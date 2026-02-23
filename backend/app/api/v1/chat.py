"""
Chat API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import json

from app.core.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.chat import (
    ChatMessageRequest,
    ChatMessageResponse,
    ChatHistoryResponse,
    ChatHistoryItem,
    ChatSessionCreate,
    ChatSessionResponse
)
from app.agents.chat_agent import chat_agent
from app.services.document_service import DocumentService
from app.crud import chat as crud_chat
from app.utils.logger import logger

router = APIRouter()


@router.post("/message", response_model=ChatMessageResponse)
async def send_message(
    request: ChatMessageRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Send a chat message and get AI response
    """
    try:
        context = None
        sources = []
        
        # Use RAG if requested
        if request.use_rag:
            doc_service = DocumentService()
            search_results = doc_service.search_documents(request.message, k=3)
            
            if search_results:
                context = "\n\n".join([r["content"] for r in search_results])
                sources = [r["metadata"].get("filename", "unknown") for r in search_results]
        
        # Get AI response
        response = await chat_agent.chat(request.message, context=context)
        
        # Save to database
        chat_message = crud_chat.create_chat_message(
            db=db,
            user_id=current_user.id,
            message=request.message,
            response=response,
            session_id=request.session_id,
            context_used=request.use_rag,
            sources=json.dumps(sources) if sources else None
        )
        
        return ChatMessageResponse(
            response=response,
            session_id=request.session_id or "default",
            context_used=request.use_rag,
            sources=sources if sources else None
        )
    
    except Exception as e:
        logger.error(f"Error in send_message: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process message: {str(e)}"
        )


@router.get("/history", response_model=ChatHistoryResponse)
async def get_chat_history(
    session_id: str = None,
    skip: int = 0,
    limit: int = 50,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get chat history for current user
    """
    try:
        messages = crud_chat.get_chat_messages_by_user(
            db=db,
            user_id=current_user.id,
            skip=skip,
            limit=limit,
            session_id=session_id
        )
        
        return ChatHistoryResponse(
            total=len(messages),
            items=[ChatHistoryItem.from_orm(msg) for msg in messages]
        )
    
    except Exception as e:
        logger.error(f"Error in get_chat_history: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get chat history: {str(e)}"
        )


@router.post("/sessions", response_model=ChatSessionResponse)
async def create_session(
    request: ChatSessionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new chat session
    """
    try:
        session = crud_chat.create_chat_session(
            db=db,
            user_id=current_user.id,
            title=request.title
        )
        
        return ChatSessionResponse.from_orm(session)
    
    except Exception as e:
        logger.error(f"Error in create_session: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create session: {str(e)}"
        )


@router.get("/sessions", response_model=List[ChatSessionResponse])
async def get_sessions(
    skip: int = 0,
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all chat sessions for current user
    """
    try:
        sessions = crud_chat.get_chat_sessions_by_user(
            db=db,
            user_id=current_user.id,
            skip=skip,
            limit=limit
        )
        
        return [ChatSessionResponse.from_orm(s) for s in sessions]
    
    except Exception as e:
        logger.error(f"Error in get_sessions: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get sessions: {str(e)}"
        )


@router.delete("/sessions/{session_id}")
async def delete_session(
    session_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete a chat session and all its messages
    """
    try:
        success = crud_chat.delete_chat_session(db=db, session_id=session_id)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Session not found"
            )
        
        return {"message": "Session deleted successfully"}
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in delete_session: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete session: {str(e)}"
        )
