"""
Schemas package - Pydantic models for request/response validation
"""
from .chat import (
    ChatMessageRequest,
    ChatMessageResponse,
    ChatHistoryItem,
    ChatHistoryResponse,
    ChatSessionCreate,
    ChatSessionResponse
)
from .slide import (
    SlideGenerateRequest,
    SlideGenerateResponse,
    SlideCompileRequest,
    SlideCompileResponse,
    SlideResponse,
    SlideHistoryResponse,
    SlideTheme,
    SlideLevel,
    SlideLanguage,
    SlideStatus
)
from .document import (
    DocumentUploadResponse,
    DocumentResponse,
    DocumentListResponse,
    DocumentSearchRequest,
    DocumentSearchResult,
    DocumentSearchResponse
)

__all__ = [
    # Chat schemas
    "ChatMessageRequest",
    "ChatMessageResponse",
    "ChatHistoryItem",
    "ChatHistoryResponse",
    "ChatSessionCreate",
    "ChatSessionResponse",
    # Slide schemas
    "SlideGenerateRequest",
    "SlideGenerateResponse",
    "SlideCompileRequest",
    "SlideCompileResponse",
    "SlideResponse",
    "SlideHistoryResponse",
    "SlideTheme",
    "SlideLevel",
    "SlideLanguage",
    "SlideStatus",
    # Document schemas
    "DocumentUploadResponse",
    "DocumentResponse",
    "DocumentListResponse",
    "DocumentSearchRequest",
    "DocumentSearchResult",
    "DocumentSearchResponse",
]
