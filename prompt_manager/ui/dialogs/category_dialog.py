"""分类对话框"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QComboBox, QGridLayout
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from prompt_manager.database import Database
from prompt_manager.models import Category


class CategoryDialog(QDialog):
    """分类编辑对话框"""
    
    # 预定义颜色
    COLORS = [
        '#3B82F6',  # 蓝色
        '#10B981',  # 绿色
        '#F59E0B',  # 黄色
        '#EF4444',  # 红色
        '#8B5CF6',  # 紫色
        '#EC4899',  # 粉色
        '#06B6D4',  # 青色
        '#6B7280',  # 灰色
    ]
    
    # 预定义图标
    ICONS = ['📁', '💼', '📚', '💡', '🏠', '📝', '🎯', '⚡', '🔥', '⭐', '🎨', '🎵', '🍔', '✈️', '🎮']
    
    def __init__(self, db: Database, category: Category = None, parent=None):
        super().__init__(parent)
        self.db = db
        self.category = category
        self.category_id = None
        
        self.setWindowTitle("编辑分类" if category else "新建分类")
        self.setModal(True)
        self.setMinimumWidth(400)
        
        self._init_ui()
        self._load_data()
        self._apply_styles()
    
    def _init_ui(self):
        """初始化 UI"""
        layout = QVBoxLayout(self)
        layout.setSpacing(16)
        
        # 名称
        name_label = QLabel("分类名称")
        layout.addWidget(name_label)
        
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("输入分类名称...")
        layout.addWidget(self.name_edit)
        
        # 颜色选择
        color_label = QLabel("选择颜色")
        layout.addWidget(color_label)
        
        self.color_grid = QGridLayout()
        self.color_grid.setSpacing(8)
        
        self.color_buttons = []
        for i, color in enumerate(self.COLORS):
            btn = QPushButton()
            btn.setFixedSize(40, 40)
            btn.setStyleSheet(f"background-color: {color}; border-radius: 4px;")
            btn.clicked.connect(lambda checked, c=color: self._on_color_selected(c))
            self.color_grid.addWidget(btn, i // 4, i % 4)
            self.color_buttons.append((btn, color))
        
        layout.addLayout(self.color_grid)
        self.selected_color = self.COLORS[0]
        
        # 图标选择
        icon_label = QLabel("选择图标")
        layout.addWidget(icon_label)
        
        self.icon_combo = QComboBox()
        self.icon_combo.addItems(self.ICONS)
        layout.addWidget(self.icon_combo)
        
        # 按钮
        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        
        self.save_button = QPushButton("保存")
        self.save_button.setObjectName("saveButton")
        self.save_button.clicked.connect(self._on_save)
        button_layout.addWidget(self.save_button)
        
        self.cancel_button = QPushButton("取消")
        self.cancel_button.setObjectName("cancelButton")
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_button)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
    
    def _load_data(self):
        """加载数据"""
        if self.category:
            self.name_edit.setText(self.category.name)
            self.selected_color = self.category.color
            self.icon_combo.setCurrentText(self.category.icon)
            
            # 高亮当前颜色
            for btn, color in self.color_buttons:
                if color == self.category.color:
                    btn.setStyleSheet(f"background-color: {color}; border: 3px solid #1E293B; border-radius: 4px;")
                else:
                    btn.setStyleSheet(f"background-color: {color}; border-radius: 4px;")
    
    def _apply_styles(self):
        """应用样式"""
        self.setStyleSheet("""
            QLabel {
                font-size: 14px;
                font-weight: bold;
                color: #1E293B;
            }
            
            QLineEdit {
                padding: 8px;
                border: 1px solid #E2E8F0;
                border-radius: 4px;
                font-size: 14px;
            }
            
            QLineEdit:focus {
                border-color: #3B82F6;
            }
            
            QComboBox {
                padding: 8px;
                border: 1px solid #E2E8F0;
                border-radius: 4px;
                font-size: 14px;
            }
            
            QPushButton#saveButton {
                background-color: #3B82F6;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 10px 24px;
                font-size: 14px;
                font-weight: bold;
            }
            
            QPushButton#saveButton:hover {
                background-color: #2563EB;
            }
            
            QPushButton#cancelButton {
                background-color: white;
                color: #3B82F6;
                border: 1px solid #3B82F6;
                border-radius: 4px;
                padding: 10px 24px;
                font-size: 14px;
            }
            
            QPushButton#cancelButton:hover {
                background-color: #EFF6FF;
            }
        """)
    
    def _on_color_selected(self, color: str):
        """颜色选择事件"""
        self.selected_color = color
        
        # 更新所有按钮样式
        for btn, c in self.color_buttons:
            if c == color:
                btn.setStyleSheet(f"background-color: {color}; border: 3px solid #1E293B; border-radius: 4px;")
            else:
                btn.setStyleSheet(f"background-color: {color}; border-radius: 4px;")
    
    def _on_save(self):
        """保存事件"""
        name = self.name_edit.text().strip()
        icon = self.icon_combo.currentText()
        
        if not name:
            from PyQt6.QtWidgets import QMessageBox
            QMessageBox.warning(self, "警告", "分类名称不能为空！")
            return
        
        try:
            if self.category:
                # 更新
                self.db.update_category(
                    self.category.id,
                    name=name,
                    color=self.selected_color,
                    icon=icon
                )
                self.category_id = self.category.id
            else:
                # 新建
                self.category_id = self.db.create_category(
                    name=name,
                    color=self.selected_color,
                    icon=icon
                )
            
            self.accept()
        except Exception as e:
            from PyQt6.QtWidgets import QMessageBox
            QMessageBox.critical(self, "错误", f"保存失败：{str(e)}")
    
    def get_category_id(self) -> int:
        """获取分类 ID"""
        return self.category_id
