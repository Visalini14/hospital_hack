#!/bin/bash
# Quick Update Script for Doctor Data
# This preserves all user registrations and appointments

cd "C:\hackwave\final\Hospital-Appointment-management-master\medicare"

echo "Activating virtual environment..."
.\venv\Scripts\Activate.ps1

echo "Updating hospital and doctor data from CSV..."
python update_doctors.py

echo "Syncing doctor user accounts (preserves existing accounts)..."
python sync_doctor_users.py

echo "Done! All user registrations preserved. You can now restart the app if needed."
echo "To start the app: python app.py"