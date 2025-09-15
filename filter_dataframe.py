import pandas as pd
import random
import string

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 28, 32],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Berlin'],
    'Salary': [50000, 60000, 70000, 55000, 65000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# Filter the DataFrame (example: people older than 30)
filtered_df = df[df['Age'] > 30]

print("\nFiltered DataFrame (Age > 30):")
print(filtered_df)

# Generate a random filename
random_filename = ''.join(random.choices(string.ascii_lowercase, k=10)) + '.py'

# Save the filtered DataFrame to the random .py file
# We'll save it as a Python script that creates this DataFrame
script_content = f'''
import pandas as pd

# Filtered data
data = {filtered_df.to_dict('records')}

filtered_df = pd.DataFrame(data)
print("Filtered DataFrame loaded from script:")
print(filtered_df)
'''

with open(random_filename, 'w') as f:
    f.write(script_content)

print(f"\nFiltered DataFrame saved to: {random_filename}")