"""
CRUD operations for Document
"""
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional

from app.models.document import Document


def create_document(
    db: Session,
    user_id: int,
    filename: str,
    file_path: str,
    file_size: int,
    file_type: str,
    chunks_count: int = 0,
    status: str = "processing"
) -> Document:
    """Create new document record"""
    db_document = Document(
        user_id=user_id,
        filename=filename,
        file_path=file_path,
        file_size=file_size,
        file_type=file_type,
        chunks_count=chunks_count,
        status=status
    )
    db.add(db_document)
    db.commit()
    db.refresh(db_document)
    return db_document


def get_document_by_id(db: Session, document_id: int) -> Optional[Document]:
    """Get document by ID"""
    return db.query(Document).filter(Document.id == document_id).first()


def get_documents_by_user(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 50
) -> List[Document]:
    """Get all documents for a user"""
    return (
        db.query(Document)
        .filter(Document.user_id == user_id)
        .order_by(desc(Document.created_at))
        .offset(skip)
        .limit(limit)
        .all()
    )


def update_document_status(
    db: Session,
    document_id: int,
    status: str,
    chunks_count: int = None,
    error_message: str = None
) -> Optional[Document]:
    """Update document processing status"""
    document = get_document_by_id(db, document_id)
    if document:
        document.status = status
        if chunks_count is not None:
            document.chunks_count = chunks_count
        if error_message:
            document.error_message = error_message
        db.commit()
        db.refresh(document)
        return document
    return None


def delete_document(db: Session, document_id: int) -> bool:
    """Delete document record"""
    document = get_document_by_id(db, document_id)
    if document:
        db.delete(document)
        db.commit()
        return True
    return False


def get_total_documents_count(db: Session, user_id: int) -> int:
    """Get total number of documents for a user"""
    return db.query(Document).filter(Document.user_id == user_id).count()
