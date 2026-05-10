"""设置对话框"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QCheckBox, QFileDialog, QLineEdit
)
from PyQt6.QtCore import Qt


class SettingsDialog(QDialog):
    """设置对话框"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("设置")
        self.setModal(True)
        self.setMinimumWidth(500)
        
        self._init_ui()
        self._apply_styles()
    
    def _init_ui(self):
        """初始化 UI"""
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        
        # 主题设置
        theme_section = self._create_theme_section()
        layout.addWidget(theme_section)
        
        # 启动设置
        startup_section = self._create_startup_section()
        layout.addWidget(startup_section)
        
        # 数据路径
        data_section = self._create_data_section()
        layout.addWidget(data_section)
        
        # 备份设置
        backup_section = self._create_backup_section()
        layout.addWidget(backup_section)
        
        layout.addStretch()
        
        # 关闭按钮
        close_button = QPushButton("关闭")
        close_button.setObjectName("closeButton")
        close_button.clicked.connect(self.accept)
        
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(close_button)
        layout.addLayout(button_layout)
    
    def _create_theme_section(self):
        """创建主题设置区域"""
        from PyQt6.QtWidgets import QGroupBox, QRadioButton, QVBoxLayout
        
        group = QGroupBox("主题")
        layout = QVBoxLayout(group)
        
        self.light_radio = QRadioButton("浅色主题")
        layout.addWidget(self.light_radio)
        
        self.dark_radio = QRadioButton("深色主题")
        layout.addWidget(self.dark_radio)
        
        self.system_radio = QRadioButton("跟随系统")
        self.system_radio.setChecked(True)
        layout.addWidget(self.system_radio)
        
        return group
    
    def _create_startup_section(self):
        """创建启动设置区域"""
        from PyQt6.QtWidgets import QGroupBox, QVBoxLayout
        
        group = QGroupBox("启动")
        layout = QVBoxLayout(group)
        
        self.startup_checkbox = QCheckBox("启动时显示主窗口")
        self.startup_checkbox.setChecked(True)
        layout.addWidget(self.startup_checkbox)
        
        return group
    
    def _create_data_section(self):
        """创建数据路径区域"""
        from PyQt6.QtWidgets import QGroupBox, QHBoxLayout, QPushButton
        
        group = QGroupBox("数据存储")
        layout = QVBoxLayout(group)
        
        path_layout = QHBoxLayout()
        
        self.path_edit = QLineEdit()
        self.path_edit.setReadOnly(True)
        self.path_edit.setText("~/Library/Application Support/PromptManager")
        path_layout.addWidget(self.path_edit)
        
        change_button = QPushButton("更改")
        change_button.clicked.connect(self._on_change_path)
        path_layout.addWidget(change_button)
        
        layout.addLayout(path_layout)
        
        return group
    
    def _create_backup_section(self):
        """创建备份设置区域"""
        from PyQt6.QtWidgets import QGroupBox, QVBoxLayout
        
        group = QGroupBox("备份")
        layout = QVBoxLayout(group)
        
        self.backup_checkbox = QCheckBox("启用自动备份")
        self.backup_checkbox.setChecked(True)
        layout.addWidget(self.backup_checkbox)
        
        return group
    
    def _apply_styles(self):
        """应用样式"""
        self.setStyleSheet("""
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                color: #1E293B;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                margin-top: 12px;
                padding-top: 12px;
            }
            
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 8px;
            }
            
            QRadioButton {
                font-size: 14px;
                color: #1E293B;
                spacing: 8px;
                padding: 4px;
            }
            
            QCheckBox {
                font-size: 14px;
                color: #1E293B;
                spacing: 8px;
                padding: 4px;
            }
            
            QLineEdit {
                padding: 8px;
                border: 1px solid #E2E8F0;
                border-radius: 4px;
                font-size: 14px;
            }
            
            QPushButton {
                background-color: #3B82F6;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-size: 14px;
            }
            
            QPushButton:hover {
                background-color: #2563EB;
            }
            
            QPushButton#closeButton {
                background-color: white;
                color: #3B82F6;
                border: 1px solid #3B82F6;
            }
            
            QPushButton#closeButton:hover {
                background-color: #EFF6FF;
            }
        """)
    
    def _on_change_path(self):
        """更改数据路径"""
        directory = QFileDialog.getExistingDirectory(
            self,
            "选择数据存储目录",
            ""
        )
        
        if directory:
            self.path_edit.setText(directory)
