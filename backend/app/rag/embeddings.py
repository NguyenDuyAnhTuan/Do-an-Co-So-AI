"""
Embeddings using Google Gemini
"""
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from app.core.config import settings
from app.utils.logger import logger

def get_embeddings() -> GoogleGenerativeAIEmbeddings:
    """
    Get Gemini embeddings model
    
    Returns:
        GoogleGenerativeAIEmbeddings instance
    """
    try:
        embeddings = GoogleGenerativeAIEmbeddings(
            model=settings.GEMINI_EMBEDDING_MODEL,
            google_api_key=settings.GOOGLE_API_KEY
        )
        logger.info("Initialized Gemini embeddings")
        return embeddings
    
    except Exception as e:
        logger.error(f"Error initializing embeddings: {str(e)}")
        raise
