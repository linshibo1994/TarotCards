"""
后端核心 API 集成测试（使用内存 SQLite，避免依赖真实数据库与外部 AI）
"""
import asyncio
import unittest

import os
import sys
from pathlib import Path

# 确保后端包可被测试加载
BACKEND_ROOT = Path(__file__).resolve().parent.parent
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.pool import StaticPool

from app.config import settings
from app.db import init_data
from app.db.database import Base, get_db
from app.main import app


class APITestCase(unittest.IsolatedAsyncioTestCase):
    """验证 Cards / Spreads / Readings 核心链路"""

    @classmethod
    def setUpClass(cls):
        # 测试环境强制使用离线 AI，避免网络调用
        settings.AI_PROVIDER = "offline"
        settings.AI_API_KEY = ""

        # 内存数据库，确保测试可重复且不会污染本地文件
        cls.engine = create_async_engine(
            "sqlite+aiosqlite:///:memory:",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        cls.SessionLocal = async_sessionmaker(cls.engine, expire_on_commit=False)

        # 将应用的数据库会话切换到测试专用内存数据库
        from app import db as _db_package  # noqa: WPS433
        from app.db import database as db_module  # noqa: WPS433

        db_module.engine = cls.engine
        db_module.AsyncSessionLocal = cls.SessionLocal
        _db_package.database = db_module

        # 初始化表结构与基础数据
        asyncio.run(cls._prepare_database())

        # 覆盖依赖，使 FastAPI 使用测试 Session
        async def override_get_db():
            async with cls.SessionLocal() as session:
                yield session

        app.dependency_overrides[get_db] = override_get_db

    @classmethod
    async def _prepare_database(cls):
        async with cls.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        await init_data.init_tarot_data(session_factory=cls.SessionLocal)

    @classmethod
    def tearDownClass(cls):
        app.dependency_overrides.clear()
        asyncio.run(cls.engine.dispose())

    async def _get_client(self) -> AsyncClient:
        transport = ASGITransport(app=app)
        return AsyncClient(transport=transport, base_url="http://testserver")

    async def test_cards_endpoint(self):
        async with await self._get_client() as client:
            resp = await client.get("/api/v1/cards")
            self.assertEqual(resp.status_code, 200)
            payload = resp.json()

            self.assertEqual(payload["code"], 0)
            self.assertEqual(payload["data"]["total"], 78)
            self.assertGreater(len(payload["data"]["items"]), 0)

    async def test_spreads_endpoint(self):
        async with await self._get_client() as client:
            resp = await client.get("/api/v1/spreads")
            self.assertEqual(resp.status_code, 200)
            spreads = resp.json()["data"]

            self.assertGreaterEqual(len(spreads), 3)
            self.assertIn("card_count", spreads[0])
            self.assertIn("positions", spreads[0])

    async def test_create_reading_flow(self):
        async with await self._get_client() as client:
            spreads_resp = await client.get("/api/v1/spreads")
            spreads = spreads_resp.json()["data"]
            spread_id = spreads[0]["id"]
            card_count = spreads[0]["card_count"]

            reading_resp = await client.post(
                "/api/v1/readings",
                json={"spread_id": spread_id, "question": "测试占卜"},
            )

            self.assertEqual(reading_resp.status_code, 200)
            reading_payload = reading_resp.json()
            self.assertEqual(reading_payload["code"], 0)

            reading = reading_payload["data"]
            self.assertEqual(reading["spread"]["id"], spread_id)
            self.assertEqual(len(reading["cards"]), card_count)
            self.assertIsNotNone(reading.get("interpretation"))


if __name__ == "__main__":
    unittest.main()
