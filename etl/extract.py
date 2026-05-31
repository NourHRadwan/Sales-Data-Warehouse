import pandas as pd
def extract_data():
    customers = pd.read_csv("data/customer_datasets.csv")
    products = pd.read_csv("data/product_datasets.csv")
    sales = pd.read_csv("data/sales_datasets.csv")
    return customers, products, sales