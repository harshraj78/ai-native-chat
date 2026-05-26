from enum import StrEnum

from pydantic import BaseModel


class DocumentStatus(StrEnum):
    processing = "PROCESSING"
    ready = "READY"
    failed = "FAILED"


class DocumentCreateResponse(BaseModel):
    document_id: str
    status: DocumentStatus


class DocumentStatusResponse(BaseModel):
    document_id: str
    status: DocumentStatus
    error_message: str | None = None
