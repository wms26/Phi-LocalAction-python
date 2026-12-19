# 萌新写的代码喵，可能不是很好喵，但是已经尽可能注释了喵，希望各位大佬谅解喵=v=
# Android / Termux 版：存档提取只走 root 直读喵（Windows 的 adb/abe 流程已废弃喵）
# ----------------------- 导包区 -----------------------
from os import environ, geteuid  # 判断 Termux 环境与 root 权限喵
from os.path import join, exists  # 路径拼接/存在性判断喵

from PhiLocalLib.ActionLib import config, runCmd  # 读配置、跑复制命令喵

# ---------------------- 定义赋值区 ----------------------


def is_termux() -> bool:
    """是否运行在 Termux 中喵"""
    return environ.get('PREFIX', '').startswith('/data/data/com.termux')


def get_userdata_direct(package_name: str = None, out_path: str = None, doExit: bool = True, name: str = '.userdata', src: str = None):
    """Android / Termux 下直接读取 app 私有目录里的数据喵（需要 root 权限喵）\n
    package_name：应用包名喵(默认读配置)喵\n
    out_path：输出路径喵(默认 outpath 下)喵\n
    doExit：失败时是否直接退出喵\n
    name：要复制的文件名喵(默认 .userdata)喵\n
    src：直接指定源文件路径喵(可选)"""
    package_name = package_name or config('package')
    out_path = out_path or join(config('outpath'), name)
    if src is None:
        if name == '.userdata':
            src = f'/data/data/{package_name}/files/.userdata'  # 应用私有目录里的账号缓存喵
        elif name.endswith('.xml'):
            src = f'/data/data/{package_name}/shared_prefs/{name}'  # Phigros 主存档喵
        else:
            src = f'/sdcard/Android/data/{package_name}/files/{name}'  # 其他文件走外置数据目录喵
    print(f'[Info]正在直读数据喵，源路径："{src}"')
    if geteuid() != 0:
        print('[Error]直读需要 root 权限喵！请先执行 tsu（推荐，保留 Termux 环境），或在 su 下用 Termux python 的完整路径运行喵')
        if doExit:
            exit()  # 输出完错误直接跑路喵(诶嘿)
        return None
    # 用系统命令复制喵，避免 Python 以非 root 身份读不到 app 私有目录喵
    cmd = f'cp "{src}" "{out_path}" && chmod 644 "{out_path}"'
    output = runCmd(cmd, outerr=True)
    if output is not None and not exists(out_path):
        print('[Error]直读失败喵：' + str(output))
        if doExit:
            exit()
        return None
    print(f'[Info]直读完成喵！保存路径："{out_path}"')
    return out_path