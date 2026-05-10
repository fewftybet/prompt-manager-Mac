# 项目快速开始指南

## 📦 项目已生成完成！

恭喜！您的大模型提示词管理工具项目已经创建完成。以下是快速开始使用项目的步骤。

---

## 🎯 项目文件清单

### 核心文档
- ✅ `README.md` - 项目说明和使用指南
- ✅ `SPEC.md` - 详细的技术规格文档
- ✅ `PROJECT_SUMMARY.md` - 本文件，项目总结

### 配置文件
- ✅ `requirements.txt` - Python 依赖包列表
- ✅ `setup.py` - macOS 打包配置文件
- ✅ `pyproject.toml` - 现代 Python 项目配置

### 启动脚本
- ✅ `run.sh` - macOS/Linux 快速启动脚本
- ✅ `run.bat` - Windows 快速启动脚本

### 源代码目录
```
prompt_manager/
├── main.py                 # 应用入口
├── database.py             # 数据库操作（SQLite）
├── models/                 # 数据模型
│   ├── prompt.py          # 提示词模型
│   ├── category.py        # 分类模型
│   └── tag.py             # 标签模型
├── ui/                     # 用户界面
│   ├── main_window.py     # 主窗口
│   ├── widgets/           # UI 组件
│   │   ├── sidebar.py     # 侧边栏
│   │   ├── prompt_list.py # 提示词列表
│   │   ├── prompt_editor.py # 编辑器
│   │   └── search_bar.py  # 搜索栏
│   └── dialogs/           # 对话框
│       ├── category_dialog.py   # 分类编辑对话框
│       └── settings_dialog.py   # 设置对话框
├── resources/             # 资源文件
│   ├── styles/main.qss   # 样式表
│   └── data/default_data.json  # 默认数据
└── services/, utils/     # 服务和工具（待扩展）
```

### 测试目录
- ✅ `tests/test_database.py` - 数据库单元测试

---

## 🚀 快速启动（3 步运行）

### 方式一：使用启动脚本（推荐）

```bash
# macOS/Linux
./run.sh

# Windows
run.bat
```

### 方式二：手动启动

```bash
# 1. 创建虚拟环境（可选但推荐）
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate     # Windows

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行应用
python -m prompt_manager.main
```

---

## 📦 打包成 DMG（macOS）

### 步骤 1：安装依赖

```bash
pip install -r requirements.txt
```

### 步骤 2：构建应用

```bash
python setup.py py2app
```

构建完成后，应用会生成在 `dist/Prompt Manager.app`

### 步骤 3：创建 DMG 安装包

```bash
hdiutil create -volname "Prompt Manager" \
  -srcfolder "dist/Prompt Manager.app" \
  -ov -format UDZO \
  PromptManager-v1.0.0.dmg
```

DMG 文件将生成在当前目录。

---

## 🎨 主要功能

### ✅ 已实现功能

1. **分类管理**
   - 创建、编辑、删除分类
   - 自定义分类颜色和图标
   - 内置分类：工作、学习、创意、生活、其他

2. **提示词管理**
   - 创建、编辑、删除提示词
   - 支持 Markdown 格式
   - 收藏功能
   - 自动记录创建和更新时间

3. **搜索功能**
   - 全文搜索（标题 + 内容 + 描述）
   - 实时搜索
   - 一键清除搜索

4. **数据管理**
   - JSON 格式导入/导出
   - SQLite 本地存储
   - 数据路径：`~/Library/Application Support/PromptManager/prompts.db`

5. **用户界面**
   - 现代化 PyQt6 界面
   - 响应式布局
   - 直观的操作流程

---

## 📝 使用示例

### 创建第一个提示词

1. 运行应用后，点击工具栏的 **"新建"** 按钮
2. 填写信息：
   - 标题：`文章润色`
   - 描述：`用于文章润色和优化的提示词`
   - 内容：`请帮我润色以下文章，使其更加流畅、专业和易读：[在此粘贴文章内容]`
3. 勾选"收藏此提示词"（可选）
4. 点击 **"保存"**

### 创建分类

1. 点击侧边栏的 **"+ 添加分类"** 按钮
2. 输入分类名称，如 `写作助手`
3. 选择颜色（如蓝色）
4. 选择图标（如 ✍️）
5. 点击 **"保存"**

### 搜索提示词

1. 在顶部搜索栏输入关键词，如 `润色`
2. 实时显示匹配的提示词
3. 双击打开查看或编辑

### 导出数据

1. 点击工具栏的 **"导出"** 按钮
2. 选择保存位置
3. 输入文件名，如 `my_prompts.json`
4. 点击 **"保存"**

---

## 🧪 运行测试

```bash
# 安装测试依赖
pip install pytest

# 运行所有测试
python -m pytest tests/

# 运行特定测试
python -m pytest tests/test_database.py -v
```

