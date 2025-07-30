
# import requests as request # type: ignore
# from flask_mail import Message
# from mail_config import mail
# from model import User, Reservation, ParkingSpot, ParkingLot
# from datetime import datetime, timedelta
# from utils.email_templates.reminder import daily_reminder_email, monthly_report_email
# from io import StringIO
# import csv
# import logging

# from celery_app import celery
# from app import create_app

# WEBHOOK_URL = "https://chat.googleapis.com/v1/spaces/AAQAORS_tRQ/messages?key=AIzaSyDdI0hCZtE6vySjMm-WEfRq3CPzqKqqsHI&token=33GmfEW0SceJtzyTMljjtIq1ej7j4n0dCgS7BK92EZI"

# logger = logging.getLogger(__name__)
# @celery.task
# def send_daily_reminder():
#     print("🔔 Running Daily Reminder Job...")
#     logger.info("✅ Daily reminder executed.")

#     app = create_app()
#     with app.app_context():
#         now = datetime.utcnow()
#         upcoming = now + timedelta(hours=24)
#         today = now.date()

#         users = User.query.all()

#         for user in users:
#             # 1️⃣ Check if the user has a reservation within next 24 hours (for email)
#             upcoming_reservation = Reservation.query.filter(
#                 Reservation.user_id == user.id,
#                 Reservation.parking_timestamp <= upcoming,
#                 Reservation.status == 'active'
#             ).first()

#             if upcoming_reservation:
#                 # ✅ Send Email Reminder
#                 subject, body, html = daily_reminder_email(user, upcoming_reservation)
#                 msg = Message(subject=subject, recipients=[user.email], body=body, html=html)

#                 try:
#                     from app import mail  # import mail here inside context
#                     mail.send(msg)
#                     print(f"✅ Email reminder sent to {user.email}")
#                 except Exception as e:
#                     print(f"❌ Failed to send email to {user.email}: {e}")
#             else:
#                 # 2️⃣ No reservation today – send Google Chat webhook reminder
#                 try:
#                     message = {
#                         "text": f"🅿️ Hi {user.full_name}, you haven’t booked a parking spot today. Reserve now on ParkNow!"
#                     }
#                     response = request.post(WEBHOOK_URL, json=message)

#                     if response.status_code == 200:
#                         print(f"📢 GChat reminder sent to {user.email}")
#                     else:
#                         print(f"⚠️ GChat send failed for {user.email}: {response.status_code} - {response.text}")
#                 except Exception as e:
#                     print(f"❌ Error sending GChat message to {user.email}: {e}")
# # @celery.task
# # def send_daily_reminder():
# #     print("🔔 Running Daily Reminder Job...")
# #     """Send daily reminders to users with upcoming or active reservations within next 24 hrs."""
# #     app = create_app()
# #     with app.app_context():
# #         now = datetime.utcnow()
# #         upcoming = now + timedelta(hours=24)

# #         # Fetch all active reservations within next 24 hrs
# #         reservations = Reservation.query.filter(
# #             Reservation.parking_timestamp <= upcoming,
# #             Reservation.status == 'active'
# #         ).all()

# #         for res in reservations:
# #             user = User.query.get(res.user_id)
# #             if not user:
# #                 continue

# #             subject, body, html = daily_reminder_email(user, res)
# #             msg = Message(subject=subject, recipients=[user.email], body=body, html=html)
# #             try:
# #                 mail.send(msg)
# #                 print(f"✅ Reminder sent to: {user.email}")
# #             except Exception as e:
# #                 print(f"❌ Failed to send reminder to {user.email}: {e}")


# @celery.task
# def send_monthly_report():
#     """Send monthly reservation summary + CSV report to all users."""
#     app = create_app()
#     with app.app_context():
#         users = User.query.all()

#         for user in users:
#             reservations = Reservation.query.filter_by(user_id=user.id).all()

#             # Generate email content
#             subject, body, html = monthly_report_email(user, len(reservations))

#             # Create CSV attachment
#             si = StringIO()
#             cw = csv.writer(si)
#             cw.writerow(['Reservation ID', 'Spot #', 'Lot Name', 'Cost', 'Status', 'Date'])

#             for r in reservations:
#                 spot = ParkingSpot.query.get(r.spot_id)
#                 lot = ParkingLot.query.get(spot.lot_id) if spot else None
#                 cw.writerow([
#                     r.id,
#                     spot.spot_number if spot else "N/A",
#                     lot.prime_location_name if lot else "N/A",
#                     f"₹{r.parking_cost:.2f}",
#                     r.status,
#                     r.parking_timestamp.strftime("%Y-%m-%d %H:%M")
#                 ])

#             msg = Message(subject=subject, recipients=[user.email], body=body, html=html)
#             msg.attach(
#                 filename=f"ParkNow_Monthly_Report_{user.id}.csv",
#                 content_type="text/csv",
#                 data=si.getvalue()
#             )

#             try:
#                 mail.send(msg)
#                 print(f"✅ Monthly report sent to: {user.email}")
#             except Exception as e:
#                 print(f"❌ Failed to send report to {user.email}: {e}")

