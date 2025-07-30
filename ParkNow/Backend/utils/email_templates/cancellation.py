from utils.email_templates.shared import EMAIL_HEADER, EMAIL_FOOTER

def cancellation_email(user, spot, reservation):
    subject = "❌ ParkNow Reservation Cancelled"
    body = f"""
Hi {user.full_name},

⚠️ Your reservation has been cancelled.

🅿️ Spot: {spot.spot_number}  
📍 Location: {spot.lot.prime_location_name}  
💳 Refunded: ₹{reservation.parking_cost}  
⏰ Time: {reservation.parking_timestamp.strftime('%Y-%m-%d %H:%M:%S')}

We hope to see you back soon!
    """
    html = f"""
{EMAIL_HEADER("❌ Reservation Cancelled")}
<p><strong>Name:</strong> {user.full_name}</p>
<p><strong>Spot:</strong> {spot.spot_number}</p>
<p><strong>Location:</strong> {spot.lot.prime_location_name}</p>
<p><strong>Refund:</strong> ₹{reservation.parking_cost}</p>
<p><strong>Cancelled At:</strong> {reservation.parking_timestamp.strftime('%Y-%m-%d %H:%M:%S')}</p>
{EMAIL_FOOTER()}
    """
    return subject, body.strip(), html.strip()
