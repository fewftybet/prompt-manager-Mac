# 提示词管理工具 (Prompt Manager)

一个轻量级的 macOS 原生提示词管理应用，使用 PyObjC 和 Cocoa 框架开发。

## 特性

- 🚀 **超轻量级** - 仅 148KB，原生 macOS 体验
- 📝 **提示词管理** - 创建、编辑、删除提示词
- 📁 **分类管理** - 支持自定义分类，拖拽移动
- ⭐ **收藏功能** - 一键收藏常用提示词
- 🔍 **快速筛选** - 按分类查看提示词
- 💾 **数据持久化** - SQLite 本地存储
- 🖱️ **拖拽支持** - 拖拽提示词到分类

## 系统要求

- macOS 10.15 或更高版本
- Python 3.x
- PyObjC

## 安装

### 方式一：下载 DMG 安装包

1. 下载最新版本的 `Prompt Manager.dmg`
2. 双击打开 DMG 文件
3. 将 `Prompt Manager.app` 拖拽到 Applications 文件夹
4. 从启动台或 Applications 文件夹启动应用

### 方式二：从源码运行

```bash
# 克隆仓库
git clone https://github.com/Diger_Young/prompt-manager.git
cd prompt-manager

# 安装依赖
pip3 install pyobjc-core pyobjc-framework-Cocoa

# 运行应用
python3 native_macos_app/simple_main.py
```

### 方式三：打包应用

```bash
# 运行打包脚本
./build_native.sh

# 打包后的应用位于 dist_native/Prompt Manager.app
```

## 使用指南

### 基本操作

1. **创建提示词**
   - 点击"新建"按钮
   - 输入标题、描述和内容
   - 点击"保存"

2. **管理分类**
   - 点击"+ 添加"创建新分类
   - 选中分类后点击"- 删除"删除分类
   - 点击分类名称筛选提示词

3. **收藏提示词**
   - 右键点击提示词
   - 选择"添加到收藏夹"
   - 在"收藏夹"分类中查看

4. **拖拽分类**
   - 选中提示词
   - 拖拽到左侧目标分类
   - 提示词自动移动到该分类

### 数据存储

- 数据存储在：`~/Library/Application Support/PromptManager/prompts.db`
- 数据库使用 SQLite，可随时备份或迁移

## 项目结构

```
prompt-manager/
├── native_macos_app/          # macOS 原生应用代码
│   ├── simple_main.py         # 主程序入口
│   ├── services/              # 服务层
│   │   └── database_manager.py
│   └── ui/                    # UI 组件
│       ├── app_delegate.py
│       └── main_window.py
├── prompt_manager/            # PyQt6 版本（已弃用）
├── build_native.sh            # 打包脚本
└── README.md
```

## 技术栈

- **语言**: Python 3
- **GUI 框架**: PyObjC + Cocoa (AppKit)
- **数据库**: SQLite
- **打包工具**: 自定义脚本

## 版本历史

### v0.1 (2024-05-10)
- 初始版本发布
- 支持提示词的增删改查
- 支持分类管理
- 支持收藏功能
- 支持拖拽移动
- 原生 macOS 应用，体积仅 148KB

## 作者

**Diger_Young**

## 许可证

MIT License

## 致谢

感谢 PyObjC 项目提供的 Python 到 Objective-C 的桥接支持。
