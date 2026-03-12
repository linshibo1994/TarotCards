from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid as uuid_lib


# ==================== Card Schemas ====================
class CardBase(BaseModel):
    """塔罗牌基础模型"""
    code: str
    name_cn: str
    name_en: str
    arcana_type: str
    suit: Optional[str] = None
    number: int
    upright_meaning: Dict[str, Any]
    reversed_meaning: Dict[str, Any]
    element: Optional[str] = None
    zodiac: Optional[str] = None
    symbolism: Optional[str] = None
    image_url: Optional[str] = None


class CardSimple(BaseModel):
    """简化的塔罗牌模型（用于列表）"""
    id: int
    code: str
    name_cn: str
    name_en: str
    arcana_type: str
    number: int
    image_url: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)


class CardDetail(CardBase):
    """塔罗牌详情模型"""
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class CardListResponse(BaseModel):
    """塔罗牌列表响应"""
    total: int
    items: List[CardSimple]


# ==================== Spread Schemas ====================
class SpreadBase(BaseModel):
    """牌阵基础模型"""
    name: str
    display_name: str
    card_count: int
    positions: List[Dict[str, Any]]
    description: Optional[str] = None
    difficulty: str = "easy"
    best_for: Optional[List[str]] = None


class SpreadDetail(SpreadBase):
    """牌阵详情模型"""
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# ==================== Reading Schemas ====================
class CreateReadingRequest(BaseModel):
    """创建占卜请求"""
    spread_id: int
    question: Optional[str] = None


class DrawnCardInfo(BaseModel):
    """抽取的牌信息"""
    position: int
    position_meaning: str
    card: CardSimple
    is_reversed: bool


class InterpretationDetail(BaseModel):
    """AI 解读详情"""
    summary: str
    card_readings: List[Dict[str, Any]]
    advice: str
    is_fallback: Optional[bool] = None


class ReadingDetailResponse(BaseModel):
    """占卜详情响应"""
    id: uuid_lib.UUID
    spread: SpreadDetail
    question: Optional[str]
    cards: List[DrawnCardInfo]
    interpretation: Optional[InterpretationDetail]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==================== Follow-up (追问) Schemas ====================
class ConversationMessage(BaseModel):
    """对话消息"""
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime


class FollowUpRequest(BaseModel):
    """追问请求"""
    question: str = Field(..., min_length=1, max_length=500, description="追问内容")


class FollowUpResponse(BaseModel):
    """追问响应"""
    reading_id: uuid_lib.UUID
    question: str
    answer: str
    conversation_history: List[ConversationMessage]
