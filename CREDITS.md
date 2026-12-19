# 致谢 / Credits喵~

## 原作者与上游项目喵

- **wms26** — [Phi-LocalAction-python](https://github.com/wms26/Phi-LocalAction-python)喵
  - 本地存档提取（adb backup + abe 解包）、AES 解密/加密、存档格式化与 sessionToken 读取的原始实现喵，以及大量注释与文档都来自原作者喵。
  - 本仓库是非官方 Fork喵：`Phi-LocalAction-python-Android`喵，由 `wms26` 的 v0.8beta-Alpha 源码适配 Termux / Android 手机端喵，保留其原项目结构与猫化注释风格喵。
  - 上游许可证为 **GNU GPLv3**喵（见 [LICENSE](LICENSE)，取自上游仓库后续提交喵），本 Fork 沿用同一许可证喵；所有修改文件顶部保留了原作者的说明注释喵。
- **nelenkov** — [android-backup-extractor (abe)](https://github.com/nelenkov/android-backup-extractor)喵
  - 上游用 `abe.jar` 在电脑上解包 `.ab` 备份喵；本 Fork 只保留手机端功能，已不再打包/调用它喵（致谢原作者喵）。
- **Mivik** — [PGR Bot 帮助文档](https://mivik.moe/pgr-bot-help/)喵
  - 获取 sessionToken 的替代途径参考了其文档与手机端工具喵。

## 社区文档 / 参考喵

- [PhigrosLibrary](https://github.com/7aGiven/PhigrosLibrary)（7aGiven / 文酱）— 云端操作思路参考喵。
- [phi-plugin](https://github.com/Catrong/phi-plugin)（Catrong / 废酱）— 上游文档中提到的 Phigros 辅助插件喵。

## 本 Fork 的改动（Android / Termux 适配）喵

- `PhiLocalLib/ActionLib.py`：只保留配置读取、AES 加解密、命令执行等手机端需要的函数喵；`check` 配置段缺失不再报 `KeyError`喵。
- `PhiLocalLib/GetPgrUserdata.py`：只保留 `is_termux()` 与 `get_userdata_direct()`喵，Root 下可直接复制 `.userdata` 与 `com.PigeonGames.Phigros.v2.playerprefs.xml`喵。
- `GetSave.py` / `GetSession.py`：只保留 Root 直读方式喵，不再依赖 adb / abe 喵。
- `PhiLocalLib/config.yaml`：只保留手机端配置项喵（`package`、`save`、`userdata_name`、`outpath`、`check_file`、`check`）喵。
- `PhiLocalLib/requirement.txt`：只保留 `pyyaml`、`pycryptodome` 两个 pip 包喵，并补充注释与 Termux 安装说明喵；新增 `termux-setup.sh` 一键安装脚本喵。
- 移除文件喵：`PhiLocalLib/adb/`（Windows 专用 adb.exe 等喵）、`.idea/`（IDE 配置喵）、`fuck_adb.py`（仅用于关闭 Windows adb 服务喵）、加密回写脚本（`EncryptSave.py`、`EncryptJsonSave.py`、`PhiLocalLib/EncryptPgrLocalSave.py`喵）、上游已废弃的 `PhiLocalLib/ModifyPgrLocalSave.py`喵、电脑端流程 `PhiLocalLib/GetPgrLocalSave.py` 与 `PhiLocalLib/abe.jar`喵。
- **重要说明喵**：本 Fork 不包含任何用户存档喵；`*.xml`、`*.ab`、`.userdata` 等运行产物已写入 `.gitignore`喵。

## 免责声明喵

本 Fork 仅用于本地学习与备份查看喵，不改变原项目“不修改游戏数据、不破坏游戏平衡”的立场喵；因使用产生的任何后果由使用者自行承担喵。