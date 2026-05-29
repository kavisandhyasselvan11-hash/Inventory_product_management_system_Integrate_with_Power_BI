import pandas as pd
import sqlite3

conn = sqlite3.connect("inventory.db")

dates = pd.date_range(start="2023-01-01", end="2023-12-31")

date_df = pd.DataFrame({
    "date": dates,
    "year": dates.year,
    "month": dates.month,
    "month_name": dates.strftime("%B")
})

date_df.to_sql("date", conn, if_exists="replace", index=False)

conn.close()

print("✅ Date table created!")