---

## 🛠️ 开发指南

### 项目结构说明

```
项目根目录/
├── prompt_manager/          # 主程序包
│   ├── main.py             # ← 入口文件
│   ├── database.py         # ← 数据库层（CRUD 操作）
│   ├── models/             # ← 数据模型层
│   ├── ui/                 # ← 界面层（PyQt6）
│   ├── services/           # ← 服务层（待扩展）
│   ├── utils/              # ← 工具函数（待扩展）
│   └── resources/          # ← 资源文件
├── tests/                  # ← 测试代码
├── build/                  # ← 构建输出（打包后生成）
└── dist/                   # ← 分发文件（打包后生成）
```

### 添加新功能

1. **添加新模型**
   - 在 `prompt_manager/models/` 创建新文件
   - 定义数据类（使用 dataclass）
   - 在 `__init__.py` 中导出

2. **添加数据库操作**
   - 在 `prompt_manager/database.py` 添加方法
   - 遵循现有的 CRUD 模式

3. **添加 UI 组件**
   - 在 `prompt_manager/ui/widgets/` 创建新组件
   - 继承 `QWidget` 或合适的基类
   - 在 `main_window.py` 中集成

4. **添加对话框**
   - 在 `prompt_manager/ui/dialogs/` 创建
   - 继承 `QDialog`
   - 设置 `setModal(True)`

### 代码风格

- 遵循 PEP 8
- 使用类型注解
- 编写文档字符串
- 保持单一职责

---

## 🔧 自定义配置

### 修改默认分类

编辑 `prompt_manager/resources/data/default_data.json`

### 修改样式

编辑 `prompt_manager/resources/styles/main.qss`

### 修改配色方案

在 `SPEC.md` 中定义了完整的配色方案，可以按需调整。

---

## 📊 数据存储

### 数据库位置

```
macOS: ~/Library/Application Support/PromptManager/prompts.db
```

### 数据库结构

- **categories** - 分类表
- **prompts** - 提示词表
- **tags** - 标签表
- **prompt_tags** - 提示词 - 标签关联表
- **templates** - 模板表（预留）

### 备份数据

**方式 1：应用内导出**
- 点击"导出"按钮，生成 JSON 文件

**方式 2：直接复制数据库**
```bash
cp ~/Library/Application\ Support/PromptManager/prompts.db ~/Desktop/prompts_backup.db
```

---

## ⚠️ 注意事项

### 首次运行

- 确保已安装 Python 3.10+
- 首次运行会自动创建数据库和默认分类
- 数据存储在用户目录，需要写入权限

### 依赖问题

如果遇到导入错误：
```bash
# 重新安装依赖
pip uninstall -y PyQt6 PyQt6-Qt6 PyQt6-sip
pip install -r requirements.txt
```

### 打包问题

如果打包失败：
```bash
# 清理构建文件
rm -rf build dist *.egg-info

# 重新构建
python setup.py py2app
```

---

## 🎯 后续扩展建议

### 短期（Phase 2）
- [ ] 标签管理界面
- [ ] 标签筛选功能
- [ ] Markdown 预览
- [ ] 深色主题支持

### 中期（Phase 3）
- [ ] 模板功能
- [ ] 快捷键自定义
- [ ] 自动备份
- [ ] 批量操作

### 长期（Phase 4+）
- [ ] 云同步
- [ ] 多语言支持
- [ ] AI 辅助优化
- [ ] 团队协作

---

## 📞 获取帮助

### 查看文档

- `README.md` - 完整使用说明
- `SPEC.md` - 技术规格和设计文档
- 代码注释 - 每个模块都有详细注释

### 调试技巧

```python
# 在代码中添加调试日志
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logger.debug("调试信息")
```

### 常见问题

详见 `README.md` 中的"常见问题"章节。

---

## ✅ 验收清单

项目已完成以下功能：

- [x] 项目结构完整
- [x] 核心功能实现（分类、提示词 CRUD）
- [x] 本地存储（SQLite）
- [x] 搜索功能
- [x] 导入导出功能
- [x] 现代化 UI 界面
- [x] 打包配置（py2app）
- [x] 完整文档（README + SPEC）
- [x] 测试代码
- [x] 快速启动脚本

---

## 🎉 开始使用

现在您可以：

1. **运行应用**：`./run.sh`
2. **创建提示词**：点击"新建"按钮
3. **管理分类**：点击"+ 添加分类"
4. **搜索内容**：使用顶部搜索栏
5. **导出数据**：点击"导出"按钮
6. **打包应用**：`python setup.py py2app`

**祝您使用愉快！** 🎊

---

<div align="center">

**Made with ❤️ for Prompt Engineers**

如有问题，请查阅 README.md 或 SPEC.md

</div>
