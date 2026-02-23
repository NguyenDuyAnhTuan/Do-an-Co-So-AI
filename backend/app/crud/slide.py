"""
CRUD operations for Slide
"""
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import datetime

from app.models.slide import Slide, SlideStatus


def create_slide(
    db: Session,
    user_id: int,
    topic: str,
    num_slides: int = 10,
    theme: str = "Madrid",
    level: str = "intermediate",
    language: str = "vietnamese",
    include_examples: bool = True,
    use_rag: bool = False
) -> Slide:
    """Create new slide record"""
    db_slide = Slide(
        user_id=user_id,
        topic=topic,
        num_slides=num_slides,
        theme=theme,
        level=level,
        language=language,
        include_examples=1 if include_examples else 0,
        use_rag=1 if use_rag else 0,
        status=SlideStatus.PENDING
    )
    db.add(db_slide)
    db.commit()
    db.refresh(db_slide)
    return db_slide


def get_slide_by_id(db: Session, slide_id: int) -> Optional[Slide]:
    """Get slide by ID"""
    return db.query(Slide).filter(Slide.id == slide_id).first()


def get_slides_by_user(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 20
) -> List[Slide]:
    """Get all slides for a user"""
    return (
        db.query(Slide)
        .filter(Slide.user_id == user_id)
        .order_by(desc(Slide.created_at))
        .offset(skip)
        .limit(limit)
        .all()
    )


def update_slide_status(
    db: Session,
    slide_id: int,
    status: SlideStatus,
    error_message: Optional[str] = None
) -> Optional[Slide]:
    """Update slide status"""
    slide = get_slide_by_id(db, slide_id)
    if slide:
        slide.status = status
        if error_message:
            slide.error_message = error_message
        slide.updated_at = datetime.now()
        db.commit()
        db.refresh(slide)
        return slide
    return None


def update_slide_latex(
    db: Session,
    slide_id: int,
    latex_code: str
) -> Optional[Slide]:
    """Update slide LaTeX code"""
    slide = get_slide_by_id(db, slide_id)
    if slide:
        slide.latex_code = latex_code
        slide.status = SlideStatus.GENERATING
        slide.updated_at = datetime.now()
        db.commit()
        db.refresh(slide)
        return slide
    return None


def update_slide_pdf(
    db: Session,
    slide_id: int,
    pdf_path: str
) -> Optional[Slide]:
    """Update slide PDF path"""
    slide = get_slide_by_id(db, slide_id)
    if slide:
        slide.pdf_path = pdf_path
        slide.status = SlideStatus.COMPLETED
        slide.compiled_at = datetime.now()
        slide.updated_at = datetime.now()
        db.commit()
        db.refresh(slide)
        return slide
    return None


def delete_slide(db: Session, slide_id: int) -> bool:
    """Delete slide"""
    slide = get_slide_by_id(db, slide_id)
    if slide:
        db.delete(slide)
        db.commit()
        return True
    return False


def get_slides_by_status(
    db: Session,
    status: SlideStatus,
    limit: int = 10
) -> List[Slide]:
    """Get slides by status (for background processing)"""
    return (
        db.query(Slide)
        .filter(Slide.status == status)
        .order_by(Slide.created_at)
        .limit(limit)
        .all()
    )
