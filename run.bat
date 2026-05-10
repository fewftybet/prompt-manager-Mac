@echo off
REM 提示词管理工具 - Windows 快速启动脚本

echo 🚀 启动提示词管理工具...

REM 检查 Python 版本
python --version

REM 检查虚拟环境
if not exist "venv" (
    echo ⚠️  未检测到虚拟环境，正在创建...
    python -m venv venv
)

REM 激活虚拟环境
call venv\Scripts\activate.bat

REM 安装依赖
echo 📦 检查依赖...
pip install -q -r requirements.txt

REM 运行应用
echo ✨ 启动应用...
python -m prompt_manager.main

pause
