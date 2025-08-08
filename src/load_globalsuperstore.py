import pandas as pd


orders = pd.read_excel('./data/Global Superstore.xls', sheet_name="Orders")

returns = pd.read_excel('./data/Global Superstore.xls', sheet_name="Returns")

people = pd.read_excel('./data/Global Superstore.xls', sheet_name="People")

print(orders.head())
print(people.head())
print(returns.head())