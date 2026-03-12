from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.config import settings
from app.api import cards, spreads, readings
from app.db.database import init_db
from app.db.init_data import init_tarot_data


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时初始化
    print("🚀 启动 TarotCards API...")
    await init_db()
    print("✓ 数据库表结构初始化完成")
    
    await init_tarot_data()
    print("✓ 塔罗牌和牌阵数据初始化完成")
    
    yield
    
    # 关闭时清理（如果需要）
    print("👋 关闭 TarotCards API...")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="TarotCards AI 塔罗占卜平台后端 API",
    lifespan=lifespan
)

# CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(cards.router, prefix="/api/v1/cards", tags=["Cards"])
app.include_router(spreads.router, prefix="/api/v1/spreads", tags=["Spreads"])
app.include_router(readings.router, prefix="/api/v1/readings", tags=["Readings"])


@app.get("/", tags=["Root"])
async def root():
    """根路径"""
    return {
        "message": "欢迎使用 TarotCards API",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """健康检查"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=7100, reload=True)
