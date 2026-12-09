"""Decrypt authenticated build input into the ephemeral runner directory."""
import base64
import hashlib
import io
import json
import os
import stat
import sys
import zipfile
from pathlib import Path, PurePosixPath
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

MAGIC = b"XMLINKCI1"
AAD = b"xm-mt5-link/source/v1"


def decrypt_input(payload, key, metadata, destination):
    if metadata.get("format") != 1 or hashlib.sha256(payload).hexdigest() != metadata["encrypted_sha256"]:
        raise ValueError("Encrypted input checksum mismatch")
    if len(key) != 32 or not payload.startswith(MAGIC) or len(payload) < len(MAGIC) + 28:
        raise ValueError("Invalid encrypted input")
    start = len(MAGIC)
    raw = AESGCM(key).decrypt(payload[start:start + 12], payload[start + 12:], AAD)
    if hashlib.sha256(raw).hexdigest() != metadata["plaintext_sha256"]:
        raise ValueError("Decrypted input checksum mismatch")
    destination = Path(destination)
    if destination.exists():
        raise ValueError("Build directory already exists")
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        infos = archive.infolist()
        if len(infos) > 400 or len({entry.filename for entry in infos}) != len(infos) or sum(entry.file_size for entry in infos) > 32 * 1024 * 1024:
            raise ValueError("Invalid source inventory")
        for entry in infos:
            name = PurePosixPath(entry.filename)
            if (name.is_absolute() or ".." in name.parts or str(name) != entry.filename or "\\" in entry.filename or ":" in entry.filename
                    or stat.S_ISLNK(entry.external_attr >> 16) or entry.is_dir()):
                raise ValueError("Unsafe source path")
        destination.mkdir(parents=True)
        for entry in infos:
            path = destination / entry.filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(archive.read(entry))


if __name__ == "__main__":
    encoded = os.environ.pop("XM_BUILD_KEY", "")
    if not encoded:
        raise SystemExit("Repository secret XM_BUILD_KEY is missing")
    root = Path.cwd()
    decrypt_input((root / "build/source.enc").read_bytes(), base64.b64decode(encoded, validate=True),
                  json.loads((root / "build/source.json").read_text(encoding="utf-8")), Path(sys.argv[1]))
    print("Authenticated build input ready; issuer private key is not present.")
