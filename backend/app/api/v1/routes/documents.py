from fastapi import APIRouter, UploadFile, status

from app.schemas.documents import DocumentCreateResponse, DocumentStatusResponse
from app.services.document_service import DocumentService

router = APIRouter()


@router.post("", response_model=DocumentCreateResponse, status_code=status.HTTP_202_ACCEPTED)
async def create_document(file: UploadFile) -> DocumentCreateResponse:
    service = DocumentService()
    return await service.enqueue_document(file)


@router.get("/{document_id}/status", response_model=DocumentStatusResponse)
async def get_document_status(document_id: str) -> DocumentStatusResponse:
    service = DocumentService()
    return await service.get_status(document_id)
