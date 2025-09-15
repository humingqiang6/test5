
import pandas as pd

# Filtered DataFrame (Age > 30)
data = {
    'Name': ['Charlie', 'Eva'],
    'Age': [35, 32],
    'City': ['Paris', 'Berlin'],
    'Salary': [70000, 65000]
}
filtered_df = pd.DataFrame(data)

print("Filtered DataFrame loaded from file:")
print(filtered_df)
