#!/usr/bin/env python3
"""
测试窗口显示
"""
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from AppKit import (
    NSApplication, NSApp, NSApplicationActivationPolicyRegular,
    NSWindow, NSTitledWindowMask, NSClosableWindowMask,
    NSMiniaturizableWindowMask, NSResizableWindowMask,
    NSBackingStoreBuffered, NSScreen, NSMakeRect
)
from Foundation import NSObject
import objc

class TestWindow(NSWindow):
    def init(self):
        self = objc.super(TestWindow, self).init()
        if self:
            screen = NSScreen.mainScreen()
            frame = screen.frame()
            
            # 窗口尺寸
            width = 800
            height = 600
            x = (frame.size.width - width) / 2
            y = (frame.size.height - height) / 2
            
            # 初始化窗口
            self.initWithContentRect_styleMask_backing_defer_(
                NSMakeRect(x, y, width, height),
                NSTitledWindowMask | NSClosableWindowMask |
                NSMiniaturizableWindowMask | NSResizableWindowMask,
                NSBackingStoreBuffered,
                False
            )
            
            self.setTitle_("测试窗口")
        return self

def main():
    app = NSApplication.sharedApplication()
    app.setActivationPolicy_(NSApplicationActivationPolicyRegular)
    
    window = TestWindow.alloc().init()
    window.makeKeyAndOrderFront_(None)
    
    print("窗口已创建并显示")
    app.run()

if __name__ == "__main__":
    main()
