class ConversationMemory:
    async def load_context(self, chat_id: str) -> str:
        # Next step: load recent messages plus optional summary from PostgreSQL.
        _ = chat_id
        return ""
