import pandas as pd


def transform_data(customers, products, sales):
    # Create revenue column
    sales['revenue'] = sales['qty'] * sales['price']

    return customers, products, sales