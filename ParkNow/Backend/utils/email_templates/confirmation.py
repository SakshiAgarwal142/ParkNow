from utils.email_templates.shared import EMAIL_HEADER, EMAIL_FOOTER

def signup_confirmation(user):
    subject = "👋 Welcome to ParkNow!"
    body = f"""
Hi {user.full_name},

Welcome to ParkNow — your smart way to find parking in seconds!

✅ Account created  
👤 Username: {user.username}  
📧 Email: {user.email}  

Book your first spot today!
    """
    html = f"""
{EMAIL_HEADER()}
<h2>👋 Welcome to ParkNow!</h2>
<p>Hi <strong>{user.full_name}</strong>,</p>
<p>We’re excited to have you onboard.</p>
<ul>
  <li><strong>Username:</strong> {user.username}</li>
  <li><strong>Email:</strong> {user.email}</li>
</ul>
{EMAIL_FOOTER()}
    """
    return subject, body.strip(), html.strip()


def booking_confirmation(user, spot, reservation):
    subject = "🅿️ ParkNow Booking Confirmation"
    body = f"""
Hi {user.full_name},

Your parking spot is confirmed.

🅿️ Spot: {spot.spot_number}  
📍 Location: {spot.lot.prime_location_name}  
💳 Cost: ₹{reservation.parking_cost}  

Thank you for choosing ParkNow!
    """
    html = f"""
{EMAIL_HEADER("✅ Booking Confirmed!")}
<p><strong>Name:</strong> {user.full_name}</p>
<p><strong>Spot:</strong> {spot.spot_number}</p>
<p><strong>Location:</strong> {spot.lot.prime_location_name}</p>
<p><strong>Cost:</strong> ₹{reservation.parking_cost}</p>
{EMAIL_FOOTER()}
    """
    return subject, body.strip(), html.strip()
