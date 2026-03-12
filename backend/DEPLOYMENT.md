# TarotCards Backend 部署完整指南

## 📦 项目概述

TarotCards Backend 是一个基于 FastAPI 的 AI 塔罗占卜平台后端服务，支持多种部署方式。

**端口配置**: 7100

## 🗂️ Docker 配置文件清单

```
backend/
├── Dockerfile                    # 开发环境 Docker 配置
├── Dockerfile.prod              # 生产环境 Docker 配置（多阶段构建）
├── .dockerignore                # Docker 构建排除文件
├── docker-compose.yml           # 开发环境编排配置
├── docker-compose.prod.yml      # 生产环境编排配置
├── gunicorn.conf.py             # Gunicorn 生产环境配置
├── docker.sh                    # Docker 管理脚本
├── Makefile                     # Make 命令快捷方式
├── .config.docker                  # 环境变量配置示例
├── validate-docker.sh           # Docker 配置验证脚本
├── DOCKER.md                    # Docker 详细使用文档
├── .github/workflows/docker.yml # GitHub Actions CI/CD 配置
└── k8s/                         # Kubernetes 部署配置
    ├── deployment.yaml          # K8s 资源定义
    └── README.md                # K8s 部署指南
```

## 🚀 快速开始

### 方式 1: 使用 Make（推荐）

```bash
# 查看所有命令
make help

# 开发环境
make build-dev      # 构建开发镜像
make start-dev      # 启动开发环境
make logs           # 查看日志
make health         # 健康检查
make stop           # 停止服务

# 生产环境
make build-prod     # 构建生产镜像
make start-prod     # 启动生产环境
```

### 方式 2: 使用 Shell 脚本

```bash
# 查看所有命令
./docker.sh help

# 开发环境
./docker.sh build-dev
./docker.sh start-dev
./docker.sh logs
./docker.sh health
./docker.sh stop

# 生产环境
./docker.sh build-prod
./docker.sh start-prod
```

### 方式 3: 使用 Docker Compose

```bash
# 开发环境
docker-compose up -d
docker-compose logs -f
docker-compose down

# 生产环境
docker-compose -f docker-compose.prod.yml up -d
docker-compose -f docker-compose.prod.yml logs -f
docker-compose -f docker-compose.prod.yml down
```

### 方式 4: 直接使用 Docker

```bash
# 开发环境
docker build -t tarot-backend:dev .
docker run -d -p 7100:7100 \
  -e OPENAI_API_KEY=your_key \
  -v $(pwd)/tarotcards.db:/app/tarotcards.db \
  tarot-backend:dev

# 生产环境
docker build -f Dockerfile.prod -t tarot-backend:prod .
docker run -d -p 7100:7100 \
  -e OPENAI_API_KEY=your_key \
  -v $(pwd)/tarotcards.db:/app/tarotcards.db \
  --restart always \
  tarot-backend:prod
```

## ⚙️ 环境配置

### 1. 创建 .config 文件

```bash
cp .config.docker .config
```

### 2. 编辑环境变量

```env
# OpenAI API 配置
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_MODEL=gpt-4

# 数据库配置
DATABASE_URL=sqlite:///./tarotcards.db

# 应用配置
APP_NAME=TarotCards API
APP_VERSION=1.0.0
```

## 🔍 验证部署

### 1. 运行验证脚本

```bash
./validate-docker.sh
```

### 2. 手动验证

```bash
# 检查容器状态
docker ps | grep tarot

# 健康检查
curl http://localhost:7100/health
# 预期输出: {"status":"healthy"}

# 访问 API 文档
open http://localhost:7100/docs

# 查看日志
docker logs -f tarot-backend
```

## 📊 镜像对比

| 特性 | 开发镜像 | 生产镜像 |
|------|---------|---------|
| Dockerfile | Dockerfile | Dockerfile.prod |
| 构建方式 | 单阶段 | 多阶段 |
| 基础镜像 | python:3.11-slim | python:3.11-slim |
| 镜像大小 | ~450MB | ~400MB |
| 运行用户 | root | appuser (非 root) |
| Web 服务器 | Uvicorn | Gunicorn + Uvicorn Workers |
| 工作进程数 | 1 | CPU × 2 + 1 |
| 热重载 | ✓ | ✗ |
| 资源限制 | ✗ | ✓ |
| 安全优化 | 基础 | 增强 |
| 适用场景 | 本地开发 | 生产部署 |

## 📈 性能配置

### Gunicorn 配置（生产环境）

- **工作进程数**: CPU 核心数 × 2 + 1
- **工作模式**: Uvicorn Workers
- **超时时间**: 120 秒
- **优雅重启**: 30 秒
- **最大请求数**: 1000（防止内存泄漏）

### 资源限制（Docker Compose）

```yaml
deploy:
  resources:
    limits:
      cpus: '2'
      memory: 1G
    reservations:
      cpus: '0.5'
      memory: 512M
```

## 🔐 安全最佳实践

