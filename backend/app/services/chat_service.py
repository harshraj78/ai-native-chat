import json
from collections.abc import AsyncIterator
from uuid import uuid4

from app.ai.chains.answer_chain import AnswerChain
from app.schemas.chats import ChatCreateRequest, ChatCreateResponse
from app.schemas.messages import MessageCreateRequest


class ChatService:
    async def create_chat(self, payload: ChatCreateRequest) -> ChatCreateResponse:
        chat_id = str(uuid4())
        # Next step: persist chat metadata and attach optional document scope.
        return ChatCreateResponse(
            chat_id=chat_id,
            title=payload.title,
            document_id=payload.document_id,
        )

    async def stream_answer(
        self,
        chat_id: str,
        payload: MessageCreateRequest,
    ) -> AsyncIterator[str]:
        message_id = str(uuid4())
        yield self._sse("metadata", {"chat_id": chat_id, "message_id": message_id})

        chain = AnswerChain()
        async for token in chain.stream(payload.content):
            yield self._sse("token", {"text": token})

        yield self._sse("citations", [])
        yield self._sse("done", {"message_id": message_id})

    @staticmethod
    def _sse(event: str, data: object) -> str:
        return f"event: {event}\ndata: {json.dumps(data)}\n\n"
