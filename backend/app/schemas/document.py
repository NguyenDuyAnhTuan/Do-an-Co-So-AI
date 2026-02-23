"""
Document schemas for file upload and management
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class DocumentUploadResponse(BaseModel):
    """Response after uploading document"""
    id: int
    filename: str
    file_size: int
    file_type: str
    chunks_created: int
    status: str = "processed"
    message: str
    created_at: datetime
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "filename": "kinh-te-vi-mo.pdf",
                "file_size": 2048576,
                "file_type": "pdf",
                "chunks_created": 45,
                "status": "processed",
                "message": "File processed successfully",
                "created_at": "2026-01-08T10:30:00"
            }
        }


class DocumentResponse(BaseModel):
    """Single document details"""
    id: int
    user_id: int
    filename: str
    file_path: str
    file_size: int
    file_type: str
    chunks_count: int = 0
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class DocumentListResponse(BaseModel):
    """List of user's documents"""
    total: int
    items: list[DocumentResponse]


class DocumentSearchRequest(BaseModel):
    """Request to search in documents"""
    query: str = Field(..., min_length=1, max_length=500)
    top_k: int = Field(default=5, ge=1, le=20, description="Number of results")
    
    class Config:
        json_schema_extra = {
            "example": {
                "query": "cung cầu thị trường",
                "top_k": 5
            }
        }


class DocumentSearchResult(BaseModel):
    """Single search result"""
    content: str
    filename: str
    score: float
    metadata: dict
    
    
class DocumentSearchResponse(BaseModel):
    """Search results"""
    query: str
    results: list[DocumentSearchResult]
    total_results: int
