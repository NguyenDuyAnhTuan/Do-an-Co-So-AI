"""
Chat schemas for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ChatMessageRequest(BaseModel):
    """Request schema for sending chat message"""
    message: str = Field(..., min_length=1, max_length=5000, description="User's message")
    use_rag: bool = Field(default=False, description="Whether to use RAG for context")
    session_id: Optional[str] = Field(None, description="Session ID for conversation continuity")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Giải thích lý thuyết cung cầu trong kinh tế học?",
                "use_rag": True,
                "session_id": "abc123"
            }
        }


class ChatMessageResponse(BaseModel):
    """Response schema for chat message"""
    response: str = Field(..., description="AI's response")
    session_id: str = Field(..., description="Session ID")
    context_used: bool = Field(default=False, description="Whether RAG context was used")
    sources: Optional[list] = Field(None, description="Sources from RAG if applicable")
    
    class Config:
        json_schema_extra = {
            "example": {
                "response": "Lý thuyết cung cầu là...",
                "session_id": "abc123",
                "context_used": True,
                "sources": ["document1.pdf", "document2.pdf"]
            }
        }


class ChatHistoryItem(BaseModel):
    """Single chat history item"""
    id: int
    user_id: int
    message: str
    response: str
    session_id: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class ChatHistoryResponse(BaseModel):
    """Response with list of chat history"""
    total: int
    items: list[ChatHistoryItem]
    
    class Config:
        json_schema_extra = {
            "example": {
                "total": 10,
                "items": []
            }
        }


class ChatSessionCreate(BaseModel):
    """Create new chat session"""
    title: Optional[str] = Field(None, max_length=200, description="Session title")
    
    
class ChatSessionResponse(BaseModel):
    """Chat session info"""
    id: int
    user_id: int
    session_id: str
    title: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    message_count: int = 0
    
    class Config:
        from_attributes = True
