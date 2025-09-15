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

# Save the filtered DataFrame to a new file
# Generate a random file name
random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
filename = f"{random_name}.py"

# Create the content for the new file
file_content = f"""
import pandas as pd

# Filtered DataFrame (Age > 30)
data = {{
    'Name': {filtered_df['Name'].tolist()},
    'Age': {filtered_df['Age'].tolist()},
    'City': {filtered_df['City'].tolist()},
    'Salary': {filtered_df['Salary'].tolist()}
}}
filtered_df = pd.DataFrame(data)

print("Filtered DataFrame loaded from file:")
print(filtered_df)
"""

# Write the content to the new file
with open(filename, 'w') as f:
    f.write(file_content)

print(f"\nFiltered DataFrame saved to {filename}")