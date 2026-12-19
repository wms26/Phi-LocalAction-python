# 萌新写的代码喵，可能不是很好喵，但是已经尽可能注释了喵，希望各位大佬谅解喵=v=
# Android / Termux 版：只保留手机端功能喵，存档通过 root 直读提取喵
# ----------------------- 导包区 -----------------------
from PhiLocalLib.ActionLib import config  # 读取配置文件喵
from PhiLocalLib.GetPgrUserdata import get_userdata_direct  # 导入 root 直读函数喵
import sys  # 用于接受命令行参数喵
import os  # 用于判断文件是否存在喵

# ---------------------- 定义赋值区 ----------------------

arguments = sys.argv  # 获取调用脚本时的参数喵
skip = len(arguments) > 1 and arguments[1].lower() == 'noget'  # 是否跳过提取喵(debug时用喵，不懂最好别带喵)

# ----------------------- 运行区 -----------------------

if not skip:
    print('[Info]正在通过 root 直读获取 phigros 存档喵（需要 root 权限喵）')
    get_userdata_direct(config('package'), name='com.PigeonGames.Phigros.v2.playerprefs.xml')  # 直读主存档喵
else:
    print('[Info]已跳过提取喵，请确认当前目录已有 com.PigeonGames.Phigros.v2.playerprefs.xml 喵')
    if not os.path.exists(os.path.join(config('outpath'), 'com.PigeonGames.Phigros.v2.playerprefs.xml')):
        print('[Warn]没找到存档文件喵，后面的解密可能会失败喵！')
        