import logging

from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

# Configure logging
logging.basicConfig(
    filename="logs/warehouse.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:

    logging.info("Sales Data Warehouse ETL Started")

    # Extract
    customers, products, sales = extract_data()

    logging.info(
        f"Extracted {len(customers)} customers, "
        f"{len(products)} products, "
        f"{len(sales)} sales records"
    )

    # Transform
    customers, products, sales = transform_data(
        customers,
        products,
        sales
    )

    logging.info("Revenue column created successfully")

    # Load
    load_data(
        customers,
        products,
        sales
    )

    logging.info("Data loaded into SQLite database successfully")

    print("Data Warehouse loaded successfully")

except Exception as e:

    logging.error(f"ETL failed: {e}")

    print(f"Error occurred: {e}")
