from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.chat import Chat


class ChatRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_for_user(self, chat_id: str, user_id: str) -> Chat | None:
        result = await self.session.execute(select(Chat).where(Chat.id == chat_id, Chat.user_id == user_id))
        return result.scalar_one_or_none()

    async def create(self, user_id: str, title: str, document_id: str | None = None) -> Chat:
        chat = Chat(user_id=user_id, title=title, document_id=document_id)
        self.session.add(chat)
        await self.session.flush()
        return chat
