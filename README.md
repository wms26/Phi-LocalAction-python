<div align="center">
<h1>Phi-LocalAction-python-Android</h1>
使用python实现的phigros手机端本地数据操作喵<br>
注意本项目已经猫化了喵，带有大量喵元素喵，介意者勿用喵！<br>
本版是只保留手机端功能的 Android / Termux 适配 Fork喵，基于 [wms26 / Phi-LocalAction-python](https://github.com/wms26/Phi-LocalAction-python) v0.8beta-Alpha喵<br><br>

[![上游仓库喵](https://img.shields.io/badge/GitHub-wms26%2FPhi--LocalAction--python-blue?style=for-the-badge&logo=Github)](https://github.com/wms26/Phi-LocalAction-python)
[![本 Fork 许可证喵](https://img.shields.io/badge/License-GPLv3-orange?style=for-the-badge&logo=Gnu)](LICENSE)

[![PhigrosLibrary](https://img.shields.io/badge/文酱-Phigros_Library-blue?style=for-the-badge&logo=Github)](https://github.com/7aGiven/PhigrosLibrary)
[![phi-plugin](https://img.shields.io/badge/废酱-phi--plugin-blue?style=for-the-badge&logo=github)](https://github.com/Catrong/phi-plugin)
</div>

> **这是一个非官方 Fork 喵**，不在上游官方仓库中喵。感谢原作者 [wms26](https://github.com/wms26) 提供了完整的本地存档提取 / 解密 / 解析实现喵，也感谢 [nelenkov](https://github.com/nelenkov/android-backup-extractor)（abe）、[7aGiven](https://github.com/7aGiven)（PhigrosLibrary）、[Catrong](https://github.com/Catrong)（phi-plugin）等社区项目喵；完整致谢见 [CREDITS.md](CREDITS.md)喵。

## 声明喵：

1. 本项目仅作为学习参考用喵，请勿用作违法用途喵！(虽然我也想不到能做什么违法的事情就是了喵)
2. 本项目与 Pigeon Games、TapTap 没有任何关联，也未获其认可或支持喵。
3. 上游作者已明确说明喵：修改本地存档基本不可能完成喵，请不要尝试把修改后的存档覆盖回游戏喵，否则可能导致 Phigros 进度重置喵；后果自负喵。
4. 本 Fork 沿用上游 **GNU GPLv3** 许可证喵（`LICENSE` 取自上游仓库喵）；原作者的版权归原作者所有喵，本 Fork 的修改同样以 GPLv3 发布喵。

## 改了什么喵（相对上游 v0.8beta-Alpha）

上游版本面向 Windows喵，默认依赖 `PhiLocalLib/adb/adb.exe`、`jdk-11.0.22\\bin\\java.exe` 和 `abe.jar`喵，在 Termux 里会直接报 `adb工具不见了喵`喵。本 Fork 只保留手机端能用的功能喵：

| 文件 | 改动 |
|---|---|
| `PhiLocalLib/ActionLib.py` | 只保留配置读取、AES 加解密、命令执行等手机端需要的函数喵 |
| `PhiLocalLib/config.yaml` | 只保留手机端配置项喵：`package`、`save`、`userdata_name`、`outpath`、`check_file`、`check`喵 |
| `PhiLocalLib/GetPgrUserdata.py` | 只保留 `is_termux()` 与 `get_userdata_direct()`，Root 下直接复制 `.userdata` 与主存档喵 |
| `GetSave.py` | 只保留 Root 直读方式喵，不再走 adb backup 喵 |
| `GetSession.py` | 只保留 Root 直读 `.userdata` 喵 |
| `PhiLocalLib/requirement.txt` | 只保留 `pyyaml`、`pycryptodome` 两个 pip 包喵 |
| `termux-setup.sh` | 一键安装 Termux 的 `python python-pip` + pip 依赖喵 |
| `.gitignore` | 忽略存档、`DecryptSave.xml`、`.userdata` 等喵 |
| 移除文件 | 加密相关 `EncryptSave.py`、`EncryptJsonSave.py`、`PhiLocalLib/EncryptPgrLocalSave.py`喵；废弃的 `PhiLocalLib/ModifyPgrLocalSave.py`喵；电脑端流程 `PhiLocalLib/GetPgrLocalSave.py`、`PhiLocalLib/abe.jar`喵；之前已删的 `PhiLocalLib/adb/`、`.idea/`、`fuck_adb.py`喵 |

## 声明喵（省略了什么功能）

- 上游已废弃的 **存档修改** 功能（`ModifyPgrLocalSave.py`）一并废弃喵，不再保留喵。
- 只保留手机端功能喵：Windows 的 `adb backup` + `abe.jar` 解包流程已删除喵；如果你的存档来自电脑上的 ab 备份喵，请先在上游电脑版解出 `com.PigeonGames.Phigros.v2.playerprefs.xml` 再放到本目录解密喵。
- 加密回写脚本没有保留喵（会话里只用到了提取 / 解密 / 解析 / sessionToken喵）；如果以后需要可以再移植喵。

## 环境准备喵！

1. 手机需安装 **Termux** 喵（F-Droid 或 GitHub 版本，不要用 Google Play 已停更的旧版喵）。
2. 需要 Python喵（Termux 里为 3.13，上游建议 Python>=3.9喵）。
3. 需要 `pip`喵，Termux 里用 `pkg install python-pip` 安装喵。
4. 需要 root 权限喵（读取 `/data/data/com.PigeonGames.Phigros/` 私有目录用喵）。

### Termux 系统包（用 `pkg` 安装，**不是** pip 包喵）

```bash
pkg install python python-pip
```

| 包 | 为什么需要喵 |
|---|---|
| `python` | 运行项目的 Python 3 脚本喵 |
| `python-pip` | 提供 pip喵；装它时会一起装 `python-ensurepip-wheels`（pip 引导用）喵。**验证：`python -m pip --version`**喵 |

（之前的 `android-tools`、`openjdk-25`、`libxml2`、`libxslt`、`clang` 已经不需要了喵：本版删掉了 adb / abe / lxml 相关功能喵。）

### Python 包（用 pip 安装喵）

```bash
python -m pip install -r PhiLocalLib/requirement.txt
# 或在网络慢时换国内源喵
python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r PhiLocalLib/requirement.txt
```

`PhiLocalLib/requirement.txt` 就是**每行一个 pip 包名**喵，不要往里写 `pkg install` 的包喵（那些不是 pip 包，会安装失败喵）：

```text
pyyaml
pycryptodome
```

- `pyyaml`：读 `config.yaml` 喵；`pycryptodome`：AES 加解密（提供 `Crypto.Cipher`）喵。
- **不要装** PyPI 上已废弃的 `Crypto` / `crypto` / `pycrypto` 包喵，装错了先 `pip uninstall crypto pycrypto pycryptodome -y` 再重装喵。
- 不想手动敲也可以直接运行 `sh termux-setup.sh`喵。

### 存储权限与 root 权限喵

- Termux 第一次访问 `/storage/emulated/0` 需要执行 `termux-setup-storage` 并允许授权喵。
- 如果脚本放在 `/sdcard/...` 下喵，可以直接 `cd /storage/emulated/0/<你的目录>`喵；**不要先 `su` 再运行 `python`**喵，`su` 会切到 `/system/bin/sh`，Termux 的 `python` 不在那个 shell 的 `PATH` 里喵。需要用 root 直读时建议在 Termux 里用 `tsu`喵；或者在 `su` 下用 Termux 的 python 完整路径 `/data/data/com.termux/files/usr/bin/python` 运行喵。

## 使用喵！

在项目根目录（例如 `/storage/emulated/0/NP/apks/Phi-LocalAction-python-Android`）执行喵：

### 获取手机phigros本地存档喵：

```
python GetSave.py [noget]
```

通过 root 直读把 `/data/data/com.PigeonGames.Phigros/shared_prefs/com.PigeonGames.Phigros.v2.playerprefs.xml` 复制到当前目录喵（需要终端已获 root 权限喵）。
`noget`：不提取喵，直接检查当前目录已有存档喵（**注意这个是方便debug的喵，不懂最好就别带这个参数**喵）。

### 存档解密喵：

目前能解密存档所有数据喵，输出同原存档一样的xml格式文件喵

```
python DecryptSave.py
```

运行后会读取目录下的`com.PigeonGames.Phigros.v2.playerprefs.xml`存档喵，然后输出已解密的`DecryptSave.xml`文件喵，同时生成 `skip_keys.txt`（本次未加密、需要跳过的键喵）。

### 存档解析：

说是说解析喵，严格来讲并不完全是喵，所以可以说是将xml存档转换解析并整理归类输出为json文件喵，但是大部分数据条目因为其命名的难懂性所以不整理归类了喵（已经整理差不多了喵，剩下的整理了也没有什么大用了喵）

```
python FormatSave.py
```

运行后会读取目录下`DecryptSave.xml`已解密存档文件喵，然后经解析后输出`DecryptSave.json`文件喵

`DecryptSave.json`文件的数据结构可以参考`PhiLocalLib/FormatPgrLocalSave.py`中`game_save`的定义喵，也可以参考[JsonSave格式说明喵](./Json_Info.md)喵

### 获取sessionToken喵：

Mivik已经做了有手机版软件了喵，其他提取方法可以参考一下[Mivik的bot说明文档](https://mivik.moe/pgr-bot-help/)喵，要软件可以去[Mivik的频道](https://pd.qq.com/s/dxabi3law)喵，频道里面也有完整的bot可以用喵

```
python GetSession.py [noget]
```

通过 root 直读 `/data/data/com.PigeonGames.Phigros/files/.userdata` 并输出 sessionToken喵。
`noget`：不获取userdata文件喵，直接读取当前目录的 `.userdata`喵（**注意这个是方便debug的喵，不懂最好就别带这个参数**喵）。

### 关于配置文件config.yaml：

直接拿编辑器打开`PhiLocalLib/config.yaml`就可以了喵，本喵认为那点注释足够说明清楚各项配置的用途了喵

Android 版的键值与上游一致喵，只是删掉了 Windows 用的 `adb` / `java` / `abe` 项喵：

- `package: com.PigeonGames.Phigros`：Phigros 的包名喵。
- `save: apps/com.PigeonGames.Phigros/sp/com.PigeonGames.Phigros.v2.playerprefs.xml`：存档在解包压缩包中的路径喵（保留兼容用喵）。
- `userdata_name: .userdata`：`.userdata` 文件名喵。
- `outpath: ./`：输出目录喵（相对运行脚本的当前目录喵）。
- `check_file: False`：Android 版无 Windows 工具，默认关闭检查喵。
- **`check:` 段必须保留**喵，否则旧代码读 `check` 会报 `KeyError: 'check'`喵（新版已做兜底，但建议保留喵）。
- YAML **不能用 Tab 缩进**喵，改配置时注意用空格喵，冒号后要有空格喵；改完可验证喵：

```bash
python -c "import yaml; yaml.safe_load(open('PhiLocalLib/config.yaml')); print('OK')"
```

## 已知限制喵

- Root 直读目前针对 `/data/data/<包名>/shared_prefs/` 与 `/data/data/<包名>/files/` 下的 Phigros 文件喵；如果改包名，请同步修改 `package:`喵。
- 只支持手机端喵：电脑的 ab 备份解包（adb + abe.jar）需要用上游电脑版处理喵。
- 本版**不包含**存档加密回写 / 存档修改功能喵（上游已废弃 / 本 Fork 未保留喵）。

## 未来计划功能喵！（沿用上游）

- [x] **存档提取喵：** root 直读主存档喵
- [x] **存档解密喵：** 完全解密所有数据喵
- [x] **存档解析喵：** 简单归类整理各数据喵
- [ ] **存档修改喵：** 已废弃，后续不再更新此功能（鸽游对本地存档有检查，修改基本不可能完成喵）
- [x] **其他喵：** 获取本地 SessionToken、模块化喵
- [x] **Android 适配喵：** 只保留手机端功能、config 精简、requirement 精简、移除 Windows 专用文件喵

## 喵喵喵~

此项目仅仅用于本地操作喵，云端操作可以看看[文酱](https://github.com/7aGiven)的项目[PhigrosLibrary](https://github.com/7aGiven/PhigrosLibrary)喵(本文档前面也留了链接喵)

喵！小小宣传一下[废酱](https://github.com/Catrong)的项目[Phi-Plugin](https://github.com/catrong/phi-plugin)，是一个适用于`Yunzai-Bot V3`的`Phigros`辅助插件喵！(本文档前面也留了链接喵)

介于本喵懒惰的性格喵，本项目也许应该可能大概会在未来也可能在现在某个时间突然停更或者消失喵(bushi)

(小声BB：我也不知道我为什么要写本地存档操作喵，就当是消遣吧喵。想专门搞这方面的大佬还是移步到[文酱](https://github.com/7aGiven)的项目[PhigrosLibrary](https://github.com/7aGiven/PhigrosLibrary)吧喵)

(快去给[文酱](https://github.com/7aGiven)和[废酱](https://github.com/Catrong)的项目点star喵！)