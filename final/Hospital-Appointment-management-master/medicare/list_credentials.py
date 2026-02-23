import sqlite3

conn = sqlite3.connect('hospital.db')
conn.row_factory = sqlite3.Row

print('=== RECEPTIONIST ACCOUNTS ===')
receptionists = conn.execute('SELECT * FROM users WHERE role = ?', ('receptionist',)).fetchall()
for user in receptionists:
    print(f'Email: {user["email"]}')
    print(f'Name: {user["name"]}')
    print('Password: password')
    print()

print('=== DOCTOR ACCOUNTS ===')
doctors = conn.execute('SELECT * FROM users WHERE role = ?', ('doctor',)).fetchall()
for user in doctors:
    print(f'Email: {user["email"]}')
    print(f'Name: {user["name"]}')
    print('Password: password')

print(f'\nTotal: {len(doctors)} doctors, {len(receptionists)} receptionists')

conn.close()