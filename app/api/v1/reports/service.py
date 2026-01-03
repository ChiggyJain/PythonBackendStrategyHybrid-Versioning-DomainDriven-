from app.api.v1.users.repository import UserRepository
from app.api.v1.reports.repository import ReportRepository

class UserReportService:
    def __init__(self):
        self.user_repo = UserRepository()
        self.report_repo = ReportRepository()

    async def build_user_summary(self, user_id: int):
        user = await self.user_repo.fetch_user(user_id)
        orders = await self.report_repo.fetch_orders(user_id)
        payments = await self.report_repo.fetch_payments(user_id)

        return {
            "user": user,
            "orders": orders,
            "payments": payments
        }