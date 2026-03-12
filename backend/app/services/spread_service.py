from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from app.models.models import Spread


class SpreadService:
    """牌阵服务层"""
    
    @staticmethod
    async def get_all_spreads(db: AsyncSession) -> List[Spread]:
        """获取所有牌阵"""
        result = await db.execute(select(Spread).order_by(Spread.card_count))
        return list(result.scalars().all())
    
    @staticmethod
    async def get_spread_by_id(db: AsyncSession, spread_id: int) -> Optional[Spread]:
        """根据 ID 获取牌阵"""
        result = await db.execute(select(Spread).where(Spread.id == spread_id))
        return result.scalar_one_or_none()
    
    @staticmethod
    async def get_spread_by_name(db: AsyncSession, name: str) -> Optional[Spread]:
        """根据名称获取牌阵"""
        result = await db.execute(select(Spread).where(Spread.name == name))
        return result.scalar_one_or_none()
