"""
Slides API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from pathlib import Path

from app.core.deps import get_current_user, get_db
from app.models.user import User
from app.models.slide import SlideStatus
from app.schemas.slide import (
    SlideGenerateRequest,
    SlideGenerateResponse,
    SlideCompileRequest,
    SlideCompileResponse,
    SlideResponse,
    SlideHistoryResponse
)
from app.agents.economics_slide_agent import economics_slide_agent
from app.agents.economics_knowledge import economics_kb
from app.services.latex_service import latex_service
from app.services.document_service import DocumentService
from app.crud import slide as crud_slide
from app.utils.logger import logger

router = APIRouter()


@router.post("/generate", response_model=SlideGenerateResponse)
async def generate_slides(
    request: SlideGenerateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Generate LaTeX Beamer slides from topic
    """
    try:
        # Create slide record
        slide = crud_slide.create_slide(
            db=db,
            user_id=current_user.id,
            topic=request.topic,
            num_slides=request.num_slides,
            theme=request.theme.value,
            level=request.level.value,
            language=request.language.value,
            include_examples=request.include_examples,
            use_rag=request.use_rag
        )
        
        # Update status to generating
        crud_slide.update_slide_status(db, slide.id, SlideStatus.GENERATING)
        
        # Get context from RAG if requested
        context = None
        if request.use_rag:
            doc_service = DocumentService()
            search_results = doc_service.search_documents(request.topic, k=5)
            if search_results:
                context = "\n\n".join([r["content"] for r in search_results])
        
        # Generate LaTeX code using advanced Economics agent
        logger.info(f"🎯 Generating slides with Economics AI Agent for: {request.topic}")
        
        result = await economics_slide_agent.generate_slides(
            topic=request.topic,
            num_slides=request.num_slides,
            theme=request.theme.value,
            level=request.level.value,
            language=request.language.value,
            include_examples=request.include_examples,
            context=context  # RAG context
        )
        
        latex_code = result["latex_code"]
        outline = result.get("outline", {})
        
        # Save LaTeX code to database
        crud_slide.update_slide_latex(db, slide.id, latex_code)
        
        logger.info(f"✅ Successfully generated {result['num_slides']} slides")
        
        return SlideGenerateResponse(
            id=slide.id,
            topic=request.topic,
            status=SlideStatus.GENERATING,
            latex_code=latex_code,
            message="Slides generated successfully. Ready to compile to PDF."
        )
    
    except Exception as e:
        logger.error(f"Error generating slides: {str(e)}")
        if 'slide' in locals():
            crud_slide.update_slide_status(
                db, slide.id, SlideStatus.FAILED, error_message=str(e)
            )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate slides: {str(e)}"
        )


@router.post("/compile", response_model=SlideCompileResponse)
async def compile_slides(
    request: SlideCompileRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Compile LaTeX slides to PDF
    """
    try:
        # Get slide from database
        slide = crud_slide.get_slide_by_id(db, request.slide_id)
        
        if not slide:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Slide not found"
            )
        
        if slide.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to compile this slide"
            )
        
        if not slide.latex_code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No LaTeX code to compile"
            )
        
        # Update status to compiling
        crud_slide.update_slide_status(db, slide.id, SlideStatus.COMPILING)
        
        # Compile to PDF
        success, pdf_path, error_message = latex_service.compile_from_code(
            latex_code=slide.latex_code,
            slide_id=slide.id
        )
        
        if success:
            # Update slide with PDF path
            crud_slide.update_slide_pdf(db, slide.id, pdf_path)
            
            return SlideCompileResponse(
                id=slide.id,
                status=SlideStatus.COMPLETED,
                pdf_url=f"/api/v1/slides/{slide.id}/download",
                error_message=None
            )
        else:
            # Update status to failed
            crud_slide.update_slide_status(
                db, slide.id, SlideStatus.FAILED, error_message=error_message
            )
            
            return SlideCompileResponse(
                id=slide.id,
                status=SlideStatus.FAILED,
                pdf_url=None,
                error_message=error_message
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error compiling slides: {str(e)}")
        crud_slide.update_slide_status(
            db, request.slide_id, SlideStatus.FAILED, error_message=str(e)
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to compile slides: {str(e)}"
        )


@router.get("/history", response_model=SlideHistoryResponse)
async def get_slides_history(
    skip: int = 0,
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get slide generation history for current user
    """
    try:
        slides = crud_slide.get_slides_by_user(
            db=db,
            user_id=current_user.id,
            skip=skip,
            limit=limit
        )
        
        return SlideHistoryResponse(
            total=len(slides),
            items=[SlideResponse.from_orm(s) for s in slides]
        )
    
    except Exception as e:
        logger.error(f"Error getting slide history: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get slide history: {str(e)}"
        )


@router.get("/{slide_id}", response_model=SlideResponse)
async def get_slide(
    slide_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get slide details by ID
    """
    try:
        slide = crud_slide.get_slide_by_id(db, slide_id)
        
        if not slide:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Slide not found"
            )
        
        if slide.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to access this slide"
            )
        
        return SlideResponse.from_orm(slide)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting slide: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get slide: {str(e)}"
        )


@router.get("/{slide_id}/download")
async def download_slide(
    slide_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Download PDF file for a slide
    """
    try:
        slide = crud_slide.get_slide_by_id(db, slide_id)
        
        if not slide:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Slide not found"
            )
        
        if slide.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to download this slide"
            )
        
        if not slide.pdf_path or not Path(slide.pdf_path).exists():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="PDF file not found. Please compile the slide first."
            )
        
        filename = f"slide_{slide.id}_{slide.topic[:30]}.pdf"
        
        return FileResponse(
            path=slide.pdf_path,
            media_type="application/pdf",
            filename=filename
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error downloading slide: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to download slide: {str(e)}"
        )


@router.delete("/{slide_id}")
async def delete_slide(
    slide_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete a slide
    """
    try:
        slide = crud_slide.get_slide_by_id(db, slide_id)
        
        if not slide:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Slide not found"
            )
        
        if slide.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this slide"
            )
        
        # Delete PDF file if exists
        if slide.pdf_path and Path(slide.pdf_path).exists():
            Path(slide.pdf_path).unlink()
        
        # Delete from database
        crud_slide.delete_slide(db, slide_id)
        
        return {"message": "Slide deleted successfully"}
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting slide: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete slide: {str(e)}"
        )
