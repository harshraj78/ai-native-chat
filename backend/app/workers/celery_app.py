from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "ai_native_chat",
    broker=settings.redis_url,
    backend=settings.redis_url,
)
