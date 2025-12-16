from app.celery_app import celery_app
import time


@celery_app.task(
    bind=True,
    autoretry_for=(Exception,),
    retry_kwargs={"max_retries": 3, "countdown": 5},
)
def add(self, x, y):
    return x + y


@celery_app.task
def long_task(seconds: int):
    time.sleep(seconds)
    return f"Finished after {seconds} seconds"
