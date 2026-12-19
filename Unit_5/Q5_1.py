
# Name: Satish Kumar Sah
# Roll Number: RU-25-11300
# Unit: 3 | Question: 5.1

import pandas as pd
import numpy as np

# 1. Create Sales DataFrame (15 unique transactions)

data = {
    'Order_ID': ['O101','O102','O103','O104','O105',
                 'O106','O107','O108','O109','O110',
                 'O111','O112','O113','O114','O115'],

    'Date': ['2026-01-01','2026-01-02',None,'2026-01-04',
             '2026-01-05','2026-01-06','2026-01-07',
             '2026-01-08','2026-01-09','2026-01-10',
             '2026-01-11','2026-01-12','2026-01-13',
             '2026-01-14','2026-01-15'],

    'Region': ['North','South','East','West','North',
               'South',None,'West','East','North',
               'South','East','West','North','South'],

    'Category': ['Electronics','Clothing','Food','Electronics',
                 'Clothing','Food','Electronics','Clothing',
                 'Food','Electronics','Clothing','Food',
                 'Electronics','Clothing','Food'],

    'Product': ['Laptop','Shirt','Rice','Mobile','Jeans',
                'Wheat','Tablet','Shoes','Sugar','Laptop',
                'Shirt','Rice','Mobile','Jeans','Sugar'],

    'Units_Sold': [5,10,20,3,8,15,6,12,25,4,
                   9,18,2,7,np.nan],

    'Unit_Price': [50000,800,60,15000,1200,50,25000,
                   1500,45,50000,800,60,15000,np.nan,45]
}

df = pd.DataFrame(data)

# Add 2 duplicate rows intentionally
df = pd.concat([df, df.iloc[[2, 5]]], ignore_index=True)

print("\nOriginal DataFrame:")
print(df)

# 2. Remove duplicate rows
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# 3. Handle Missing Values

# Numeric columns: Median
df['Units_Sold'] = df['Units_Sold'].fillna(
    df['Units_Sold'].median()
)

df['Unit_Price'] = df['Unit_Price'].fillna(
    df['Unit_Price'].median()
)

# Categorical columns: Mode
df['Date'] = df['Date'].fillna(df['Date'].mode()[0])
df['Region'] = df['Region'].fillna(df['Region'].mode()[0])
df['Category'] = df['Category'].fillna(df['Category'].mode()[0])
df['Product'] = df['Product'].fillna(df['Product'].mode()[0])

df['Date'] = pd.to_datetime(df['Date'])

print("\nAfter Missing Value Treatment:")
print(df)

# 4. Calculate Total Sales using Series Arithmetic
units = df['Units_Sold']
price = df['Unit_Price']

# Series multiplication uses index alignment
df['Total_Sales'] = units * price

print("\nTotal Sales:")
print(df[['Order_ID', 'Units_Sold', 'Unit_Price', 'Total_Sales']])

# 5. Filtering using loc
print("\nNorth Region Records using loc:")
print(df.loc[df['Region'] == 'North',
             ['Order_ID', 'Product', 'Total_Sales']])

# 6. Filtering using iloc
print("\nFirst 5 Records using iloc:")
print(df.iloc[0:5, 0:5])

# 7. GroupBy Region and Category
print("\nSales Summary by Region and Category:")
summary = df.groupby(['Region', 'Category']).agg(
    Total_Sales_Sum=('Total_Sales', 'sum'),
    Total_Sales_Mean=('Total_Sales', 'mean'),
    Transaction_Count=('Order_ID', 'count')
)

print(summary)

# 8. GroupBy Region
print("\nRegion-wise Summary:")
print(df.groupby('Region').agg(
    Total_Sales=('Total_Sales', 'sum'),
    Average_Sales=('Total_Sales', 'mean'),
    Transactions=('Order_ID', 'count')
))

# 9. GroupBy Category
print("\nCategory-wise Summary:")
print(df.groupby('Category').agg(
    Total_Sales=('Total_Sales', 'sum'),
    Average_Sales=('Total_Sales', 'mean'),
    Transactions=('Order_ID', 'count')
))

# 10. Statistical Description
print("\nStatistical Description:")
print(df.describe())

print("\nTotal Unique Transactions:", len(df))
print("Data Cleaning and Aggregation Completed!")
