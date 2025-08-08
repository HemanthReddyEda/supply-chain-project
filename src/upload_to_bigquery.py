import pandas as pd
from google.cloud import bigquery
import os

# === AUTHENTICATION ===
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "supply-chain-467809-259840691188.json"

# === CONFIG ===
project_id = "supply-chain-467809"
dataset_id = "467809"

# === FILES TO UPLOAD ===
csv_files = [
    ("data/orders.csv", "fact_orders"),
    ("data/inventory.csv", "fact_inventory")
]

# === INIT BQ CLIENT ===
client = bigquery.Client(project=project_id)

for csv_file, table_name in csv_files:
    print(f"Uploading {csv_file} to {dataset_id}.{table_name}...")

    df = pd.read_csv(csv_file)
    table_ref = f"{project_id}.{dataset_id}.{table_name}"

    job = client.load_table_from_dataframe(df, table_ref)
    job.result()  # Wait until job finishes

    print(f"✅ Uploaded to BigQuery → {table_ref}")
