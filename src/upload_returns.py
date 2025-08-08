import pandas as pd
from google.cloud import bigquery
import os

# === AUTHENTICATION ===
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "supply-chain-467809-259840691188.json"

# === CONFIG ===
project_id = "supply-chain-467809"
dataset_id = "467809"
table_name = "returns"
csv_path = "data/returns.csv"

# === INIT BQ CLIENT ===
client = bigquery.Client(project=project_id)

# === LOAD CSV ===
df = pd.read_csv(csv_path)

# === DEFINE TABLE REF ===
table_ref = f"{project_id}.{dataset_id}.{table_name}"

# === LOAD TO BIGQUERY ===
job = client.load_table_from_dataframe(df, table_ref)
job.result()

print(f"✅ Uploaded {csv_path} to {table_ref}")
