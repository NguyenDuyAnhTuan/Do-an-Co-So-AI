"""
Chat API endpoints placeholder
"""
from fastapi import APIRouter

router = APIRouter()

@router.post("/message")
async def send_message():
    return {"message": "Send chat message endpoint - to be implemented"}

@router.get("/history")
async def get_chat_history():
    return {"message": "Get chat history endpoint - to be implemented"}
