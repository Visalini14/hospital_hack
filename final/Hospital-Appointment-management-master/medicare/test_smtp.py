import os
import smtplib  
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
EMAIL_USERNAME = os.getenv('EMAIL_USERNAME')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')

print("🔍 Direct email test...")
print(f"SMTP_SERVER: {SMTP_SERVER}")
print(f"SMTP_PORT: {SMTP_PORT}")
print(f"EMAIL_USERNAME: {EMAIL_USERNAME}")
print(f"EMAIL_PASSWORD: {'***' if EMAIL_PASSWORD else 'None'}")
print()

try:
    print("🔗 Attempting SMTP connection...")
    if SMTP_PORT == 465:
        print("📡 Using SSL connection...")
        server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
    else:
        print("📡 Using TLS connection...")  
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
    
    print("🔑 Attempting login...")
    server.login(EMAIL_USERNAME, EMAIL_PASSWORD)
    server.quit()
    print("✅ Email connection SUCCESSFUL!")
    print("❓ This means emails should work, but console notification should appear only if SMTP fails.")
    
except Exception as e:
    print("=" * 80)
    print("🚨 EMAIL CONNECTION FAILED - THIS SHOULD TRIGGER CONSOLE NOTIFICATION")
    print("=" * 80)
    print(f"📧 Error: {str(e)}")
    print("=" * 80)
    print("✅ This error means console notifications should appear in the main app!")
    print("=" * 80)