import random
import string

def generate_random_filename():
    """Generates a random filename with .py extension."""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_string}.py"

def hello_world_function():
    """Prints 'Привет, мир!' to the console."""
    print('Привет, мир!')

# Execute the function
hello_world_function()