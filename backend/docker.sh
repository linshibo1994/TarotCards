#!/bin/bash
# Docker 构建和部署脚本

set -e

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 打印带颜色的消息
print_message() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

# 检查 Docker 是否安装
check_docker() {
    if ! command -v docker &> /dev/null; then
        print_error "Docker 未安装，请先安装 Docker"
        exit 1
    fi
    print_message "Docker 版本: $(docker --version)"
}

# 检查 Docker Compose 是否安装
check_docker_compose() {
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose 未安装，请先安装 Docker Compose"
        exit 1
    fi
    print_message "Docker Compose 版本: $(docker-compose --version)"
}

# 构建开发镜像
build_dev() {
    print_message "开始构建开发镜像..."
    docker build -t tarot-backend:dev .
    print_message "开发镜像构建完成！"
}

# 构建生产镜像
build_prod() {
    print_message "开始构建生产镜像..."
    docker build -f Dockerfile.prod -t tarot-backend:prod .
    print_message "生产镜像构建完成！"
}

# 启动开发环境
start_dev() {
    print_message "启动开发环境..."
    docker-compose up -d
    print_message "开发环境已启动！"
    print_message "API 文档: http://localhost:7100/docs"
}

# 启动生产环境
start_prod() {
    print_message "启动生产环境..."
    docker-compose -f docker-compose.prod.yml up -d
    print_message "生产环境已启动！"
    print_message "API 文档: http://localhost:7100/docs"
}

# 停止服务
stop() {
    print_message "停止服务..."
    docker-compose down 2>/dev/null || true
    docker-compose -f docker-compose.prod.yml down 2>/dev/null || true
    print_message "服务已停止！"
}

# 查看日志
logs() {
    docker-compose logs -f
}

# 健康检查
health_check() {
    print_message "执行健康检查..."
    sleep 3
    response=$(curl -s http://localhost:7100/health)
    if [ "$response" == '{"status":"healthy"}' ]; then
        print_message "健康检查通过！ ✓"
        return 0
    else
        print_error "健康检查失败！ ✗"
        return 1
    fi
}

# 清理资源
clean() {
    print_warning "这将删除所有 TarotCards 相关的容器和镜像，确定要继续吗？(y/N)"
    read -r response
    if [[ "$response" =~ ^([yY][eE][sS]|[yY])$ ]]; then
        print_message "清理 Docker 资源..."
        docker-compose down -v 2>/dev/null || true
        docker-compose -f docker-compose.prod.yml down -v 2>/dev/null || true
        docker rmi -f tarot-backend:dev tarot-backend:prod 2>/dev/null || true
        print_message "清理完成！"
    else
        print_message "取消清理操作"
    fi
}

# 显示帮助信息
show_help() {
    cat << EOF
TarotCards Backend Docker 管理脚本

使用方法: ./docker.sh [命令]

命令:
  build-dev       构建开发镜像
  build-prod      构建生产镜像
  start-dev       启动开发环境
  start-prod      启动生产环境
  stop            停止所有服务
  restart-dev     重启开发环境
  restart-prod    重启生产环境
  logs            查看日志
  health          健康检查
  clean           清理 Docker 资源
  help            显示此帮助信息

示例:
  ./docker.sh build-dev     # 构建开发镜像
  ./docker.sh start-dev     # 启动开发环境
  ./docker.sh logs          # 查看日志
  ./docker.sh health        # 健康检查
EOF
}

# 主函数
main() {
    check_docker

    case "${1:-help}" in
        build-dev)
            build_dev
            ;;
        build-prod)
            build_prod
            ;;
        start-dev)
            check_docker_compose
            start_dev
            health_check || true
            ;;
        start-prod)
            check_docker_compose
            start_prod
            health_check || true
            ;;
        stop)
            check_docker_compose
            stop
            ;;
        restart-dev)
            check_docker_compose
            stop
            start_dev
            health_check || true
            ;;
        restart-prod)
            check_docker_compose
            stop
            start_prod
            health_check || true
            ;;
        logs)
            check_docker_compose
            logs
            ;;
        health)
            health_check
            ;;
        clean)
            clean
            ;;
        help|--help|-h)
            show_help
            ;;
        *)
            print_error "未知命令: $1"
            show_help
            exit 1
            ;;
    esac
}

# 执行主函数
main "$@"
