# 大模型提示词管理工具 (Prompt Manager)

## 1. 项目概述

### 项目名称
**Prompt Manager** - 大模型提示词管理工具

### 项目类型
macOS 桌面应用程序

### 核心功能概述
一款专为管理和组织大模型提示词（Prompts）而设计的本地桌面工具，支持分类管理、快速搜索、标签系统、提示词模板等功能，数据存储在本地，确保隐私安全。

### 目标用户
- AI 开发者
- Prompt 工程师
- 使用大模型进行内容创作的用户
- 需要管理大量提示词的专业人士

---

## 2. UI/UX 设计

### 窗口模型
- **主窗口**: 单窗口应用，包含侧边栏分类导航和主内容区域
- **对话框**: 
  - 新建/编辑提示词弹窗
  - 设置弹窗
  - 分类管理弹窗
  - 导入/导出弹窗

### 布局结构
```
┌─────────────────────────────────────────────────────────────┐
│  标题栏 (窗口标题 + 最小化/最大化/关闭按钮)                   │
├─────────────────────────────────────────────────────────────┤
│  工具栏 (搜索框 | 新建按钮 | 导入/导出)                      │
├──────────────┬──────────────────────────────────────────────┤
│              │                                              │
│   侧边栏     │              主内容区域                       │
│  (分类列表)  │            (提示词列表/详情)                  │
│              │                                              │
│  - 全部分类  │  ┌─────────────────────────────────────────┐ │
│  - 常用      │  │ 提示词卡片                               │ │
│  - 工作      │  │ 标题 | 分类 | 标签 | 预览               │ │
│  - 学习      │  └─────────────────────────────────────────┘ │
│  - 创意      │  ┌─────────────────────────────────────────┐ │
│  - ...       │  │ 提示词卡片                               │ │
│              │  └─────────────────────────────────────────┘ │
│  [+ 添加分类]│                                              │
├──────────────┴──────────────────────────────────────────────┤
│  状态栏 (提示词总数 | 当前分类)                              │
└─────────────────────────────────────────────────────────────┘
```

### 视觉设计

#### 配色方案
| 用途 | 颜色名称 | 十六进制 |
|------|----------|----------|
| 主色 | 深海蓝 | #2563EB |
| 副色 | 天空蓝 | #3B82F6 |
| 强调色 | 琥珀橙 | #F59E0B |
| 背景色 | 雪白 | #F8FAFC |
| 侧边栏背景 | 浅灰 | #F1F5F9 |
| 文字主色 | 深灰 | #1E293B |
| 文字副色 | 中灰 | #64748B |
| 边框色 | 浅灰 | #E2E8F0 |
| 成功色 | 翠绿 | #10B981 |
| 警告色 | 橙色 | #F97316 |
| 错误色 | 红色 | #EF4444 |

#### 字体设计
- **标题字体**: SF Pro Display, 18pt, 粗体
- **正文字体**: SF Pro Text, 14pt, 常规
- **辅助字体**: SF Pro Text, 12pt, 常规
- **代码字体**: SF Mono, 13pt, 常规

#### 间距系统
- 基础单位: 4px
- 小间距: 8px
- 中间距: 16px
- 大间距: 24px
- 超大间距: 32px

#### 视觉效果
- 卡片阴影: `0 1px 3px rgba(0,0,0,0.1)`
- 悬停阴影: `0 4px 6px rgba(0,0,0,0.1)`
- 圆角: 8px (卡片), 6px (按钮), 4px (输入框)
- 过渡动画: 150ms ease-in-out

### 组件列表

#### 侧边栏组件
- **分类列表项**: 选中态(蓝色背景+白色文字)、默认态(透明)、悬停态(浅蓝背景)
- **添加分类按钮**: 虚线边框样式
- **分类编辑按钮**: 悬停时显示编辑/删除图标

#### 提示词卡片组件
- **默认状态**: 白色背景，轻微阴影
- **悬停状态**: 阴影加深，显示操作按钮
- **选中状态**: 蓝色边框

#### 按钮组件
- **主要按钮**: 蓝色背景，白色文字
- **次要按钮**: 白色背景，蓝色边框和文字
- **图标按钮**: 透明背景，悬停时浅灰背景
- **禁用状态**: 50% 透明度

