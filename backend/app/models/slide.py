"""
Slide Model - Store generated slides
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database.db import Base
import enum


class SlideStatus(str, enum.Enum):
    """Slide generation status"""
    PENDING = "pending"
    GENERATING = "generating"
    COMPILING = "compiling"
    COMPLETED = "completed"
    FAILED = "failed"


class Slide(Base):
    """Slide model"""
    __tablename__ = "slides"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    topic = Column(String(500), nullable=False)
    num_slides = Column(Integer, default=10)
    theme = Column(String(50), default="Madrid")
    level = Column(String(20), default="intermediate")
    language = Column(String(20), default="vietnamese")
    include_examples = Column(Integer, default=1)  # SQLite uses INTEGER for boolean
    use_rag = Column(Integer, default=0)
    
    # Generated content
    latex_code = Column(Text, nullable=True)
    pdf_path = Column(String(500), nullable=True)
    
    # Status
    status = Column(SQLEnum(SlideStatus), default=SlideStatus.PENDING, nullable=False)
    error_message = Column(Text, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    compiled_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationship
    user = relationship("User", back_populates="slides")
    
    def __repr__(self):
        return f"<Slide(id={self.id}, topic={self.topic}, status={self.status})>"
