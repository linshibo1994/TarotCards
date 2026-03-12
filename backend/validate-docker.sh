#!/bin/bash
# Docker 配置验证脚本

set -e

echo "======================================"
echo "TarotCards Backend Docker 配置验证"
echo "======================================"
echo ""

# 1. 检查必需文件
echo "✓ 检查必需文件..."
files=(
    "Dockerfile"
    "Dockerfile.prod"
    ".dockerignore"
    "docker-compose.yml"
    "docker-compose.prod.yml"
    "gunicorn.conf.py"
    "docker.sh"
    "Makefile"
    ".config.docker"
    "requirements.txt"
)

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✓ $file"
    else
        echo "  ✗ $file (缺失)"
        exit 1
    fi
done

echo ""

# 2. 验证 Docker 环境
echo "✓ 检查 Docker 环境..."
if command -v docker &> /dev/null; then
    echo "  ✓ Docker 已安装: $(docker --version)"
else
    echo "  ✗ Docker 未安装"
    exit 1
fi

if command -v docker-compose &> /dev/null; then
    echo "  ✓ Docker Compose 已安装: $(docker-compose --version)"
else
    echo "  ✗ Docker Compose 未安装"
    exit 1
fi

echo ""

# 3. 验证 Dockerfile 语法
echo "✓ 验证 Dockerfile 语法..."
if docker build -f Dockerfile --no-cache -t tarot-backend:validate-dev . > /tmp/docker-build-dev.log 2>&1; then
    echo "  ✓ Dockerfile 语法正确"
    docker rmi tarot-backend:validate-dev > /dev/null 2>&1 || true
else
    echo "  ✗ Dockerfile 语法错误"
    tail -20 /tmp/docker-build-dev.log
    exit 1
fi

echo ""

# 4. 验证生产 Dockerfile 语法
echo "✓ 验证 Dockerfile.prod 语法..."
if docker build -f Dockerfile.prod --no-cache -t tarot-backend:validate-prod . > /tmp/docker-build-prod.log 2>&1; then
    echo "  ✓ Dockerfile.prod 语法正确"
    docker rmi tarot-backend:validate-prod > /dev/null 2>&1 || true
else
    echo "  ✗ Dockerfile.prod 语法错误"
    tail -20 /tmp/docker-build-prod.log
    exit 1
fi

echo ""

# 5. 验证 docker-compose 配置
echo "✓ 验证 docker-compose 配置..."
if docker-compose config > /dev/null 2>&1; then
    echo "  ✓ docker-compose.yml 配置正确"
else
    echo "  ✗ docker-compose.yml 配置错误"
    docker-compose config
    exit 1
fi

if docker-compose -f docker-compose.prod.yml config > /dev/null 2>&1; then
    echo "  ✓ docker-compose.prod.yml 配置正确"
else
    echo "  ✗ docker-compose.prod.yml 配置错误"
    docker-compose -f docker-compose.prod.yml config
    exit 1
fi

echo ""

# 6. 检查端口占用
echo "✓ 检查端口 7100 占用情况..."
if lsof -i :7100 > /dev/null 2>&1; then
    echo "  ⚠ 端口 7100 已被占用"
    lsof -i :7100
else
    echo "  ✓ 端口 7100 可用"
fi

echo ""

# 7. 生成配置摘要
echo "======================================"
echo "配置摘要"
echo "======================================"
echo ""
echo "📦 Docker 镜像:"
echo "  - 开发镜像: tarot-backend:dev"
echo "  - 生产镜像: tarot-backend:prod"
echo ""
echo "🔌 端口配置:"
echo "  - HTTP: 7100"
echo ""
echo "📁 数据卷:"
echo "  - 数据库: ./tarotcards.db"
echo ""
echo "🚀 快速启动命令:"
echo "  开发环境: make start-dev 或 ./docker.sh start-dev"
echo "  生产环境: make start-prod 或 ./docker.sh start-prod"
echo ""
echo "📖 API 文档: http://localhost:7100/docs"
echo "🏥 健康检查: http://localhost:7100/health"
echo ""
echo "======================================"
echo "✅ 所有验证通过！"
echo "======================================"
