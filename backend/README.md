# TarotCards Backend（FastAPI）

这是 TarotCards AI 塔罗占卜平台的后端服务，提供塔罗牌信息、牌阵信息与占卜生成能力。

## 1. 技术栈
- FastAPI + Uvicorn
- SQLAlchemy 2.0 Async ORM
- PostgreSQL（推荐）
- OpenAI GPT-4 生成解读

## 2. 安装与运行

### 2.1 Python 环境
推荐 Python 3.11+

### 2.2 安装依赖
```bash
pip install -r requirements.txt
```

### 2.3 配置环境变量
复制 `.config.example` 为 `.config` 并填入真实配置：
```bash
cp .config.example .config
```

### 2.4 启动服务
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

启动后会自动：
1. 创建数据库表
2. 如果塔罗牌/牌阵为空，则自动初始化 78 张牌与 2 个基础牌阵

## 3. API 一览（MVP）
- GET `/api/v1/cards`：获取所有塔罗牌
- GET `/api/v1/cards/{card_id}`：获取单张牌详情
- GET `/api/v1/cards/code/{code}`：按 code 获取单张牌
- GET `/api/v1/spreads`：获取牌阵列表
- GET `/api/v1/spreads/{spread_id}`：获取牌阵详情
- POST `/api/v1/readings`：创建新的占卜（抽牌 + AI 解读 + 保存）
- GET `/api/v1/readings/{reading_id}`：查询占卜记录

## 4. API 文档
启动服务后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
