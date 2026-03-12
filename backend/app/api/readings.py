from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from datetime import datetime
from app.db.database import get_db
from app.services.reading_service import ReadingService
from app.services.card_service import CardService
from app.services.ai_service import get_followup_service
from app.config import settings
from app.schemas.response import APIResponse
from app.schemas.schemas import (
    CreateReadingRequest,
    ReadingDetailResponse,
    DrawnCardInfo,
    CardSimple,
    SpreadDetail,
    InterpretationDetail,
    FollowUpRequest,
    FollowUpResponse,
    ConversationMessage,
)

router = APIRouter()

# 内存缓存对话历史（生产环境应使用 Redis）
_conversation_cache: dict = {}


@router.post("", response_model=APIResponse[ReadingDetailResponse])
async def create_reading(
    request: CreateReadingRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    创建新的占卜
    
    流程：
    1. 验证牌阵 ID
    2. 抽取指定数量的牌（Fisher-Yates 算法）
    3. 随机决定正逆位
    4. 调用 AI 服务生成解读
    5. 保存到数据库
    6. 返回完整结果
    """
    try:
        service = ReadingService()
        reading = await service.create_reading(
            db=db,
            spread_id=request.spread_id,
            question=request.question
        )
        
        # 构建响应数据
        # 获取牌阵详情
        spread_detail = SpreadDetail.model_validate(reading.spread)
        
        # 构建抽取的牌信息
        cards = []
        for card_data in reading.cards_drawn:
            # 获取完整的卡牌信息
            card = await CardService.get_card_by_id(db, card_data["card_id"])
            if card:
                cards.append(DrawnCardInfo(
                    position=card_data["position"],
                    position_meaning=card_data["position_meaning"],
                    card=CardSimple.model_validate(card),
                    is_reversed=card_data["is_reversed"]
                ))
        
        # 构建解读信息
        interpretation = None
        if reading.interpretation:
            interpretation = InterpretationDetail(**reading.interpretation)
        
        response_data = ReadingDetailResponse(
            id=reading.id,
            spread=spread_detail,
            question=reading.question,
            cards=cards,
            interpretation=interpretation,
            created_at=reading.created_at
        )
        
        return APIResponse(
            code=0,
            data=response_data,
            message="占卜创建成功"
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"创建占卜失败: {str(e)}")


@router.get("/{reading_id}", response_model=APIResponse[ReadingDetailResponse])
async def get_reading(reading_id: str, db: AsyncSession = Depends(get_db)):
    """获取占卜结果"""
    try:
        reading_uuid = uuid.UUID(reading_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="无效的占卜 ID 格式")
    
    reading = await ReadingService.get_reading_by_id(db, reading_uuid)
    if not reading:
        raise HTTPException(status_code=404, detail=f"占卜记录 {reading_id} 不存在")
    
    # 构建响应数据（与 create_reading 类似）
    spread_detail = SpreadDetail.model_validate(reading.spread)
    
    cards = []
    for card_data in reading.cards_drawn:
        card = await CardService.get_card_by_id(db, card_data["card_id"])
        if card:
            cards.append(DrawnCardInfo(
                position=card_data["position"],
                position_meaning=card_data["position_meaning"],
                card=CardSimple.model_validate(card),
                is_reversed=card_data["is_reversed"]
            ))
    
    interpretation = None
    if reading.interpretation:
        interpretation = InterpretationDetail(**reading.interpretation)
    
    response_data = ReadingDetailResponse(
        id=reading.id,
        spread=spread_detail,
        question=reading.question,
        cards=cards,
        interpretation=interpretation,
        created_at=reading.created_at
    )
    
    return APIResponse(
        code=0,
        data=response_data,
        message="success"
    )


@router.post("/{reading_id}/followup", response_model=APIResponse[FollowUpResponse])
async def followup_reading(
    reading_id: str,
    request: FollowUpRequest,
    db: AsyncSession = Depends(get_db),
):
    """发送追问并获取 AI 回复（多轮对话）"""
    # 1) 验证 reading_id
    try:
        reading_uuid = uuid.UUID(reading_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="无效的占卜 ID 格式")

    # 2) 验证 reading 存在，并作为上下文来源
    reading = await ReadingService.get_reading_by_id(db, reading_uuid)
    if not reading:
        raise HTTPException(status_code=404, detail=f"占卜记录 {reading_id} 不存在")

    # 3) 构建追问上下文
    cards_context = []
    for card_data in (reading.cards_drawn or []):
        cards_context.append(
            {
                "name": card_data.get("card_name_cn") or card_data.get("card_name_en") or "",
                "is_reversed": bool(card_data.get("is_reversed")),
                "position_meaning": card_data.get("position_meaning") or "",
            }
        )

    reading_context = {
        "spread_name": reading.spread.display_name if reading.spread else "",
        "question": reading.question or "",
        "cards": cards_context,
        "interpretation": reading.interpretation or {},
    }

    # 4) 从缓存获取历史对话，并调用 FollowUpService 生成回复
    cache_key = str(reading_id)
    history_models = _conversation_cache.get(cache_key, [])
    history_for_ai = [{"role": m.role, "content": m.content} for m in history_models]

    followup_service = get_followup_service(settings)
    user_ts = datetime.utcnow()
    answer_text = await followup_service.generate_followup_response(
        reading_context=reading_context,
        conversation_history=history_for_ai,
        new_question=request.question,
    )
    assistant_ts = datetime.utcnow()

    # 5) 写入缓存（key 为 reading_id 字符串）
    user_msg = ConversationMessage(role="user", content=request.question, timestamp=user_ts)
    assistant_msg = ConversationMessage(role="assistant", content=answer_text, timestamp=assistant_ts)
    updated_history = history_models + [user_msg, assistant_msg]
    _conversation_cache[cache_key] = updated_history

    # 6) 返回追问响应
    response_data = FollowUpResponse(
        reading_id=reading_uuid,
        question=request.question,
        answer=answer_text,
        conversation_history=updated_history,
    )
    return APIResponse(code=0, data=response_data, message="success")


@router.get("/{reading_id}/conversation", response_model=APIResponse[list[ConversationMessage]])
async def get_conversation_history(
    reading_id: str,
    db: AsyncSession = Depends(get_db),
):
    """获取对话历史"""
    try:
        reading_uuid = uuid.UUID(reading_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="无效的占卜 ID 格式")

    reading = await ReadingService.get_reading_by_id(db, reading_uuid)
    if not reading:
        raise HTTPException(status_code=404, detail=f"占卜记录 {reading_id} 不存在")

    cache_key = str(reading_id)
    history_models = _conversation_cache.get(cache_key, [])
    return APIResponse(code=0, data=history_models, message="success")
