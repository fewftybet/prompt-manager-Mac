#!/bin/bash

set -e

echo "======================================"
echo "  提示词管理工具 - PyObjC 原生版本打包"
echo "======================================"
echo ""

# 配置
APP_NAME="Prompt Manager"
APP_BUNDLE="dist_native/${APP_NAME}.app"
DMG_FILE="dist_native/${APP_NAME}.dmg"
BUILD_DIR="build_native"
SRC_DIR="native_macos_app"

# 颜色
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# 清理旧构建
echo "[1/7] 清理旧构建..."
rm -rf dist_native ${BUILD_DIR}
echo "  ✓ 清理完成"
echo ""

# 安装 PyObjC
echo "[2/7] 安装 PyObjC..."
pip3 install --quiet pyobjc-core pyobjc-framework-Cocoa 2>&1 | tail -1
echo "  ✓ PyObjC 已安装"
echo ""

# 创建应用包目录结构
echo "[3/7] 创建应用包结构..."
mkdir -p "${APP_BUNDLE}/Contents/MacOS"
mkdir -p "${APP_BUNDLE}/Contents/Resources"
mkdir -p "${BUILD_DIR}"
echo "  ✓ 目录结构创建完成"
echo ""

# 创建 Info.plist
echo "[4/7] 创建 Info.plist..."
cat > "${APP_BUNDLE}/Contents/Info.plist" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleName</key>
    <string>${APP_NAME}</string>
    <key>CFBundleDisplayName</key>
    <string>提示词管理工具</string>
    <key>CFBundleIdentifier</key>
    <string>com.promptmanager.native</string>
    <key>CFBundleVersion</key>
    <string>1.0.0</string>
    <key>CFBundleShortVersionString</key>
    <string>1.0.0</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>CFBundleExecutable</key>
    <string>PromptManager</string>
    <key>CFBundleIconFile</key>
    <string>AppIcon</string>
    <key>LSMinimumSystemVersion</key>
    <string>10.15</string>
    <key>NSHighResolutionCapable</key>
    <true/>
    <key>NSRequiresAquaSystemAppearance</key>
    <true/>
    <key>NSHumanReadableCopyright</key>
    <string>© 2026 Prompt Manager</string>
    <key>CFBundleDevelopmentRegion</key>
    <string>zh_CN</string>
    <key>CFBundleInfoDictionaryVersion</key>
    <string>6.0</string>
    <key>CFBundleSpokenName</key>
    <string>Prompt Manager</string>
    <key>LSApplicationCategoryType</key>
    <string>public.app-category.productivity</string>
    <key>LSUIElement</key>
    <false/>
</dict>
</plist>
EOF
echo "  ✓ Info.plist 创建完成"
echo ""

# 复制源代码到 Resources
echo "[5/7] 复制源代码..."
cp -R "${SRC_DIR}" "${APP_BUNDLE}/Contents/Resources/"
echo "  ✓ 源代码已复制"
echo ""

# 创建启动脚本
echo "[6/7] 创建启动脚本..."

# 找到带有 PyObjC 的 Python 路径
PYTHON_PATH=$(which python3)
if [ -z "$PYTHON_PATH" ]; then
    PYTHON_PATH="/usr/local/bin/python3"
fi

cat > "${APP_BUNDLE}/Contents/MacOS/PromptManager" << EOF
#!/bin/bash
# 启动应用 - 使用 Python 启动器
SCRIPT_DIR="\$( cd "\$( dirname "\${BASH_SOURCE[0]}" )" && pwd )"
RESOURCES_DIR="\${SCRIPT_DIR}/../Resources"

# 启动应用（使用 launcher.py）
exec "$PYTHON_PATH" "\${RESOURCES_DIR}/native_macos_app/launcher.py"
EOF
chmod +x "${APP_BUNDLE}/Contents/MacOS/PromptManager"
echo "  ✓ 启动脚本创建完成 (使用 Python: $PYTHON_PATH)"
echo ""

# 创建 PkgInfo
echo "APPL????" > "${APP_BUNDLE}/Contents/PkgInfo"

# 获取体积
APP_SIZE=$(du -sh "${APP_BUNDLE}" | awk '{print $1}')
echo -e "${GREEN}  📦 .app 体积：${APP_SIZE}${NC}"
echo ""

# 创建 DMG
echo "[7/7] 创建 DMG..."
DMG_CONTENT_DIR="${BUILD_DIR}/dmg_content"
rm -rf "${DMG_CONTENT_DIR}"
mkdir -p "${DMG_CONTENT_DIR}"

cp -R "${APP_BUNDLE}" "${DMG_CONTENT_DIR}/"
ln -s /Applications "${DMG_CONTENT_DIR}/Applications"

rm -f "${DMG_FILE}"
hdiutil create -volname "${APP_NAME}" \
    -srcfolder "${DMG_CONTENT_DIR}" \
    -ov -format UDZO \
    "${DMG_FILE}" 2>&1 | tail -2

DMG_SIZE=$(du -sh "${DMG_FILE}" | awk '{print $1}')
echo -e "${GREEN}  💿 DMG 体积：${DMG_SIZE}${NC}"
echo ""

# 清理
rm -rf "${DMG_CONTENT_DIR}"

# 签名
echo "代码签名..."
if command -v codesign &> /dev/null; then
    # 先移除所有现有签名
    codesign --remove-signature "${APP_BUNDLE}" 2>/dev/null || true
    # 使用 ad-hoc 签名（- 表示 ad-hoc）
    codesign --deep --force --sign - --timestamp=none \
        --options runtime \
        "${APP_BUNDLE}" 2>&1 | tail -1
    echo "  ✓ 应用已签名"
    
    # 验证签名
    codesign --verify --verbose "${APP_BUNDLE}" 2>&1 | head -3
fi
echo ""

# 结果
echo "======================================"
echo "  构建成功！"
echo "======================================"
echo ""
echo "  📦 .app 路径：${APP_BUNDLE}"
echo "  📦 .app 体积：${APP_SIZE}"
echo "  💿 DMG 路径：${DMG_FILE}"
echo "  💿 DMG 体积：${DMG_SIZE}"
echo ""
echo "======================================"
echo ""

# 打开 DMG 目录
open -R "${DMG_FILE}"
