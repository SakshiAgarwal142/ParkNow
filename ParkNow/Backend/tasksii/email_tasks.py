# from flask_mail import Message
# from mail_config import mail
# from celery_app import celery
# from flask import current_app

# @celery.task(name='tasks.email_tasks.send_async_email')
# def send_async_email(subject, recipients, body_text, body_html=None):
#     print("📧 Sending email to", recipients)
#     with current_app.app_context():
#         msg = Message(subject=subject, recipients=recipients, body=body_text)
        
#         if body_html:
#             msg.html = body_html
        
#         mail.send(msg)

