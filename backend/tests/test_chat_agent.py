"""
Unit tests for Chat Agent
"""
import pytest
from unittest.mock import Mock, patch
from app.agents.chat_agent import chat_agent, ChatAgent

class TestChatAgent:
    """Test suite for ChatAgent"""
    
    @pytest.fixture
    def agent(self):
        """Create a fresh agent instance"""
        return ChatAgent()
    
    @pytest.mark.asyncio
    async def test_chat_basic_message(self, agent):
        """Test basic chat functionality"""
        with patch('app.services.llm_service.llm_service.generate_response') as mock_llm:
            mock_llm.return_value = "Test response"
            
            response = await agent.chat("Hello")
            
            assert response == "Test response"
            assert len(agent.conversation_history) == 1
            mock_llm.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_chat_with_context(self, agent):
        """Test chat with RAG context"""
        with patch('app.services.llm_service.llm_service.generate_response') as mock_llm:
            mock_llm.return_value = "Context-based response"
            
            context = "Economics is the study of..."
            response = await agent.chat("What is economics?", context=context)
            
            assert "Context-based response" in response
            # Verify prompt includes context
            call_args = mock_llm.call_args
            assert context in call_args[1]['prompt']
    
    @pytest.mark.asyncio
    async def test_chat_caching(self, agent):
        """Test response caching"""
        with patch('app.services.llm_service.llm_service.generate_response') as mock_llm:
            mock_llm.return_value = "Cached response"
            
            # First call - should hit LLM
            response1 = await agent.chat("Same question", use_cache=True)
            
            # Second call - should use cache
            response2 = await agent.chat("Same question", use_cache=True)
            
            assert response1 == response2
            # LLM should only be called once
            assert mock_llm.call_count == 1
    
    def test_clear_memory(self, agent):
        """Test conversation memory clearing"""
        agent.conversation_history = [{"input": "test", "output": "test"}]
        agent.clear_memory()
        assert len(agent.conversation_history) == 0
    
    @pytest.mark.asyncio
    async def test_memory_limit(self, agent):
        """Test conversation history limit"""
        with patch('app.services.llm_service.llm_service.generate_response') as mock_llm:
            mock_llm.return_value = "Response"
            
            # Add 15 conversations
            for i in range(15):
                await agent.chat(f"Message {i}", use_cache=False)
            
            # Should keep only last 10
            assert len(agent.conversation_history) == 10
            assert agent.conversation_history[0]['input'] == "Message 5"
    
    def test_get_conversation_context(self, agent):
        """Test getting conversation context"""
        agent.conversation_history = [
            {"input": "Q1", "output": "A1"},
            {"input": "Q2", "output": "A2"},
            {"input": "Q3", "output": "A3"}
        ]
        
        context = agent.get_conversation_context(limit=2)
        
        assert "Q2" in context
        assert "Q3" in context
        assert "Q1" not in context  # Should not include first one

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
