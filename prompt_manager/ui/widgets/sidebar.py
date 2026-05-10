"""侧边栏组件"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QListWidget, QListWidgetItem,
    QPushButton, QLabel, QMenu, QMessageBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QColor

from prompt_manager.database import Database
from prompt_manager.ui.dialogs.category_dialog import CategoryDialog


class Sidebar(QWidget):
    """侧边栏分类列表组件"""
    
    category_selected = pyqtSignal(int)
    category_added = pyqtSignal(int)
    
    def __init__(self, db: Database):
        super().__init__()
        self.db = db
        self.setMinimumWidth(200)
        self.setMaximumWidth(300)
        
        self._init_ui()
        self._load_categories()
        self._apply_styles()
    
    def _init_ui(self):
        """初始化 UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)
        
        # 标题
        title_label = QLabel("分类")
        title_label.setObjectName("sidebarTitle")
        layout.addWidget(title_label)
        
        # 分类列表
        self.category_list = QListWidget()
        self.category_list.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.category_list.customContextMenuRequested.connect(self._show_context_menu)
        self.category_list.itemClicked.connect(self._on_item_clicked)
        layout.addWidget(self.category_list)
        
        # 添加分类按钮
        self.add_button = QPushButton("+ 添加分类")
        self.add_button.clicked.connect(self._on_add_category)
        layout.addWidget(self.add_button)
    
    def _load_categories(self):
        """加载分类列表"""
        self.category_list.clear()
        
        # 添加特殊分类
        all_item = QListWidgetItem("📋 全部分类")
        all_item.setData(Qt.ItemDataRole.UserRole, 0)
        self.category_list.addItem(all_item)
        
        favorite_item = QListWidgetItem("⭐ 收藏夹")
        favorite_item.setData(Qt.ItemDataRole.UserRole, -1)
        self.category_list.addItem(favorite_item)
        
        # 添加自定义分类
        categories = self.db.get_all_categories()
        for category in categories:
            item = QListWidgetItem(f"{category.icon} {category.name}")
            item.setData(Qt.ItemDataRole.UserRole, category.id)
            item.setData(Qt.ItemDataRole.UserRole + 1, category.color)
            self.category_list.addItem(item)
    
    def refresh_categories(self):
        """刷新分类列表"""
        self._load_categories()
    
    def _apply_styles(self):
        """应用样式"""
        self.setStyleSheet("""
            QWidget#sidebar {
                background-color: #F8FAFC;
                border-left: 1px solid #E2E8F0;
            }
            
            QLabel#sidebarTitle {
                font-size: 15px;
                font-weight: bold;
                color: #0F172A;
                padding: 12px 8px 8px 8px;
            }
            
            QListWidget {
                background-color: transparent;
                border: none;
                outline: none;
            }
            
            QListWidget::item {
                padding: 10px 8px;
                border-radius: 6px;
                margin: 2px 4px;
                color: #334155;
            }
            
            QListWidget::item:hover {
                background-color: #E0E7FF;
                color: #1E40AF;
            }
            
            QListWidget::item:selected {
                background-color: #3B82F6;
                color: white;
                font-weight: 500;
            }
            
            QPushButton {
                background-color: transparent;
                border: 1px dashed #CBD5E1;
                border-radius: 6px;
                padding: 8px;
                color: #64748B;
                font-size: 13px;
            }
            
            QPushButton:hover {
                background-color: #EFF6FF;
                border-color: #3B82F6;
                color: #3B82F6;
            }
        """)
    
    def _on_item_clicked(self, item: QListWidgetItem):
        """列表项点击事件"""
        category_id = item.data(Qt.ItemDataRole.UserRole)
        self.category_selected.emit(category_id)
    
    def _on_add_category(self):
        """添加分类事件"""
        dialog = CategoryDialog(self.db, parent=self)
        if dialog.exec():
            category_id = dialog.get_category_id()
            if category_id:
                self._load_categories()
                self.category_added.emit(category_id)
    
    def _show_context_menu(self, pos):
        """显示右键菜单"""
        item = self.category_list.itemAt(pos)
        if not item:
            return
        
        category_id = item.data(Qt.ItemDataRole.UserRole)
        if category_id <= 0:  # 特殊分类不能编辑
            return
        
        menu = QMenu(self)
        edit_action = menu.addAction("编辑")
        delete_action = menu.addAction("删除")
        
        action = menu.exec(self.category_list.mapToGlobal(pos))
        
        if action == edit_action:
            self._on_edit_category(category_id)
        elif action == delete_action:
            self._on_delete_category(category_id, item)
    
    def _on_edit_category(self, category_id: int):
        """编辑分类"""
        category = self.db.get_category(category_id)
        if not category:
            return
        
        dialog = CategoryDialog(self.db, category, parent=self)
        if dialog.exec():
            self._load_categories()
    
    def _on_delete_category(self, category_id: int, item: QListWidgetItem):
        """删除分类"""
        reply = QMessageBox.question(
            self,
            "确认删除",
            f"确定要删除分类'{item.text()}'吗？\n该分类下的提示词将移至默认分类。",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.db.delete_category(category_id)
            self._load_categories()
