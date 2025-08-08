import streamlit as st
import pandas as pd
from google.cloud import bigquery
import os

# === Setup Credentials ===
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "supply-chain-467809-259840691188.json"
project_id = "supply-chain-467809"
dataset = "467809"

# === Initialize BigQuery Client ===
client = bigquery.Client(project=project_id)

# === Queries ===
orders_query = f"""
SELECT * FROM `{project_id}.{dataset}.fact_orders`
"""
inventory_query = f"""
SELECT * FROM `{project_id}.{dataset}.fact_inventory`
"""

# === Fetch Data ===
orders = client.query(orders_query).to_dataframe()
inventory = client.query(inventory_query).to_dataframe()

# === Preprocess Dates ===
orders['Order_Date'] = pd.to_datetime(orders['Order_Date'], errors='coerce')
orders['Ship_Date'] = pd.to_datetime(orders['Ship_Date'], errors='coerce')
inventory['date'] = pd.to_datetime(inventory['date'], errors='coerce')

# === KPIs ===
total_orders = len(orders)
unique_products = orders['Product_Name'].nunique() if 'Product_Name' in orders.columns else orders['Product_ID'].nunique()
average_lead_time = (orders['Ship_Date'] - orders['Order_Date']).dt.days.mean()
total_sales = orders['Sales'].sum()

# === UI ===
st.set_page_config(layout="wide")
st.title("📦 Supply Chain Dashboard (Live from BigQuery)")

# Section 1: KPIs
st.header("🧾 Order Insights")
col1, col2 = st.columns(2)
with col1:
    st.metric("Total Orders", total_orders)
    st.metric("Unique Products", unique_products)
with col2:
    st.metric("Avg Lead Time (Days)", f"{average_lead_time:.2f}" if pd.notna(average_lead_time) else "N/A")
    st.metric("Total Sales", f"${total_sales:,.2f}")
st.line_chart(orders.groupby('Order_Date')['Sales'].sum())

# Section 2: Inventory
st.header("📊 Inventory Levels")
col3, col4 = st.columns(2)
with col3:
    st.metric("Products Simulated", inventory['product_id'].nunique())
with col4:
    st.metric("Inventory Start", str(inventory['date'].min().date()))
    st.metric("Inventory End", str(inventory['date'].max().date()))
st.line_chart(inventory.groupby('date')['inventory_level'].sum())


# === Additional Queries ===
returns_query = f"""
SELECT * FROM `{project_id}.{dataset}.returns`
"""
customers_query = f"""
SELECT * FROM `{project_id}.{dataset}.dim_customers`
"""

# === Fetch Returns & Customer Data ===
returns = client.query(returns_query).to_dataframe()
customers = client.query(customers_query).to_dataframe()

# -------------------
# Section 4: Returns
# -------------------
st.header("🔁 Returns Overview")
col5, col6 = st.columns(2)
with col5:
    st.metric("Total Returns", len(returns))
with col6:
    if 'Order ID' in returns.columns and not returns.empty:
        return_rate = (len(returns) / orders['Order_ID'].nunique()) * 100
        st.metric("Return Rate", f"{return_rate:.2f}%")
    else:
        st.metric("Return Rate", "0.00%")

# -------------------
# Section 5: Customer Insights
# -------------------
st.header("👥 Customer Segment Analysis")

# Segment-wise sales
if 'Customer ID' in orders.columns and 'customer_id' in customers.columns:
    merged = pd.merge(orders, customers, left_on='Customer_ID', right_on='customer_id', how='left')
    seg_sales = merged.groupby('segment')['Sales'].sum().sort_values(ascending=False)
    st.subheader("💼 Sales by Customer Segment")
    st.bar_chart(seg_sales)

# Top customers by profit
if 'Customer_Name' in orders.columns:
    top_customers = orders.groupby('Customer_Name')['Profit'].sum().sort_values(ascending=False).head(10)
    st.subheader("🏆 Top 10 Customers by Profit")
    st.bar_chart(top_customers)




# Section 3: Product Filter
st.subheader("📁 Product-wise Inventory View")
product_list = sorted(inventory['product_name'].dropna().unique())
selected_product = st.selectbox("Select Product", product_list)
filtered = inventory[inventory['product_name'] == selected_product]
if not filtered.empty:
    st.line_chart(filtered.set_index('date')['inventory_level'])
else:
    st.warning("No inventory data available for this product.")
