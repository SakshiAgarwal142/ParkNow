# tasks.py

import csv, logging, requests
from io import StringIO
from datetime import datetime, timedelta

from model import User, Reservation, ParkingSpot, ParkingLot
# from celery import current_app as celery
# from app import create_app
from flask_mail import Message
from mail import mail
from celery_app import celery

from utils.email_templates.reminder import daily_reminder_email, monthly_report_email
from utils.email_templates.confirmation import booking_confirmation
from utils.email_templates.cancellation import cancellation_email
from utils.formatting.jinja_utils import roles_list, format_report


logger = logging.getLogger(__name__)

# 🔗 Google Chat Webhook
WEBHOOK_URL = "https://chat.googleapis.com/v1/spaces/AAQAORS_tRQ/messages?key=AIzaSyDdI0hCZtE6vySjMm-WEfRq3CPzqKqqsHI&token=33GmfEW0SceJtzyTMljjtIq1ej7j4n0dCgS7BK92EZI"

def send_webhook(message: str):
    try:
        response = requests.post(WEBHOOK_URL, json={"text": message})
        if response.status_code == 200:
            logger.info("📣 Webhook sent successfully.")
        else:
            logger.warning(f"⚠️ Webhook failed: {response.status_code}")
    except Exception as e:
        logger.error(f"❌ Webhook network error: {e}")

# 🎟 New User Signup
@celery.task
def notify_new_user(user_id):
    from app import create_app
    app = create_app()
    with app.app_context():
        u = User.query.get(user_id)
        if u:
            send_webhook(f"👤 New User Signed Up: {u.full_name} ({u.email})")    


@celery.task
def notify_reservation_confirmation(reservation_id):
    from app import create_app
    app = create_app()

    with app.app_context():
        r = Reservation.query.get(reservation_id)
        user = User.query.get(r.user_id)
        spot = ParkingSpot.query.get(r.spot_id)
        lot = ParkingLot.query.get(spot.lot_id) if spot else None

        if user and r:
            send_webhook(
                f"✅ New Reservation:\nUser: {user.full_name}\nSpot: {spot.spot_number if spot else 'N/A'}\nLot: {lot.prime_location_name if lot else 'N/A'}\nTime: {r.parking_timestamp.strftime('%Y-%m-%d %H:%M')}"
            )
@celery.task
def notify_new_parking_lot(lot_id):
    from app import create_app
    app = create_app()

    with app.app_context():
        lot = ParkingLot.query.get(lot_id)
        if lot:
            send_webhook(
                f"🆕 New Parking Lot Created:\n📍 {lot.prime_location_name}\n📫 {lot.address}, {lot.pin_code}"
            )            
# 📤 CSV Export Notification
@celery.task
def notify_csv_export(current_user):
    from app import create_app
    app = create_app()
    with app.app_context():
        user = User.query.get(current_user)
        if user:
            send_webhook(f"📤 CSV Export Completed for {user.full_name} ({user.email})")


# 1️⃣ DAILY REMINDER - every evening
@celery.task
def send_daily_reminder():
    print("🔔 Running Daily Reminder Job...")
    from app import create_app  # Import here to avoid circular imports
    app = create_app()
    with app.app_context():
        now = datetime.utcnow()
        upcoming = now + timedelta(hours=24)
        users = User.query.all()

        for user in users:
            upcoming_reservation = Reservation.query.filter(
                Reservation.user_id == user.id,
                Reservation.parking_timestamp <= upcoming,
                Reservation.status == 'active'
            ).first()

            if upcoming_reservation:
                subject, body, html = daily_reminder_email(user, upcoming_reservation)
                msg = Message(subject=subject, recipients=[user.email], body=body, html=html)

                try:
                    mail.send(msg)
                    print(f"✅ Email reminder sent to {user.email}")
                except Exception as e:
                    print(f"❌ Email failed for {user.email}: {e}")
            else:
                try:
                    message = {
                        "text": f"🅿️ Hey {user.full_name}, you haven't booked a parking spot today. Reserve now on ParkNow!"
                    }
                    response = requests.post(WEBHOOK_URL, json=message)
                    if response.status_code == 200:
                        print(f"📢 GChat reminder sent to {user.email}")
                    else:
                        print(f"⚠️ GChat failed for {user.email}: {response.status_code}")
                except Exception as e:
                    print(f"❌ GChat error for {user.email}: {e}")

               

