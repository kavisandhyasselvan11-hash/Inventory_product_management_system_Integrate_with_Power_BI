import os
import pandas as pd
import sqlite3

DB_FILE = "inventory.db"

# 🔹 Step 1: Create DB from CSV (always recreate for now)
def create_database():
    conn = sqlite3.connect(DB_FILE)

    # Load CSV files
    products = pd.read_csv('data/products.csv')
    inventory = pd.read_csv('data/inventory.csv')
    sales = pd.read_csv('data/sales.csv')

    # Write to SQLite tables
    products.to_sql('products', conn, if_exists='replace', index=False)
    inventory.to_sql('inventory', conn, if_exists='replace', index=False)
    sales.to_sql('sales', conn, if_exists='replace', index=False)

    conn.close()
    print("✅ Database created successfully!")

# 🔹 Step 2: Get DB connection
def get_connection():
    return sqlite3.connect(DB_FILE)

# 🔹 Step 3: Get products (for dropdown)
def get_products():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM products", conn)
    conn.close()
    return df

# 🔹 Step 4: Get inventory based on product
def get_inventory_by_product(product_name):
    conn = get_connection()

    query = """
    SELECT p.product_name, i.stock
    FROM products p
    JOIN inventory i ON p.product_id = i.product_id
    WHERE p.product_name = ?
    """

    df = pd.read_sql(query, conn, params=(product_name,))
    conn.close()
    return df