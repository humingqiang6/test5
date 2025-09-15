
import pandas as pd

# Filtered data
data = [{'Name': 'Charlie', 'Age': 35, 'City': 'Paris', 'Salary': 70000}, {'Name': 'Eva', 'Age': 32, 'City': 'Berlin', 'Salary': 65000}]

filtered_df = pd.DataFrame(data)
print("Filtered DataFrame loaded from script:")
print(filtered_df)
