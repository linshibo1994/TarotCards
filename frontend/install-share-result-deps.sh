#!/bin/bash

# ShareResult 组件依赖安装脚本
# 用途：自动安装 html2canvas 依赖

echo "=========================================="
echo "  ShareResult 组件依赖安装"
echo "=========================================="
echo ""

# 检查当前目录
if [ ! -f "package.json" ]; then
    echo "错误: 请在项目根目录（包含 package.json 的目录）运行此脚本"
    exit 1
fi

echo "检测包管理器..."

# 检测并使用合适的包管理器
if command -v pnpm &> /dev/null; then
    echo "✓ 检测到 pnpm"
    PM="pnpm"
    INSTALL_CMD="pnpm add html2canvas"
elif command -v yarn &> /dev/null; then
    echo "✓ 检测到 yarn"
    PM="yarn"
    INSTALL_CMD="yarn add html2canvas"
elif command -v npm &> /dev/null; then
    echo "✓ 检测到 npm"
    PM="npm"
    INSTALL_CMD="npm install html2canvas"
else
    echo "✗ 未检测到任何包管理器（npm、yarn、pnpm）"
    exit 1
fi

echo ""
echo "正在安装 html2canvas..."
echo "命令: $INSTALL_CMD"
echo ""

# 执行安装
if $INSTALL_CMD; then
    echo ""
    echo "=========================================="
    echo "  ✓ 安装完成！"
    echo "=========================================="
    echo ""
    echo "html2canvas 已成功安装到项目中"
    echo ""
    echo "下一步："
    echo "1. 导入组件: import ShareResult from '@/components/tarot/ShareResult.vue'"
    echo "2. 查看文档: src/components/tarot/ShareResult.README.md"
    echo "3. 运行示例: 参考 ShareResultExample.vue"
    echo ""
else
    echo ""
    echo "=========================================="
    echo "  ✗ 安装失败"
    echo "=========================================="
    echo ""
    echo "请手动运行以下命令："
    echo "  $INSTALL_CMD"
    echo ""
    exit 1
fi
