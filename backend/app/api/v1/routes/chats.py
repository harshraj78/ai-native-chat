from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import CurrentUser, get_current_user
from app.db.repositories.chats import ChatRepository
from app.db.repositories.messages import MessageRepository
from app.db.session import get_session
from app.schemas.chats import ChatCreateRequest, ChatCreateResponse
from app.schemas.messages import MessageCreateRequest
from app.services.chat_service import ChatService

router = APIRouter()


@router.post("", response_model=ChatCreateResponse)
async def create_chat(
    payload: ChatCreateRequest,
    user: Annotated[CurrentUser, Depends(get_current_user)],
    session: Annotated[AsyncSession, Depends(get_session)],
) -> ChatCreateResponse:
    service = ChatService(
        chats=ChatRepository(session),
        messages=MessageRepository(session),
    )
    response = await service.create_chat(payload=payload, user=user)
    await session.commit()
    return response


@router.post("/{chat_id}/stream")
async def stream_message(
    chat_id: str,
    payload: MessageCreateRequest,
    user: Annotated[CurrentUser, Depends(get_current_user)],
    session: Annotated[AsyncSession, Depends(get_session)],
) -> StreamingResponse:
    service = ChatService(
        chats=ChatRepository(session),
        messages=MessageRepository(session),
    )

    async def event_stream():
        async for event in service.stream_answer(chat_id=chat_id, payload=payload, user=user):
            yield event
        await session.commit()

    return StreamingResponse(event_stream(), media_type="text/event-stream")
