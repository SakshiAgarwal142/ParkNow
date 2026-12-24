
from flask_caching import Cache
from celery_app import celery

cache = Cache()
def init_celery(app):
    celery.conf.update(
        broker=app.config["CELERY_BROKER_URL"],
        backend=app.config["CELERY_RESULT_BACKEND"],
        timezone='Asia/Kolkata',
        enable_utc=True,
        task_serializer='json',
        result_serializer='json',
        accept_content=['json']
    )

    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask


