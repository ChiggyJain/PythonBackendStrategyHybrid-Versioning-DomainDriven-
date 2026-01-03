from sqlalchemy import text
from app.infra.db.mysql import AsyncSessionLocal

class UserRepository:
    async def fetch_user(self, user_id: int):
        async with AsyncSessionLocal() as session:
            result = await session.execute(
                text("SELECT id, name, email FROM users WHERE id=:id"),
                {"id": user_id}
            )
            row = result.fetchone()
            return dict(row) if row else None