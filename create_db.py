import pandas as pd
import sqlite3

print("Starting DB creation...")

conn = sqlite3.connect("inventory.db")

try:
    products = pd.read_csv(r"C:\Users\sandh\OneDrive\ドキュメント\Semester-3\Internship\Final\data\products.csv")
    inventory = pd.read_csv(r"C:\Users\sandh\OneDrive\ドキュメント\Semester-3\Internship\Final\data\inventory.csv")
    sales = pd.read_csv(r"C:\Users\sandh\OneDrive\ドキュメント\Semester-3\Internship\Final\data\sales.csv")

    print("CSV files loaded")

    products.to_sql("products", conn, if_exists="replace", index=False)
    inventory.to_sql("inventory", conn, if_exists="replace", index=False)
    sales.to_sql("sales", conn, if_exists="replace", index=False)

    print("Tables written to DB")

except Exception as e:
    print("❌ ERROR:", e)

finally:
    conn.close()
    print("Done")