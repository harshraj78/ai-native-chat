import json
from collections.abc import AsyncIterator
from uuid import uuid4

from app.ai.chains.answer_chain import AnswerChain
from app.db.models.message import MessageRole, MessageStatus
from app.db.repositories.chats import ChatRepository
from app.db.repositories.messages import MessageRepository
from app.schemas.chats import ChatCreateRequest, ChatCreateResponse
from app.schemas.messages import MessageCreateRequest
from app.services.auth_context import CurrentUser


class ChatService:
    def __init__(self, chats: ChatRepository, messages: MessageRepository) -> None:
        self.chats = chats
        self.messages = messages

    async def create_chat(self, payload: ChatCreateRequest, user: CurrentUser) -> ChatCreateResponse:
        chat = await self.chats.create(
            user_id=user.id,
            title=payload.title,
            document_id=payload.document_id,
        )

        return ChatCreateResponse(
            chat_id=chat.id,
            title=chat.title,
            document_id=chat.document_id,
        )

    async def stream_answer(
        self,
        chat_id: str,
        payload: MessageCreateRequest,
        user: CurrentUser,
    ) -> AsyncIterator[str]:
        chat = await self.chats.get_for_user(chat_id=chat_id, user_id=user.id)
        if not chat:
            yield self._sse("error", {"message": "Chat not found"})
            return

        user_message = await self.messages.create(
            chat_id=chat.id,
            role=MessageRole.user,
            content=payload.content,
        )
        message_id = str(uuid4())
        yield self._sse("metadata", {"chat_id": chat_id, "message_id": message_id})

        chain = AnswerChain()
        response_parts: list[str] = []
        async for token in chain.stream(payload.content):
            response_parts.append(token)
            yield self._sse("token", {"text": token})

        await self.messages.create(
            chat_id=chat.id,
            role=MessageRole.assistant,
            content="".join(response_parts),
            status=MessageStatus.complete,
        )

        _ = user_message
        yield self._sse("citations", [])
        yield self._sse("done", {"message_id": message_id})

    @staticmethod
    def _sse(event: str, data: object) -> str:
        return f"event: {event}\ndata: {json.dumps(data)}\n\n"
