"""主窗口模块"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QToolBar, QStatusBar, QLabel, QMessageBox, QFileDialog
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QAction, QIcon

from prompt_manager.database import Database
from prompt_manager.ui.widgets.sidebar import Sidebar
from prompt_manager.ui.widgets.prompt_list import PromptList
from prompt_manager.ui.widgets.prompt_editor import PromptEditor
from prompt_manager.ui.widgets.search_bar import SearchBar
from prompt_manager.ui.dialogs.category_dialog import CategoryDialog
from prompt_manager.ui.dialogs.settings_dialog import SettingsDialog


class MainWindow(QMainWindow):
    """主窗口类"""
    
    # 信号
    prompt_selected = pyqtSignal(int)
    category_changed = pyqtSignal(int)
    
    def __init__(self, db: Database):
        super().__init__()
        self.db = db
        self.current_prompt_id = None
        self.current_category_id = 0  # 0 表示全部分类
        
        # 正确的初始化顺序：先初始化 UI 组件，再连接信号
        self._init_ui()
        self._init_toolbar()
        self._init_statusbar()
        # 信号连接在 UI 组件完全初始化之后
        self._connect_signals()
        # 最后加载数据
        self._load_prompts()
    
    def _init_ui(self):
        """初始化 UI"""
        self.setWindowTitle("提示词管理工具")
        self.setMinimumSize(1200, 800)
        self.resize(1400, 900)
        
        # 创建中心部件
        center_widget = QWidget()
        self.setCentralWidget(center_widget)
        
        # 主布局 - 使用垂直分割器，分为上下两部分
        main_splitter = QSplitter(Qt.Orientation.Vertical)
        
        # 上半部分：提示词列表
        top_widget = QWidget()
        top_layout = QHBoxLayout(top_widget)
        top_layout.setContentsMargins(0, 0, 0, 0)
        top_layout.setSpacing(0)
        
        # 左侧：提示词列表
        self.prompt_list = PromptList(self.db)
        top_layout.addWidget(self.prompt_list)
        
        # 右侧：分类侧边栏
        self.sidebar = Sidebar(self.db)
        top_layout.addWidget(self.sidebar)
        
        main_splitter.addWidget(top_widget)
        
        # 下半部分：提示词详情/编辑器
        bottom_widget = QWidget()
        bottom_layout = QVBoxLayout(bottom_widget)
        bottom_layout.setContentsMargins(16, 16, 16, 16)
        bottom_layout.setSpacing(16)
        
        # 提示词编辑器（用于编辑）
        self.prompt_editor = PromptEditor(self.db)
        self.prompt_editor.setVisible(False)
        bottom_layout.addWidget(self.prompt_editor)
        
        # 提示词详情视图（用于查看）
        self.prompt_detail = QLabel("选择一个提示词查看详情")
        self.prompt_detail.setObjectName("promptDetail")
        self.prompt_detail.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.prompt_detail.setWordWrap(True)
        self.prompt_detail.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse | Qt.TextInteractionFlag.TextSelectableByKeyboard)
        self.prompt_detail.setStyleSheet("""
            QLabel#promptDetail {
                background-color: white;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                padding: 16px;
                color: #1E293B;
                font-size: 14px;
                line-height: 1.6;
            }
        """)
        bottom_layout.addWidget(self.prompt_detail)
        
        main_splitter.addWidget(bottom_widget)
        
        # 设置分割器比例和尺寸（上下各占一半，设置最小高度）
        main_splitter.setStretchFactor(0, 1)
        main_splitter.setStretchFactor(1, 1)
        main_splitter.setSizes([500, 500])
        
        # 设置最小高度，确保组件可见
        self.prompt_list.setMinimumHeight(300)
        self.sidebar.setMinimumWidth(200)
        self.sidebar.setMaximumWidth(300)
        self.prompt_detail.setMinimumHeight(200)
        
        # 将分割器添加到主布局
        main_layout = QVBoxLayout(center_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        main_layout.addWidget(main_splitter)
        
        # 连接详情更新信号
        self.prompt_list.prompt_selected.connect(self._update_detail)
    
    def _init_toolbar(self):
        """初始化工具栏"""
        toolbar = QToolBar()
        toolbar.setMovable(False)
        self.addToolBar(toolbar)
        
        # 新建提示词
        new_action = QAction("新建", self)
        new_action.setShortcut("Ctrl+N")
        new_action.triggered.connect(self._on_new_prompt)
        toolbar.addAction(new_action)
        
        toolbar.addSeparator()
        
        # 导入
        import_action = QAction("导入", self)
        import_action.triggered.connect(self._on_import)
        toolbar.addAction(import_action)
        
        # 导出
        export_action = QAction("导出", self)
        export_action.triggered.connect(self._on_export)
        toolbar.addAction(export_action)
        
        toolbar.addSeparator()
        
        # 添加工具栏的搜索框
        self.search_bar = SearchBar()
        toolbar.addWidget(self.search_bar)
        
        toolbar.addSeparator()
        
        # 设置
        settings_action = QAction("设置", self)
        settings_action.triggered.connect(self._on_settings)
        toolbar.addAction(settings_action)
    
    def _init_statusbar(self):
        """初始化状态栏"""
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)
        
        self.status_label = QLabel("就绪")
        self.statusbar.addWidget(self.status_label)
        
        self.count_label = QLabel()
        self.statusbar.addPermanentWidget(self.count_label)
    
    def _connect_signals(self):
        """连接信号"""
        # 侧边栏信号
        self.sidebar.category_selected.connect(self._on_category_selected)
        self.sidebar.category_added.connect(self._on_category_added)
        
        # 搜索栏信号
        self.search_bar.search_changed.connect(self._on_search_changed)
        
        # 提示词列表信号
        self.prompt_list.prompt_selected.connect(self._on_prompt_selected)
        self.prompt_list.prompt_deleted.connect(self._on_prompt_deleted)
        
        # 提示词编辑器信号
        self.prompt_editor.prompt_saved.connect(self._on_prompt_saved)
        self.prompt_editor.prompt_closed.connect(self._on_prompt_closed)
    
    def _load_prompts(self):
        """加载提示词列表"""
        if self.current_category_id == 0:
            prompts = self.db.get_all_prompts()
        elif self.current_category_id == -1:
            prompts = self.db.get_favorite_prompts()
        else:
            prompts = self.db.get_prompts_by_category(self.current_category_id)
        
        self.prompt_list.set_prompts(prompts)
        self._update_status(len(prompts))
    
    def _update_detail(self, prompt_id: int):
        """更新详情显示"""
        prompt = self.db.get_prompt(prompt_id)
        if prompt:
            detail_html = f"""
            <div style="font-family: sans-serif; padding: 10px;">
                <h2 style="color: #0F172A; margin-bottom: 10px; font-size: 20px;">{prompt.title}</h2>
            """
            
            if prompt.description:
                detail_html += f"""
                <div style="background-color: #F1F5F9; padding: 12px; border-radius: 6px; margin-bottom: 16px; color: #475569;">
                    <strong>描述：</strong>{prompt.description}
                </div>
                """
            
            # 获取分类信息
            category = self.db.get_category(prompt.category_id)
            if category:
                detail_html += f"""
                <div style="margin-bottom: 16px;">
                    <span style="background-color: {category.color}; color: white; padding: 4px 12px; border-radius: 12px; font-size: 12px;">
                        {category.icon} {category.name}
                    </span>
                </div>
                """
            
            # 内容区域
            detail_html += f"""
                <div style="background-color: #F8FAFC; padding: 16px; border-radius: 8px; border: 1px solid #E2E8F0;">
                    <div style="color: #64748B; font-size: 12px; margin-bottom: 8px;">内容：</div>
                    <div style="color: #1E293B; font-size: 14px; line-height: 1.6; white-space: pre-wrap;">{prompt.content}</div>
                </div>
                """
            
            # 底部信息
            if prompt.updated_at:
                detail_html += f"""
                <div style="margin-top: 16px; color: #94A3B8; font-size: 12px;">
                    更新时间：{prompt.updated_at.strftime("%Y-%m-%d %H:%M")}
                </div>
                """
            
            detail_html += "</div>"
            self.prompt_detail.setText(detail_html)
        else:
            self.prompt_detail.setText("选择一个提示词查看详情")
    
    def _update_status(self, count: int):
        """更新状态栏"""
        if self.current_category_id == 0:
            category_name = "全部分类"
        elif self.current_category_id == -1:
            category_name = "收藏夹"
        else:
            category = self.db.get_category(self.current_category_id)
            category_name = category.name if category else "未知分类"
        
        self.status_label.setText(f"当前：{category_name}")
        self.count_label.setText(f"共 {count} 条")
    
    # ==================== 事件处理 ====================
    
    def _on_new_prompt(self):
        """新建提示词"""
        self.prompt_editor.clear()
        self.prompt_editor.setVisible(True)
        self.prompt_list.setVisible(False)
    
    def _on_category_selected(self, category_id: int):
        """分类选择事件"""
        self.current_category_id = category_id
        self._load_prompts()
    
    def _on_category_added(self, category_id: int):
        """分类添加事件"""
        # 刷新提示词列表（如果需要）
        pass
    
    def _on_search_changed(self, keyword: str):
        """搜索变化事件"""
        if keyword:
            prompts = self.db.search_prompts(keyword)
            self.prompt_list.set_prompts(prompts)
            self._update_status(len(prompts))
        else:
            self._load_prompts()
    
    def _on_prompt_selected(self, prompt_id: int):
        """提示词选择事件"""
        self.current_prompt_id = prompt_id
        self.prompt_editor.load_prompt(prompt_id)
        self.prompt_editor.setVisible(True)
        self.prompt_list.setVisible(False)
    
    def _on_prompt_deleted(self, prompt_id: int):
        """提示词删除事件"""
        self._load_prompts()
        self.status_label.setText("已删除")
    
    def _on_prompt_saved(self, prompt_id: int):
        """提示词保存事件"""
        self._load_prompts()
        self.status_label.setText("已保存")
    
    def _on_prompt_closed(self):
        """提示词编辑器关闭事件"""
        self.prompt_editor.setVisible(False)
        self.prompt_list.setVisible(True)
        self.current_prompt_id = None
    
    def _on_import(self):
        """导入数据"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "导入数据",
            "",
            "JSON 文件 (*.json)"
        )
        
        if file_path:
            try:
                import json
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                self.db.import_data(data)
                self.sidebar.refresh_categories()
                self._load_prompts()
                QMessageBox.information(self, "成功", "数据导入成功！")
            except Exception as e:
                QMessageBox.critical(self, "错误", f"导入失败：{str(e)}")
    
    def _on_export(self):
        """导出数据"""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "导出数据",
            "prompts_export.json",
            "JSON 文件 (*.json)"
        )
        
        if file_path:
            try:
                import json
                data = self.db.export_data()
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                QMessageBox.information(self, "成功", "数据导出成功！")
            except Exception as e:
                QMessageBox.critical(self, "错误", f"导出失败：{str(e)}")
    
    def _on_settings(self):
        """打开设置"""
        dialog = SettingsDialog(self)
        dialog.exec()
