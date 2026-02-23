"""
LLM Service - Google Gemini Integration
"""
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.messages import HumanMessage, SystemMessage
from app.core.config import settings
from app.utils.logger import logger

class LLMService:
    """Service for interacting with LLM providers"""
    
    def __init__(self):
        self.llm = None
        self.embeddings = None
        self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize Gemini LLM"""
        try:
            if not settings.GOOGLE_API_KEY:
                raise ValueError("GOOGLE_API_KEY is required. Please configure it in .env file")
            
            # Initialize Google Gemini
            self.llm = ChatGoogleGenerativeAI(
                model=settings.GEMINI_MODEL,
                google_api_key=settings.GOOGLE_API_KEY,
                temperature=0.7,
                convert_system_message_to_human=True
            )
            
            self.embeddings = GoogleGenerativeAIEmbeddings(
                model=settings.GEMINI_EMBEDDING_MODEL,
                google_api_key=settings.GOOGLE_API_KEY
            )
            
            logger.info(f"Initialized Gemini LLM: {settings.GEMINI_MODEL}")
        
        except Exception as e:
            logger.error(f"Failed to initialize Gemini LLM: {str(e)}")
            raise
    
    def generate_response(self, prompt: str, system_message: str = None) -> str:
        """Generate response from LLM"""
        try:
            messages = []
            if system_message:
                messages.append(SystemMessage(content=system_message))
            messages.append(HumanMessage(content=prompt))
            
            response = self.llm.invoke(messages)
            return response.content
        
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            raise
    
    def get_embeddings(self):
        """Get embeddings model"""
        return self.embeddings

# Singleton instance
llm_service = LLMService()
