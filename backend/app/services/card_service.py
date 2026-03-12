from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from app.models.models import TarotCard


class CardService:
    """塔罗牌服务层"""
    
    @staticmethod
    async def get_all_cards(db: AsyncSession) -> List[TarotCard]:
        """获取所有塔罗牌"""
        result = await db.execute(select(TarotCard).order_by(TarotCard.arcana_type, TarotCard.number))
        return list(result.scalars().all())
    
    @staticmethod
    async def get_card_by_id(db: AsyncSession, card_id: int) -> Optional[TarotCard]:
        """根据 ID 获取牌"""
        result = await db.execute(select(TarotCard).where(TarotCard.id == card_id))
        return result.scalar_one_or_none()
    
    @staticmethod
    async def get_card_by_code(db: AsyncSession, code: str) -> Optional[TarotCard]:
        """根据代码获取牌"""
        result = await db.execute(select(TarotCard).where(TarotCard.code == code))
        return result.scalar_one_or_none()
