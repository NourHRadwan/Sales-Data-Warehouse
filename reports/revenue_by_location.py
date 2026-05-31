import sqlite3
import pandas as pd

conn = sqlite3.connect("database/sales.db")

query = """
SELECT
    c.c_location,
    SUM(f.revenue) AS total_revenue
FROM fact_sales f
JOIN dim_customers c
    ON f.c_id = c.c_id
GROUP BY c.c_location
ORDER BY total_revenue DESC;
"""

df = pd.read_sql(query, conn)

print(df)

conn.close()
