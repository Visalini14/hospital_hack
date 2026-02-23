import sqlite3

conn = sqlite3.connect('hospital.db')
cursor = conn.cursor()

cursor.execute('SELECT name, specialization_english FROM doctors ORDER BY name')
doctors = cursor.fetchall()

print('Current doctors in database:')
for d in doctors:
    print(f'  {d[0]} - {d[1]}')

print(f'\nTotal doctors: {len(doctors)}')

# Check for duplicates
from collections import Counter
names = [d[0] for d in doctors]
name_counts = Counter(names)
duplicates = [(name, count) for name, count in name_counts.items() if count > 1]

if duplicates:
    print(f'\nDuplicate doctors found:')
    for name, count in duplicates:
        print(f'  {name} appears {count} times')
else:
    print('\nNo duplicate doctors found.')

conn.close()