#### 输入组件
- **文本输入框**: 白色背景，灰色边框，聚焦时蓝色边框
- **文本域**: 可调整大小
- **搜索框**: 带搜索图标，圆角样式

---

## 3. 功能规范

### 3.1 提示词管理

#### 创建提示词
- 标题 (必填，最大100字符)
- 内容 (必填，支持Markdown，最大10000字符)
- 分类 (必填，单选)
- 标签 (可选，多个)
- 描述 (可选，最大500字符)
- 创建时间 (自动生成)
- 更新时间 (自动更新)

#### 编辑提示词
- 支持修改所有字段
- 自动记录更新时间

#### 删除提示词
- 确认对话框
- 支持批量删除

#### 复制提示词
- 一键复制到剪贴板
- 复制成功提示

### 3.2 分类管理

#### 内置分类
- 全部提示词
- 收藏夹
- 最近使用

#### 自定义分类
- 新建分类 (名称、颜色、图标)
- 编辑分类
- 删除分类 (提示词移至默认分类)
- 分类排序 (拖拽)

#### 分类颜色
- 预设8种颜色可选:
  - 蓝色 #3B82F6
  - 绿色 #10B981
  - 黄色 #F59E0B
  - 红色 #EF4444
  - 紫色 #8B5CF6
  - 粉色 #EC4899
  - 青色 #06B6D4
  - 灰色 #6B7280

### 3.3 标签系统

- 添加多个标签
- 标签自动补全
- 按标签筛选
- 标签管理 (增删改)

### 3.4 搜索功能

- 全文搜索 (标题+内容+描述)
- 实时搜索
- 搜索高亮
- 搜索历史记录

### 3.5 导入/导出

#### 导出格式
- JSON (完整数据)
- Markdown (单文件/多文件)
- 纯文本

#### 导入格式
- JSON
- Markdown 文件/文件夹

### 3.6 模板功能

- 创建提示词模板
- 使用模板快速创建
- 模板分类管理

### 3.7 设置功能

- 主题: 浅色/深色/跟随系统
- 启动行为: 启动时显示主窗口/最小化
- 数据路径: 自定义存储位置
- 自动备份: 开启/关闭备份
- 快捷键自定义

---

## 4. 技术架构

### 4.1 技术栈

| 层级 | 技术选择 |
|------|----------|
| 编程语言 | Python 3.10+ |
| GUI框架 | PyQt6 (Qt for Python) |
| 本地存储 | SQLite3 + JSON配置文件 |
| 打包工具 | py2app |
| 代码编辑器 | PyCharm / VSCode |

### 4.2 项目结构

```
PromptManager/
├── prompt_manager/
│   ├── __init__.py
│   ├── main.py                 # 入口文件
│   ├── app.py                  # 应用主类
│   ├── config.py               # 配置管理
│   ├── database.py             # 数据库操作
│   ├── models/
│   │   ├── __init__.py
│   │   ├── prompt.py           # 提示词模型
│   │   ├── category.py         # 分类模型
│   │   └── tag.py              # 标签模型
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── main_window.py      # 主窗口
│   │   ├── widgets/
│   │   │   ├── __init__.py
│   │   │   ├── sidebar.py      # 侧边栏
│   │   │   ├── prompt_list.py # 提示词列表
│   │   │   ├── prompt_card.py # 提示词卡片
│   │   │   ├── prompt_editor.py# 编辑器
│   │   │   └── search_bar.py  # 搜索栏
│   │   └── dialogs/
│   │       ├── __init__.py
│   │       ├── category_dialog.py
│   │       ├── settings_dialog.py
│   │       └── import_export_dialog.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── prompt_service.py
│   │   ├── category_service.py
│   │   ├── search_service.py
│   │   └── import_export_service.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── clipboard.py
│   │   ├── markdown.py
│   │   └── shortcuts.py
│   └── resources/
│       ├── __init__.py
│       ├── icons/
│       ├── styles/
│       │   └── main.qss
│       └── data/
│           └── default_data.json
├── tests/
│   ├── __init__.py
│   ├── test_database.py
│   └── test_services.py
├── build/
│   └── setup.py
├── README.md
├── requirements.txt
├── pyproject.toml
└── SPEC.md
```

