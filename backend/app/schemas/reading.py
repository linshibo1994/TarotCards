from __future__ import annotations

from datetime import datetime
import uuid
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field


class ReadingCreate(BaseModel):
    """创建占卜时的请求字段。"""

    spread_id: int = Field(..., description="牌阵ID")
    question: Optional[str] = Field(None, description="用户问题（可选）")


class ReadingInDB(BaseModel):
    """数据库中的占卜记录字段。"""

    id: uuid.UUID
    user_id: Optional[int] = None
    spread_id: int
    question: Optional[str] = None
    cards_drawn: List[Dict[str, Any]]
    interpretation: Optional[Dict[str, Any]] = None
    is_favorite: bool = False
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ReadingResponse(BaseModel):
    """API 响应格式（单次占卜）。"""

    code: int = 0
    data: ReadingInDB
