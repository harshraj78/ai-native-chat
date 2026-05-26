from langchain_openai import ChatOpenAI

from app.core.config import settings


def get_chat_model(streaming: bool = False) -> ChatOpenAI:
    return ChatOpenAI(
        api_key=settings.openai_api_key,
        model=settings.openai_chat_model,
        streaming=streaming,
    )
