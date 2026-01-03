from fastapi import APIRouter
from app.api.v1.reports.service import UserReportService

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/user-summary/{user_id}")
async def user_summary(user_id: int):
    return await UserReportService().build_user_summary(user_id)