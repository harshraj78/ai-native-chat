from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.schemas.chats import ChatCreateRequest, ChatCreateResponse
from app.schemas.messages import MessageCreateRequest
from app.services.chat_service import ChatService

router = APIRouter()


@router.post("", response_model=ChatCreateResponse)
async def create_chat(payload: ChatCreateRequest) -> ChatCreateResponse:
    service = ChatService()
    return await service.create_chat(payload)


@router.post("/{chat_id}/stream")
async def stream_message(chat_id: str, payload: MessageCreateRequest) -> StreamingResponse:
    service = ChatService()
    return StreamingResponse(
        service.stream_answer(chat_id=chat_id, payload=payload),
        media_type="text/event-stream",
    )
