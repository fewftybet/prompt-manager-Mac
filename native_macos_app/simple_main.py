#!/usr/bin/env python3
"""
简化版提示词管理工具 - macOS 原生版本
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from AppKit import (
    NSApplication, NSApp, NSApplicationActivationPolicyRegular,
    NSWindow, NSView, NSTableView, NSTableColumn, NSTextField, NSButton,
    NSScrollView, NSColor, NSFont, NSMakeRect, NSSize,
    NSTitledWindowMask, NSClosableWindowMask,
    NSMiniaturizableWindowMask, NSResizableWindowMask,
    NSBackingStoreBuffered, NSScreen, NSBezelBorder, NSRoundedBezelStyle,
    NSDragOperationMove, NSDragOperationNone
)
from Foundation import NSObject, NSSelectorFromString
import objc
import sqlite3
from datetime import datetime
from pathlib import Path


class SimpleDatabase:
    """简化版数据库"""
    def __init__(self):
        data_dir = Path.home() / "Library" / "Application Support" / "PromptManager"
        data_dir.mkdir(parents=True, exist_ok=True)
        self.db_path = str(data_dir / "prompts.db")
        self._init_db()
    
    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                color TEXT DEFAULT '#3B82F6',
                icon TEXT DEFAULT '📁',
                sort_order INTEGER DEFAULT 0
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS prompts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                description TEXT,
                category_id INTEGER DEFAULT 1,
                is_favorite INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 检查是否有默认分类
        cursor.execute("SELECT COUNT(*) FROM categories")
        if cursor.fetchone()[0] == 0:
            default_categories = [
                ('工作', '#3B82F6', '💼', 0),
                ('学习', '#10B981', '📚', 1),
                ('创意', '#F59E0B', '💡', 2),
                ('生活', '#EC4899', '🏠', 3),
                ('其他', '#6B7280', '📝', 4),
            ]
            cursor.executemany(
                "INSERT INTO categories (name, color, icon, sort_order) VALUES (?, ?, ?, ?)",
                default_categories
            )
        
        conn.commit()
        conn.close()
    
    def get_all_categories(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM categories ORDER BY sort_order, name")
        result = cursor.fetchall()
        conn.close()
        return result
    
    def get_all_prompts(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM prompts ORDER BY updated_at DESC")
        result = cursor.fetchall()
        conn.close()
        return result
    
    def create_prompt(self, title, content, description="", category_id=1):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            "INSERT INTO prompts (title, content, description, category_id, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
            (title, content, description, category_id, now, now)
        )
        prompt_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return prompt_id
    
    def get_prompts_by_category(self, category_id):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM prompts WHERE category_id = ? ORDER BY updated_at DESC", (category_id,))
        result = cursor.fetchall()
        conn.close()
        return result
    
    def get_favorite_prompts(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM prompts WHERE is_favorite = 1 ORDER BY updated_at DESC")
        result = cursor.fetchall()
        conn.close()
        return result
    
    def update_prompt(self, prompt_id, title, content, description, category_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            "UPDATE prompts SET title = ?, content = ?, description = ?, category_id = ?, updated_at = ? WHERE id = ?",
            (title, content, description, category_id, now, prompt_id)
        )
        conn.commit()
        conn.close()
    
    def toggle_favorite(self, prompt_id, is_favorite):
        """切换收藏状态"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE prompts SET is_favorite = ? WHERE id = ?",
            (1 if is_favorite else 0, prompt_id)
        )
        conn.commit()
        conn.close()
    
    def delete_prompt(self, prompt_id):
        """删除提示词"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM prompts WHERE id = ?", (prompt_id,))
        conn.commit()
        conn.close()
    
    def move_prompt_to_category(self, prompt_id, category_id):
        """移动提示词到指定分类"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            "UPDATE prompts SET category_id = ?, updated_at = ? WHERE id = ?",
            (category_id, now, prompt_id)
        )
        conn.commit()
        conn.close()
    
    def create_category(self, name, color='#3B82F6', icon='📁'):
        """创建新分类"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO categories (name, color, icon, sort_order) VALUES (?, ?, ?, ?)",
            (name, color, icon, 0)
        )
        category_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return category_id
    
    def delete_category(self, category_id):
        """删除分类，将提示词移动到默认分类"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 获取第一个非特殊分类作为默认分类
        cursor.execute("SELECT id FROM categories WHERE id > 0 ORDER BY id LIMIT 1")
        default_category = cursor.fetchone()
        if default_category:
            default_id = default_category[0]
            # 将该分类下的提示词移动到默认分类
            cursor.execute(
                "UPDATE prompts SET category_id = ? WHERE category_id = ?",
                (default_id, category_id)
            )
        
        # 删除分类
        cursor.execute("DELETE FROM categories WHERE id = ?", (category_id,))
        conn.commit()
        conn.close()


