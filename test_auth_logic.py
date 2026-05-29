import sqlite3
import hashlib

def verify_password(stored_hash, password):
    return stored_hash == hashlib.sha256(password.encode()).hexdigest()

conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM users WHERE username = ?', ('admin',))
user = cursor.fetchone()

if user:
    print('User found:', user[1])
    print('Column values:')
    print(f'  user[0] (user_id): {user[0]}')
    print(f'  user[1] (username): {user[1]}')
    print(f'  user[2] (password): {user[2][:20]}...')
    print(f'  user[3] (email): {user[3]}')
    print(f'  user[4] (role): {user[4]}')
    print(f'  user[5] (status): {user[5]}')
    print()
    print('Testing authenticate_user logic:')
    print(f'  Check: user[3] == "pending" -> {user[3] == "pending"} (BUG: should check user[5]!)')
    print(f'  Correct: user[5] == "pending" -> {user[5] == "pending"}')
    print()
    print('  Password verification: verify_password(user[2], "admin123") ->', verify_password(user[2], 'admin123'))
    print()
    print('With current (buggy) code:')
    if user[3] == 'pending':
        print('    Would return: False, "Account pending"')
    elif verify_password(user[2], 'admin123'):
        print(f'    Would return: True, "{user[4]}"')
    else:
        print('    Would return: False, "Invalid credentials"')
    print()
    print('This should work! But if it fails, the bug is in the logic.')
conn.close()
