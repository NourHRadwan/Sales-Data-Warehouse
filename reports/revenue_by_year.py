import sqlite3
import pandas as pd

conn = sqlite3.connect("database/sales.db")

query = """
SELECT
    SUBSTR(order_date, 7, 4) AS year,
    SUM(revenue) AS total_revenue
FROM fact_sales
GROUP BY year
ORDER BY year;
"""

df = pd.read_sql(query, conn)

print(df)

conn.close()
