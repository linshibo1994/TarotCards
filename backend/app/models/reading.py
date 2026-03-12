from __future__ import annotations

from datetime import datetime
import uuid
from typing import Any, Dict, List, Optional, TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, JSON, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base

if TYPE_CHECKING:
    from .spread import Spread


class Reading(Base):
    """占卜记录模型。"""

    __tablename__ = "readings"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    user_id: Mapped[Optional[int]] = mapped_column(
        Integer,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )
    spread_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("spreads.id"),
        nullable=False,
    )
    question: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    cards_drawn: Mapped[List[Dict[str, Any]]] = mapped_column(JSON, nullable=False)
    interpretation: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, nullable=True)
    is_favorite: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # 关系
    spread: Mapped["Spread"] = relationship("Spread", backref="readings")
