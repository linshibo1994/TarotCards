# TarotCards Docker 部署指南

## 快速开始

### 1. 配置环境变量

复制环境变量示例文件：
```bash
cp .config.docker.example .config
```

编辑 `.config` 文件，填入你的配置：
```env
# 必填项
AI_API_KEY=sk-your-openai-api-key
POSTGRES_PASSWORD=your-secure-password

# 可选项（根据需要修改）
AI_PROVIDER=openai
AI_MODEL=gpt-4
```

### 2. 启动服务

#### 开发环境

前台运行（可直接看到日志）：
```bash
make dev
# 或
docker-compose up --build
```

后台运行：
```bash
make dev-d
# 或
docker-compose up --build -d
```

#### 生产环境

```bash
make prod
# 或
docker-compose -f docker-compose.prod.yml up --build -d
```

### 3. 访问服务

启动成功后，可以通过以下地址访问：

- **前端应用**: http://localhost:3100
- **后端 API**: http://localhost:7100
- **API 文档**: http://localhost:7100/docs
- **ReDoc 文档**: http://localhost:7100/redoc

## 常用命令

| 命令 | 说明 |
|------|------|
| `make help` | 显示所有可用命令 |
| `make dev` | 开发环境启动（前台） |
| `make dev-d` | 开发环境启动（后台） |
| `make prod` | 生产环境启动 |
| `make stop` | 停止所有服务 |
| `make logs` | 查看所有日志 |
| `make logs-backend` | 查看后端日志 |
| `make logs-frontend` | 查看前端日志 |
| `make restart-backend` | 重启后端服务 |
| `make restart-frontend` | 重启前端服务 |
| `make shell-backend` | 进入后端容器 |
| `make shell-frontend` | 进入前端容器 |
| `make migrate` | 执行数据库迁移 |
| `make clean` | 清理所有数据（危险） |

## 服务架构

### 服务端口

| 服务 | 端口 | 说明 |
|------|------|------|
| 前端 (frontend) | 3100 | Vue 应用 |
| 后端 (backend) | 7100 | FastAPI 应用 |
| PostgreSQL | 5432 | 数据库（仅内部访问） |
| Redis | 6379 | 缓存（仅内部访问） |

### 网络架构

所有服务通过 `tarot-network` 桥接网络连接，内部服务可以通过服务名互相访问：
- 后端访问数据库: `postgres:5432`
- 后端访问缓存: `redis:6379`
- 前端访问后端: `http://backend:7100`

## AI 供应商配置

### OpenAI

```env
AI_PROVIDER=openai
AI_MODEL=gpt-4
AI_API_KEY=sk-xxx
```

可用模型：
- `gpt-4` - 最强大的模型
- `gpt-4-turbo-preview` - 更快的 GPT-4
- `gpt-3.5-turbo` - 性价比高

### Anthropic Claude

```env
AI_PROVIDER=anthropic
AI_MODEL=claude-3-sonnet-20240229
AI_API_KEY=sk-ant-xxx
```

可用模型：
- `claude-3-opus-20240229` - 最强大
- `claude-3-sonnet-20240229` - 平衡性能
- `claude-3-haiku-20240307` - 最快速

### 第三方供应商

#### DeepSeek

```env
AI_PROVIDER=custom
AI_MODEL=deepseek-chat
AI_API_KEY=sk-xxx
AI_BASE_URL=https://api.deepseek.com/v1
```

#### 通义千问 (Qwen)

```env
AI_PROVIDER=custom
AI_MODEL=qwen-turbo
AI_API_KEY=sk-xxx
AI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
```

## 数据持久化

### 数据卷

项目使用 Docker 数据卷持久化数据：

- `postgres_data` - PostgreSQL 数据库文件
- `redis_data` - Redis 持久化文件

### 备份数据

备份 PostgreSQL 数据库：
```bash
docker-compose exec postgres pg_dump -U tarot tarot > backup.sql
```

恢复数据库：
```bash
docker-compose exec -T postgres psql -U tarot tarot < backup.sql
```

### 清理数据

**警告：这将删除所有数据！**

```bash
make clean
# 或
docker-compose down -v
```

## 开发调试

### 查看日志

实时查看所有服务日志：
```bash
make logs
```

只看后端日志：
```bash
make logs-backend
```

只看前端日志：
```bash
make logs-frontend
```

### 进入容器

进入后端容器调试：
```bash
make shell-backend
```

