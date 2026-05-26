from pydantic import BaseModel, Field


class ChatCreateRequest(BaseModel):
    document_id: str | None = None
    title: str = Field(default="New chat", max_length=120)


class ChatCreateResponse(BaseModel):
    chat_id: str
    title: str
    document_id: str | None = None
