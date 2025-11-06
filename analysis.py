import pandas as pd
import sqlite3

conn = sqlite3.connect(r"C:\Users\Alice Owusu Gyimah\Desktop\Projects\gold_mining.db")

SQL_QUERY = """
SELECT
mine_name,
country,
year,
production_tons,
revenue_usd
FROM
gold_production
WHERE
production_tons > 50000
ORDER BY
revenue_usd DESC;
"""
df = pd.read_sql(SQL_QUERY,conn)
conn.close()
print("High-Production Golds Mines:")
print(df)

