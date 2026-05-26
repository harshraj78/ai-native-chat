from enum import StrEnum

from pydantic import BaseModel


class DocumentStatus(StrEnum):
    uploading = "UPLOADING"
    processing = "PROCESSING"
    ready = "READY"
    failed = "FAILED"
    deleted = "DELETED"


class DocumentCreateResponse(BaseModel):
    document_id: str
    status: DocumentStatus
    filename: str


class DocumentStatusResponse(BaseModel):
    document_id: str
    status: DocumentStatus
    error_message: str | None = None
