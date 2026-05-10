"""搜索栏组件"""

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLineEdit, QLabel
from PyQt6.QtCore import Qt, pyqtSignal


class SearchBar(QWidget):
    """搜索栏组件"""
    
    search_changed = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self._init_ui()
        self._apply_styles()
    
    def _init_ui(self):
        """初始化 UI"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 4, 8, 4)
        layout.setSpacing(8)
        
        # 搜索图标
        search_icon = QLabel("🔍")
        search_icon.setFixedWidth(16)
        search_icon.setStyleSheet("font-size: 14px;")
        layout.addWidget(search_icon)
        
        # 搜索输入框
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索提示词...")
        self.search_edit.setFixedHeight(28)
        self.search_edit.setMaximumWidth(300)
        self.search_edit.textChanged.connect(self._on_text_changed)
        layout.addWidget(self.search_edit)
        
        # 清除按钮
        self.clear_label = QLabel("✕")
        self.clear_label.setCursor(Qt.CursorShape.PointingHandCursor)
        self.clear_label.mousePressEvent = self._on_clear_clicked
        self.clear_label.setFixedWidth(16)
        self.clear_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.clear_label.setStyleSheet("font-size: 12px;")
        layout.addWidget(self.clear_label)
        
        layout.addStretch()
    
    def _apply_styles(self):
        """应用样式"""
        self.setStyleSheet("""
            QWidget {
                background-color: transparent;
                border: none;
            }
            
            QLabel {
                color: #64748B;
                font-size: 14px;
            }
            
            QLineEdit {
                border: 1px solid #E2E8F0;
                border-radius: 4px;
                font-size: 13px;
                padding: 4px 8px;
                background-color: white;
                color: #1E293B;
            }
            
            QLineEdit:hover {
                border-color: #CBD5E1;
            }
            
            QLineEdit:focus {
                border-color: #3B82F6;
                background-color: white;
            }
            
            QLineEdit::placeholder {
                color: #94A3B8;
            }
        """)
    
    def _on_text_changed(self, text: str):
        """文本变化事件"""
        self.search_changed.emit(text)
    
    def _on_clear_clicked(self, event):
        """清除按钮点击事件"""
        self.search_edit.clear()
        self.search_changed.emit("")