### 4.3 数据库设计

#### prompts 表
```sql
CREATE TABLE prompts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    description TEXT,
    category_id INTEGER NOT NULL,
    is_favorite INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(id)
);
```

#### categories 表
```sql
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    color TEXT NOT NULL,
    icon TEXT,
    sort_order INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### tags 表
```sql
CREATE TABLE tags (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    color TEXT DEFAULT '#3B82F6',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### prompt_tags 关联表
```sql
CREATE TABLE prompt_tags (
    prompt_id INTEGER NOT NULL,
    tag_id INTEGER NOT NULL,
    PRIMARY KEY (prompt_id, tag_id),
    FOREIGN KEY (prompt_id) REFERENCES prompts(id) ON DELETE CASCADE,
    FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
);
```

#### templates 表
```sql
CREATE TABLE templates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    content TEXT NOT NULL,
    category_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 5. 打包与分发

### 5.1 py2app 配置

```python
# setup.py
from setuptools import setup
import py2app

APP = ['prompt_manager/main.py']
DATA_FILES = ['prompt_manager/resources/']
OPTIONS = {
    'py2app': {
        'app_name': 'Prompt Manager',
        'bundle_identifier': 'com.promptmanager.app',
        'iconfile': 'prompt_manager/resources/icons/app.icns',
        'shortcut': True,
        'plist': {
            'CFBundleName': 'Prompt Manager',
            'CFBundleDisplayName': 'Prompt Manager',
            'CFBundleIdentifier': 'com.promptmanager.app',
            'CFBundleVersion': '1.0.0',
            'CFBundleShortVersionString': '1.0.0',
            'CFBundlePackageType': 'APPL',
            'CFBundleExecutable': 'Prompt Manager',
            'LSMinimumSystemVersion': '10.15',
            'NSHighResolutionCapable': True,
            'NSHumanReadableCopyright': 'Copyright © 2024. All rights reserved.',
        }
    }
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
```

### 5.2 构建命令

```bash
# 安装依赖
pip install -r requirements.txt

# 构建 DMG
python setup.py py2app

# 或使用命令行
py2applet --make-setup prompt_manager/main.py
python setup.py py2app
```

---

## 6. 开发计划

### Phase 1: 基础功能 (MVP)
- [x] 项目初始化
- [x] 数据库设计
- [x] 主窗口布局
- [x] 分类管理 (CRUD)
- [x] 提示词管理 (CRUD)
- [x] 本地存储

### Phase 2: 增强功能
- [ ] 搜索功能
- [ ] 标签系统
- [ ] 导入/导出
- [ ] 收藏夹

### Phase 3: 高级功能
- [ ] 模板功能
- [ ] 深色主题
- [ ] 快捷键
- [ ] 自动备份

### Phase 4: 打包发布
- [ ] py2app 配置
- [ ] DMG 打包
- [ ] 测试验证

---

## 7. 验收标准

### 功能验收
- [ ] 能够创建、编辑、删除提示词
- [ ] 能够创建、编辑、删除分类
- [ ] 搜索功能正常工作
- [ ] 数据正确保存在本地 SQLite
- [ ] 能够导出 JSON/Markdown 格式
- [ ] 能够导入 JSON/Markdown 格式
- [ ] 应用能够打包成 DMG 并在 macOS 正常运行

### 视觉验收
- [ ] 界面布局符合设计规范
- [ ] 颜色符合配色方案
- [ ] 交互状态正确显示
- [ ] 响应式布局适配不同窗口大小

### 性能验收
- [ ] 启动时间 < 3秒
- [ ] 搜索响应时间 < 100ms
- [ ] 1000条提示词下保持流畅

---

## 8. 依赖清单

```
PyQt6>=6.5.0
PyQt6-Qt6>=6.5.0
PyQt6-sip>=13.5.0
py2app>=0.28
markdown>=3.5.0
```

---

## 9. 后续扩展

- 云同步功能
- 多语言支持
- 插件系统
- AI 辅助优化提示词
- 团队协作/共享
