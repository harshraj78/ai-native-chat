from app.workers.celery_app import celery_app


@celery_app.task(name="documents.ingest")
def ingest_document(document_id: str) -> str:
    # Next step: call IngestionChain from an async runner and persist status transitions.
    return document_id
