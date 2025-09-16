import pandas as pd

# Filtered DataFrame (age > 21)
data = {'name': ['Alice', 'Bob', 'David', 'Eve'], 'age': [25, 32, 47, 22], 'city': ['New York', 'London', 'Tokyo', 'Berlin']}
df = pd.DataFrame(data)
print(df)
