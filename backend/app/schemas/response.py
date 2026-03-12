from pydantic import BaseModel
from typing import Generic, TypeVar, Optional

T = TypeVar('T')

class APIResponse(BaseModel, Generic[T]):
    """统一 API 响应格式"""
    code: int = 0
    data: Optional[T] = None
    message: str = "success"
    
    class Config:
        json_schema_extra = {
            "example": {
                "code": 0,
                "data": {},
                "message": "success"
            }
        }
