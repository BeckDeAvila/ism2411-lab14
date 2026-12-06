# Self-Assessment
# 1. Filling missing values is the hardest decision because
# I would want to know why the values are missing first.
# 2. Yes, my comments explain why I made each decision.
# 3. I did not expect to see a quantity of 9999 or negative
# revenue from customer returns.

import pandas as pd

# Exercise 1
df = pd.read_csv('data/messy_sales.csv')
df.info()
print(df.isnull().sum())

# Data quality issues:
# Some order dates and identifiers are missing.
# Unit price contains dollar signs and is stored as text.
# Order dates have inconsistent formats.
# Quantity sold contains an incorrect value of 9999.

# Exercise 2
df.columns = df.columns.str.lower().str.replace(' ', '_')
print(df.columns.tolist())

# Exercise 3
print("Before cleaning:", df.shape)

# Drop missing identifiers because we cannot track these orders.
df = df.dropna(subset=['order_id', 'order_date']).copy()

# Remove currency symbols so prices can be used in calculations.
df['unit_price'] = df['unit_price'].astype(str).str.replace('$', '', regex=False).str.replace(',', '', regex=False)
df['unit_price'] = pd.to_numeric(df['unit_price'], errors='coerce')

df['quantity_sold'] = pd.to_numeric(df['quantity_sold'], errors='coerce')

# Fill missing numbers with the mean to avoid losing more orders.
df['unit_price'] = df['unit_price'].fillna(df['unit_price'].mean())
df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean().round())

print("After cleaning:", df.shape)
print(df.isnull().sum())

# Exercise 4
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print("Invalid dates:", df['order_date'].isna().sum())

df['unit_price'] = df['unit_price'].astype(float)
df['quantity_sold'] = df['quantity_sold'].astype(int)

df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)
print(df.dtypes)

# Exercise 5
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates()
print(df.shape)

# Exercise 6
print(df.describe())

# Negative revenue could be caused by customer returns.
# A quantity of 9999 could be a placeholder entered by an employee.
# Remove 9999 because it is an error that affects the statistics.
# Keep negative revenue because returns are real transactions.

df = df[df['quantity_sold'] != 9999]

# Exercise 7
df.to_csv('data/clean_sales.csv', index=False)

reloaded = pd.read_csv('data/clean_sales.csv')
reloaded.info()

reloaded = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
reloaded.info()

print("Final shape:", reloaded.shape)