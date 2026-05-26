from uuid import uuid4

from fastapi import UploadFile

from app.schemas.documents import DocumentCreateResponse, DocumentStatus, DocumentStatusResponse


class DocumentService:
    async def enqueue_document(self, file: UploadFile) -> DocumentCreateResponse:
        document_id = str(uuid4())
        # Next step: persist document metadata, store the file, then enqueue Celery ingestion.
        _ = file
        return DocumentCreateResponse(document_id=document_id, status=DocumentStatus.processing)

    async def get_status(self, document_id: str) -> DocumentStatusResponse:
        # Next step: read status from PostgreSQL instead of returning a placeholder.
        return DocumentStatusResponse(document_id=document_id, status=DocumentStatus.processing)