### ✅ 已实施

1. ✓ 使用非 root 用户运行（生产环境）
2. ✓ 多阶段构建减少攻击面
3. ✓ .dockerignore 排除敏感文件
4. ✓ 健康检查自动重启
5. ✓ 最小化基础镜像
6. ✓ 环境变量管理敏感信息

### 📋 推荐改进

1. ⚠️ 定期更新基础镜像
2. ⚠️ 使用镜像扫描工具（Trivy）
3. ⚠️ 启用容器签名验证
4. ⚠️ 使用私有镜像仓库
5. ⚠️ 配置日志审计
6. ⚠️ 使用 Secret 管理工具（Vault）

## 🌐 访问服务

部署成功后，可以访问以下地址：

- **根路径**: http://localhost:7100/
- **API 文档**: http://localhost:7100/docs
- **ReDoc 文档**: http://localhost:7100/redoc
- **健康检查**: http://localhost:7100/health

## 📖 详细文档

- [Docker 详细使用文档](DOCKER.md)
- [Kubernetes 部署指南](k8s/README.md)
- [GitHub Actions CI/CD](.github/workflows/docker.yml)

## 🐛 故障排查

### 问题 1: 端口已被占用

```bash
# 查看端口占用
lsof -i :7100

# 停止占用端口的进程
kill -9 <PID>
```

### 问题 2: 镜像构建失败

```bash
# 清理 Docker 缓存
docker builder prune -a

# 重新构建
docker build --no-cache -t tarot-backend:dev .
```

### 问题 3: 容器无法启动

```bash
# 查看详细日志
docker logs tarot-backend

# 进入容器调试
docker exec -it tarot-backend /bin/bash
```

### 问题 4: 健康检查失败

```bash
# 检查服务是否正常运行
docker exec tarot-backend curl http://localhost:7100/health

# 检查防火墙设置
# 确认环境变量是否正确
docker exec tarot-backend env | grep OPENAI
```

## 🔄 CI/CD 集成

### GitHub Actions

项目已配置完整的 CI/CD 流程：

1. **代码质量检查**: Black, isort, pylint
2. **构建测试**: 多架构镜像构建
3. **安全扫描**: Trivy 漏洞扫描
4. **自动部署**: 测试环境和生产环境

配置文件：`.github/workflows/docker.yml`

### 必需的 GitHub Secrets

```
DOCKER_USERNAME          # Docker Hub 用户名
DOCKER_PASSWORD          # Docker Hub 密码
STAGING_HOST            # 测试服务器地址
STAGING_USER            # 测试服务器用户
STAGING_SSH_KEY         # 测试服务器 SSH 密钥
PRODUCTION_HOST         # 生产服务器地址
PRODUCTION_USER         # 生产服务器用户
PRODUCTION_SSH_KEY      # 生产服务器 SSH 密钥
```

## ☸️ Kubernetes 部署

### 快速部署

```bash
# 应用配置
kubectl apply -f k8s/deployment.yaml

# 查看状态
kubectl get all -n tarotcards

# 查看日志
kubectl logs -f deployment/tarot-backend -n tarotcards
```

详细信息请参考：[k8s/README.md](k8s/README.md)

## 📝 维护操作

### 查看运行状态

```bash
# 使用 Make
make health

# 使用 Shell 脚本
./docker.sh health

# 使用 Docker
docker ps | grep tarot
docker stats tarot-backend
```

### 查看日志

```bash
# 实时日志
make logs

# 导出日志
docker logs tarot-backend > backend.log 2>&1
```

### 备份数据库

```bash
# 从容器复制数据库
docker cp tarot-backend:/app/tarotcards.db ./backup/tarotcards-$(date +%Y%m%d).db
```

### 更新服务

```bash
# 拉取最新代码
git pull

# 重建并重启
make stop
make build-prod
make start-prod
```

## 🎯 性能优化建议

### 1. 使用 PostgreSQL

生产环境建议使用 PostgreSQL 替代 SQLite：

```env
DATABASE_URL=postgresql://user:password@postgres:5432/tarotcards
```

### 2. 启用 Redis 缓存

```yaml
services:
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
```

### 3. 配置 Nginx 反向代理

```nginx
upstream backend {
    server localhost:7100;
}

server {
    listen 80;
    server_name api.tarotcards.com;

    location / {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 4. 启用 Gzip 压缩

在 Nginx 或 FastAPI 中启用 Gzip 压缩减少传输大小。

### 5. CDN 加速

将静态资源托管到 CDN，减少服务器负载。

## 📞 支持和反馈

如有问题或建议，请：

1. 查看文档：`DOCKER.md` 和 `k8s/README.md`
2. 运行验证脚本：`./validate-docker.sh`
3. 查看日志：`make logs`
4. 提交 Issue 或 Pull Request

## 📄 许可证

本项目采用 MIT 许可证。

---

**最后更新**: 2024-12-12
**维护者**: TarotCards Team
**版本**: 1.0.0
