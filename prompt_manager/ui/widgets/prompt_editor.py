"""提示词编辑器组件"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QTextEdit, QPushButton, QCheckBox,
    QMessageBox, QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSignal

from prompt_manager.database import Database
from prompt_manager.models import Prompt


class PromptEditor(QWidget):
    """提示词编辑器组件"""
    
    prompt_saved = pyqtSignal(int)
    prompt_closed = pyqtSignal()
    
    def __init__(self, db: Database):
        super().__init__()
        self.db = db
        self.current_prompt_id = None
        self._init_ui()
        self._apply_styles()
    
    def _init_ui(self):
        """初始化 UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)
        
        # 创建滚动区域
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QScrollArea.Shape.NoFrame)
        
        # 滚动区域的内容 widget
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setSpacing(16)
        
        # 标题
        title_label = QLabel("标题")
        title_label.setObjectName("editorLabel")
        content_layout.addWidget(title_label)
        
        self.title_edit = QLineEdit()
        self.title_edit.setPlaceholderText("输入提示词标题...")
        self.title_edit.setMaxLength(100)
        content_layout.addWidget(self.title_edit)
        
        # 描述
        desc_label = QLabel("描述（可选）")
        desc_label.setObjectName("editorLabel")
        content_layout.addWidget(desc_label)
        
        self.description_edit = QLineEdit()
        self.description_edit.setPlaceholderText("简要描述提示词的用途...")
        self.description_edit.setMaxLength(500)
        content_layout.addWidget(self.description_edit)
        
        # 内容
        content_label = QLabel("内容")
        content_label.setObjectName("editorLabel")
        content_layout.addWidget(content_label)
        
        self.content_edit = QTextEdit()
        self.content_edit.setPlaceholderText("输入提示词内容，支持 Markdown 格式...")
        self.content_edit.setMinimumHeight(300)
        content_layout.addWidget(self.content_edit)
        
        # 收藏
        self.favorite_checkbox = QCheckBox("收藏此提示词")
        content_layout.addWidget(self.favorite_checkbox)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        
        # 保存按钮
        self.save_button = QPushButton("保存")
        self.save_button.setObjectName("saveButton")
        self.save_button.clicked.connect(self._on_save)
        button_layout.addWidget(self.save_button)
        
        # 取消按钮
        self.cancel_button = QPushButton("取消")
        self.cancel_button.setObjectName("cancelButton")
        self.cancel_button.clicked.connect(self._on_cancel)
        button_layout.addWidget(self.cancel_button)
        
        button_layout.addStretch()
        content_layout.addLayout(button_layout)
        
        scroll_area.setWidget(content_widget)
        layout.addWidget(scroll_area)
    
    def _apply_styles(self):
        """应用样式"""
        self.setStyleSheet("""
            QLabel#editorLabel {
                font-size: 14px;
                font-weight: bold;
                color: #1E293B;
            }
            
            QLineEdit {
                padding: 8px;
                border: 1px solid #E2E8F0;
                border-radius: 4px;
                font-size: 14px;
                background-color: white;
            }
            
            QLineEdit:focus {
                border-color: #3B82F6;
            }
            
            QTextEdit {
                padding: 8px;
                border: 1px solid #E2E8F0;
                border-radius: 4px;
                font-size: 14px;
                background-color: white;
                font-family: "SF Mono", "Monaco", "Inconsolata", monospace;
            }
            
            QTextEdit:focus {
                border-color: #3B82F6;
            }
            
            QCheckBox {
                font-size: 14px;
                color: #1E293B;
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
    
    def load_prompt(self, prompt_id: int):
        """加载提示词"""
        prompt = self.db.get_prompt(prompt_id)
        if not prompt:
            return
        
        self.current_prompt_id = prompt_id
        self.title_edit.setText(prompt.title)
        self.description_edit.setText(prompt.description)
        self.content_edit.setPlainText(prompt.content)
        self.favorite_checkbox.setChecked(prompt.is_favorite)
    
    def clear(self):
        """清空编辑器"""
        self.current_prompt_id = None
        self.title_edit.clear()
        self.description_edit.clear()
        self.content_edit.clear()
        self.favorite_checkbox.setChecked(False)
    
    def _on_save(self):
        """保存事件"""
        title = self.title_edit.text().strip()
        content = self.content_edit.toPlainText().strip()
        description = self.description_edit.text().strip()
        is_favorite = self.favorite_checkbox.isChecked()
        
        # 验证必填字段
        if not title:
            QMessageBox.warning(self, "警告", "标题不能为空！")
            self.title_edit.setFocus()
            return
        
        if not content:
            QMessageBox.warning(self, "警告", "内容不能为空！")
            self.content_edit.setFocus()
            return
        
        # 获取默认分类（第一个分类）
        categories = self.db.get_all_categories()
        if not categories:
            # 如果没有分类，创建一个默认分类
            category_id = self.db.create_category("默认分类", "#3B82F6", "📁")
        else:
            category_id = categories[0].id
        
        try:
            if self.current_prompt_id:
                # 更新
                self.db.update_prompt(
                    self.current_prompt_id,
                    title=title,
                    content=content,
                    description=description,
                    is_favorite=is_favorite
                )
                prompt_id = self.current_prompt_id
            else:
                # 新建
                prompt_id = self.db.create_prompt(
                    title=title,
                    content=content,
                    category_id=category_id,
                    description=description,
                    is_favorite=is_favorite
                )
            
            self.prompt_saved.emit(prompt_id)
            QMessageBox.information(self, "成功", "提示词已保存！")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"保存失败：{str(e)}")
    
    def _on_cancel(self):
        """取消事件"""
        self.prompt_closed.emit()
