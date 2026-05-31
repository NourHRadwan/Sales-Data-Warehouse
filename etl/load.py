import sqlite3

def load_data(customers, products, sales):

    conn = sqlite3.connect("database/sales.db")

    customers.to_sql(
        "dim_customers",
        conn,
        if_exists="replace",
        index=False
    )

    products.to_sql(
        "dim_products",
        conn,
        if_exists="replace",
        index=False
    )

    sales.to_sql(
        "fact_sales",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()