import pandas as pd
from google.cloud import bigquery
import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "supply-chain-467809-259840691188.json"

project_id = "supply-chain-467809"
dataset_id = "467809"

orders_df = pd.read_csv("data/orders.csv")

# DIM PRODUCTS
dim_products = orders_df[['Product_ID', 'Product_Name', 'Category', 'Sub-Category']].drop_duplicates()
dim_products.columns = ['product_id', 'product_name', 'category', 'sub_category']

# DIM LOCATIONS
dim_locations = orders_df[['City', 'State', 'Country', 'Postal_Code', 'Region']].drop_duplicates()
dim_locations.columns = ['city', 'state', 'country', 'postal_code', 'region']

# DIM CUSTOMERS
dim_customers = orders_df[['Customer_ID', 'Customer_Name', 'Segment']].drop_duplicates()
dim_customers.columns = ['customer_id', 'customer_name', 'segment']

# DIM TIME
orders_df['Order_Date'] = pd.to_datetime(orders_df['Order_Date'], errors='coerce')
dim_time = pd.DataFrame()
dim_time['date'] = pd.date_range(orders_df['Order_Date'].min(), orders_df['Order_Date'].max()).dropna()
dim_time['day'] = dim_time['date'].dt.day
dim_time['month'] = dim_time['date'].dt.month
dim_time['year'] = dim_time['date'].dt.year
dim_time['quarter'] = dim_time['date'].dt.quarter
dim_time['week'] = dim_time['date'].dt.isocalendar().week

# UPLOAD TO BIGQUERY
client = bigquery.Client(project=project_id)

tables = [
    (dim_products, 'dim_products'),
    (dim_locations, 'dim_locations'),
    (dim_customers, 'dim_customers'),
    (dim_time, 'dim_time')
]

for df, name in tables:
    print(f"Uploading {name} to BigQuery...")
    table_ref = f"{project_id}.{dataset_id}.{name}"
    job = client.load_table_from_dataframe(df, table_ref)
    job.result()
    print(f"✅ Uploaded → {table_ref}")
