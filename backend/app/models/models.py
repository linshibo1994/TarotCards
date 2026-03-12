from sqlalchemy import Column, Integer, String, Text, JSON, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy.types import TypeDecorator, CHAR
from app.db.database import Base
import uuid as uuid_lib


class GUID(TypeDecorator):
    """
    Platform-independent GUID type.
    Uses PostgreSQL's UUID type, otherwise uses CHAR(36), storing as stringified hex values.
    """
    impl = CHAR
    cache_ok = True

    def load_dialect_impl(self, dialect):
        if dialect.name == 'postgresql':
            from sqlalchemy.dialects.postgresql import UUID
            return dialect.type_descriptor(UUID())
        else:
            return dialect.type_descriptor(CHAR(36))

    def process_bind_param(self, value, dialect):
        if value is None:
            return value
        elif dialect.name == 'postgresql':
            return str(value)
        else:
            if isinstance(value, uuid_lib.UUID):
                return str(value)
            else:
                return str(uuid_lib.UUID(value))

    def process_result_value(self, value, dialect):
        if value is None:
            return value
        else:
            if not isinstance(value, uuid_lib.UUID):
                value = uuid_lib.UUID(value)
            return value


class TarotCard(Base):
    """塔罗牌模型"""
    __tablename__ = "tarot_cards"
    
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(20), unique=True, nullable=False, index=True)
    name_cn = Column(String(50), nullable=False)
    name_en = Column(String(50), nullable=False)
    arcana_type = Column(String(10), nullable=False)
    suit = Column(String(20), nullable=True)
    number = Column(Integer, nullable=False)
    upright_meaning = Column(JSON, nullable=False)
    reversed_meaning = Column(JSON, nullable=False)
    element = Column(String(10), nullable=True)
    zodiac = Column(String(50), nullable=True)
    symbolism = Column(Text, nullable=True)
    image_url = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class Spread(Base):
    """牌阵模型"""
    __tablename__ = "spreads"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False, index=True)
    display_name = Column(String(50), nullable=False)
    card_count = Column(Integer, nullable=False)
    positions = Column(JSON, nullable=False)
    description = Column(Text, nullable=True)
    difficulty = Column(String(20), default="easy")
    best_for = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    readings = relationship("Reading", back_populates="spread", lazy="selectin")


class Reading(Base):
    """占卜记录模型"""
    __tablename__ = "readings"

    id = Column(GUID(), primary_key=True, default=uuid_lib.uuid4)
    user_id = Column(Integer, nullable=True)
    spread_id = Column(Integer, ForeignKey("spreads.id"), nullable=False)
    question = Column(Text, nullable=True)
    cards_drawn = Column(JSON, nullable=False)
    interpretation = Column(JSON, nullable=True)
    is_favorite = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    spread = relationship("Spread", back_populates="readings", lazy="selectin")
