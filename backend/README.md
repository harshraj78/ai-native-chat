# AI-Native Chat Python Backend

This service is the migration target for the AI/RAG backend. It is intentionally
introduced beside the existing Next.js app so the frontend can keep working
while document ingestion, retrieval, streaming chat, and vector lifecycle logic
move into Python incrementally.

## Scope

- FastAPI HTTP API
- Pydantic request and response contracts
- SQLAlchemy-ready service boundaries
- LangChain pipeline boundaries for ingestion, retrieval, answering, citations,
  and memory
- Pinecone vector lifecycle abstraction
- Background worker-ready document ingestion design

## Local Development

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000
```

## First Migration Path

1. Wire the Next.js upload flow to `POST /api/v1/documents`.
2. Move PDF parsing, chunking, embeddings, and Pinecone upsert into
   `app.services.ingestion_service`.
3. Wire the chat UI to `POST /api/v1/chats/{chat_id}/stream`.
4. Move chat persistence and citation storage into the Python backend.
