import sys
import time
sys.path.append('.')

from app import send_appointment_email

print("🧪 Testing email notification system...")
print("This will trigger the same email function that runs when appointments are confirmed.")
print()

# Test the email notification function directly
send_appointment_email(
    patient_email="visaliniganesh@gmail.com",
    patient_name="Test Patient",
    doctor_name="Dr. Test Doctor", 
    appointment_date="2026-02-24",
    appointment_time="10:00 AM",
    status="Confirmed"
)

print("⏳ Waiting for async email function to complete...")
time.sleep(3)  # Wait for async thread to complete

print("✅ Email notification test completed!")
print("If you don't see a large email notification above, there might be an issue.")