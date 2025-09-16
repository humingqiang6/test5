import random
import string

def generate_random_filename(extension=".txt"):
    """Generates a random filename with the specified extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return random_name + extension

def print_multiplication_table(size, filename):
    """Generates a multiplication table of the given size and saves it to a file."""
    with open(filename, 'w') as f:
        for i in range(1, size + 1):
            line = "\t".join(str(i * j) for j in range(1, size + 1))
            f.write(line + "\n")
            print(line)  # Also print to stdout

# Generate table and save to file with random name
table_size = 10
output_file = generate_random_filename()
print(f"Generating {table_size}x{table_size} multiplication table in file: {output_file}")
print_multiplication_table(table_size, output_file)
print(f"Table saved to {output_file}")