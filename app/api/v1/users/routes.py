from fastapi import APIRouter, Depends
from app.api.v1.users.service import UserService

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/{user_id}")
async def get_user(user_id: int):
    return await UserService().get_user(user_id)