import sqlite3

conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()

# Get schema for each table
for table in ['products', 'inventory', 'sales', 'date']:
    cursor.execute(f"PRAGMA table_info({table})")
    columns = cursor.fetchall()
    print(f"\n{table} columns:")
    for col in columns:
        print(f"  - {col[1]} ({col[2]})")

conn.close()
