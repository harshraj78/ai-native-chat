class RetrievalChain:
    async def retrieve(self, question: str, document_id: str | None = None) -> list[dict]:
        # Next step: rewrite query, retrieve from Pinecone, optionally rerank.
        _ = question
        _ = document_id
        return []
