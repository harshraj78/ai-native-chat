from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.document import Document, DocumentStatus


class DocumentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_for_user(self, document_id: str, user_id: str) -> Document | None:
        result = await self.session.execute(
            select(Document).where(Document.id == document_id, Document.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def create(
        self,
        user_id: str,
        original_filename: str,
        storage_url: str,
        mime_type: str,
        size_bytes: int | None,
    ) -> Document:
        document = Document(
            user_id=user_id,
            original_filename=original_filename,
            storage_url=storage_url,
            mime_type=mime_type,
            size_bytes=size_bytes,
            status=DocumentStatus.processing,
        )
        self.session.add(document)
        await self.session.flush()
        return document

    async def set_status(
        self,
        document: Document,
        status: DocumentStatus,
        error_message: str | None = None,
    ) -> Document:
        document.status = status
        document.error_message = error_message
        await self.session.flush()
        return document
