"""Only authenticated, encrypted MSVC objects may leave the ephemeral runner."""
import base64
import io
import os
from pathlib import Path, PurePosixPath
import shutil
import sys
import zipfile

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

LIMIT = 256 * 1024 * 1024
CONTEXT = b'xm-mt5-link/windows-clcache/v1/'


def seal(directory, key, scope):
    stream = io.BytesIO()
    size = 0
    with zipfile.ZipFile(stream, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=1) as archive:
        for path in sorted(directory.rglob('*')):
            if path.is_file() and not path.is_symlink():
                size += path.stat().st_size
                if size > LIMIT:
                    raise ValueError('oversized cache')
                archive.write(path, path.relative_to(directory).as_posix())
    if not size:
        raise ValueError('empty cache')
    nonce = os.urandom(12)
    return nonce + AESGCM(key).encrypt(nonce, stream.getvalue(), CONTEXT + scope.encode())


def restore(payload, directory, key, scope):
    raw = AESGCM(key).decrypt(payload[:12], payload[12:], CONTEXT + scope.encode())
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        files = archive.infolist()
        if len(files) > 50000 or sum(f.file_size for f in files) > LIMIT:
            raise ValueError('oversized cache')
        for item in files:
            path = PurePosixPath(item.filename)
            if (path.is_absolute() or '..' in path.parts or str(path) != item.filename or
                    ':' in item.filename or '\\' in item.filename or item.is_dir()):
                raise ValueError('invalid cache path')
        archive.extractall(directory)


def main(action):
    directory = Path(os.environ['RUNNER_TEMP']) / 'xmlink-clcache'
    blob = Path(os.environ['RUNNER_TEMP']) / 'xmlink-cache.enc'
    scope = os.environ['CACHE_SCOPE']
    key = base64.b64decode(os.environ.pop('XM_BUILD_KEY'), validate=True)
    if action == 'restore':
        if not blob.is_file():
            print('No prior compiler cache. Building from scratch.')
            return
        try:
            if blob.stat().st_size > LIMIT + 1024 * 1024:
                raise ValueError('oversized cache')
            restore(blob.read_bytes(), directory, key, scope)
            print('Authenticated compiler cache restored.')
        except Exception:
            if directory.exists():
                shutil.rmtree(directory)
            print('::warning::Invalid compiler cache ignored. Building from scratch.')
        finally:
            blob.unlink(missing_ok=True)
    elif action == 'save':
        sealed = seal(directory, key, scope)
        blob.write_bytes(sealed)
        print('Encrypted compiler cache prepared:', len(sealed), 'bytes')
    else:
        raise ValueError('unknown action')


if __name__ == '__main__':
    main(sys.argv[1])
