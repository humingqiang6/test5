import random
import string
import os

def generate_random_filename():
    """Generates a random filename with .py extension."""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_string}.py"

def hello_world_function():
    """Prints 'Привет, мир!' to the console."""
    print('Привет, мир!')

# Generate a random filename
filename = generate_random_filename()

# Write the function to the file with random name
with open(filename, 'w', encoding='utf-8') as f:
    f.write("def hello_world_function():\n")
    f.write("    \"\"\"Prints 'Привет, мир!' to the console.\"\"\"\n")
    f.write("    print('Привет, мир!')\n\n")
    f.write("# Execute the function\n")
    f.write("hello_world_function()\n")

print(f"Файл {filename} успешно создан.")