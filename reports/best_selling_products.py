import sqlite3
import pandas as pd

conn = sqlite3.connect("database/sales.db")

query = """
SELECT
    p_name,
    SUM(qty) AS total_quantity_sold
FROM fact_sales
GROUP BY p_name
ORDER BY total_quantity_sold DESC;
"""

df = pd.read_sql(query, conn)

print(df)

conn.close()
