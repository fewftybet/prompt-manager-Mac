"""
应用委托 - 管理应用生命周期和菜单
"""

import objc
from AppKit import (
    NSObject, NSApplication, NSMenu, NSMenuItem, NSAlert,
    NSInformationalAlertStyle, NSWarningAlertStyle
)
from Foundation import NSObject, NSBundle

from native_macos_app.ui.main_window import MainWindow
from native_macos_app.services.database_manager import DatabaseManager


class AppDelegate(NSObject):
    """应用委托类"""
    
    window = objc.IBOutlet()
    db_manager = None
    
    def applicationDidFinishLaunching_(self, notification):
        """应用启动完成"""
        # 初始化数据库
        self.db_manager = DatabaseManager.alloc().init()
        
        # 创建主窗口
        self.window = MainWindow.alloc().initWithDatabase_(self.db_manager)
        
        # 创建菜单栏
        self.setupMenuBar()
        
        # 显示窗口（必须在最后）
        if self.window:
            self.window.makeKeyAndOrderFront_(None)
            self.window.center()
        
        return True
    
    def applicationShouldTerminateAfterLastWindowClosed_(self, sender):
        """最后一个窗口关闭时退出"""
        return True
    
    def applicationShouldTerminate_(self, sender):
        """应用终止"""
        if self.db_manager:
            self.db_manager.close()
        return True
    
    def setupMenuBar(self):
        """设置菜单栏"""
        main_menu = NSApp().mainMenu()
        if not main_menu:
            main_menu = NSMenu.alloc().initWithTitle_("MainMenu")
            NSApp().setMainMenu_(main_menu)
        
        # === 应用菜单 ===
        app_menu = NSMenu.alloc().initWithTitle_("Prompt Manager")
        
        about_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "关于提示词管理工具", "orderFrontStandardAboutPanel:", "")
        app_menu.addItem_(about_item)
        
        app_menu.addItem_(NSMenuItem.separatorItem())
        
        services_menu = NSMenu.alloc().initWithTitle_("Services")
        services_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "Services", None, "")
        services_item.setSubmenu_(services_menu)
        app_menu.addItem_(services_item)
        
        app_menu.addItem_(NSMenuItem.separatorItem())
        
        hide_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "隐藏提示词管理工具", "hide:", "h")
        app_menu.addItem_(hide_item)
        
        hide_others_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "隐藏其他", "hideOtherApplications:", "")
        hide_others_item.setKeyEquivalentModifierMask_(131072 | 1048576)
        app_menu.addItem_(hide_others_item)
        
        show_all_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "显示全部", "unhideAllApplications:", "")
        app_menu.addItem_(show_all_item)
        
        app_menu.addItem_(NSMenuItem.separatorItem())
        
        quit_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "退出", "terminate:", "q")
        app_menu.addItem_(quit_item)
        
        main_menu.addItem_(app_menu)
        
        # === 文件菜单 ===
        file_menu = NSMenu.alloc().initWithTitle_("文件")
        
        new_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "新建提示词", "newPrompt:", "n")
        new_item.setTarget_(self.window)
        file_menu.addItem_(new_item)
        
        file_menu.addItem_(NSMenuItem.separatorItem())
        
        import_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "导入...", "importData:", "i")
        import_item.setTarget_(self.window)
        file_menu.addItem_(import_item)
        
        export_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "导出...", "exportData:", "e")
        export_item.setTarget_(self.window)
        file_menu.addItem_(export_item)
        
        file_menu.addItem_(NSMenuItem.separatorItem())
        
        close_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "关闭", "performClose:", "w")
        close_item.setTarget_(NSApp())
        file_menu.addItem_(close_item)
        
        main_menu.addItem_(file_menu)
        
        # === 编辑菜单 ===
        edit_menu = NSMenu.alloc().initWithTitle_("编辑")
        
        edit_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "撤销", "undo:", "z"))
        edit_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "重做", "redo:", "Z"))
        
        edit_menu.addItem_(NSMenuItem.separatorItem())
        
        edit_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "剪切", "cut:", "x"))
        edit_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "复制", "copy:", "c"))
        edit_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "粘贴", "paste:", "v"))
        edit_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "全选", "selectAll:", "a"))
        
        main_menu.addItem_(edit_menu)
        
        # === 窗口菜单 ===
        window_menu = NSMenu.alloc().initWithTitle_("窗口")
        
        window_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "最小化", "performMiniaturize:", "m"))
        window_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "缩放", "performZoom:", ""))
        
        window_menu.addItem_(NSMenuItem.separatorItem())
        
        window_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "前置所有窗口", "arrangeInFront:", ""))
        
        main_menu.addItem_(window_menu)
        
        # === 帮助菜单 ===
        help_menu = NSMenu.alloc().initWithTitle_("帮助")
        help_menu.addItem_(NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "帮助", "showHelp:", "?"))
        main_menu.addItem_(help_menu)
    
    def showAlertWithTitle_message_(self, title, message):
        """显示警告对话框"""
        alert = NSAlert.alloc().init()
        alert.setMessageText_(title)
        alert.setInformativeText_(message)
        alert.setAlertStyle_(NSInformationalAlertStyle)
        alert.runModal()
