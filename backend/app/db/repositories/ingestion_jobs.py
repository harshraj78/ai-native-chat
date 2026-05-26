from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.ingestion_job import IngestionJob, IngestionJobStatus


class IngestionJobRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create_queued(self, document_id: str) -> IngestionJob:
        job = IngestionJob(document_id=document_id, status=IngestionJobStatus.queued)
        self.session.add(job)
        await self.session.flush()
        return job
