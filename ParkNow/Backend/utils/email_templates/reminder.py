
from utils.email_templates.shared import EMAIL_HEADER, EMAIL_FOOTER


def daily_reminder_email(user, reservation):
    subject = "⏰ Reminder: Your ParkNow Spot is Reserved"
    
    body = f"""
Hi {user.full_name},

Just a reminder that you have an upcoming parking reservation.

✨ Location: {reservation.parking_spot.parking_lot.prime_location_name}
🔐 Spot No.: {reservation.parking_spot.spot_number}
⏰ Time: {reservation.parking_timestamp.strftime('%Y-%m-%d %H:%M')}

Happy parking!
- ParkNow Team
    """

    html = f"""
{EMAIL_HEADER("\u23f0 Reminder: Spot Reserved")}
<p>Hi <strong>{user.full_name}</strong>,</p>
<p>This is your reservation reminder. Your parking spot is booked and waiting for you!</p>
<ul>
  <li><strong>🌟 Location:</strong> {reservation.parking_spot.parking_lot.prime_location_name}</li>
  <li><strong>🔐 Spot No.:</strong> {reservation.parking_spot.spot_number}</li>
  <li><strong>⏰ Time:</strong> {reservation.parking_timestamp.strftime('%A, %d %B %Y %I:%M %p')}</li>
  <li><strong>💼 Status:</strong> {reservation.status.title()}</li>
</ul>
<p>Need to make changes? You can update or cancel directly from your dashboard.</p>
<p>Thanks for choosing ParkNow 🚗</p>
{EMAIL_FOOTER()}
    """
    return subject, body, html

def monthly_report_email(user, reservation_count):
    subject = f"📊 Your ParkNow Report is Ready ({user.full_name})"

    body = f"""
Hi {user.full_name},

Here's your parking activity summary:

✅ Total Reservations: {reservation_count}
📅 Monthly Activity Period: Last 30 days
✉️ Email: {user.email}

Your CSV report is attached for full details.
Cheers,
ParkNow
    """

    html = f"""
{EMAIL_HEADER("📊 Monthly Usage Report")}
<p>Hello <strong>{user.full_name}</strong>,</p>
<p>Here’s what you’ve been up to this past month:</p>
<ul>
  <li><strong>📅 Reservations:</strong> {reservation_count}</li>
  <li><strong>📧 Email:</strong> {user.email}</li>
</ul>
<div style="margin: 20px 0;">
  <a href="http://localhost:5173/login" style="background-color: #1e88e5; color: white; padding: 12px 20px; border-radius: 6px; text-decoration: none;">
    🔧 View Dashboard
  </a>
</div>
<p>Your CSV report is attached with complete reservation details. Keep parking smart with ParkNow!</p>
{EMAIL_FOOTER()}
    """
    return subject, body, html


# def daily_reminder_email(user, reservation):
#     subject = "⏰ ParkNow Reminder: Your Spot is Reserved"

#     body = f"""
# Hi {user.full_name},

# This is a reminder that you have an active parking reservation.

# 🔒 Spot ID: {reservation.spot_id}  
# 📅 Time: {reservation.parking_timestamp.strftime('%Y-%m-%d %H:%M')}  
#     """

#     html = f"""
# {EMAIL_HEADER("⏰ Reservation Reminder")}
# <tr>
#   <td style="font-size: 16px; color: #333;">
#     <p>Hi <strong>{user.full_name}</strong>,</p>
#     <p>This is a quick reminder that your parking spot is booked and ready for you.</p>
#     <ul>
#       <li><strong>Spot ID:</strong> {reservation.spot_id}</li>
#       <li><strong>Time:</strong> {reservation.parking_timestamp.strftime('%Y-%m-%d %H:%M')}</li>
#     </ul>
#     <p>Thank you for choosing ParkNow.</p>
#   </td>
# </tr>
# {EMAIL_FOOTER()}
#     """
#     return subject, body, html



# def monthly_report_email(user, reservation_count):
#     subject = f"📊 Your ParkNow Monthly Report – {datetime.utcnow().strftime('%B %Y')}"

#     body = f"""
# Hi {user.full_name},

# Your monthly report is ready!

# 📈 Total Reservations: {reservation_count}  
# 📎 Report attached as CSV
#     """

#     html = f"""
# {EMAIL_HEADER("📊 Monthly Activity Summary")}
# <tr>
#   <td style="font-size: 16px; color: #333;">
#     <p>Hi <strong>{user.full_name}</strong>,</p>
#     <p>Here is your usage summary for <strong>{datetime.utcnow().strftime('%B %Y')}</strong>.</p>
#     <ul>
#       <li><strong>Total Reservations:</strong> {reservation_count}</li>
#       <li><strong>Email:</strong> {user.email}</li>
#     </ul>
#     <p>We’ve attached your full CSV report with all reservation details.</p>
#     <div style="margin: 20px 0;">
#       <a href="http://localhost:5173/login" style="background-color: #2F80ED; color: #fff; padding: 12px 24px; border-radius: 5px; text-decoration: none; display: inline-block;">
#         View Dashboard
#       </a>
#     </div>
#     <p>Thank you for using ParkNow!</p>
#   </td>
# </tr>
# {EMAIL_FOOTER()}
#     """
#     return subject, body, html

# def daily_reminder_email(user, reservation):
#     subject = "⏰ ParkNow Reminder: Your Spot is Reserved"
#     body = f"""
# Hi {user.full_name},

# This is a reminder that you have an active parking reservation.

# 🔒 Spot ID: {reservation.spot_id}  
# 📅 Time: {reservation.parking_timestamp.strftime('%Y-%m-%d %H:%M')}  

# Thanks for using ParkNow!
#     """.strip()

#     html = f"""
# {EMAIL_HEADER("⏰ Reminder: Reservation Confirmed")}
# <p>Hi <strong>{user.full_name}</strong>,</p>
# <p>This is a reminder that you have an active reservation scheduled.</p>
# <ul>
#   <li><strong>Spot ID:</strong> {reservation.spot_id}</li>
#   <li><strong>Time:</strong> {reservation.parking_timestamp.strftime('%Y-%m-%d %H:%M')}</li>
# </ul>
# {EMAIL_FOOTER()}
#     """
#     return subject, body, html


# def monthly_report_email(user, reservation_count):
#     subject = "📊 ParkNow Monthly Report"
#     body = f"""
# Hi {user.full_name},

# Here’s your usage summary for the month:

# 🧾 Total Reservations: {reservation_count}  
# 👤 Account: {user.email}  

# The full report is attached as a CSV.

# Thanks for using ParkNow!
#     """.strip()


#     html = f"""
# {EMAIL_HEADER("📊 Monthly Usage Summary")}
# <p>Hi <strong>{user.full_name}</strong>,</p>
# <p>Here’s your activity overview:</p>
# <ul>
#   <li><strong>Total Reservations:</strong> {reservation_count}</li>
#   <li><strong>Email:</strong> {user.email}</li>
# </ul>
# <p>Your detailed CSV report is attached.</p>
# {EMAIL_FOOTER()}
#     """
#     return subject, body, html
