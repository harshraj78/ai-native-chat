from typing import Annotated

from fastapi import APIRouter, Depends, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import CurrentUser, get_current_user
from app.db.repositories.documents import DocumentRepository
from app.db.repositories.ingestion_jobs import IngestionJobRepository
from app.db.session import get_session
from app.schemas.documents import DocumentCreateResponse, DocumentStatusResponse
from app.services.document_service import DocumentService

router = APIRouter()


@router.post("", response_model=DocumentCreateResponse, status_code=status.HTTP_202_ACCEPTED)
async def create_document(
    file: UploadFile,
    user: Annotated[CurrentUser, Depends(get_current_user)],
    session: Annotated[AsyncSession, Depends(get_session)],
) -> DocumentCreateResponse:
    service = DocumentService(
        documents=DocumentRepository(session),
        ingestion_jobs=IngestionJobRepository(session),
    )
    response = await service.enqueue_document(file=file, user=user)
    await session.commit()
    return response


@router.get("/{document_id}/status", response_model=DocumentStatusResponse)
async def get_document_status(
    document_id: str,
    user: Annotated[CurrentUser, Depends(get_current_user)],
    session: Annotated[AsyncSession, Depends(get_session)],
) -> DocumentStatusResponse:
    service = DocumentService(
        documents=DocumentRepository(session),
        ingestion_jobs=IngestionJobRepository(session),
    )
    return await service.get_status(document_id=document_id, user=user)
