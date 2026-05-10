#!/usr/bin/env python3
"""
启动器 - 用于从 .app 包启动应用
"""
import sys
import os

# 获取 launcher.py 所在目录
launcher_dir = os.path.dirname(os.path.abspath(__file__))
# Resources 目录是 launcher_dir 的父目录
resources_dir = os.path.dirname(launcher_dir)

# 添加 Resources 到 Python 路径
sys.path.insert(0, resources_dir)

# 切换到 Resources 目录
os.chdir(resources_dir)

# 导入并启动主程序
try:
    # 直接导入 simple_main，因为 native_macos_app 已经在路径中
    from simple_main import main
    main()
except Exception as e:
    import traceback
    # 写入日志文件（使用 /tmp 目录，确保可写）
    log_path = "/tmp/PromptManager.log"
    with open(log_path, "w") as f:
        f.write(f"Python version: {sys.version}\n")
        f.write(f"Python path: {sys.path}\n")
        f.write(f"Current dir: {os.getcwd()}\n")
        f.write(f"Launcher dir: {launcher_dir}\n")
        f.write(f"Resources dir: {resources_dir}\n")
        f.write(f"Error: {e}\n")
        f.write(traceback.format_exc())
    # 重新抛出异常
    raise
