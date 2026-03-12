.PHONY: help dev dev-d prod stop clean logs logs-backend logs-frontend restart-backend restart-frontend shell-backend shell-frontend migrate db-reset

# 默认目标：显示帮助信息
help:
	@echo "TarotCards Docker 管理命令"
	@echo ""
	@echo "基础命令:"
	@echo "  make dev              - 启动开发环境（前台运行）"
	@echo "  make dev-d            - 启动开发环境（后台运行）"
	@echo "  make prod             - 启动生产环境"
	@echo "  make stop             - 停止所有服务"
	@echo "  make clean            - 清理所有数据（危险操作）"
	@echo ""
	@echo "日志查看:"
	@echo "  make logs             - 查看所有服务日志"
	@echo "  make logs-backend     - 查看后端日志"
	@echo "  make logs-frontend    - 查看前端日志"
	@echo ""
	@echo "服务管理:"
	@echo "  make restart-backend  - 重启后端服务"
	@echo "  make restart-frontend - 重启前端服务"
	@echo "  make shell-backend    - 进入后端容器"
	@echo "  make shell-frontend   - 进入前端容器"
	@echo ""
	@echo "数据库管理:"
	@echo "  make migrate          - 执行数据库迁移"
	@echo "  make db-reset         - 重置数据库（危险操作）"

# 开发环境启动（前台）
dev:
	@echo "启动开发环境..."
	docker-compose up --build

# 开发环境启动（后台）
dev-d:
	@echo "启动开发环境（后台）..."
	docker-compose up --build -d
	@echo "服务已启动！"
	@echo "前端: http://localhost:3100"
	@echo "后端: http://localhost:7100"
	@echo "API 文档: http://localhost:7100/docs"

# 生产环境启动
prod:
	@echo "启动生产环境..."
	docker-compose -f docker-compose.prod.yml up --build -d
	@echo "生产环境已启动！"

# 停止所有服务
stop:
	@echo "停止所有服务..."
	docker-compose down

# 清理所有数据（包括数据卷）
clean:
	@echo "警告: 这将删除所有数据！"
	@read -p "确认删除? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker-compose down -v; \
		docker system prune -f; \
		echo "清理完成！"; \
	else \
		echo "已取消"; \
	fi

# 查看所有日志
logs:
	docker-compose logs -f

# 查看后端日志
logs-backend:
	docker-compose logs -f backend

# 查看前端日志
logs-frontend:
	docker-compose logs -f frontend

# 重启后端服务
restart-backend:
	@echo "重启后端服务..."
	docker-compose restart backend

# 重启前端服务
restart-frontend:
	@echo "重启前端服务..."
	docker-compose restart frontend

# 进入后端容器
shell-backend:
	docker-compose exec backend /bin/bash

# 进入前端容器
shell-frontend:
	docker-compose exec frontend /bin/sh

# 执行数据库迁移
migrate:
	@echo "执行数据库迁移..."
	docker-compose exec backend alembic upgrade head
	@echo "迁移完成！"

# 重置数据库
db-reset:
	@echo "警告: 这将清空数据库所有数据！"
	@read -p "确认重置? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker-compose exec backend alembic downgrade base; \
		docker-compose exec backend alembic upgrade head; \
		echo "数据库已重置！"; \
	else \
		echo "已取消"; \
	fi
