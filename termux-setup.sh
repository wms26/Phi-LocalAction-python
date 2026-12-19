#!/usr/bin/env sh
# Termux 一键准备喵（在项目根目录执行：sh termux-setup.sh）
# 依次安装：Python + pip、Python 包喵
set -e

echo '[Info] 安装 Termux 系统包喵（python python-pip）'
pkg install -y python python-pip

echo '[Info] 安装 Python 依赖喵'
python -m pip install -r PhiLocalLib/requirement.txt

echo '[Info] 安装完成喵！现在可以：python DecryptSave.py'