#!/bin/bash

# 提示词管理工具 - 快速启动脚本

echo "🚀 启动提示词管理工具..."

# 检查 Python 版本
python3 --version

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "⚠️  未检测到虚拟环境，正在创建..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
echo "📦 检查依赖..."
pip install -q -r requirements.txt

# 运行应用
echo "✨ 启动应用..."
python -m prompt_manager.main
