# 提示词管理工具 (Prompt Manager)

<div align="center">

📝 一款专为管理和组织大模型提示词而设计的本地桌面工具

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.5.0+-green.svg)](https://www.riverbankcomputing.com/software/pyqt/)
[![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey.svg)](https://www.apple.com/macos/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## 📖 目录

- [功能特性](#-功能特性)
- [界面预览](#-界面预览)
- [快速开始](#-快速开始)
- [使用指南](#-使用指南)
- [项目结构](#-项目结构)
- [开发指南](#-开发指南)
- [打包发布](#-打包发布)
- [常见问题](#-常见问题)
- [贡献指南](#-贡献指南)
- [许可证](#-许可证)

---

## ✨ 功能特性

### 🎯 核心功能

- **分类管理** - 创建自定义分类，使用颜色和图标区分
- **提示词管理** - 创建、编辑、删除提示词，支持 Markdown 格式
- **收藏功能** - 快速标记常用提示词
- **全文搜索** - 实时搜索标题、内容和描述
- **标签系统** - 为提示词添加多个标签，便于组织
- **导入导出** - 支持 JSON 格式的数据导入导出
- **本地存储** - 使用 SQLite 数据库，数据完全本地化

### 🎨 界面特性

- **现代化 UI** - 基于 PyQt6 的美观界面
- **响应式设计** - 自适应不同窗口大小
- **浅色/深色主题** - 支持主题切换（开发中）
- **流畅动画** - 平滑的交互体验

### 🔒 隐私安全

- **完全离线** - 无需网络连接
- **本地存储** - 数据存储在本地
- **无数据收集** - 不收集任何用户数据

---

## 🖼️ 界面预览

### 主界面

```
┌─────────────────────────────────────────────────────────────┐
│  提示词管理工具                              - □ ×          │
├─────────────────────────────────────────────────────────────┤
│  [📄] 新建  |  [📥] 导入  [📤] 导出  |  [⚙️] 设置          │
├─────────────────────────────────────────────────────────────┤
│  🔍 搜索提示词...                                    ✕      │
├──────────────┬──────────────────────────────────────────────┤
│              │                                              │
│  📋 全部分类  │  提示词列表                                  │
│  ⭐ 收藏夹   │  ┌─────────────────────────────────────────┐ │
│              │  │ ✍️ 文章润色                    ⭐       │ │
│  📁 工作     │  │ 用于文章润色和优化的提示词               │ │
│  📚 学习     │  │ 请帮我润色以下文章，使其更加...          │ │
│  💡 创意     │  │ 📁 写作助手           2024-01-15        │ │
│  🏠 生活     │  └─────────────────────────────────────────┘ │
│  📝 其他     │  ┌─────────────────────────────────────────┐ │
│              │  │ 💻 代码审查                             │ │
│  [+ 添加分类]│  │ 用于代码审查和质量改进                   │ │
│              │  │ 请审查以下代码，指出潜在的问题...        │ │
│              │  │ 📁 代码生成           2024-01-14        │ │
│              │  └─────────────────────────────────────────┘ │
├──────────────┴──────────────────────────────────────────────┤
│  当前：全部分类                              共 15 条        │
└─────────────────────────────────────────────────────────────┘
```

### 编辑器界面

```
┌─────────────────────────────────────────────────────────────┐
│  编辑提示词                                                 │
├─────────────────────────────────────────────────────────────┤
│  标题                                                       │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ 文章润色                                                │ │
│  └────────────────────────────────────────────────────────┘ │
│                                                             │
│  描述（可选）                                               │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ 用于文章润色和优化的提示词                              │ │
│  └────────────────────────────────────────────────────────┘ │
│                                                             │
│  内容                                                       │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ 请帮我润色以下文章，使其更加流畅、专业和易读：          │ │
│  │                                                         │ │
│  │ [在此粘贴文章内容]                                     │ │
│  │                                                         │ │
│  └────────────────────────────────────────────────────────┘ │
│                                                             │
│  ☑ 收藏此提示词                                             │
│                                                             │
│  [💾 保存]  [❌ 取消]                                        │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 快速开始

### 环境要求

- **操作系统**: macOS 10.15 或更高版本
- **Python**: 3.10 或更高版本
- **内存**: 至少 512MB 可用内存
- **磁盘**: 至少 100MB 可用磁盘空间

### 安装步骤

#### 1. 克隆或下载项目

```bash
git clone <repository-url>
cd 大模型提示词管理工具
```

#### 2. 创建虚拟环境（推荐）

```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. 安装依赖

```bash
pip install -r requirements.txt
```

#### 4. 运行应用

```bash
python -m prompt_manager.main
```

### 从源码打包 DMG

#### 1. 安装 py2app

```bash
pip install py2app
```

#### 2. 构建应用

```bash
python setup.py py2app
```

#### 3. 创建 DMG（可选）

```bash
# 使用 hdiutil 创建 DMG
hdiutil create -volname "Prompt Manager" -srcfolder "dist/Prompt Manager.app" -ov -format UDZO PromptManager.dmg
```

---

## 📖 使用指南

### 基础操作

#### 创建分类

1. 点击侧边栏底部的 **"+ 添加分类"** 按钮
2. 输入分类名称
3. 选择分类颜色和图标
4. 点击 **"保存"**

#### 创建提示词

1. 点击工具栏的 **"新建"** 按钮
2. 填写标题（必填）
3. 填写内容（必填，支持 Markdown）
4. 可选填写描述
5. 勾选"收藏此提示词"（可选）
6. 点击 **"保存"**

#### 编辑提示词

1. 双击列表中的提示词
2. 修改内容
3. 点击 **"保存"**

#### 删除提示词

1. 右键点击提示词
2. 选择 **"删除"**
3. 确认删除

#### 搜索提示词

1. 在顶部搜索栏输入关键词
2. 实时显示搜索结果
3. 点击 **"✕"** 清除搜索

### 高级功能

#### 导入数据

1. 点击工具栏的 **"导入"** 按钮
2. 选择 JSON 文件
3. 确认导入

#### 导出数据

1. 点击工具栏的 **"导出"** 按钮
2. 选择保存位置
3. 确认导出

#### 管理收藏

1. 点击侧边栏的 **"⭐ 收藏夹"**
2. 查看所有收藏的提示词
3. 在编辑时勾选/取消勾选收藏

---

## 📁 项目结构

```
PromptManager/
├── prompt_manager/
│   ├── __init__.py              # 包初始化
│   ├── main.py                  # 应用入口
│   ├── database.py              # 数据库操作
│   ├── models/
│   │   ├── __init__.py
│   │   ├── prompt.py            # 提示词模型
│   │   ├── category.py          # 分类模型
│   │   └── tag.py               # 标签模型
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── main_window.py       # 主窗口
│   │   ├── widgets/
│   │   │   ├── __init__.py
│   │   │   ├── sidebar.py       # 侧边栏
│   │   │   ├── prompt_list.py   # 提示词列表
│   │   │   ├── prompt_editor.py # 编辑器
│   │   │   └── search_bar.py    # 搜索栏
│   │   └── dialogs/
│   │       ├── __init__.py
│   │       ├── category_dialog.py
│   │       └── settings_dialog.py
│   ├── services/
│   │   └── __init__.py
│   ├── utils/
│   │   └── __init__.py
│   └── resources/
│       ├── __init__.py
│       ├── icons/               # 图标资源
│       ├── styles/
│       │   └── main.qss         # 样式表
│       └── data/
│           └── default_data.json # 默认数据
├── tests/
│   ├── __init__.py
│   └── test_database.py         # 数据库测试
├── build/
│   └── setup.py                 # 打包配置
├── README.md                    # 项目说明
├── SPEC.md                      # 详细规格文档
├── requirements.txt             # 依赖列表
├── pyproject.toml              # 项目配置
└── setup.py                     # 打包脚本
```

---

## 💻 开发指南

### 代码风格

- 遵循 PEP 8 编码规范
- 使用类型注解
- 编写清晰的文档字符串
- 保持函数和方法的单一职责

### 运行测试

```bash
python -m pytest tests/
```

### 添加新功能

1. 在相应的模块中创建文件
2. 实现功能代码
3. 编写单元测试
4. 更新文档

### 调试技巧

使用 Python 的 logging 模块进行调试：

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug("调试信息")
logger.info("一般信息")
logger.warning("警告信息")
logger.error("错误信息")
```

---

## 📦 打包发布

### 开发环境打包

```bash
# 1. 清理旧的构建文件
rm -rf build dist *.egg-info

# 2. 构建应用
python setup.py py2app

# 3. 测试应用
open dist/Prompt\ Manager.app
```

### 生产环境打包

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 构建应用
python setup.py py2app

# 3. 创建 DMG
hdiutil create -volname "Prompt Manager" \
  -srcfolder "dist/Prompt Manager.app" \
  -ov -format UDZO \
  PromptManager-v1.0.0.dmg
```

### 代码签名（可选）

```bash
# 使用开发者证书签名
codesign --deep --force --verify \
  --entitlements entitlements.plist \
  --sign "Developer ID Application: Your Name" \
  dist/Prompt\ Manager.app
```

### 公证（可选，用于 Gatekeeper）

```bash
# 提交公证
xcrun notarytool submit dist/Prompt\ Manager.app \
  --apple-id "your@email.com" \
  --password "app-specific-password" \
  --team-id "TEAM_ID" \
  --wait

# 附加公证凭证
xcrun stapler staple dist/Prompt\ Manager.app
```

---

## ❓ 常见问题

### Q: 应用启动失败

**A**: 检查 Python 版本是否为 3.10+，依赖是否已安装：

```bash
python3 --version
pip list | grep PyQt6
```

### Q: 数据存储在哪里？

**A**: 数据默认存储在：
```
~/Library/Application Support/PromptManager/prompts.db
```

### Q: 如何备份数据？

**A**: 有两种方式：
1. 使用应用内的"导出"功能导出 JSON 文件
2. 直接复制 `prompts.db` 文件

### Q: 可以自定义数据存储路径吗？

**A**: 当前版本暂不支持，计划在后续版本中添加。

### Q: 支持 Windows 或 Linux 吗？

**A**: 当前版本仅支持 macOS，但代码基于跨平台的 PyQt6，理论上可以移植。

### Q: 如何贡献代码？

**A**: 欢迎提交 Pull Request！请先查看贡献指南。

---

## 🤝 贡献指南

我们欢迎各种形式的贡献：

- 报告 Bug
- 提出新功能建议
- 改进文档
- 提交代码

### 贡献流程

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 代码规范

- 遵循 PEP 8
- 编写清晰的注释
- 添加必要的单元测试

---

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

---

## 🙏 致谢

感谢以下开源项目：

- [PyQt6](https://www.riverbankcomputing.com/software/pyqt/) - Python GUI 框架
- [SQLite](https://www.sqlite.org/) - 嵌入式数据库

---

## 📬 联系方式

- **作者**: Prompt Manager Team
- **邮箱**: your.email@example.com
- **项目地址**: [GitHub](https://github.com/yourusername/prompt-manager)

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star！**

Made with ❤️ by Prompt Manager Team

</div>
