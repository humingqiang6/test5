import random
import string


def generate_random_filename(extension='.py'):
    """Generates a random filename with the specified extension."""
    chars = string.ascii_lowercase + string.digits
    filename = ''.join(random.choice(chars) for _ in range(10))
    return filename + extension


def factorial(n):
    """Calculates the factorial of a non-negative integer n."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


if __name__ == '__main__':
    # Example usage
    number = 5
    print(f"The factorial of {number} is {factorial(number)}")