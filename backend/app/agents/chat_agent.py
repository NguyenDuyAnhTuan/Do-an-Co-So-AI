"""
Chat Agent using LangChain and Gemini
"""
from langchain.agents import AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from app.services.llm_service import llm_service
from app.utils.logger import logger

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
    """Economics Chat Agent"""
    
    def __init__(self):
        self.llm = llm_service.llm
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
    
    async def chat(self, message: str, context: str = None) -> str:
        """
        Process chat message and return response
        
        Args:
            message: User's message
            context: Additional context from RAG (optional)
        
        Returns:
            AI response
        """
        try:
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
            
            # Store in memory
            self.memory.save_context(
                {"input": message},
                {"output": response}
            )
            
            logger.info(f"Chat response generated successfully")
            return response
        
        except Exception as e:
            logger.error(f"Error in chat agent: {str(e)}")
            raise
    
    def clear_memory(self):
        """Clear conversation memory"""
        self.memory.clear()

# Singleton instance
chat_agent = ChatAgent()
