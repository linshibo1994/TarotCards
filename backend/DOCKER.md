# Docker 部署指南

## 快速开始

### 开发环境

```bash
# 构建镜像
docker build -t tarot-backend:dev .

# 运行容器
docker run -d \
  --name tarot-backend \
  -p 7100:7100 \
  -e OPENAI_API_KEY=your_api_key \
  -v $(pwd)/tarotcards.db:/app/tarotcards.db \
  tarot-backend:dev

# 使用 docker-compose（推荐）
docker-compose up -d
```

### 生产环境

```bash
# 构建生产镜像
docker build -f Dockerfile.prod -t tarot-backend:prod .

# 运行生产容器
docker run -d \
  --name tarot-backend-prod \
  -p 7100:7100 \
  -e OPENAI_API_KEY=your_api_key \
  -v $(pwd)/tarotcards.db:/app/tarotcards.db \
  --restart always \
  tarot-backend:prod

# 使用 docker-compose（推荐）
docker-compose -f docker-compose.prod.yml up -d
```

## 环境变量

在项目根目录创建 `.config` 文件：

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_MODEL=gpt-4
DATABASE_URL=sqlite:///./tarotcards.db
```

## 常用命令

### 查看日志
```bash
docker logs -f tarot-backend
```

### 进入容器
```bash
docker exec -it tarot-backend /bin/bash
```

### 重启容器
```bash
docker restart tarot-backend
```

### 停止容器
```bash
docker stop tarot-backend
```

### 删除容器
```bash
docker rm -f tarot-backend
```

### 查看容器状态
```bash
docker ps -a | grep tarot
```

### 健康检查
```bash
curl http://localhost:7100/health
```

## Docker Compose 命令

### 启动服务
```bash
# 开发环境
docker-compose up -d

# 生产环境
docker-compose -f docker-compose.prod.yml up -d
```

### 查看日志
```bash
docker-compose logs -f
```

### 停止服务
```bash
docker-compose down
```

### 重新构建并启动
```bash
docker-compose up -d --build
```

### 查看服务状态
```bash
docker-compose ps
```

## 镜像优化

### 开发镜像 (Dockerfile)
- 基于 python:3.11-slim
- 包含完整开发依赖
- 支持热重载
- 镜像大小约 450MB

### 生产镜像 (Dockerfile.prod)
- 多阶段构建
- 非 root 用户运行
- Gunicorn + Uvicorn Workers
- 资源限制和优化
- 镜像大小约 400MB

## 性能调优

### Gunicorn 配置
- 工作进程数：CPU 核心数 × 2 + 1
- 超时时间：120 秒
- 优雅重启：30 秒
- 最大请求数：1000（防止内存泄漏）

### 健康检查
- 间隔：30 秒
- 超时：10 秒
- 重试次数：3 次
- 启动延迟：5 秒（开发）/ 10 秒（生产）

## 故障排查

### 容器无法启动
1. 检查端口是否被占用：`lsof -i :7100`
2. 查看容器日志：`docker logs tarot-backend`
3. 检查环境变量是否正确

### 健康检查失败
1. 确认应用正常启动：`docker exec tarot-backend curl http://localhost:7100/health`
2. 检查防火墙设置
3. 验证数据库连接

### 性能问题
1. 增加工作进程数（修改 gunicorn.conf.py）
2. 调整资源限制（修改 docker-compose.prod.yml）
3. 启用 Redis 缓存
4. 使用数据库连接池

## 安全建议

1. **不要在镜像中硬编码敏感信息**
2. **使用 .dockerignore 排除不必要的文件**
3. **定期更新基础镜像和依赖**
4. **使用非 root 用户运行应用**（生产环境已配置）
5. **限制容器资源使用**（生产环境已配置）

## 监控和日志

### 查看实时日志
```bash
docker-compose logs -f backend
```

### 查看资源使用
```bash
docker stats tarot-backend
```

### 导出日志
```bash
docker logs tarot-backend > backend.log 2>&1
```

## CI/CD 集成

### GitHub Actions 示例
```yaml
name: Build and Push Docker Image

on:
  push:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Build Docker image
        run: |
          cd backend
          docker build -f Dockerfile.prod -t tarot-backend:latest .

      - name: Push to registry
        run: |
          echo "${{ secrets.DOCKER_PASSWORD }}" | docker login -u "${{ secrets.DOCKER_USERNAME }}" --password-stdin
          docker push tarot-backend:latest
```

## 访问服务

- API 文档：http://localhost:7100/docs
- ReDoc 文档：http://localhost:7100/redoc
- 健康检查：http://localhost:7100/health
- 根路径：http://localhost:7100/
