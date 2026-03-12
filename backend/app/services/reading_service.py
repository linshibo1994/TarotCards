from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Dict, Any, Optional
import uuid
from app.models.models import Reading, TarotCard, Spread
from app.utils.shuffle import draw_cards_with_position
from app.services.ai_service import get_ai_service
from app.services.card_service import CardService
from app.services.spread_service import SpreadService
from app.config import settings


class ReadingService:
    """占卜服务层"""

    def __init__(self):
        self.ai_service = get_ai_service(settings)
    
    async def create_reading(
        self,
        db: AsyncSession,
        spread_id: int,
        question: Optional[str] = None
    ) -> Reading:
        """
        创建新的占卜
        
        流程：
        1. 获取牌阵信息
        2. 获取所有塔罗牌
        3. 使用 Fisher-Yates 算法抽牌
        4. 随机决定正逆位
        5. 调用 AI 生成解读
        6. 保存到数据库
        """
        # 1. 获取牌阵信息
        spread = await SpreadService.get_spread_by_id(db, spread_id)
        if not spread:
            raise ValueError(f"牌阵 ID {spread_id} 不存在")
        
        # 2. 获取所有塔罗牌
        all_cards = await CardService.get_all_cards(db)
        if len(all_cards) < spread.card_count:
            raise ValueError(f"塔罗牌数量不足，需要 {spread.card_count} 张")
        
        # 3. 抽牌（包含正逆位）
        drawn_cards_data = draw_cards_with_position(all_cards, spread.card_count)
        
        # 4. 构建卡牌信息（用于存储和 AI 解读）
        cards_drawn = []
        cards_info_for_ai = []
        
        for i, item in enumerate(drawn_cards_data, 1):
            card: TarotCard = item["card"]
            is_reversed: bool = item["is_reversed"]
            position_info = spread.positions[i-1]
            
            # 用于存储
            card_record = {
                "position": i,
                "position_meaning": position_info["meaning"],
                "card_id": card.id,
                "card_code": card.code,
                "card_name_cn": card.name_cn,
                "card_name_en": card.name_en,
                "is_reversed": is_reversed,
                "image_url": card.image_url
            }
            cards_drawn.append(card_record)
            
            # 用于 AI 解读
            cards_info_for_ai.append({
                "card": {
                    "name_cn": card.name_cn,
                    "name_en": card.name_en,
                    "upright_meaning": card.upright_meaning,
                    "reversed_meaning": card.reversed_meaning
                },
                "is_reversed": is_reversed
            })
        
        # 5. 调用 AI 生成解读
        spread_info = {
            "display_name": spread.display_name,
            "positions": spread.positions
        }
        interpretation = await self.ai_service.generate_interpretation(
            cards_info_for_ai,
            spread_info,
            question or ""
        )
        
        # 6. 保存到数据库
        reading = Reading(
            id=uuid.uuid4(),
            spread_id=spread_id,
            question=question,
            cards_drawn=cards_drawn,
            interpretation=interpretation
        )
        db.add(reading)
        await db.commit()
        await db.refresh(reading)
        
        return reading
    
    @staticmethod
    async def get_reading_by_id(db: AsyncSession, reading_id: uuid.UUID) -> Optional[Reading]:
        """根据 ID 获取占卜记录"""
        result = await db.execute(
            select(Reading).where(Reading.id == reading_id)
        )
        return result.scalar_one_or_none()
