# XM × MT5 Windows 下载

v1.029 首次打开可直接导出机器申请，无需填写交易账号。指纹浏览器直接上传 XM-MT5-Link-Extension.zip。插件 0.3.10 支持在未接入网站上按需导出脱敏兼容报告，不会启用该站交易。升级前停止并退出，备份及保留 config、groups 和 runtime，更新完整包和插件。已有 EA 1.020 与原授权可继续使用。

支持模拟账户与实盘账户，首次配置须明确选择账户类型，当前反向开仓适配黄金。支持普通 Chrome、比特、HubStudio。

## 固定下载地址

- [Windows x64 完整包](https://github.com/goodperson888/xm-mt5-link/releases/latest/download/XM-MT5-Link-Windows-x64.zip)
- [Windows 包 SHA-256](https://github.com/goodperson888/xm-mt5-link/releases/latest/download/XM-MT5-Link-Windows-x64.zip.sha256)
- [浏览器插件 ZIP](https://github.com/goodperson888/xm-mt5-link/releases/latest/download/XM-MT5-Link-Extension.zip)
- [使用说明](docs/使用说明.html)

每次手动发布成功以上链接都会指向新版本，无需更换客户下载链接。旧版本保存在 Releases，更新由用户手动下载，不会后台自动升级。

## 客户使用

首次打开先点“导出机器申请”，把 .xmlreq 交给发行方；收到 .xmllic 后点“导入离线授权”。不需要预填账号、安装 EA 或登录网页。点“进入账户组管理 → 新增账户组”再配置交易账户。指定账户白名单用户可先进入账户组管理，逐组配置后导出指定账户申请。

比特／HubStudio 上传插件时，直接选完整包解压后与 XM-Link.exe 同目录的 `XM-MT5-Link-Extension.zip`，不解压、不改后缀。普通 Chrome 选择“加载已解压的扩展程序”，选 `extension` 目录。每个环境只保留一份插件。

不兼容的网址（例如 `my.xmwebsite.online/trades/positions`）目前仅可诊断。打开目标 XM 持仓页，手动切换一次挂单、历史、持仓后，点插件 → “网址不兼容？导出兼容报告” → “导出当前网页兼容报告”，将下载的 `XM-site-*.json` 交给支持人员。无需导入连接文件或启动交易。报告保留域名、脱敏路径、页面语言、已识别的控件和近期同源接口路径模板；不保存页面原文、账号、链接参数、Cookie 或响应内容，不会自动上传。若浏览器限制读取，报告只含脱敏地址与版本等基础信息。

下载上面的 **Windows x64 完整包**（文件名 `XM-MT5-Link-Windows-x64.zip`），解压到独立文件夹后直接双击 **XM-Link.exe**，也可用“启动联动.cmd”。请保留 EXE 同目录全部文件。单独的插件包、GitHub 的 Source code ZIP 和绿色 Code → Download ZIP 都不是完整程序。

按向导选择账户类型、填写账户并安装 EA；MT5 挂载 EA 并加载本组 set、允许本组 WebRequest 地址。在实际使用的浏览器环境装插件，导入本组连接文件。客户无需安装 Python、Git 或编译工具。

HubStudio：目标环境 → 编辑环境 → 高级设置 → 端口扫描保护 → “允许被扫描的本地网络端口”追加本组端口，默认 `18767`。保留保护和已有项，保存后关闭并重开环境。多组使用界面实际端口；仅允许网址 `127.0.0.1` 不能代替端口放行。

桌面点“检查连接”，确认两边就绪；核对已导入的授权，再手动启动。暂停跟开保留退出保护；停止或关控制窗口关闭全部联动。双边全平清理两个账户全部持仓和挂单。详细规则见包内“使用说明.html”。

v1.026新增机器共享离线授权：同一电脑及系统用户导入一次，各账户组共享有效期和最多同时运行组数；组数由发行方选择1～100（默认3），可配置更多组，换账户请新增独立组。各组仍须独立浏览器环境和MT5终端。旧固定账户对授权继续仅适用于原账户，升级机器授权需重签，公钥无需更换。空仓暂停可释放名额，有仓位／挂单或待核对结果时暂停仍占名额；超额或到期禁止新增跟开，已有仓位退出保护继续。

## 发行方手动打包

进入本仓库 **Actions → 手动打包 Windows → Run workflow**，选择是否发布，然后点 Run workflow。只有此手动入口，没有 push、PR、定时打包；修改仓库不会自动发布。

Windows runner 编译独立 EXE，验证资源签名、强制离线授权、Tk 和隔离 EA 安装。全部通过后才生成公开 Release；失败保留旧下载版本。可取消“发布”只生成 Actions 构建产物。

公开仓库仅保存流程、使用文档和 AES-GCM 加密构建输入；解密密钥使用仓库 Actions Secret，签发私钥仍留在发行方本机。仓库及 Release 不包含授权签发私钥、客户账户配置或运行记录。原始源码更新后，由发行方本机重新准备加密输入并提交，再手动打包。

开发明文源码另存于发行方私有仓库 `goodperson888/xm-mt5-link-source`，使用获授权的 GitHub 账号拉取。这里是客户下载与手动构建入口。

CI 安装自检不等于券商交易验收；真实 Stop Out、多品种、非空挂单和客户机器的实际执行仍需对应验证。软件未附 Windows Authenticode 代码签名证书。

实盘模式已增加配置和账户类型隔离；尚未进行券商实盘成交或真实 Stop Out 现场验收。旧模拟配置不会自动切换实盘，新账户类型请新增账户组重新配置。
