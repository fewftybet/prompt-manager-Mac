# 安装和运行指南

## ✅ 问题已修复

导入错误已经修复！现在可以按照以下步骤安装依赖并运行应用。

---

## 📦 安装依赖

### 方式一：使用安装脚本（推荐）

```bash
./install_deps.sh
```

### 方式二：手动安装

```bash
pip3 install PyQt6 PyQt6-Qt6 PyQt6-sip markdown py2app
```

或者只安装运行时依赖：

```bash
pip3 install PyQt6 markdown
```

---

## 🚀 运行应用

### 方式一：直接运行

```bash
python3 -m prompt_manager.main
```

### 方式二：使用启动脚本

```bash
./run.sh
```

---

## ✅ 验证安装

运行以下命令验证模块是否可以正常导入：

```bash
python3 -c "from prompt_manager.models import Prompt, Category, Tag; print('✅ 模型正常')"
python3 -c "from prompt_manager.database import Database; print('✅ 数据库正常')"
python3 -c "from prompt_manager.ui.main_window import MainWindow; print('✅ UI 正常')"
```

---

## 📝 常见问题

### Q: 提示找不到 PyQt6 模块

**A:** 运行以下命令安装：
```bash
pip3 install PyQt6
```

### Q: 安装速度慢

**A:** 使用国内镜像：
```bash
pip3 install PyQt6 -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q: 权限错误

**A:** 使用 `--user` 参数：
```bash
pip3 install PyQt6 --user
```

---

## 🎯 下一步

1. 安装依赖：`./install_deps.sh`
2. 运行应用：`python3 -m prompt_manager.main`
3. 开始使用！

---

<div align="center">

**安装完成后，应用将自动打开！** 🎉

</div>
