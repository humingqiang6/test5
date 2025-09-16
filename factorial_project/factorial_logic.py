import random
import string


def generate_random_filename(extension='.py'):
    """Generates a random filename with the given extension."""
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"factorial_calculator_{random_chars}{extension}"


def calculate_factorial(n):
    """
    Calculates the factorial of a non-negative integer n.

    Args:
        n (int): A non-negative integer.

    Returns:
        int: The factorial of n.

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
        return n * calculate_factorial(n - 1)


def main():
    """Main function to demonstrate the factorial calculation."""
    # Generate a random filename
    filename = generate_random_filename()
    print(f"Generated filename: {filename}")

    # Example usage of the calculate_factorial function
    number = 5
    try:
        result = calculate_factorial(number)
        print(f"The factorial of {number} is {result}")
    except (ValueError, TypeError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()