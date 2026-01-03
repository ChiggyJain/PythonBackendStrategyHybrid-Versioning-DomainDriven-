from app.api.v1.users.repository import UserRepository
from app.infra.redis.client import redis_client

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    async def get_user(self, user_id: int):
        cache_key = f"user:{user_id}"
        cached = await redis_client.get(cache_key)
        if cached:
            return {"source": "cache", "data": cached}

        user = await self.repo.fetch_user(user_id)
        await redis_client.set(cache_key, str(user), ex=60)
        return {"source": "db", "data": user}