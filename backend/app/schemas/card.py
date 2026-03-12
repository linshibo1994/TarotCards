from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, Optional

from pydantic import BaseModel, ConfigDict, Field


class CardBase(BaseModel):
    """塔罗牌基础字段。"""

    code: str = Field(..., max_length=20, description="牌面编码")
    name_cn: str = Field(..., max_length=50, description="中文名")
    name_en: str = Field(..., max_length=50, description="英文名")
    arcana_type: str = Field(..., description="阿尔卡那类型：major/minor")
    suit: Optional[str] = Field(None, description="花色（小阿尔卡那）")
    number: int = Field(..., description="序号")
    upright_meaning: Dict[str, Any] = Field(..., description="正位含义")
    reversed_meaning: Dict[str, Any] = Field(..., description="逆位含义")
    element: Optional[str] = Field(None, description="元素")
    zodiac: Optional[str] = Field(None, description="星座/占星")
    symbolism: Optional[str] = Field(None, description="象征意义")
    image_url: Optional[str] = Field(None, description="图片URL")


class CardCreate(CardBase):
    """创建塔罗牌时的字段。"""
    pass


class CardUpdate(BaseModel):
    """更新塔罗牌时的字段（全部可选）。"""

    code: Optional[str] = None
    name_cn: Optional[str] = None
    name_en: Optional[str] = None
    arcana_type: Optional[str] = None
    suit: Optional[str] = None
    number: Optional[int] = None
    upright_meaning: Optional[Dict[str, Any]] = None
    reversed_meaning: Optional[Dict[str, Any]] = None
    element: Optional[str] = None
    zodiac: Optional[str] = None
    symbolism: Optional[str] = None
    image_url: Optional[str] = None


class CardInDB(CardBase):
    """数据库中的完整字段。"""

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CardResponse(BaseModel):
    """API 响应格式（单张牌）。"""

    code: int = 0
    data: CardInDB
