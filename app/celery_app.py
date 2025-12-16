from celery import Celery
from settings import settings

celery_app = Celery(
    "worker",
    broker=settings.REDIS_DATABASE_URI,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)

celery_app.autodiscover_tasks(["app"])
