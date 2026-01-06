"""
Users API endpoints placeholder
"""
from fastapi import APIRouter

router = APIRouter()

@router.get("/me")
async def get_current_user_profile():
    return {"message": "Get current user profile endpoint - to be implemented"}

@router.put("/me")
async def update_user_profile():
    return {"message": "Update user profile endpoint - to be implemented"}
