import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime

# ---------------------------------
# Extract
# ---------------------------------

def extract_data(path):
    print("Reading sales CSV data...")
    df = pd.read_csv(path)
    return df


# ---------------------------------
# Transform
# ---------------------------------

def transform_data(df):

    print("Cleaning and transforming dataset")

    df["order_date"] = pd.to_datetime(df["date"])
    df.drop(columns=["date"], inplace=True)

    df["total_value"] = df["price"] * df["quantity"]

    df["product"] = df["product"].str.lower()

    df["city"] = df["city"].str.lower()

    df["processed_time"] = datetime.now()

    return df


# ---------------------------------
# Load
# ---------------------------------

def load_to_database(df):

    print("Connecting to database")

    engine = create_engine(
        "mysql+pymysql://user:password@localhost:3306/salesdb"
    )

    df.to_sql(
        name="sales",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("Data loaded successfully")


# ---------------------------------
# Analytics
# ---------------------------------

def analytics(df):

    print("Running analytics")

    revenue_by_city = df.groupby("city")["total_value"].sum()

    revenue_by_product = df.groupby("product")["total_value"].sum()

    print("\nRevenue by City")
    print(revenue_by_city)

    print("\nRevenue by Product")
    print(revenue_by_product)


# ---------------------------------
# Pipeline Runner
# ---------------------------------

def run_pipeline():

    file_path = "data/sales_records.csv"

    raw = extract_data(file_path)

    transformed = transform_data(raw)

    analytics(transformed)

    load_to_database(transformed)


if __name__ == "__main__":
    run_pipeline()
