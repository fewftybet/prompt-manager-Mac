"""提示词列表组件"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QListWidget, QListWidgetItem,
    QLabel, QHBoxLayout, QMenu
)
from PyQt6.QtCore import Qt, pyqtSignal

from prompt_manager.database import Database
from prompt_manager.models import Prompt


class PromptList(QWidget):
    """提示词列表组件"""
    
    prompt_selected = pyqtSignal(int)
    prompt_deleted = pyqtSignal(int)
    
    def __init__(self, db: Database):
        super().__init__()
        self.db = db
        self._init_ui()
        self._apply_styles()
    
    def _init_ui(self):
        """初始化 UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # 标题
        header_label = QLabel("提示词列表")
        header_label.setObjectName("promptListHeader")
        header_label.setStyleSheet("padding: 12px 8px 8px 8px;")
        layout.addWidget(header_label)
        
        # 提示词列表
        self.list_widget = QListWidget()
        self.list_widget.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.list_widget.customContextMenuRequested.connect(self._show_context_menu)
        self.list_widget.itemDoubleClicked.connect(self._on_item_double_clicked)
        self.list_widget.itemClicked.connect(self._on_item_clicked)
        layout.addWidget(self.list_widget)
    
    def set_prompts(self, prompts: list):
        """设置提示词列表"""
        self.list_widget.clear()
        
        for prompt in prompts:
            item = QListWidgetItem()
            widget = PromptCardWidget(prompt, self.db)
            item.setSizeHint(widget.sizeHint())
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, widget)
    
    def _apply_styles(self):
        """应用样式"""
        self.setStyleSheet("""
            QLabel#promptListHeader {
                font-size: 16px;
                font-weight: bold;
                color: #0F172A;
                padding: 12px 8px 8px 8px;
            }
            
            QListWidget {
                background-color: white;
                border: none;
                outline: none;
            }
            
            QListWidget::item {
                border-radius: 8px;
                margin: 4px 8px;
                background-color: white;
                border: 1px solid #E2E8F0;
            }
            
            QListWidget::item:hover {
                background-color: #F8FAFC;
                border-color: #CBD5E1;
            }
            
            QListWidget::item:selected {
                background-color: #EFF6FF;
                border-color: #3B82F6;
            }
        """)
    
    def _on_item_clicked(self, item: QListWidgetItem):
        """列表项单击事件"""
        widget = self.list_widget.itemWidget(item)
        if widget and hasattr(widget, 'prompt_id'):
            self.prompt_selected.emit(widget.prompt_id)
    
    def _on_item_double_clicked(self, item: QListWidgetItem):
        """列表项双击事件 - 进入编辑模式"""
        widget = self.list_widget.itemWidget(item)
        if widget and hasattr(widget, 'prompt_id'):
            self.prompt_selected.emit(widget.prompt_id)
    
    def _show_context_menu(self, pos):
        """显示右键菜单"""
        item = self.list_widget.itemAt(pos)
        if not item:
            return
        
        widget = self.list_widget.itemWidget(item)
        if not widget or not hasattr(widget, 'prompt_id'):
            return
        
        menu = QMenu(self)
        view_action = menu.addAction("查看")
        edit_action = menu.addAction("编辑")
        delete_action = menu.addAction("删除")
        
        action = menu.exec(self.list_widget.mapToGlobal(pos))
        
        if action == delete_action:
            self._on_delete_prompt(widget.prompt_id)
    
    def _on_delete_prompt(self, prompt_id: int):
        """删除提示词"""
        from PyQt6.QtWidgets import QMessageBox
        
        reply = QMessageBox.question(
            self,
            "确认删除",
            "确定要删除该提示词吗？",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.db.delete_prompt(prompt_id)
            self.prompt_deleted.emit(prompt_id)


class PromptCardWidget(QWidget):
    """提示词卡片组件"""
    
    def __init__(self, prompt: Prompt, db: Database):
        super().__init__()
        self.prompt_id = prompt.id
        self.prompt = prompt
        self.db = db
        self._init_ui()
        self._apply_styles()
    
    def _init_ui(self):
        """初始化 UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)
        
        # 标题行
        title_layout = QHBoxLayout()
        title_layout.setSpacing(8)
        
        # 标题
        title_label = QLabel(self.prompt.title)
        title_label.setObjectName("promptTitle")
        title_label.setWordWrap(True)
        title_layout.addWidget(title_label)
        
        # 收藏图标
        if self.prompt.is_favorite:
            fav_label = QLabel("⭐")
            title_layout.addWidget(fav_label)
        
        title_layout.addStretch()
        layout.addLayout(title_layout)
        
        # 描述
        if self.prompt.description:
            desc_label = QLabel(self.prompt.description)
            desc_label.setObjectName("promptDescription")
            desc_label.setWordWrap(True)
            layout.addWidget(desc_label)
        
        # 内容预览
        preview_text = self.prompt.content[:100] + "..." if len(self.prompt.content) > 100 else self.prompt.content
        preview_text = preview_text.replace('\n', ' ')
        preview_label = QLabel(preview_text)
        preview_label.setObjectName("promptPreview")
        preview_label.setWordWrap(True)
        layout.addWidget(preview_label)
        
        # 底部信息
        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(12)
        
        # 分类
        category = self.db.get_category(self.prompt.category_id)
        if category:
            cat_label = QLabel(f"{category.icon} {category.name}")
            cat_label.setObjectName("promptCategory")
            bottom_layout.addWidget(cat_label)
        
        bottom_layout.addStretch()
        
        # 更新时间
        if self.prompt.updated_at:
            time_str = self.prompt.updated_at.strftime("%Y-%m-%d")
            time_label = QLabel(time_str)
            time_label.setObjectName("promptTime")
            bottom_layout.addWidget(time_label)
        
        layout.addLayout(bottom_layout)
    
    def _apply_styles(self):
        """应用样式"""
        self.setStyleSheet("""
            QWidget {
                background-color: white;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
            }
            
            QWidget:hover {
                background-color: #F8FAFC;
                border-color: #CBD5E1;
            }
            
            QLabel#promptTitle {
                font-size: 15px;
                font-weight: bold;
                color: #0F172A;
            }
            
            QLabel#promptDescription {
                font-size: 13px;
                color: #475569;
            }
            
            QLabel#promptPreview {
                font-size: 12px;
                color: #64748B;
                background-color: #F8FAFC;
                padding: 4px;
                border-radius: 4px;
            }
            
            QLabel#promptCategory {
                font-size: 12px;
                color: #1E40AF;
                font-weight: 500;
            }
            
            QLabel#promptTime {
                font-size: 11px;
                color: #94A3B8;
            }
        """)
    
    def sizeHint(self):
        """推荐尺寸"""
        return self.layout().sizeHint()
