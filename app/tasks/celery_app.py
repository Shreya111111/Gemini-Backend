from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "gemini_backend",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=["app.tasks.gemini_tasks"]
)