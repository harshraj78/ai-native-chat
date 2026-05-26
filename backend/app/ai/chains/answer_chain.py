from collections.abc import AsyncIterator


class AnswerChain:
    async def stream(self, question: str) -> AsyncIterator[str]:
        # Placeholder until retrieval, memory, and OpenAI streaming are wired.
        # Keeping this isolated lets API contracts stabilize before model calls.
        yield f"Received: {question}"
