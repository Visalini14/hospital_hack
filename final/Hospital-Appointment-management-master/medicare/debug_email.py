import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

# Email configuration
SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
EMAIL_USERNAME = os.getenv('EMAIL_USERNAME')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')
EMAIL_FROM_NAME = os.getenv('EMAIL_FROM_NAME', 'MediCare Hospital')

def test_direct_email():
    try:
        print("🔧 Testing direct email send...")
        print(f"SMTP: {SMTP_SERVER}:{SMTP_PORT}")
        print(f"From: {EMAIL_USERNAME}")
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = f"{EMAIL_FROM_NAME} <{EMAIL_USERNAME}>"
        msg['To'] = EMAIL_USERNAME  # Send to yourself for testing
        msg['Subject'] = "MediCare - Test Appointment Confirmation"
        
        email_body = f"""
Dear Test Patient,

Great news! Your appointment has been CONFIRMED.

📅 Appointment Details:
━━━━━━━━━━━━━━━━━━━━━━━━━
👨‍⚕️ Doctor: Dr. Test Doctor
📅 Date: 2026-02-24
🕐 Time: 10:00 AM
✅ Status: Confirmed

This is a test email from MediCare Hospital system.

Best regards,
MediCare Hospital Team
"""
        
        msg.attach(MIMEText(email_body, 'plain', 'utf-8'))
        
        print("📧 Connecting to SMTP server...")
        if SMTP_PORT == 465:
            # Use SSL for port 465
            server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
            print("🔐 Using SSL connection...")
        else:
            # Use TLS for port 587
            server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
            print("🔐 Starting TLS...")
            server.starttls()
        print("🔑 Logging in...")
        server.login(EMAIL_USERNAME, EMAIL_PASSWORD)
        print("📨 Sending email...")
        text = msg.as_string()
        server.sendmail(EMAIL_USERNAME, EMAIL_USERNAME, text)
        server.quit()
        
        print(f"✅ EMAIL SENT SUCCESSFULLY to {EMAIL_USERNAME}!")
        print("📧 Check your Gmail inbox (and spam folder)")
        
    except Exception as e:
        print(f"❌ EMAIL FAILED: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_direct_email()