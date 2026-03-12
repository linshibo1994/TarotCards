from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.db.database import get_db
from app.services.spread_service import SpreadService
from app.schemas.response import APIResponse
from app.schemas.schemas import SpreadDetail

router = APIRouter()


@router.get("", response_model=APIResponse[List[SpreadDetail]])
async def get_all_spreads(db: AsyncSession = Depends(get_db)):
    """获取所有牌阵列表"""
    spreads = await SpreadService.get_all_spreads(db)
    
    items = [SpreadDetail.model_validate(spread) for spread in spreads]
    
    return APIResponse(
        code=0,
        data=items,
        message="success"
    )


@router.get("/{spread_id}", response_model=APIResponse[SpreadDetail])
async def get_spread_by_id(spread_id: int, db: AsyncSession = Depends(get_db)):
    """获取牌阵详情"""
    spread = await SpreadService.get_spread_by_id(db, spread_id)
    if not spread:
        raise HTTPException(status_code=404, detail=f"牌阵 ID {spread_id} 不存在")
    
    return APIResponse(
        code=0,
        data=SpreadDetail.model_validate(spread),
        message="success"
    )


@router.get("/name/{name}", response_model=APIResponse[SpreadDetail])
async def get_spread_by_name(name: str, db: AsyncSession = Depends(get_db)):
    """根据名称获取牌阵"""
    spread = await SpreadService.get_spread_by_name(db, name)
    if not spread:
        raise HTTPException(status_code=404, detail=f"牌阵名称 {name} 不存在")
    
    return APIResponse(
        code=0,
        data=SpreadDetail.model_validate(spread),
        message="success"
    )
