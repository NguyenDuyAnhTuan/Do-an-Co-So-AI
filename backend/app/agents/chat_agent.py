"""
Chat Agent using Gemini - Simplified without LangChain agents
"""
from app.services.llm_service import llm_service
from app.services.cache_service import cache_service
from app.utils.logger import logger
import hashlib

# System prompt for Economics chatbot
ECONOMICS_SYSTEM_PROMPT = """Bạn là một trợ lý AI chuyên về Kinh tế học, Tài chính, Kinh doanh và Marketing.

Nhiệm vụ của bạn:
- Trả lời câu hỏi về Kinh tế một cách học thuật, rõ ràng và dễ hiểu
- Sử dụng ngôn ngữ Tiếng Việt (trừ khi được yêu cầu Tiếng Anh)
- Giải thích các khái niệm có cấu trúc, không dài dòng
- Dựa vào tài liệu người dùng đã cung cấp (nếu có)
- Nếu không có thông tin, hãy nói rõ ràng

Phong cách: Học thuật, súc tích, thân thiện với sinh viên.
"""

class ChatAgent:
    """Economics Chat Agent with caching"""
    
    def __init__(self):
        self.llm = llm_service.llm
        self.conversation_history = []  # Simple memory replacement
    
    def _generate_cache_key(self, message: str, context: str = None) -> str:
        """Generate cache key for request"""
        data = f"{message}:{context or ''}"
        return f"chat:{hashlib.md5(data.encode()).hexdigest()}"
    
    async def chat(self, message: str, context: str = None, use_cache: bool = True) -> str:
        """
        Process chat message and return response
        
        Args:
            message: User's message
            context: Additional context from RAG (optional)
            use_cache: Whether to use cached response (default: True)
        
        Returns:
            AI response
        """
        try:
            # Check cache first
            if use_cache:
                cache_key = self._generate_cache_key(message, context)
                cached_response = cache_service.get(cache_key)
                if cached_response:
                    logger.info("Returning cached response")
                    return cached_response
            
            # Build prompt with context if available
            full_prompt = message
            if context:
                full_prompt = f"""Dựa trên thông tin sau từ tài liệu:

{context}

Câu hỏi: {message}

Hãy trả lời dựa trên thông tin đã cung cấp."""
            
            # Generate response
            response = llm_service.generate_response(
                prompt=full_prompt,
                system_message=ECONOMICS_SYSTEM_PROMPT
            )
            
            # Cache response (5 minutes TTL)
            if use_cache:
                cache_service.set(cache_key, response, ttl=300)
            
            # Store in simple memory
            self.conversation_history.append({
                "input": message,
                "output": response
            })
            
            # Keep only last 10 conversations
            if len(self.conversation_history) > 10:
                self.conversation_history = self.conversation_history[-10:]
            
            logger.info(f"Chat response generated successfully")
            return response
        
        except Exception as e:
            logger.error(f"Error in chat agent: {str(e)}")
            raise
    
    def clear_memory(self):
        """Clear conversation memory"""
        self.conversation_history = []
    
    def get_conversation_context(self, limit: int = 5) -> str:
        """Get recent conversation context"""
        recent = self.conversation_history[-limit:]
        context_parts = []
        for conv in recent:
            context_parts.append(f"User: {conv['input']}\nAssistant: {conv['output']}")
        return "\n\n".join(context_parts)

# Singleton instance
chat_agent = ChatAgent()
