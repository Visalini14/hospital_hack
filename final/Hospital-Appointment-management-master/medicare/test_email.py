import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Email configuration
SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
EMAIL_USERNAME = os.getenv('EMAIL_USERNAME', 'your-email@gmail.com')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD', 'your-app-password')
EMAIL_FROM_NAME = os.getenv('EMAIL_FROM_NAME', 'MediCare Hospital')

def test_email_configuration():
    """Test if email configuration is working"""
    
    # Check if credentials are configured
    if EMAIL_USERNAME == 'your-email@gmail.com' or EMAIL_PASSWORD == 'your-app-password':
        print("❌ Email credentials not configured!")
        print("Please update .env file with your actual email credentials.")
        print("See EMAIL_SETUP.md for instructions.")
        return False
    
    try:
        print("🔧 Testing email configuration...")
        print(f"SMTP Server: {SMTP_SERVER}:{SMTP_PORT}")
        print(f"Username: {EMAIL_USERNAME}")
        print(f"From Name: {EMAIL_FROM_NAME}")
        
        # Test SMTP connection
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_USERNAME, EMAIL_PASSWORD)
        server.quit()
        
        print("✅ Email configuration test successful!")
        print("📧 Email notifications are ready to use.")
        return True
        
    except Exception as e:
        print(f"❌ Email configuration test failed: {str(e)}")
        print("\n🔍 Troubleshooting tips:")
        print("1. Make sure you're using Gmail App Password, not regular password")
        print("2. Enable 2-Step Verification in Gmail first")
        print("3. Check your internet connection")
        print("4. Verify .env file configuration")
        return False

def send_test_email():
    """Send a test email to verify functionality"""
    test_email = input("\nEnter email address to send test email (or press Enter to skip): ").strip()
    
    if not test_email:
        print("Test email skipped.")
        return
    
    try:
        # Create test message
        msg = MIMEMultipart()
        msg['From'] = f"{EMAIL_FROM_NAME} <{EMAIL_USERNAME}>"
        msg['To'] = test_email
        msg['Subject'] = "Test Email - MediCare Hospital System"
        
        email_body = f"""
Dear User,

This is a test email from the MediCare Hospital appointment management system.

If you received this email, the email notification system is working correctly! 🎉

📧 System Information:
━━━━━━━━━━━━━━━━━━━━━━━━━
• SMTP Server: {SMTP_SERVER}
• From: {EMAIL_FROM_NAME}
• Status: Email notifications active

The system will now automatically send emails when:
✅ Receptionists confirm appointments
✅ Appointments are rescheduled

Best regards,
MediCare Hospital Team
━━━━━━━━━━━━━━━━━━━━━━━━━

This is a test message from the appointment management system.
"""
        
        msg.attach(MIMEText(email_body, 'plain', 'utf-8'))
        
        # Send email
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_USERNAME, EMAIL_PASSWORD)
        text = msg.as_string()
        server.sendmail(EMAIL_USERNAME, test_email, text)
        server.quit()
        
        print(f"✅ Test email sent successfully to {test_email}")
        print("📧 Check your inbox (and spam folder) for the test email.")
        
    except Exception as e:
        print(f"❌ Failed to send test email: {str(e)}")

if __name__ == "__main__":
    print("🏥 MediCare Hospital - Email Configuration Test")
    print("=" * 50)
    
    if test_email_configuration():
        send_test_email()
    
    print("\n✨ Email system setup complete!")
    print("📋 Next steps:")
    print("1. Start the Flask application: python app.py")
    print("2. Login as receptionist: reception@example.com / password")  
    print("3. Confirm appointments to trigger email notifications")