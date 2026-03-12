from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_db
from app.services.card_service import CardService
from app.schemas.response import APIResponse
from app.schemas.schemas import CardListResponse, CardDetail, CardSimple

router = APIRouter()


@router.get("", response_model=APIResponse[CardListResponse])
async def get_all_cards(db: AsyncSession = Depends(get_db)):
    """获取所有塔罗牌列表"""
    cards = await CardService.get_all_cards(db)
    
    items = [CardSimple.model_validate(card) for card in cards]
    
    return APIResponse(
        code=0,
        data=CardListResponse(total=len(items), items=items),
        message="success"
    )


@router.get("/{card_id}", response_model=APIResponse[CardDetail])
async def get_card_by_id(card_id: int, db: AsyncSession = Depends(get_db)):
    """获取单张牌详情"""
    card = await CardService.get_card_by_id(db, card_id)
    if not card:
        raise HTTPException(status_code=404, detail=f"塔罗牌 ID {card_id} 不存在")
    
    return APIResponse(
        code=0,
        data=CardDetail.model_validate(card),
        message="success"
    )


@router.get("/code/{code}", response_model=APIResponse[CardDetail])
async def get_card_by_code(code: str, db: AsyncSession = Depends(get_db)):
    """根据代码获取牌"""
    card = await CardService.get_card_by_code(db, code)
    if not card:
        raise HTTPException(status_code=404, detail=f"塔罗牌代码 {code} 不存在")
    
    return APIResponse(
        code=0,
        data=CardDetail.model_validate(card),
        message="success"
    )
