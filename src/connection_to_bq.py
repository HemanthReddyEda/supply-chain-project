import pandas as pd
from google.cloud import bigquery
from google.oauth2 import service_account


key_path = "supply-chain-467809-259840691188.json"
project_id = "supply-chain-467809"
dataset_id = "supply-chain"          

# Authenticate
credentials = service_account.Credentials.from_service_account_file(key_path)
client = bigquery.Client(credentials=credentials, project=project_id)

print("Connected to BigQuery as:", client.project)