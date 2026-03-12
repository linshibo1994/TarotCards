.PHONY: help build-dev build-prod start-dev start-prod stop restart-dev restart-prod logs health clean

# 默认目标
help:
	@echo "TarotCards Backend Docker 管理命令"
	@echo ""
	@echo "使用方法: make [命令]"
	@echo ""
	@echo "命令:"
	@echo "  build-dev       构建开发镜像"
	@echo "  build-prod      构建生产镜像"
	@echo "  start-dev       启动开发环境"
	@echo "  start-prod      启动生产环境"
	@echo "  stop            停止所有服务"
	@echo "  restart-dev     重启开发环境"
	@echo "  restart-prod    重启生产环境"
	@echo "  logs            查看日志"
	@echo "  health          健康检查"
	@echo "  clean           清理 Docker 资源"
	@echo ""

# 构建开发镜像
build-dev:
	@echo "🔨 构建开发镜像..."
	docker build -t tarot-backend:dev .
	@echo "✅ 开发镜像构建完成"

# 构建生产镜像
build-prod:
	@echo "🔨 构建生产镜像..."
	docker build -f Dockerfile.prod -t tarot-backend:prod .
	@echo "✅ 生产镜像构建完成"

# 启动开发环境
start-dev:
	@echo "🚀 启动开发环境..."
	docker-compose up -d
	@echo "✅ 开发环境已启动"
	@echo "📖 API 文档: http://localhost:7100/docs"

# 启动生产环境
start-prod:
	@echo "🚀 启动生产环境..."
	docker-compose -f docker-compose.prod.yml up -d
	@echo "✅ 生产环境已启动"
	@echo "📖 API 文档: http://localhost:7100/docs"

# 停止服务
stop:
	@echo "🛑 停止服务..."
	docker-compose down 2>/dev/null || true
	docker-compose -f docker-compose.prod.yml down 2>/dev/null || true
	@echo "✅ 服务已停止"

# 重启开发环境
restart-dev: stop start-dev
	@echo "✅ 开发环境已重启"

# 重启生产环境
restart-prod: stop start-prod
	@echo "✅ 生产环境已重启"

# 查看日志
logs:
	@echo "📋 查看日志 (Ctrl+C 退出)..."
	docker-compose logs -f

# 健康检查
health:
	@echo "🏥 执行健康检查..."
	@sleep 2
	@curl -s http://localhost:7100/health | grep -q "healthy" && echo "✅ 健康检查通过" || echo "❌ 健康检查失败"

# 清理 Docker 资源
clean:
	@echo "🧹 清理 Docker 资源..."
	docker-compose down -v 2>/dev/null || true
	docker-compose -f docker-compose.prod.yml down -v 2>/dev/null || true
	@echo "✅ 清理完成"

# 完整测试流程（开发环境）
test-dev: build-dev start-dev
	@echo "⏳ 等待服务启动..."
	@sleep 5
	@make health

# 完整测试流程（生产环境）
test-prod: build-prod start-prod
	@echo "⏳ 等待服务启动..."
	@sleep 5
	@make health
