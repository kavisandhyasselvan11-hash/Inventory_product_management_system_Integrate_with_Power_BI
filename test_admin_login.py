import sqlite3
import hashlib
import os

db_path = os.path.join(os.path.dirname(__file__), 'inventory.db')
print(f"Database path: {db_path}")
print(f"Database exists: {os.path.exists(db_path)}")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Check if users table exists
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
table_exists = cursor.fetchone()
print(f"\nUsers table exists: {table_exists is not None}")

if table_exists:
    # Get admin user
    cursor.execute('SELECT user_id, username, password, role, status FROM users WHERE username=?', ('admin',))
    admin = cursor.fetchone()
    print(f"\nAdmin user found: {admin is not None}")
    
    if admin:
        print(f"  user_id: {admin[0]}")
        print(f"  username: {admin[1]}")
        print(f"  password hash (first 30 chars): {admin[2][:30]}")
        print(f"  role: {admin[3]}")
        print(f"  status: {admin[4]}")
        
        # Test password
        test_hash = hashlib.sha256('admin123'.encode()).hexdigest()
        print(f"\nPassword verification:")
        print(f"  Expected hash (first 30 chars): {test_hash[:30]}")
        print(f"  Hashes match: {admin[2] == test_hash}")
    else:
        print("\n⚠️ Admin user NOT found in database!")
        # Show all users
        cursor.execute('SELECT username, role, status FROM users')
        all_users = cursor.fetchall()
        print(f"Total users in database: {len(all_users)}")
        for user in all_users:
            print(f"  - {user[0]} ({user[1]}, {user[2]})")
else:
    print("\n⚠️ Users table does not exist!")

conn.close()
