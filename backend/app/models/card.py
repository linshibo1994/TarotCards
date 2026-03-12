from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, Optional

from sqlalchemy import DateTime, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class TarotCard(Base):
    """塔罗牌模型。"""

    __tablename__ = "tarot_cards"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    name_cn: Mapped[str] = mapped_column(String(50), nullable=False)
    name_en: Mapped[str] = mapped_column(String(50), nullable=False)
    arcana_type: Mapped[str] = mapped_column(String(10), nullable=False)  # major/minor
    suit: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)  # wands/cups/swords/pentacles
    number: Mapped[int] = mapped_column(Integer, nullable=False)
    upright_meaning: Mapped[Dict[str, Any]] = mapped_column(JSON, nullable=False)
    reversed_meaning: Mapped[Dict[str, Any]] = mapped_column(JSON, nullable=False)
    element: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    zodiac: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    symbolism: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    image_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )
