def factorial(n):
    """
    Calculate the factorial of a number using recursion.
    
    Args:
        n (int): A non-negative integer
    
    Returns:
        int: The factorial of n
    
    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
    """
    # Type checking
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    
    # Value validation
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    # Base cases
    if n == 0 or n == 1:
        return 1
    
    # Recursive case
    return n * factorial(n - 1)

# Example usage
if __name__ == "__main__":
    # Test the factorial function
    test_numbers = [0, 1, 5, 10]
    for num in test_numbers:
        result = factorial(num)
        print(f"{num}! = {result}")