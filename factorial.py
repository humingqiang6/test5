#!/usr/bin/env python3
"""
Factorial implementation in Python
File: factorial.py
"""

def factorial_recursive(n):
    """Simple recursive implementation of factorial"""
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

def factorial_iterative(n):
    """Iterative implementation of factorial"""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Example usage
if __name__ == "__main__":
    print(f"5! (recursive) = {factorial_recursive(5)}")
    print(f"5! (iterative) = {factorial_iterative(5)}")