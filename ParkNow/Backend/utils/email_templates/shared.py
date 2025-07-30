def EMAIL_HEADER(title="🚗 ParkNow"):
    return f"""
<div style="background: linear-gradient(to right, #004d99, #0077cc); padding: 24px; text-align: center; color: white; border-radius: 12px 12px 0 0;">
  <h1 style="margin: 0; font-size: 26px; font-family: 'Segoe UI', sans-serif;">{title}</h1>
  <p style="margin: 8px 0 0; font-style: italic; font-size: 14px;">Smart Parking. Seamless Experience.</p>
</div>
<div style="padding: 24px; font-family: 'Segoe UI', sans-serif; font-size: 16px; color: #333;">
"""

def EMAIL_FOOTER():
    return """
</div>
<div style="background-color: #e9f0f7; text-align: center; font-size: 12px; color: #555; padding: 16px; border-top: 1px solid #ccc; border-radius: 0 0 12px 12px;">
  🚗 ParkNow · Chennai, India<br>
  Need help? Reply to this mail or <a href="mailto:support@parknow.in" style="color: #004d99; text-decoration: none;">contact support</a>.<br><br>
  <a href="https://linkedin.com" style="margin: 0 8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/174/174857.png" width="20" alt="LinkedIn">
  </a>
  <a href="https://github.com" style="margin: 0 8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/733/733553.png" width="20" alt="GitHub">
  </a>
  <a href="https://instagram.com" style="margin: 0 8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/1384/1384063.png" width="20" alt="Instagram">
  </a>
</div>
"""