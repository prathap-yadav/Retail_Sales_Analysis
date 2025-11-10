import pandas as pd
import numpy as np

# Load the sales data
data = pd.read_csv('../data/sales_data.csv')

# Clean the data
data.dropna(inplace=True)
data['Revenue'] = data['Quantity'] * data['UnitPrice']

# Summary
print("Cleaned Data Preview:")
print(data.head())

# Save cleaned data
data.to_csv('../data/cleaned_sales_data.csv', index=False)
print("Cleaned data saved successfully!")
