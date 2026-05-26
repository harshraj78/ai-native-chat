from fastapi import UploadFile

from app.db.models.document import DocumentStatus as DbDocumentStatus
from app.db.repositories.documents import DocumentRepository
from app.db.repositories.ingestion_jobs import IngestionJobRepository
from app.schemas.documents import (
    DocumentCreateResponse,
    DocumentStatus,
    DocumentStatusResponse,
)
from app.services.auth_context import CurrentUser


class DocumentService:
    def __init__(
        self,
        documents: DocumentRepository,
        ingestion_jobs: IngestionJobRepository,
    ) -> None:
        self.documents = documents
        self.ingestion_jobs = ingestion_jobs

    async def enqueue_document(self, file: UploadFile, user: CurrentUser) -> DocumentCreateResponse:
        document = await self.documents.create(
            user_id=user.id,
            original_filename=file.filename or "document.pdf",
            storage_url=f"pending://{file.filename or 'document.pdf'}",
            mime_type=file.content_type or "application/pdf",
            size_bytes=file.size,
        )
        await self.ingestion_jobs.create_queued(document.id)

        return DocumentCreateResponse(
            document_id=document.id,
            status=DocumentStatus(document.status.value),
            filename=document.original_filename,
        )

    async def get_status(self, document_id: str, user: CurrentUser) -> DocumentStatusResponse:
        document = await self.documents.get_for_user(document_id=document_id, user_id=user.id)
        if not document:
            return DocumentStatusResponse(
                document_id=document_id,
                status=DocumentStatus.failed,
                error_message="Document not found",
            )

        return DocumentStatusResponse(
            document_id=document.id,
            status=DocumentStatus(document.status.value),
            error_message=document.error_message,
        )
