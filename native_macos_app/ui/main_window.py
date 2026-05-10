"""
主窗口 - macOS 原生实现
"""

import objc
from AppKit import (
    NSWindow, NSView, NSScrollView, NSTableView, NSTableColumn,
    NSTextField, NSButton, NSSplitView, NSTextView, NSColor, NSFont,
    NSMakeRect, NSSize,
    NSTitledWindowMask, NSClosableWindowMask,
    NSMiniaturizableWindowMask, NSResizableWindowMask,
    NSViewWidthSizable, NSViewHeightSizable,
    NSScreen, NSBackingStoreBuffered,
    NSBezelBorder, NSRoundedBezelStyle,
    NSNoBorder, NSSplitViewDividerStyleThin,
    NSTableViewLastColumnOnlyAutoresizingStyle,
    NSTableViewUniformColumnAutoresizingStyle
)
from Foundation import NSObject, NSSelectorFromString

from native_macos_app.services.database_manager import DatabaseManager


class MainWindow(NSWindow):
    """主窗口类"""
    
    def initWithDatabase_(self, db_manager):
        """初始化窗口"""
        screen_frame = NSScreen.mainScreen().frame()
        window_width = 1200
        window_height = 800
        
        x = (screen_frame.size.width - window_width) / 2
        y = (screen_frame.size.height - window_height) / 2
        
        # 使用正确的初始化方法
        self = objc.super(MainWindow, self).initWithContentRect_styleMask_backing_defer_(
            NSMakeRect(x, y, window_width, window_height),
            NSTitledWindowMask | NSClosableWindowMask |
            NSMiniaturizableWindowMask | NSResizableWindowMask,
            NSBackingStoreBuffered,
            False
        )
        
        if self:
            # 设置标题
            self.setTitle_("提示词管理工具")
            self.setMinSize_(NSSize(800, 600))
            
            # 初始化数据
            self.db_manager = db_manager
            self.current_category_id = 0
            self.current_prompt_id = None
            self.categories = []
            self.prompts = []
            
            # 初始化 UI
            self._init_ui()
            self._load_categories()
            self._load_prompts()
        
        return self
    
    def _init_ui(self):
        """初始化用户界面"""
        self.setTitle_("提示词管理工具")
        self.setMinSize_(NSSize(800, 600))
        
        content_view = NSView.alloc().initWithFrame_(self.contentRectForFrameRect_(self.frame()))
        content_view.setAutoresizesSubviews_(True)
        content_view.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        
        # 分割视图
        self.split_view = NSSplitView.alloc().initWithFrame_(content_view.bounds())
        self.split_view.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        self.split_view.setDividerStyle_(NSSplitViewDividerStyleThin)
        
        # 左侧面板
        left_panel = NSView.alloc().initWithFrame_(NSMakeRect(0, 0, 900, 500))
        left_panel.setAutoresizesSubviews_(True)
        left_panel.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        
        self._init_sidebar(left_panel)
        self._init_prompt_list(left_panel)
        
        # 右侧面板
        right_panel = NSView.alloc().initWithFrame_(NSMakeRect(0, 0, 300, 500))
        right_panel.setAutoresizesSubviews_(True)
        right_panel.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        
        self._init_detail_view(right_panel)
        
        self.split_view.addSubview_(left_panel)
        self.split_view.addSubview_(right_panel)
        self.split_view.setPosition_(900, ofDividerAtIndex=0)
        
        content_view.addSubview_(self.split_view)
        self.setContentView_(content_view)
    
    def _init_sidebar(self, parent_view):
        """初始化分类侧边栏"""
        sidebar_width = 180
        self.sidebar_view = NSView.alloc().initWithFrame_(
            NSMakeRect(0, 0, sidebar_width, parent_view.frame().size.height))
        self.sidebar_view.setAutoresizesSubviews_(True)
        self.sidebar_view.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        self.sidebar_view.setBackgroundColor_(NSColor.colorWithCalibratedRed_green_blue_alpha_(0.96, 0.97, 0.98, 1.0))
        
        # 标题
        title_label = NSTextField.alloc().initWithFrame_(NSMakeRect(10, 460, 160, 30))
        title_label.setStringValue_("分类")
        title_label.setEditable_(False)
        title_label.setBezeled_(False)
        title_label.setDrawsBackground_(False)
        title_label.setFont_(NSFont.boldSystemFontOfSize_(14))
        self.sidebar_view.addSubview_(title_label)
        
        # 分类列表
        self.category_table = NSTableView.alloc().initWithFrame_(
            NSMakeRect(5, 50, sidebar_width - 10, 400))
        self.category_table.setAutoresizesSubviews_(True)
        self.category_table.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        
        column = NSTableColumn.alloc().initWithIdentifier_("category")
        column.setWidth_(sidebar_width - 20)
        self.category_table.addTableColumn_(column)
        
        self.category_table.setDataSource_(self)
        self.category_table.setDelegate_(self)
        self.category_table.setColumnAutoresizingStyle_(NSTableViewLastColumnOnlyAutoresizingStyle)
        
        scroll_view = NSScrollView.alloc().initWithFrame_(NSMakeRect(5, 50, sidebar_width - 10, 400))
        scroll_view.setHasVerticalScroller_(True)
        scroll_view.setHasHorizontalScroller_(False)
        scroll_view.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        scroll_view.setBorderType_(NSNoBorder)
        scroll_view.setDocumentView_(self.category_table)
        self.sidebar_view.addSubview_(scroll_view)
        
        # 添加按钮
        add_button = NSButton.alloc().initWithFrame_(NSMakeRect(10, 10, sidebar_width - 20, 30))
        add_button.setTitle_("+ 添加分类")
        add_button.setBezelStyle_(NSRoundedBezelStyle)
        add_button.setTarget_(self)
        add_button.setAction_(NSSelectorFromString('addCategory:'))
        add_button.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        self.sidebar_view.addSubview_(add_button)
        
        parent_view.addSubview_(self.sidebar_view)
    
    def _init_prompt_list(self, parent_view):
        """初始化提示词列表"""
        sidebar_width = 180
        list_width = 300
        
        self.prompt_list_view = NSView.alloc().initWithFrame_(
            NSMakeRect(sidebar_width, 0, list_width, parent_view.frame().size.height))
        self.prompt_list_view.setAutoresizesSubviews_(True)
        self.prompt_list_view.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        
        # 标题
        title_label = NSTextField.alloc().initWithFrame_(NSMakeRect(10, 460, list_width - 20, 30))
        title_label.setStringValue_("提示词列表")
        title_label.setEditable_(False)
        title_label.setBezeled_(False)
        title_label.setDrawsBackground_(False)
        title_label.setFont_(NSFont.boldSystemFontOfSize_(14))
        self.prompt_list_view.addSubview_(title_label)
        
        # 表格
        self.prompt_table = NSTableView.alloc().initWithFrame_(
            NSMakeRect(10, 50, list_width - 20, 400))
        self.prompt_table.setAutoresizesSubviews_(True)
        self.prompt_table.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        
        title_column = NSTableColumn.alloc().initWithIdentifier_("title")
        title_column.setWidth_(list_width - 30)
        self.prompt_table.addTableColumn_(title_column)
        
        desc_column = NSTableColumn.alloc().initWithIdentifier_("description")
        desc_column.setWidth_(list_width - 30)
        self.prompt_table.addTableColumn_(desc_column)
        
        self.prompt_table.setDataSource_(self)
        self.prompt_table.setDelegate_(self)
        self.prompt_table.setColumnAutoresizingStyle_(NSTableViewUniformColumnAutoresizingStyle)
        
        scroll_view = NSScrollView.alloc().initWithFrame_(NSMakeRect(10, 50, list_width - 20, 400))
        scroll_view.setHasVerticalScroller_(True)
        scroll_view.setHasHorizontalScroller_(False)
        scroll_view.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        scroll_view.setBorderType_(NSBezelBorder)
        scroll_view.setDocumentView_(self.prompt_table)
        self.prompt_list_view.addSubview_(scroll_view)
        
        parent_view.addSubview_(self.prompt_list_view)
    
    def _init_detail_view(self, parent_view):
        """初始化详情视图"""
        self.detail_view = NSView.alloc().initWithFrame_(parent_view.bounds())
        self.detail_view.setAutoresizesSubviews_(True)
        self.detail_view.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        self.detail_view.setBackgroundColor_(NSColor.whiteColor())
        
        # 标题
        self.title_field = NSTextField.alloc().initWithFrame_(NSMakeRect(20, 350, 260, 30))
        self.title_field.setPlaceholderString_("标题")
        self.title_field.setFont_(NSFont.boldSystemFontOfSize_(16))
        self.title_field.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        self.detail_view.addSubview_(self.title_field)
        
        # 描述
        self.desc_field = NSTextField.alloc().initWithFrame_(NSMakeRect(20, 310, 260, 30))
        self.desc_field.setPlaceholderString_("描述")
        self.desc_field.setFont_(NSFont.systemFontOfSize_(12))
        self.desc_field.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        self.detail_view.addSubview_(self.desc_field)
        
        # 内容标签
        content_label = NSTextField.alloc().initWithFrame_(NSMakeRect(20, 270, 100, 20))
        content_label.setStringValue_("内容：")
        content_label.setEditable_(False)
        content_label.setBezeled_(False)
        content_label.setDrawsBackground_(False)
        content_label.setFont_(NSFont.systemFontOfSize_(12))
        self.detail_view.addSubview_(content_label)
        
        # 内容编辑器
        self.content_editor = NSTextView.alloc().initWithFrame_(NSMakeRect(20, 50, 260, 210))
        self.content_editor.setMinSize_(NSSize(260, 200))
        self.content_editor.setMaxSize_(NSSize(260, 10000))
        self.content_editor.setVerticallyResizable_(True)
        self.content_editor.setHorizontallyResizable_(False)
        self.content_editor.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        self.content_editor.setDrawsBackground_(True)
        self.content_editor.setBackgroundColor_(NSColor.colorWithCalibratedRed_green_blue_alpha_(0.98, 0.98, 0.98, 1.0))
        self.detail_view.addSubview_(self.content_editor)
        
        # 保存按钮
        save_button = NSButton.alloc().initWithFrame_(NSMakeRect(20, 10, 120, 30))
        save_button.setTitle_("保存")
        save_button.setBezelStyle_(NSRoundedBezelStyle)
        save_button.setTarget_(self)
        save_button.setAction_(NSSelectorFromString('savePrompt:'))
        save_button.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        self.detail_view.addSubview_(save_button)
        
        # 删除按钮
        delete_button = NSButton.alloc().initWithFrame_(NSMakeRect(160, 10, 120, 30))
        delete_button.setTitle_("删除")
        delete_button.setBezelStyle_(NSRoundedBezelStyle)
        delete_button.setTarget_(self)
        delete_button.setAction_(NSSelectorFromString('deletePrompt:'))
        delete_button.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        self.detail_view.addSubview_(delete_button)
        
        parent_view.addSubview_(self.detail_view)
    
    def _load_categories(self):
        """加载分类列表"""
        self.categories = []
        self.categories.append({'id': 0, 'name': '📋 全部分类'})
        self.categories.append({'id': -1, 'name': '⭐ 收藏夹'})
        
        db_categories = self.db_manager.get_all_categories()
        for cat in db_categories:
            self.categories.append({
                'id': cat['id'],
                'name': f"{cat['icon']} {cat['name']}"
            })
        
        self.category_table.reloadData()
    
    def _load_prompts(self):
        """加载提示词列表"""
        if self.current_category_id == 0:
            self.prompts = self.db_manager.get_all_prompts()
        elif self.current_category_id == -1:
            self.prompts = self.db_manager.get_favorite_prompts()
        else:
            self.prompts = self.db_manager.get_prompts_by_category(self.current_category_id)
        
        self.prompt_table.reloadData()
    
    # NSTableView 数据源
    def numberOfRowsInTableView_(self, table_view):
        if table_view == self.category_table:
            return len(self.categories)
        elif table_view == self.prompt_table:
            return len(self.prompts) if self.prompts else 0
        return 0
    
    def tableView_viewForTableColumn_row_(self, table_view, table_column, row):
        if table_view == self.category_table:
            category = self.categories[row]
            view = NSTextField.alloc().initWithFrame_(NSMakeRect(0, 0, 150, 24))
            view.setStringValue_(category['name'])
            view.setEditable_(False)
            view.setBezeled_(False)
            view.setDrawsBackground_(False)
            view.setFont_(NSFont.systemFontOfSize_(13))
            return view
        
        elif table_view == self.prompt_table:
            prompt = self.prompts[row]
            if table_column.identifier() == 'title':
                view = NSTextField.alloc().initWithFrame_(NSMakeRect(0, 0, 250, 20))
                view.setStringValue_(prompt['title'])
                view.setEditable_(False)
                view.setBezeled_(False)
                view.setDrawsBackground_(False)
                view.setFont_(NSFont.boldSystemFontOfSize_(13))
                return view
            elif table_column.identifier() == 'description':
                desc = prompt.get('description', '') or ''
                view = NSTextField.alloc().initWithFrame_(NSMakeRect(0, 0, 250, 16))
                view.setStringValue_(desc[:50] + '...' if len(desc) > 50 else desc)
                view.setEditable_(False)
                view.setBezeled_(False)
                view.setDrawsBackground_(False)
                view.setFont_(NSFont.systemFontOfSize_(11))
                return view
        
        return None
    
    # NSTableView 委托
    def tableViewSelectionDidChange_(self, notification):
        table_view = notification.object()
        
        if table_view == self.category_table:
            row = self.category_table.selectedRow()
            if row >= 0 and row < len(self.categories):
                self.current_category_id = self.categories[row]['id']
                self._load_prompts()
        
        elif table_view == self.prompt_table:
            row = self.prompt_table.selectedRow()
            if row >= 0 and self.prompts and row < len(self.prompts):
                prompt = self.prompts[row]
                self.current_prompt_id = prompt['id']
                self._load_prompt_detail(prompt)
    
    def _load_prompt_detail(self, prompt):
        self.title_field.setStringValue_(prompt['title'])
        self.desc_field.setStringValue_(prompt.get('description', '') or '')
        self.content_editor.setString_(prompt['content'])
    
    # 动作方法
    def addCategory_(self, sender):
        from AppKit import NSAlert, NSTextField, NSOKButton, NSCancelButton
        
        alert = NSAlert.alloc().init()
        alert.setMessageText_("添加新分类")
        alert.setInformativeText_("请输入分类名称：")
        alert.addButtonWithTitle_(NSOKButton)
        alert.addButtonWithTitle_(NSCancelButton)
        
        text_field = NSTextField.alloc().initWithFrame_(NSMakeRect(0, 0, 200, 24))
        text_field.setPlaceholderString_("分类名称")
        alert.setAccessoryView_(text_field)
        
        response = alert.runModal()
        if response == NSOKButton:
            name = text_field.stringValue()
            if name:
                self.db_manager.create_category(name)
                self._load_categories()
    
    def savePrompt_(self, sender):
        title = self.title_field.stringValue()
        description = self.desc_field.stringValue()
        content = self.content_editor.string()
        
        if not title:
            return
        
        if self.current_prompt_id:
            self.db_manager.update_prompt(
                self.current_prompt_id,
                title=title,
                description=description if description else None,
                content=content if content else None,
                category_id=self.current_category_id if self.current_category_id > 0 else 1
            )
        else:
            self.current_prompt_id = self.db_manager.create_prompt(
                title=title,
                content=content,
                description=description if description else '',
                category_id=self.current_category_id if self.current_category_id > 0 else 1
            )
        
        self._load_prompts()
        
        delegate = NSApp().delegate()
        if delegate:
            delegate.showAlertWithTitle_message_("保存成功", "提示词已保存")
    
    def deletePrompt_(self, sender):
        if not self.current_prompt_id:
            return
        
        from AppKit import NSAlert, NSWarningAlertStyle, NSOKButton, NSCancelButton
        
        alert = NSAlert.alloc().init()
        alert.setMessageText_("确认删除")
        alert.setInformativeText_("确定要删除该提示词吗？")
        alert.setAlertStyle_(NSWarningAlertStyle)
        alert.addButtonWithTitle_(NSOKButton)
        alert.addButtonWithTitle_(NSCancelButton)
        
        response = alert.runModal()
        if response == NSOKButton:
            self.db_manager.delete_prompt(self.current_prompt_id)
            self.current_prompt_id = None
            self._load_prompts()
            
            self.title_field.setStringValue_('')
            self.desc_field.setStringValue_('')
            self.content_editor.setString_('')
    
    def newPrompt_(self, sender):
        self.current_prompt_id = None
        self.title_field.setStringValue_('')
        self.desc_field.setStringValue_('')
        self.content_editor.setString_('')
        self.title_field.becomeFirstResponder()
    
    def importData_(self, sender):
        pass
    
    def exportData_(self, sender):
        pass
