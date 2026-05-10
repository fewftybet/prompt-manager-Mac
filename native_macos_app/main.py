"""
提示词管理工具 - macOS 原生版本
使用 PyObjC 和 Cocoa 框架
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from AppKit import NSApplication, NSApp, NSApplicationActivationPolicyRegular
from Foundation import NSObject
import objc

from native_macos_app.ui.app_delegate import AppDelegate


def main():
    """主函数"""
    # 创建 NSApplication
    app = NSApplication.sharedApplication()
    
    # 设置应用激活策略（显示 dock 图标）
    app.setActivationPolicy_(NSApplicationActivationPolicyRegular)
    
    # 创建应用委托
    delegate = AppDelegate.alloc().init()
    app.setDelegate_(delegate)
    
    # 激活应用
    app.activateIgnoringOtherApps_(True)
    
    # 运行应用主循环
    app.run()


if __name__ == "__main__":
    main()
