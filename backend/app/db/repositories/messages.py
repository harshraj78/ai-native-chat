from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.message import Message, MessageRole, MessageStatus


class MessageRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_recent(self, chat_id: str, limit: int = 12) -> list[Message]:
        result = await self.session.execute(
            select(Message)
            .where(Message.chat_id == chat_id)
            .order_by(Message.created_at.desc())
            .limit(limit)
        )
        return list(reversed(result.scalars().all()))

    async def create(
        self,
        chat_id: str,
        role: MessageRole,
        content: str,
        status: MessageStatus = MessageStatus.complete,
    ) -> Message:
        message = Message(chat_id=chat_id, role=role, content=content, status=status)
        self.session.add(message)
        await self.session.flush()
        return message
