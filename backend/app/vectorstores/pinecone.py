from pinecone import Pinecone

from app.core.config import settings


class PineconeVectorStore:
    def __init__(self) -> None:
        self._client = Pinecone(api_key=settings.pinecone_api_key)
        self._index = self._client.Index(settings.pinecone_index_name)

    async def upsert_chunks(self, vectors: list[dict]) -> None:
        # Pinecone SDK is sync today; run in a worker thread when used from async routes.
        self._index.upsert(vectors=vectors)

    async def delete_document(self, document_id: str) -> None:
        self._index.delete(filter={"document_id": document_id})
