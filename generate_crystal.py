import os
import random
import string

# Generate random filename
random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
filename = f"/workspace/{random_string}.cr"

# Crystal program content
crystal_code = '''# This program outputs the current time in Crystal
puts Time.local
'''

# Write to file
with open(filename, 'w') as f:
    f.write(crystal_code)

print(f"Crystal program saved to: {filename}")

# Try to run it if Crystal is available
import subprocess
try:
    result = subprocess.run(['crystal', 'run', filename], capture_output=True, text=True, timeout=10)
    print("Program output:")
    print(result.stdout)
    if result.stderr:
        print("Program errors:")
        print(result.stderr)
except FileNotFoundError:
    print("Crystal interpreter not found. Program saved to file.")
except subprocess.TimeoutExpired:
    print("Program execution timed out.")
except Exception as e:
    print(f"Error running program: {e}")