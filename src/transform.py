import load_globalsuperstore
import fake_store_api

orders = load_globalsuperstore.orders
returns = load_globalsuperstore.returns
peoples = load_globalsuperstore.people

products = fake_store_api.get_products()

inventory_df = fake_store_api.simulate_inventory(products,days=30)

def clean_column_names(df):
    df.columns = (
        df.columns.str.strip()
                  .str.lower()
                  .str.replace(r"[^\w]+", "_", regex=True)
                  .str.replace(r"+", "", regex=True)
                  .str.strip("_")
    )
    return df

# Clean column names

orders = clean_column_names(orders)
inventory = clean_column_names(inventory)
products = clean_column_names(products)

orders.to_csv('./data/orders.csv',index=False)
returns.to_csv('./data/returns.csv',index=False)
peoples.to_csv('./data/peoples.csv',index=False)
inventory_df.to_csv('./data/inventory.csv',index=False)