class SimpleWindow(NSObject):
    """简化版窗口"""
    
    def init(self):
        self = objc.super(SimpleWindow, self).init()
        if self is None:
            return None
        
        # 初始化数据库
        self.db = SimpleDatabase()
        self.prompts = []
        self.categories = []
        
        # 创建窗口
        screen = NSScreen.mainScreen()
        frame = screen.frame()
        
        width = 1000
        height = 700
        x = (frame.size.width - width) / 2
        y = (frame.size.height - height) / 2
        
        self.window = NSWindow.alloc().initWithContentRect_styleMask_backing_defer_(
            NSMakeRect(x, y, width, height),
            NSTitledWindowMask | NSClosableWindowMask |
            NSMiniaturizableWindowMask | NSResizableWindowMask,
            NSBackingStoreBuffered,
            False
        )
        
        self.window.setTitle_("提示词管理工具")
        self.window.setMinSize_(NSSize(600, 400))
        
        # 创建内容视图
        content_view = NSView.alloc().initWithFrame_(self.window.contentRectForFrameRect_(self.window.frame()))
        
        # 左侧分类列表
        self._create_category_list(content_view)
        
        # 中间提示词列表
        self._create_prompt_list(content_view)
        
        # 右侧编辑区
        self._create_editor(content_view)
        
        self.window.setContentView_(content_view)
        
        # 加载数据
        self._load_data()
        
        return self
    
    def _create_category_list(self, parent):
        """创建分类列表"""
        # 标题
        title = NSTextField.alloc().initWithFrame_(NSMakeRect(10, 650, 160, 30))
        title.setStringValue_("分类")
        title.setEditable_(False)
        title.setBezeled_(False)
        title.setDrawsBackground_(False)
        title.setFont_(NSFont.boldSystemFontOfSize_(14))
        parent.addSubview_(title)
        
        # 表格
        self.category_table = NSTableView.alloc().initWithFrame_(NSMakeRect(10, 50, 160, 590))
        column = NSTableColumn.alloc().initWithIdentifier_("category")
        column.setWidth_(140)
        self.category_table.addTableColumn_(column)
        self.category_table.setDataSource_(self)
        self.category_table.setDelegate_(self)
        
        # 注册拖拽类型 - 接收提示词拖拽
        self.category_table.registerForDraggedTypes_(["public.text", "prompt.id"])
        
        scroll = NSScrollView.alloc().initWithFrame_(NSMakeRect(10, 50, 160, 590))
        scroll.setHasVerticalScroller_(True)
        scroll.setBorderType_(NSBezelBorder)
        scroll.setDocumentView_(self.category_table)
        parent.addSubview_(scroll)
        
        # 添加按钮
        btn = NSButton.alloc().initWithFrame_(NSMakeRect(10, 10, 75, 30))
        btn.setTitle_("+ 添加")
        btn.setBezelStyle_(NSRoundedBezelStyle)
        btn.setTarget_(self)
        btn.setAction_(NSSelectorFromString('addCategory:'))
        parent.addSubview_(btn)
        
        # 删除按钮
        del_btn = NSButton.alloc().initWithFrame_(NSMakeRect(95, 10, 75, 30))
        del_btn.setTitle_("- 删除")
        del_btn.setBezelStyle_(NSRoundedBezelStyle)
        del_btn.setTarget_(self)
        del_btn.setAction_(NSSelectorFromString('deleteCategory:'))
        parent.addSubview_(del_btn)
    
    def _create_prompt_list(self, parent):
        """创建提示词列表"""
        # 标题
        title = NSTextField.alloc().initWithFrame_(NSMakeRect(190, 650, 300, 30))
        title.setStringValue_("提示词列表")
        title.setEditable_(False)
        title.setBezeled_(False)
        title.setDrawsBackground_(False)
        title.setFont_(NSFont.boldSystemFontOfSize_(14))
        parent.addSubview_(title)
        
        # 表格
        self.prompt_table = NSTableView.alloc().initWithFrame_(NSMakeRect(190, 50, 300, 590))
        col1 = NSTableColumn.alloc().initWithIdentifier_("title")
        col1.setWidth_(280)
        self.prompt_table.addTableColumn_(col1)
        self.prompt_table.setDataSource_(self)
        self.prompt_table.setDelegate_(self)
        
        # 启用右键菜单
        self.prompt_table.setMenu_(self._create_prompt_context_menu())
        
        # 启用拖拽 - 设置拖拽源
        self.prompt_table.setDraggingSourceOperationMask_forLocal_(NSDragOperationMove, True)
        
        scroll = NSScrollView.alloc().initWithFrame_(NSMakeRect(190, 50, 300, 590))
        scroll.setHasVerticalScroller_(True)
        scroll.setBorderType_(NSBezelBorder)
        scroll.setDocumentView_(self.prompt_table)
        parent.addSubview_(scroll)
    
    def _create_prompt_context_menu(self):
        """创建提示词右键菜单"""
        from AppKit import NSMenu, NSMenuItem
        
        menu = NSMenu.alloc().init()
        
        # 添加到收藏夹
        add_fav_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "添加到收藏夹", "addToFavorites:", "")
        add_fav_item.setTarget_(self)
        menu.addItem_(add_fav_item)
        
        # 从收藏夹移除
        remove_fav_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "从收藏夹移除", "removeFromFavorites:", "")
        remove_fav_item.setTarget_(self)
        menu.addItem_(remove_fav_item)
        
        menu.addItem_(NSMenuItem.separatorItem())
        
        # 删除提示词
        delete_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "删除", "deletePromptFromMenu:", "")
        delete_item.setTarget_(self)
        menu.addItem_(delete_item)
        
        return menu
    
    def _create_editor(self, parent):
        """创建编辑器"""
        x = 510
        
        # 标题输入
        self.title_field = NSTextField.alloc().initWithFrame_(NSMakeRect(x, 620, 460, 30))
        self.title_field.setPlaceholderString_("标题")
        parent.addSubview_(self.title_field)
        
        # 描述输入
        self.desc_field = NSTextField.alloc().initWithFrame_(NSMakeRect(x, 580, 460, 30))
        self.desc_field.setPlaceholderString_("描述")
        parent.addSubview_(self.desc_field)
        
        # 内容标签
        label = NSTextField.alloc().initWithFrame_(NSMakeRect(x, 540, 100, 20))
        label.setStringValue_("内容：")
        label.setEditable_(False)
        label.setBezeled_(False)
        label.setDrawsBackground_(False)
        parent.addSubview_(label)
        
        # 内容编辑器
        from AppKit import NSTextView
        self.content_editor = NSTextView.alloc().initWithFrame_(NSMakeRect(x, 100, 460, 430))
        parent.addSubview_(self.content_editor)
        
        # 保存按钮
        save_btn = NSButton.alloc().initWithFrame_(NSMakeRect(x, 50, 100, 30))
        save_btn.setTitle_("保存")
        save_btn.setBezelStyle_(NSRoundedBezelStyle)
        save_btn.setTarget_(self)
        save_btn.setAction_(NSSelectorFromString('savePrompt:'))
        parent.addSubview_(save_btn)
        
        # 新建按钮
        new_btn = NSButton.alloc().initWithFrame_(NSMakeRect(x + 120, 50, 100, 30))
        new_btn.setTitle_("新建")
        new_btn.setBezelStyle_(NSRoundedBezelStyle)
        new_btn.setTarget_(self)
        new_btn.setAction_(NSSelectorFromString('newPrompt:'))
        parent.addSubview_(new_btn)
    
    def _load_data(self):
        """加载数据"""
        self.categories = [{'id': 0, 'name': '📋 全部分类'}, {'id': -1, 'name': '⭐ 收藏夹'}]
        for cat in self.db.get_all_categories():
            self.categories.append({'id': cat['id'], 'name': f"{cat['icon']} {cat['name']}"})
        
        self.prompts = []
        for p in self.db.get_all_prompts():
            self.prompts.append(dict(p))
        
        self.category_table.reloadData()
        self.prompt_table.reloadData()
    
    # NSTableView 数据源
    def numberOfRowsInTableView_(self, table_view):
        if table_view == self.category_table:
            return len(self.categories)
        elif table_view == self.prompt_table:
            return len(self.prompts)
        return 0
    
    def tableView_objectValueForTableColumn_row_(self, table_view, table_column, row):
        if table_view == self.category_table:
            return self.categories[row]['name']
        elif table_view == self.prompt_table:
            return self.prompts[row]['title']
        return ""
    
    # NSTableView 委托 - 选择变化
    def tableViewSelectionDidChange_(self, notification):
        table_view = notification.object()
        
        if table_view == self.category_table:
            row = self.category_table.selectedRow()
            if row >= 0 and row < len(self.categories):
                category_id = self.categories[row]['id']
                self._load_prompts_by_category(category_id)
        
        elif table_view == self.prompt_table:
            row = self.prompt_table.selectedRow()
            if row >= 0 and row < len(self.prompts):
                prompt = self.prompts[row]
                self._show_prompt_detail(prompt)
    
    def _load_prompts_by_category(self, category_id):
        """根据分类加载提示词"""
        if category_id == 0:  # 全部分类
            self.prompts = [dict(p) for p in self.db.get_all_prompts()]
        elif category_id == -1:  # 收藏夹
            self.prompts = [dict(p) for p in self.db.get_favorite_prompts()]
        else:
            self.prompts = [dict(p) for p in self.db.get_prompts_by_category(category_id)]
        self.prompt_table.reloadData()
    
    def _show_prompt_detail(self, prompt):
        """显示提示词详情"""
        self.title_field.setStringValue_(prompt.get('title', ''))
        self.desc_field.setStringValue_(prompt.get('description', '') or '')
        self.content_editor.setString_(prompt.get('content', '') or '')
        self.current_prompt_id = prompt.get('id')
    
    # === 拖拽功能 ===
    
    def tableView_writeRowsWithIndexes_toPasteboard_(self, table_view, row_indexes, pasteboard):
        """开始拖拽提示词"""
        if table_view == self.prompt_table:
            # 获取拖拽的行
            row = row_indexes.firstIndex()
            if row < len(self.prompts):
                prompt = self.prompts[row]
                # 将提示词ID写入剪贴板
                pasteboard.declareTypes_owner_(["prompt.id"], self)
                pasteboard.setString_forType_(str(prompt['id']), "prompt.id")
                self.dragged_prompt_id = prompt['id']
                return True
        return False
    
    def tableView_validateDrop_proposedRow_proposedDropOperation_(self, table_view, info, row, drop_operation):
        """验证拖拽目标"""
        if table_view == self.category_table:
            # 检查是否是提示词拖拽
            if info.draggingPasteboard().types().containsObject_("prompt.id"):
                # 高亮显示目标行
                return NSDragOperationMove
        return NSDragOperationNone
    
    def tableView_acceptDrop_row_dropOperation_(self, table_view, info, row, drop_operation):
        """接受拖拽"""
        if table_view == self.category_table:
            # 获取拖拽的提示词ID
            prompt_id_str = info.draggingPasteboard().stringForType_("prompt.id")
            if prompt_id_str:
                try:
                    prompt_id = int(prompt_id_str)
                    # 获取目标分类
                    if row >= 0 and row < len(self.categories):
                        category_id = self.categories[row]['id']
                        # 排除特殊分类
                        if category_id > 0:
                            # 移动提示词到目标分类
                            self.db.move_prompt_to_category(prompt_id, category_id)
                            # 刷新显示
                            self._load_data()
                            print(f"已将提示词移动到分类: {self.categories[row]['name']}")
                            return True
                except ValueError:
                    pass
        return False
    
    # 动作方法
    def savePrompt_(self, sender):
        title = self.title_field.stringValue()
        desc = self.desc_field.stringValue()
        content = self.content_editor.string()
        
        if not title:
            return
        
        # 获取当前选中的分类
        category_id = 1  # 默认分类
        cat_row = self.category_table.selectedRow()
        if cat_row >= 0 and cat_row < len(self.categories):
            cat_id = self.categories[cat_row]['id']
            if cat_id > 0:  # 不是特殊分类
                category_id = cat_id
        
        if hasattr(self, 'current_prompt_id') and self.current_prompt_id:
            # 更新现有提示词
            self.db.update_prompt(self.current_prompt_id, title, content, desc, category_id)
        else:
            # 创建新提示词
            self.db.create_prompt(title, content, desc, category_id)
        
        self._load_data()
        print("保存成功")
    
    def newPrompt_(self, sender):
        self.current_prompt_id = None
        self.title_field.setStringValue_("")
        self.desc_field.setStringValue_("")
        self.content_editor.setString_("")
        self.title_field.becomeFirstResponder()
    
    def addCategory_(self, sender):
        """添加新分类"""
        from AppKit import NSAlert, NSTextField, NSOKButton, NSCancelButton
        
        alert = NSAlert.alloc().init()
        alert.setMessageText_("添加新分类")
        alert.setInformativeText_("请输入分类名称：")
        alert.addButtonWithTitle_("确定")
        alert.addButtonWithTitle_("取消")
        
        text_field = NSTextField.alloc().initWithFrame_(NSMakeRect(0, 0, 200, 24))
        text_field.setPlaceholderString_("分类名称")
        alert.setAccessoryView_(text_field)
        
        response = alert.runModal()
        if response == 1000:  # 确定按钮
            name = text_field.stringValue()
            if name:
                self.db.create_category(name)
                self._load_data()
                print(f"已添加分类: {name}")
    
    def deleteCategory_(self, sender):
        """删除分类"""
        row = self.category_table.selectedRow()
        if row < 0 or row >= len(self.categories):
            print("请先选择一个分类")
            return
        
        category = self.categories[row]
        category_id = category['id']
        
        # 不能删除特殊分类
        if category_id <= 0:
            print("不能删除系统分类")
            return
        
        from AppKit import NSAlert, NSWarningAlertStyle
        
        alert = NSAlert.alloc().init()
        alert.setMessageText_("确认删除分类")
        alert.setInformativeText_(f"确定要删除分类 '{category['name']}' 吗？\n该分类下的提示词将被移动到默认分类。")
        alert.setAlertStyle_(NSWarningAlertStyle)
        alert.addButtonWithTitle_("删除")
        alert.addButtonWithTitle_("取消")
        
        response = alert.runModal()
        if response == 1000:  # 删除按钮
            self.db.delete_category(category_id)
            self._load_data()
            print(f"已删除分类: {category['name']}")
    
    def addToFavorites_(self, sender):
        """添加到收藏夹"""
        row = self.prompt_table.selectedRow()
        if row >= 0 and row < len(self.prompts):
            prompt = self.prompts[row]
            self.db.toggle_favorite(prompt['id'], True)
            self._load_data()
            print(f"已将 '{prompt['title']}' 添加到收藏夹")
    
    def removeFromFavorites_(self, sender):
        """从收藏夹移除"""
        row = self.prompt_table.selectedRow()
        if row >= 0 and row < len(self.prompts):
            prompt = self.prompts[row]
            self.db.toggle_favorite(prompt['id'], False)
            self._load_data()
            print(f"已将 '{prompt['title']}' 从收藏夹移除")
    
    def deletePromptFromMenu_(self, sender):
        """从右键菜单删除提示词"""
        row = self.prompt_table.selectedRow()
        if row >= 0 and row < len(self.prompts):
            prompt = self.prompts[row]
            self.db.delete_prompt(prompt['id'])
            self._load_data()
            # 清空编辑区
            self.title_field.setStringValue_("")
            self.desc_field.setStringValue_("")
            self.content_editor.setString_("")
            print(f"已删除 '{prompt['title']}'")
    
    def show(self):
        self.window.makeKeyAndOrderFront_(None)
        self.window.center()


def main():
    app = NSApplication.sharedApplication()
    app.setActivationPolicy_(NSApplicationActivationPolicyRegular)
    
    window = SimpleWindow.alloc().init()
    window.show()
    
    app.run()


if __name__ == "__main__":
    main()
