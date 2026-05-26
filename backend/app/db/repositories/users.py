from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.user import User


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_clerk_id(self, clerk_id: str) -> User | None:
        result = await self.session.execute(select(User).where(User.clerk_id == clerk_id))
        return result.scalar_one_or_none()

    async def upsert_from_auth(self, clerk_id: str, email: str) -> User:
        user = await self.get_by_clerk_id(clerk_id)
        if user:
            if user.email != email:
                user.email = email
                await self.session.flush()
            return user

        user = User(clerk_id=clerk_id, email=email)
        self.session.add(user)
        await self.session.flush()
        return user
