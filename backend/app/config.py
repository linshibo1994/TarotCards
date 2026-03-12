from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, AliasChoices, field_validator
from typing import Any


class Settings(BaseSettings):
    """应用配置管理（从 .config 读取）"""

    # 应用配置
    APP_NAME: str = "TarotCards API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # 数据库配置（默认使用项目内置的 SQLite，便于本地启动）
    DATABASE_URL: str = Field(
        default="sqlite+aiosqlite:///./tarotcards.db",
        description="数据库连接串，默认使用内置 SQLite，生产环境请切换为 PostgreSQL",
    )

    # AI 配置（多供应商）
    AI_PROVIDER: str = Field(default="openai", description="AI 供应商类型(openai/anthropic/custom)")
    AI_MODEL: str = Field(
        default="gpt-4",
        validation_alias=AliasChoices("AI_MODEL", "OPENAI_MODEL")
    )
    AI_API_KEY: str = Field(
        default="",
        validation_alias=AliasChoices("AI_API_KEY", "OPENAI_API_KEY")
    )
    AI_BASE_URL: str = ""
    AI_MAX_TOKENS: int = 2000
    AI_TEMPERATURE: float = 0.7

    # CORS 配置 - 使用 str 类型并在 validator 中转换为列表
    CORS_ORIGINS: Any = Field(default=["*"])

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        """支持逗号分隔的字符串格式、JSON 数组格式或单个值"""
        if v is None or v == "":
            return ["*"]
        if isinstance(v, list):
            return v
        if isinstance(v, str):
            v = v.strip()
            # 空字符串返回默认值
            if not v:
                return ["*"]
            # 如果是 JSON 数组格式
            if v.startswith("["):
                import json
                try:
                    return json.loads(v)
                except json.JSONDecodeError:
                    return ["*"]
            # 如果是逗号分隔的字符串
            if "," in v:
                return [origin.strip() for origin in v.split(",") if origin.strip()]
            # 单个值（如 "*" 或单个域名）
            return [v]
        return ["*"]

    model_config = SettingsConfigDict(
        env_file=".config",
        env_file_encoding="utf-8",
        extra="ignore",  # 兼容旧的 OPENAI_* 环境变量，避免启动报错
    )


settings = Settings()
