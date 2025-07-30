
# from celery.schedules import crontab

# celery.beat_schedule = {
#     "send-daily-reminder": {
#         "task": "tasks.reminder.send_daily_reminder",
#         # "schedule": crontab(hour=22, minute=50),  # for testing set to near current time
#         "schedule": crontab(minute="*/1"),  # Run every minute (FOR TESTING ONLY)
#     }
# }
# from tasks.reminder import send_daily_reminder
# from celery.schedules import schedule
# CELERY_BEAT_SCHEDULE = {
#     'send-daily-reminder': {
#         'task': 'tasks.reminder.send_daily_reminder',
#         'schedule': schedule(10.0),  # every 10 seconds for testing
#     }
# }

# from celery.schedules import crontab

# CELERY_BEAT_SCHEDULE = {
#     'daily-reminder': {
#         'task': 'tasks.send_daily_reminder',
#         'schedule': crontab(hour=18, minute=0),  # 🔔 Every day at 6 PM UTC
#     },
#     'monthly-report': {
#         'task': 'tasks.send_monthly_report',
#         'schedule': crontab(day_of_month=1, hour=8, minute=0),  # 📊 1st day of month at 8 AM
#     },
# }

from celery.schedules import crontab

beat_schedule = {
    #Daily Reminder (Every day at 6:00 PM IST) 
    'daily-reminder': {
        'task': 'tasks.send_daily_reminder',
        'schedule': crontab(hour=18, minute=0),  # 6:00 PM IST
    },

    # b. Monthly Report (1st day of every month at 10:00 AM IST) 
    'monthly-report': {
        'task': 'tasks.send_monthly_report',
        'schedule': crontab(day_of_month=1, hour=10, minute=0),  # 1st of month, 10 AM
    },

    #  Daily reminder 
    'test-daily-reminder': {
        'task': 'tasks.send_daily_reminder',
        'schedule': crontab(hour=18, minute=1),  # 6:00 PM IST
    },

    #  Monthly report every 30 seconds
    'test-monthly-report': {
        'task': 'tasks.send_monthly_report',
         'schedule': crontab(hour=18, minute=2),  # 6:00 PM IST
    },

    # # 🔔 Notify User Signup 
    # 'notify-user-signup': {
    #     'task': 'tasks.notify_new_user',
    #     'schedule': crontab(hour=18, minute=3),  # 6:00 PM IST
    #     'args': (1,)  # test user_id
    # },

    # # 🔔 Notify Reservation 
    # 'notify-reservation': {
    #     'task': 'tasks.notify_reservation',
    #     'schedule': crontab(hour=18, minute=4),  # 6:00 PM IST
    #     'args': (1,)  # test reservation_id
    # },

    # # 🔔 Notify New Lot 
    # 'notify-new-lot': {
    #     'task': 'tasks.notify_new_lot',
    #   'schedule': crontab(hour=18, minute=5),  # 6:00 PM IST
    #     'args': (1,)  # test lot_id
    # },

    # ⚙️ c. Export CSV
    'run-export-csv': {
        'task': 'tasks.export_parking_history_csv',
        'schedule': crontab(hour=18, minute=6),  # 6:00 PM IST
        'args': (1,)  
    },
    
}

#  # ✅ use standalone celery app
# beat_schedule = {
    
#     'daily-reminder': {
#         'task': 'tasks.send_daily_reminder',
#         'schedule': 180.0,  
#     },
#     'monthly-report': {
#         'task': 'tasks.send_monthly_report',
#         'schedule': 180.0,  
#     },
#      'run-daily-reminder': {
#         'task': 'tasks.send_daily_reminder',
#         'schedule': 15.0  # Every 15 seconds
#     },
#     'run-monthly-report': {
#         'task': 'tasks.send_monthly_report',
#         'schedule': 15.0
#     },
#     'notify-user-signup': {
#         'task': 'tasks.notify_new_user',
#         'schedule': 15.0,
#         'args': (1,)  # TEST user_id # type: ignore
#     },
#     'notify-reservation': {
#         'task': 'tasks.notify_reservation',
#         'schedule': 15.0,
#         'args': (1,)  # TEST reservation_id # type: ignore
#     },
#     'notify-new-lot': {
#         'task': 'tasks.notify_new_lot',
#         'schedule': 8900.0,
#         'args': (1,)  # TEST lot_id # type: ignore
#     },
#     'run-export-csv': {
#         'task': 'tasks.export_parking_history_csv',
#         'schedule': 15.0,
#         'args': (1,)  # TEST user_id # type: ignore
#     }
# }

# timezone = 'Asia/Kolkata'
# task_serializer = 'json'
# result_serializer = 'json'
# accept_content = ['json']

# from celery.schedules import crontab
# from celery_app import celery  # ✅ use standalone celery app

# celery.conf.beat_schedule = {
#     'send-daily-reminder': {
#         'task': 'tasks.reminder.send_daily_reminder',
#         'schedule': 86400.0,
#     },
#     'send-monthly-report': {
#         'task': 'tasks.reminder.send_monthly_report',
#         'schedule': 2592000.0,
#     }
# }




# # In one terminal: start Celery worker
# celery -A celery_config.celery worker --loglevel=info

# # In another terminal: start Celery beat scheduler
# celery -A celery_config.celery beat --loglevel=info
