"""
Import Power BI CSV Data into SQLite Database
Converts CSV files to SQL tables ready for Power BI connection
"""

import pandas as pd
import sqlite3
import os
from datetime import datetime

DB_FILE = "inventory.db"
DATA_SOURCE = r"C:\Users\sandh\OneDrive\ドキュメント\Semester-3\Internship\Final\InventoryDashboard"

print("=" * 80)
print("📊 IMPORTING POWER BI DATA INTO SQL DATABASE")
print("=" * 80)

try:
    # Connect to database
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    print(f"\n✅ Database: {DB_FILE}")
    print(f"📁 Data Source: {DATA_SOURCE}\n")
    
    # ==================== PRODUCTS TABLE ====================
    print("1️⃣  Loading Products...")
    products_df = pd.read_csv(os.path.join(DATA_SOURCE, "Products.csv"))
    print(f"   Columns: {list(products_df.columns)}")
    print(f"   Rows: {len(products_df)}")
    products_df.to_sql("products", conn, if_exists="replace", index=False)
    print("   ✅ Products table created")
    
    # ==================== INVENTORY TABLE ====================
    print("\n2️⃣  Loading Inventory...")
    inventory_df = pd.read_csv(os.path.join(DATA_SOURCE, "Inventory.csv"))
    print(f"   Columns: {list(inventory_df.columns)}")
    print(f"   Rows: {len(inventory_df)}")
    inventory_df.to_sql("inventory", conn, if_exists="replace", index=False)
    print("   ✅ Inventory table created")
    
    # ==================== SALES TABLE ====================
    print("\n3️⃣  Loading Sales...")
    sales_df = pd.read_csv(os.path.join(DATA_SOURCE, "Sales.csv"))
    print(f"   Columns: {list(sales_df.columns)}")
    print(f"   Rows: {len(sales_df)}")
    sales_df.to_sql("sales", conn, if_exists="replace", index=False)
    print("   ✅ Sales table created")
    
    # ==================== DATE TABLE ====================
    print("\n4️⃣  Loading Date Dimension...")
    date_df = pd.read_csv(os.path.join(DATA_SOURCE, "Date.csv"))
    print(f"   Columns: {list(date_df.columns)}")
    print(f"   Rows: {len(date_df)}")
    date_df.to_sql("date", conn, if_exists="replace", index=False)
    print("   ✅ Date table created")
    
    conn.commit()
    
    # ==================== VERIFICATION ====================
    print("\n" + "=" * 80)
    print("✅ VERIFICATION")
    print("=" * 80)
    
    tables = ["products", "inventory", "sales", "date"]
    
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        cursor.execute(f"PRAGMA table_info({table})")
        cols = [col[1] for col in cursor.fetchall()]
        print(f"\n📋 {table.upper()}")
        print(f"   Rows: {count}")
        print(f"   Columns: {cols}")
    
    conn.close()
    
    print("\n" + "=" * 80)
    print("✅ DATA IMPORT SUCCESSFUL")
    print("=" * 80)
    print(f"\n📊 Database ready for Power BI connection!")
    print(f"📁 Location: {os.path.abspath(DB_FILE)}")
    print(f"📅 Import completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
