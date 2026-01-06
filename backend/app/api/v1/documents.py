"""
Documents API endpoints - File upload and management
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from typing import List
from app.services.document_service import document_service
from app.core.deps import get_current_user

router = APIRouter()

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user = Depends(get_current_user)
):
    """
    Upload a document (PDF, DOCX, TXT, CSV)
    
    - Saves file to data/uploads/
    - Processes and chunks content
    - Embeds with Gemini and stores in FAISS
    - Persists to disk (survives restart)
    """
    try:
        result = await document_service.upload_and_process(
            file=file,
            user_id=current_user.id
        )
        return result
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/search")
async def search_documents(
    query: str,
    k: int = 5,
    current_user = Depends(get_current_user)
):
    """
    Search uploaded documents by query
    
    - Uses FAISS similarity search
    - Returns top k relevant chunks
    """
    try:
        results = document_service.search_documents(query=query, k=k)
        return {
            "query": query,
            "results": results
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/")
async def list_documents(current_user = Depends(get_current_user)):
    """List all uploaded documents"""
    return {"message": "List documents endpoint - to be implemented"}

@router.delete("/{document_id}")
async def delete_document(
    document_id: int,
    current_user = Depends(get_current_user)
):
    """Delete a document"""
    return {"message": "Delete document endpoint - to be implemented"}

