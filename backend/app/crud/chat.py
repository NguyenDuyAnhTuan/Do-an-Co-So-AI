"""
CRUD operations for Chat
"""
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import datetime
import uuid

from app.models.chat import ChatMessage, ChatSession
from app.schemas.chat import ChatMessageRequest


def create_chat_message(
    db: Session,
    user_id: int,
    message: str,
    response: str,
    session_id: Optional[str] = None,
    context_used: bool = False,
    sources: Optional[str] = None
) -> ChatMessage:
    """Create new chat message"""
    db_message = ChatMessage(
        user_id=user_id,
        session_id=session_id,
        message=message,
        response=response,
        context_used=context_used,
        sources=sources
    )
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    
    # Update session message count if session exists
    if session_id:
        session = get_chat_session_by_session_id(db, session_id)
        if session:
            session.message_count += 1
            session.updated_at = datetime.now()
            db.commit()
    
    return db_message


def get_chat_messages_by_user(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 50,
    session_id: Optional[str] = None
) -> List[ChatMessage]:
    """Get chat messages for a user"""
    query = db.query(ChatMessage).filter(ChatMessage.user_id == user_id)
    
    if session_id:
        query = query.filter(ChatMessage.session_id == session_id)
    
    return query.order_by(desc(ChatMessage.created_at)).offset(skip).limit(limit).all()


def get_chat_message_by_id(db: Session, message_id: int) -> Optional[ChatMessage]:
    """Get chat message by ID"""
    return db.query(ChatMessage).filter(ChatMessage.id == message_id).first()


def delete_chat_message(db: Session, message_id: int) -> bool:
    """Delete chat message"""
    message = get_chat_message_by_id(db, message_id)
    if message:
        db.delete(message)
        db.commit()
        return True
    return False


# Chat Session CRUD
def create_chat_session(
    db: Session,
    user_id: int,
    title: Optional[str] = None
) -> ChatSession:
    """Create new chat session"""
    session_id = str(uuid.uuid4())
    
    db_session = ChatSession(
        user_id=user_id,
        session_id=session_id,
        title=title or f"Chat Session {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    )
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session


def get_chat_session_by_session_id(db: Session, session_id: str) -> Optional[ChatSession]:
    """Get chat session by session_id"""
    return db.query(ChatSession).filter(ChatSession.session_id == session_id).first()


def get_chat_sessions_by_user(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 20
) -> List[ChatSession]:
    """Get all chat sessions for a user"""
    return (
        db.query(ChatSession)
        .filter(ChatSession.user_id == user_id)
        .order_by(desc(ChatSession.updated_at))
        .offset(skip)
        .limit(limit)
        .all()
    )


def delete_chat_session(db: Session, session_id: str) -> bool:
    """Delete chat session and all its messages"""
    session = get_chat_session_by_session_id(db, session_id)
    if session:
        # Delete all messages in this session
        db.query(ChatMessage).filter(ChatMessage.session_id == session_id).delete()
        db.delete(session)
        db.commit()
        return True
    return False


def update_chat_session_title(db: Session, session_id: str, title: str) -> Optional[ChatSession]:
    """Update chat session title"""
    session = get_chat_session_by_session_id(db, session_id)
    if session:
        session.title = title
        session.updated_at = datetime.now()
        db.commit()
        db.refresh(session)
        return session
    return None
