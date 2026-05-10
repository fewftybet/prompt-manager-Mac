#!/bin/bash

echo "📦 正在安装依赖..."
pip3 install PyQt6 PyQt6-Qt6 PyQt6-sip markdown py2app

echo ""
echo "✅ 依赖安装完成！"
echo ""
echo "🚀 现在可以运行应用："
echo "   python3 -m prompt_manager.main"
echo ""
echo "或者使用启动脚本："
echo "   ./run.sh"
