"""
Base schemas for common response patterns
"""
from pydantic import BaseModel, Field
from typing import Generic, TypeVar, Optional, List
from datetime import datetime

DataT = TypeVar("DataT")

class ResponseBase(BaseModel):
    """Base response schema"""
    success: bool = True
    message: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class ResponseWithData(ResponseBase, Generic[DataT]):
    """Response with data"""
    data: DataT

class PaginatedResponse(ResponseBase, Generic[DataT]):
    """Paginated response"""
    data: List[DataT]
    page: int
    page_size: int
    total: int
    total_pages: int

class ErrorResponse(BaseModel):
    """Error response"""
    success: bool = False
    error: str
    detail: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class HealthResponse(BaseModel):
    """Health check response"""
    status: str = "healthy"
    version: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    services: dict = {
        "database": "connected",
        "llm": "ready",
        "vector_store": "available"
    }
