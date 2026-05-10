# 图标资源说明

## 当前状态

由于项目使用纯代码绘制界面，暂时不需要外部图标文件。PyQt6 使用 Unicode 字符和样式表来呈现界面元素。

## 如需添加图标

### 方式一：使用 Unicode 字符（推荐）

当前项目已使用 Unicode 字符作为图标：
- 📋 全部分类
- ⭐ 收藏夹
- 📁 分类
- 🔍 搜索
- ✕ 清除
- 💾 保存
- ❌ 取消

### 方式二：使用图标字体

如需使用专业图标，可以集成：
- [Font Awesome](https://fontawesome.com/)
- [Material Icons](https://fonts.google.com/icons)

### 方式三：使用 SVG/PNG 图标

1. 将图标文件放入 `prompt_manager/resources/icons/` 目录
2. 在代码中使用 `QIcon('path/to/icon.png')`

### 应用图标（ICNS）

如需自定义应用图标，需要创建 `app.icns` 文件：

```bash
# 准备 1024x1024 的 PNG 图标
# 使用 icoutils 或在线工具转换为 ICNS
mkdir prompt_manager.iconset
sips -z 512 512 icon.png --out prompt_manager.iconset/icon_512x512.png
sips -z 256 256 icon.png --out prompt_manager.iconset/icon_256x256.png
sips -z 128 128 icon.png --out prompt_manager.iconset/icon_128x128.png
iconutil -c icns prompt_manager.iconset -o prompt_manager/resources/icons/app.icns
```

## 推荐图标尺寸

- 应用图标：1024x1024（源文件）
- 工具栏图标：16x16, 24x24, 32x32
- 列表图标：24x24, 32x32
- 分类图标：使用 Unicode Emoji

## 颜色规范

图标颜色应遵循 SPEC.md 中的配色方案：
- 主色：#3B82F6（蓝色）
- 成功：#10B981（绿色）
- 警告：#F59E0B（黄色）
- 错误：#EF4444（红色）
