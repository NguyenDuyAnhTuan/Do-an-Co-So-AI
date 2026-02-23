"""
Slide schemas for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime
from enum import Enum


class SlideTheme(str, Enum):
    """Available Beamer themes"""
    MADRID = "Madrid"
    BERLIN = "Berlin"
    CAMBRIDGE = "CambridgeUS"
    WARSAW = "Warsaw"
    COPENHAGEN = "Copenhagen"
    SINGAPORE = "Singapore"
    ANTIBES = "Antibes"


class SlideLevel(str, Enum):
    """Content difficulty level"""
    BASIC = "basic"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class SlideLanguage(str, Enum):
    """Slide language"""
    VIETNAMESE = "vietnamese"
    ENGLISH = "english"


class SlideStatus(str, Enum):
    """Slide generation status"""
    PENDING = "pending"
    GENERATING = "generating"
    COMPILING = "compiling"
    COMPLETED = "completed"
    FAILED = "failed"


class SlideGenerateRequest(BaseModel):
    """Request schema for generating slides"""
    topic: str = Field(..., min_length=3, max_length=500, description="Slide topic (economics related)")
    num_slides: int = Field(default=10, ge=5, le=50, description="Desired number of slides")
    theme: SlideTheme = Field(default=SlideTheme.MADRID, description="Beamer theme")
    level: SlideLevel = Field(default=SlideLevel.INTERMEDIATE, description="Content difficulty level")
    language: SlideLanguage = Field(default=SlideLanguage.VIETNAMESE, description="Slide language")
    include_examples: bool = Field(default=True, description="Include examples/case studies")
    use_rag: bool = Field(default=False, description="Use RAG to include uploaded documents")
    
    class Config:
        json_schema_extra = {
            "example": {
                "topic": "Lý thuyết cung cầu trong kinh tế thị trường",
                "num_slides": 15,
                "theme": "Madrid",
                "level": "intermediate",
                "language": "vietnamese",
                "include_examples": True,
                "use_rag": True
            }
        }


class SlideGenerateResponse(BaseModel):
    """Response schema after generating slides"""
    id: int = Field(..., description="Slide ID")
    topic: str
    status: SlideStatus
    latex_code: Optional[str] = Field(None, description="Generated LaTeX code")
    message: str = Field(..., description="Status message")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "topic": "Lý thuyết cung cầu",
                "status": "generating",
                "latex_code": None,
                "message": "Generating slides..."
            }
        }


class SlideCompileRequest(BaseModel):
    """Request to compile LaTeX to PDF"""
    slide_id: int = Field(..., description="Slide ID to compile")


class SlideCompileResponse(BaseModel):
    """Response after compiling to PDF"""
    id: int
    status: SlideStatus
    pdf_url: Optional[str] = Field(None, description="URL to download PDF")
    error_message: Optional[str] = Field(None, description="Error if compilation failed")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "status": "completed",
                "pdf_url": "/api/v1/slides/1/download",
                "error_message": None
            }
        }


class SlideResponse(BaseModel):
    """Single slide details"""
    id: int
    user_id: int
    topic: str
    num_slides: int
    theme: str
    level: str
    language: str
    status: SlideStatus
    latex_code: Optional[str] = None
    pdf_path: Optional[str] = None
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class SlideHistoryResponse(BaseModel):
    """List of user's slides"""
    total: int
    items: list[SlideResponse]
    
    class Config:
        json_schema_extra = {
            "example": {
                "total": 5,
                "items": []
            }
        }
