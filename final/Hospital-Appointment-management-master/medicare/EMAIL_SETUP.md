# Email Notification Setup Guide

## ✅ Email Feature Implemented!

The system now automatically sends email notifications to patients when:
1. **Receptionist confirms an appointment** → Patient gets confirmation email
2. **Anyone reschedules an appointment** → Patient gets rescheduled appointment email

## 🔧 Setup Instructions

### Step 1: Configure Email Settings
1. Copy `.env.template` to `.env`:
   ```bash
   cp .env.template .env
   ```

2. Edit `.env` with your email credentials:
   ```env
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587
   EMAIL_USERNAME=your-email@gmail.com
   EMAIL_PASSWORD=your-app-password
   EMAIL_FROM_NAME=MediCare Hospital
   ```

### Step 2: Gmail Setup (Recommended)
1. **Enable 2-Step Verification** in your Gmail account
2. **Generate App Password**:
   - Gmail Settings → Security → 2-Step Verification → App passwords
   - Select "Mail" and generate password
   - Use this app password (not your regular Gmail password)

### Step 3: Test Email Configuration
1. Book a test appointment as a patient
2. Login as receptionist: `reception@example.com` / `password`
3. Confirm the appointment
4. Check if email was sent (check spam folder too)

## 📧 Email Templates

### Confirmation Email
- Subject: "Appointment Confirmed - MediCare Hospital"
- Includes patient name, doctor, date/time, instructions

### Rescheduled Email  
- Subject: "Appointment Rescheduled - MediCare Hospital"
- Includes updated appointment details

## 🔍 Troubleshooting

### Common Issues:
1. **Gmail authentication error**
   - Make sure you're using App Password, not regular password
   - Enable 2-Step Verification first

2. **SMTP connection error**
   - Check firewall settings
   - Verify SMTP server and port

3. **Emails not received**
   - Check spam/junk folder
   - Verify recipient email address
   - Check app logs for error messages

### Email Testing
- Console output shows "✅ Email sent successfully" or "❌ Failed to send email"
- Emails are sent asynchronously (won't block the web interface)

## 🚀 Ready to Use!

1. The email system is fully integrated
2. No additional installation needed
3. Just configure your `.env` file and test!

**Next Steps**: Configure your Gmail credentials and test the email notifications!