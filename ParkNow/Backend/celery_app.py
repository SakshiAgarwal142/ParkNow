
# from celery import Celery

# def make_celery():
#     celery = Celery(
#         "ParkNow",
#         broker='redis://localhost:6379/0',
#         backend='redis://localhost:6379/0',
#     )
#     celery.config_from_object('celery_config')  # ✅ Load config from separate file
#     celery.autodiscover_tasks(['tasks.email_tasks', 'tasks.reminder'])

#     return celery

# celery = make_celery()
# from celery_config import *

# from tasks.reminder import send_daily_reminder

from celery import Celery

def make_celery():
    celery = Celery('ParkNow')
    celery.conf.update(
        broker_url='redis://localhost:6379/0',
        result_backend='redis://localhost:6379/0',
        timezone='Asia/Kolkata',
        enable_utc=False,
    )
    celery.config_from_object('celery_config')

    return celery
celery = make_celery()
import tasks

# ✅ This is what Celery will import when you use -A
# celery = make_celery()
# import tasks
# from celery import Celery




 
    # celery.conf.beat_schedule = {
    #     'print-every-15-seconds': {
    #         'task': 'tasks.print_hello',
    #         'schedule': 15.0, 
    #     },
    #     'daily-reminder': {
    #         'task': 'tasks.send_daily_reminder',
    #         'schedule': 30.0,  
    #     },
    #     'monthly-report': {
    #         'task': 'tasks.send_monthly_report',
    #         'schedule': 60.0,  
    #     },
    # }
# celery = Celery('ParkNow')
# celery.conf.update(
#     broker_url='redis://localhost:6379/0',
#     result_backend='redis://localhost:6379/0',
#     timezone='Asia/Kolkata',
#     enable_utc=False,
# )

# import tasks
# celery.conf.beat_schedule = {
#     'print-every-15-seconds': {
#         'task': 'tasks.print_hello',
#         'schedule': 15.0, 
#     },
#      'daily-reminder': {
#         'task': 'tasks.send_daily_reminder',
#         'schedule': 2.0,  
#     },
#     'monthly-report': {
#         'task': 'tasks.send_monthly_report',
#         'schedule': 1.0,  
#     },
# }

# from celery import Celery
# from celery.schedules import crontab

# celery = Celery('ParkNow')
# celery.conf.update(
#     broker_url='redis://localhost:6379/0',
#     result_backend='redis://localhost:6379/0',
#     timezone='Asia/Kolkata',
#     enable_utc=False,
# )

# celery.conf.beat_schedule = {
#     'print-every-15-seconds': {
#         'task': 'tasks.print_hello',
#         'schedule': 15.0,  # seconds
#     },
#      'daily-reminder': {
#         'task': 'tasks.send_daily_reminder',
#         'schedule': crontab(minute='*/1'),  # 🔁 every 1 minute for testing
#     },
#     'monthly-report': {
#         'task': 'tasks.send_monthly_report',
#         'schedule': crontab(minute='*/5'),  # 🔁 every 5 minutes for testing
#     },
# }




# from celery import Celery
# def make_celery():
#     celery = Celery(
#         "ParkNow",
#         broker='redis://localhost:6379/0',
#         backend='redis://localhost:6379/0',
#     )
#     celery.conf.timezone = 'Asia/Kolkata'
#     celery.conf.task_serializer = 'json'
#     celery.conf.result_serializer = 'json'
#     celery.conf.accept_content = ['json']
#     celery.config_from_object('celery_config')
#     # celery.autodiscover_tasks(['tasks.email_tasks', 'tasks.reminder'])
#     return celery

# celery = make_celery()



# from celery_config import *
# import tasks.email_tasks
# import tasks.reminder



# from celery import Celery
# celery = Celery("ParkNow")

# def init_celery(app):
#     celery.conf.update(
#         broker=app.config["CELERY_BROKER_URL"],
#         backend=app.config["CELERY_RESULT_BACKEND"],
#         timezone='Asia/Kolkata',
#         enable_utc=True,
#         task_serializer='json',
#         result_serializer='json',
#         accept_content=['json']
#     )

#     class ContextTask(celery.Task):
#         def __call__(self, *args, **kwargs):
#             with app.app_context():
#                 return self.run(*args, **kwargs)

#     celery.Task = ContextTask
#     return celery


# from celery import Celery
# from app import create_app
# from flask import Flask
# from model import db 

# def make_celery(app: Flask):
#     celery = Celery(
#         'ParkNow',
#         broker=app.config['CELERY_BROKER_URL'],
#         backend=app.config['CELERY_RESULT_BACKEND']
#     )

#     # Update Celery config from Flask config
#     celery.conf.update({
#         'timezone': 'Asia/Kolkata',
#         'enable_utc': True,
#         'task_serializer': 'json',
#         'result_serializer': 'json',
#         'accept_content': ['json']
#     })

#     # Enable Flask app context for each task
#     class ContextTask(celery.Task):
#         def __call__(self, *args, **kwargs):
#             with app.app_context():
#                 return self.run(*args, **kwargs)

#     celery.Task = ContextTask
#     return celery

# flask_app = create_app()  
# celery = make_celery(flask_app)