from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field


class SpreadBase(BaseModel):
    """牌阵基础字段。"""

    name: str = Field(..., max_length=50, description="牌阵编码")
    display_name: str = Field(..., max_length=50, description="展示名称")
    card_count: int = Field(..., ge=1, description="抽牌数量")
    positions: List[Dict[str, Any]] = Field(..., description="位置含义列表")
    description: Optional[str] = Field(None, description="牌阵描述")
    difficulty: str = Field("easy", description="难度")
    best_for: List[str] = Field(default_factory=list, description="适用场景")


class SpreadCreate(SpreadBase):
    """创建牌阵时的字段。"""
    pass


class SpreadInDB(SpreadBase):
    """数据库中的完整字段。"""

    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SpreadResponse(BaseModel):
    """API 响应格式（单个牌阵）。"""

    code: int = 0
    data: SpreadInDB
