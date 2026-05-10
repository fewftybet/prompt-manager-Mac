"""应用主入口"""

import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from prompt_manager.database import Database
from prompt_manager.ui.main_window import MainWindow


def main():
    """主函数"""
    # 启用高 DPI 支持
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    
    # 创建应用
    app = QApplication(sys.argv)
    app.setApplicationName("Prompt Manager")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("PromptManager")
    
    # 设置全局字体
    font = QFont("SF Pro Text", 13)
    app.setFont(font)
    
    # 加载全局样式表
    import os
    style_path = os.path.join(os.path.dirname(__file__), 'resources', 'styles', 'global.qss')
    if os.path.exists(style_path):
        with open(style_path, 'r', encoding='utf-8') as f:
            app.setStyleSheet(f.read())
    
    # 初始化数据库
    db = Database()
    
    # 创建主窗口
    window = MainWindow(db)
    window.show()
    
    # 运行应用
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
