# This is the filtered DataFrame
import pandas as pd

# Filtered data
data = [{'Name': 'Bob', 'Age': 30, 'City': 'London', 'Salary': 60000}, {'Name': 'Charlie', 'Age': 35, 'City': 'Paris', 'Salary': 70000}, {'Name': 'David', 'Age': 28, 'City': 'Tokyo', 'Salary': 55000}]
filtered_df = pd.DataFrame(data)
print(filtered_df)
