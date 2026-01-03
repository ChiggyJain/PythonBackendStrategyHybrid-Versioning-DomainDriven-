from sqlalchemy import text
from app.infra.db.mysql import AsyncSessionLocal

class ReportRepository:
    async def fetch_orders(self, user_id: int):
        async with AsyncSessionLocal() as session:
            res = await session.execute(
                text("SELECT id, amount, status FROM orders WHERE user_id=:uid"),
                {"uid": user_id}
            )
            return [dict(r) for r in res.fetchall()]

    async def fetch_payments(self, user_id: int):
        async with AsyncSessionLocal() as session:
            res = await session.execute(
                text("SELECT id, amount, mode FROM payments WHERE user_id=:uid"),
                {"uid": user_id}
            )
            return [dict(r) for r in res.fetchall()]