进入前端容器：
```bash
make shell-frontend
```

### 数据库操作

执行数据库迁移：
```bash
make migrate
```

重置数据库（清空所有数据）：
```bash
make db-reset
```

直接访问数据库：
```bash
docker-compose exec postgres psql -U tarot tarot
```

## 生产环境部署

### 1. 准备环境变量

创建生产环境配置文件 `.config`：

```env
# 数据库配置（使用强密码）
POSTGRES_USER=tarot
POSTGRES_PASSWORD=your-very-strong-password-here
POSTGRES_DB=tarot

# AI 配置
AI_PROVIDER=openai
AI_MODEL=gpt-4
AI_API_KEY=sk-your-production-api-key
AI_MAX_TOKENS=2000
AI_TEMPERATURE=0.7

# 前端配置（修改为实际域名）
VITE_API_BASE_URL=https://api.yourdomain.com/api/v1

# 生产环境必须关闭调试
DEBUG=false
```

### 2. 创建 Dockerfile.prod

后端生产环境 Dockerfile（`backend/Dockerfile.prod`）：

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 暴露端口
EXPOSE 7100

# 使用 uvicorn 运行（生产环境配置）
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7100", "--workers", "4"]
```

### 3. 启动生产环境

```bash
make prod
```

### 4. 配置反向代理（Nginx）

示例 Nginx 配置：

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    # 前端
    location / {
        proxy_pass http://localhost:3100;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    # 后端 API
    location /api/ {
        proxy_pass http://localhost:7100;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 故障排查

### 服务无法启动

1. 检查端口是否被占用：
```bash
lsof -i :3100
lsof -i :7100
```

2. 查看服务日志：
```bash
make logs
```

3. 检查环境变量配置是否正确：
```bash
docker-compose config
```

### 数据库连接失败

1. 确认数据库容器正在运行：
```bash
docker-compose ps
```

2. 检查数据库健康状态：
```bash
docker-compose exec postgres pg_isready -U tarot
```

3. 查看数据库日志：
```bash
docker-compose logs postgres
```

### AI 服务调用失败

1. 检查 API Key 是否正确配置
2. 确认 AI_PROVIDER 和 AI_MODEL 匹配
3. 查看后端日志中的错误信息：
```bash
make logs-backend
```

### 前端无法连接后端

1. 确认 VITE_API_BASE_URL 配置正确
2. 检查后端服务是否正常运行
3. 查看浏览器控制台网络请求

## 性能优化

### 生产环境建议

1. **使用多个 Worker**：后端使用 4 个 uvicorn worker
2. **启用 Redis 持久化**：`redis-server --appendonly yes`
3. **配置资源限制**：在 docker-compose.yml 中添加资源限制
4. **使用 CDN**：静态资源使用 CDN 加速
5. **配置缓存**：合理配置 Redis 缓存策略

### 监控建议

1. 使用 Docker Stats 监控资源使用：
```bash
docker stats
```

2. 定期备份数据库
3. 配置日志轮转避免日志文件过大
4. 监控 API 响应时间和错误率

## 安全建议

1. **修改默认密码**：使用强密码替换示例密码
2. **限制网络访问**：数据库和 Redis 仅内部访问
3. **使用 HTTPS**：生产环境必须配置 SSL 证书
4. **定期更新镜像**：及时更新 Docker 镜像修复安全漏洞
5. **环境变量保护**：不要将 .config 文件提交到版本控制

## 常见问题

### Q: 如何更新服务？

A: 拉取最新代码后重新构建：
```bash
git pull
make dev-d
```

### Q: 如何重置所有服务？

A: 停止并清理所有数据：
```bash
make clean
make dev-d
```

### Q: 如何修改端口？

A: 编辑 docker-compose.yml 中的 ports 配置，例如：
```yaml
ports:
  - "8080:3100"  # 将前端映射到 8080
```

### Q: 如何使用本地开发的前端/后端？

A: 可以单独启动某个服务，例如只启动数据库和 Redis：
```bash
docker-compose up postgres redis -d
```

然后在本地运行前端和后端进行开发。

## 更多信息

- [Docker 官方文档](https://docs.docker.com/)
- [Docker Compose 文档](https://docs.docker.com/compose/)
- [FastAPI 文档](https://fastapi.tiangolo.com/)
- [Vue 3 文档](https://vuejs.org/)

## 支持

如有问题，请查看项目主 README 或提交 Issue。
