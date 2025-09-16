import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_string}.py"

def hello_world():
    print('Привет, мир!')

if __name__ == "__main__":
    hello_world()