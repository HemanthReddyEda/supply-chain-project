import requests
import pandas as pd
import random
import datetime

def get_products():
    response = requests.get('https://fakestoreapi.com/products')
    return response.json()

def simulate_inventory(products, days=30):
    inventory = []
    start_date = datetime.datetime.now() - datetime.timedelta(days=days)

    for product in products:
        base_stock = random.randint(50, 200)
        for day in range(days):
            date = start_date + datetime.timedelta(days=day)
            daily_sale = random.randint(0, 10)
            base_stock = max(0, base_stock - daily_sale)

            if day % 7 == 0:
                base_stock += random.randint(20, 50)

            inventory.append({
                'product_id': product['id'],
                'product_name': product['title'],
                'category': product['category'],
                'price': product['price'],
                'date': date.date(),
                'inventory_level': base_stock
            })

    return pd.DataFrame(inventory)


