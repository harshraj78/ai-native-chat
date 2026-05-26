from pydantic import BaseModel, Field


class MessageCreateRequest(BaseModel):
    content: str = Field(min_length=1, max_length=20_000)


class Citation(BaseModel):
    document_id: str
    chunk_id: str
    page_number: int
    quote: str | None = None
    score: float | None = None


class MessageResponse(BaseModel):
    message_id: str
    role: str
    content: str
    citations: list[Citation] = []
