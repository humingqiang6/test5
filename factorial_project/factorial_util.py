import random
import string


def generate_random_filename(extension='.py'):
    """Generates a random filename with the given extension."""
    chars = string.ascii_lowercase + string.digits
    random_str = ''.join(random.choice(chars) for _ in range(8))
    return f"script_{random_str}{extension}"


def calculate_factorial(n):
    """
    Calculates the factorial of a non-negative integer n.

    Args:
        n (int): A non-negative integer.

    Returns:
        int: The factorial of n (n!).

    Raises:
        ValueError: If n is negative.
        TypeError: If n is not an integer.
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    if n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result


def save_function_to_file(filename):
    """Saves the calculate_factorial function to a Python file."""
    function_code = '''
def calculate_factorial(n):
    """
    Calculates the factorial of a non-negative integer n.

    Args:
        n (int): A non-negative integer.

    Returns:
        int: The factorial of n (n!).

    Raises:
        ValueError: If n is negative.
        TypeError: If n is not an integer.
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    if n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
'''

    with open(filename, 'w') as f:
        f.write(function_code)


if __name__ == "__main__":
    # Generate a random filename
    filename = generate_random_filename()

    # Save the function to the file
    save_function_to_file(filename)

    print(f"Function saved to {filename}")

    # Example usage of the function (can be removed or commented out)
    # number = 5
    # print(f"The factorial of {number} is {calculate_factorial(number)}")
