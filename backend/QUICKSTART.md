# 🚀 TarotCards 后端快速启动指南

## 第一步：安装依赖

```bash
cd /Users/linshibo/GithubProject/TarotCards/backend
pip3 install -r requirements.txt
```

## 第二步：配置环境变量

```bash
# 复制配置模板
cp .config.example .config

# 编辑 .config 文件，填入你的 OpenAI API Key
vim .config
```

`.config` 配置示例：
```env
# 使用 SQLite（开发环境）
DATABASE_URL=sqlite+aiosqlite:///./tarotcards.db

# 或使用 PostgreSQL（生产环境）
# DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/tarotcards

# OpenAI API Key（必填）
OPENAI_API_KEY=sk-your-real-api-key-here

# 模型选择
OPENAI_MODEL=gpt-4

# 调试模式
DEBUG=True
```

## 第三步：启动服务

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

启动成功后会看到：
```
🚀 启动 TarotCards API...
✓ 数据库表结构初始化完成
✓ 已初始化 78 张塔罗牌
✓ 已初始化 2 个牌阵
✓ 塔罗牌和牌阵数据初始化完成
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## 第四步：访问 API 文档

打开浏览器访问：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **根路径**: http://localhost:8000/

## 第五步：测试 API

### 1. 获取所有塔罗牌

```bash
curl http://localhost:8000/api/v1/cards
```

### 2. 获取单张牌详情

```bash
curl http://localhost:8000/api/v1/cards/1
```

### 3. 获取所有牌阵

```bash
curl http://localhost:8000/api/v1/spreads
```

### 4. 创建占卜

```bash
curl -X POST http://localhost:8000/api/v1/readings \
  -H "Content-Type: application/json" \
  -d '{
    "spread_id": 1,
    "question": "我的事业前景如何？"
  }'
```

### 5. 获取占卜结果

```bash
# 使用上一步返回的 reading_id
curl http://localhost:8000/api/v1/readings/{reading_id}
```

## 常见问题

### Q1: 数据库连接失败？

**A**: 检查 `.config` 中的 `DATABASE_URL` 是否正确。
- SQLite: 确保目录有写权限
- PostgreSQL: 确保数据库已创建且服务正在运行

### Q2: OpenAI API 调用失败？

**A**: 
1. 检查 `OPENAI_API_KEY` 是否正确
2. 检查网络连接
3. 如果 API key 无效,占卜仍会成功,但会返回降级解读（不含 AI 生成内容）

### Q3: 端口 8000 被占用？

**A**: 修改启动命令中的端口号：
```bash
uvicorn app.main:app --reload --port 8888
```

### Q4: 如何重置数据库？

**A**: 
```bash
# SQLite
rm tarotcards.db

# PostgreSQL
psql -U your_user -d tarotcards -c "DROP SCHEMA public CASCADE; CREATE SCHEMA public;"

# 重启服务会自动重新初始化
```

## 生产环境部署

### 使用 Gunicorn + Uvicorn Workers

```bash
pip install gunicorn
gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

### 使用 Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 下一步

- 查看 `PROJECT_SUMMARY.md` 了解项目详情
- 查看 `README.md` 了解架构设计
- 访问 `/docs` 查看完整 API 文档
- 修改 `app/db/init_data.py` 自定义塔罗牌数据

---

**祝你使用愉快！ 🎴✨**
