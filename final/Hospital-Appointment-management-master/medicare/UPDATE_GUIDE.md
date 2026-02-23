# Database Update Guide

## The Problem
Previously, every time we updated doctor data by running `init_db.py`, it would:
- Drop ALL tables (including users)
- Delete all registered patient accounts
- Force everyone to re-register

## The Solution
Now we have two different approaches:

### For Fresh Setup (First Time Only)
```bash
python init_db.py
python sync_doctor_users.py
```
**Use this ONLY for:**
- First time database setup
- Complete database reset (when you want to start fresh)

### For Updating Doctor Data (Regular Updates)
```bash
python update_doctors.py
python sync_doctor_users.py
```
**Use this for:**
- Adding/updating doctor information
- Modifying hospital data
- Regular CSV updates
- **Preserves all user registrations and appointments**

### Quick Update Script
Run the PowerShell script for easy updates:
```bash
.\quick_update.ps1
```

## Files Explanation
- `init_db.py` - Full database reset (destroys all data)
- `update_doctors.py` - Updates only hospitals/doctors (preserves user data)
- `sync_doctor_users.py` - Creates user accounts for doctors (smart, no duplicates)
- `quick_update.ps1` - Automated update script

**Remember:** Use `update_doctors.py` for regular updates to preserve user registrations!