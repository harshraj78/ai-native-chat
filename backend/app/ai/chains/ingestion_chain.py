class IngestionChain:
    async def run(self, document_id: str) -> None:
        # Next step: extract pages, split chunks, embed, and upsert vectors.
        _ = document_id
