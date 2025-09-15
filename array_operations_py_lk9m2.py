# Basic Array Operations in Python
# This script demonstrates sum and mean calculations on arrays

import statistics

# Function to calculate sum of array elements
def calculate_sum(arr):
    return sum(arr)

# Function to calculate mean of array elements
def calculate_mean(arr):
    return statistics.mean(arr)

# Example arrays
array1 = [1, 2, 3, 4, 5]
array2 = [10.5, 20.3, 15.7, 8.9, 12.1]
array3 = [-3, -1, 0, 2, 4]

# Perform operations on the arrays
print("Array Operations:")
print("=================")

print(f"\nArray 1: {array1}")
print(f"Sum: {calculate_sum(array1)}")
print(f"Mean: {calculate_mean(array1)}")

print(f"\nArray 2: {array2}")
print(f"Sum: {calculate_sum(array2)}")
print(f"Mean: {calculate_mean(array2)}")

print(f"\nArray 3: {array3}")
print(f"Sum: {calculate_sum(array3)}")
print(f"Mean: {calculate_mean(array3)}")

# Additional operations
print("\nAdditional Operations:")
print("=====================")
print(f"Sum of all elements in Array 1 and Array 2: {calculate_sum(array1) + calculate_sum(array2)}")
combined_array = array1 + array2
print(f"Mean of all elements in Array 1 and Array 2: {calculate_mean(combined_array)}")