# 2️⃣ MONTHLY REPORT - first of every month
@celery.task
def send_monthly_report():
    print("📊 Running Monthly Report Job...")
    from app import create_app  
    app = create_app()

    with app.app_context():
        users = User.query.all()

        for user in users:
            reservations = Reservation.query.filter_by(user_id=user.id).all()

            # Generate email HTML
            subject, body, html = monthly_report_email(user, len(reservations))

            # Create CSV
            si = StringIO()
            writer = csv.writer(si)
            writer.writerow(['Reservation ID', 'Spot Number', 'Lot Name', 'Cost', 'Status', 'Date'])

            for r in reservations:
                spot = ParkingSpot.query.get(r.spot_id)
                lot = ParkingLot.query.get(spot.lot_id) if spot else None
                writer.writerow([
                    r.id,
                    spot.spot_number if spot else "N/A",
                    lot.prime_location_name if lot else "N/A",
                    f"₹{r.parking_cost:.2f}" if r.parking_cost else "₹0.00",
                    r.status,
                    r.parking_timestamp.strftime("%Y-%m-%d %H:%M")
                ])

            msg = Message(subject=subject, recipients=[user.email], body=body, html=html)
            msg.attach(
                filename=f"ParkNow_Monthly_Report_{user.id}.csv",
                content_type="text/csv",
                data=si.getvalue()
            )

            try:
                mail.send(msg)
                print(f"✅ Monthly report sent to: {user.email}")

                # ✅ Webhook Notification
                try:
                    message = {
                        "text": f"📧 Monthly report emailed to {user.full_name} ({user.email})."
                    }
                    requests.post(WEBHOOK_URL, json=message)
                except Exception as e:
                    print(f"⚠️ Webhook error for {user.email}: {e}")

            except Exception as e:
                print(f"❌ Report failed for {user.email}: {e}")


# 3️⃣ USER EXPORT - async from dashboard

@celery.task
def export_parking_history_csv(user_id):
    print(f"📥 Exporting CSV for User#{user_id}")
    from app import create_app
    app = create_app()
    
    with app.app_context():
        user = User.query.get(user_id)
        if not user:
            return f"❌ User not found with ID: {user_id}"

        reservations = Reservation.query.filter_by(user_id=user_id).all()
        output = StringIO(newline='')
        writer = csv.writer(output)

        # Header
        writer.writerow(['Reservation ID', 'Spot Number', 'Lot Name', 'Vehicle No.', 'Status', 'Cost', 'Payment', 'Parking Time', 'Leaving Time'])

        for r in reservations:
            spot = ParkingSpot.query.get(r.spot_id)
            lot = ParkingLot.query.get(spot.lot_id) if spot else None

            writer.writerow([
                r.id,
                spot.spot_number if spot else "N/A",
                lot.prime_location_name if lot else "N/A",
                r.vehicle_number or "N/A",
                r.status,
                f"₹{r.parking_cost:.2f}" if r.parking_cost else "₹0.00",
                r.payment_status,
                r.parking_timestamp.strftime('%Y-%m-%d %H:%M:%S') if r.parking_timestamp else 'N/A',
                r.leaving_timestamp.strftime('%Y-%m-%d %H:%M:%S') if r.leaving_timestamp else 'N/A',
            ])
        # return output.getvalue() 

        # 📂 Save to static/exports/
        import os
        export_dir = os.path.join(app.root_path, 'static', 'exports')
        os.makedirs(export_dir, exist_ok=True)

        filename = f"user_{user_id}.csv"
        filepath = os.path.join(export_dir, filename)

        with open(filepath, 'w', newline='', encoding='utf-8') as f:
           f.write('\ufeff' + output.getvalue())

        print(f"✅ CSV saved to: {filepath}")
        send_webhook(f"📁 CSV Export ready for {user.full_name} ({user.email}) — File: {filename}")
        return f"/static/exports/{filename}"
    

@celery.task()
def send_async_email(subject, recipients, body_text, body_html=None):
    print("📧 Sending email to", recipients)
    from app import current_app
    with current_app.app_context():
        msg = Message(subject=subject, recipients=recipients, body=body_text)
        
        if body_html:
            msg.html = body_html
        
        mail.send(msg)



