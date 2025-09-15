# Basic Array Operations in Python

def array_sum(arr):
    """Calculate the sum of an array"""
    return sum(arr)

def array_mean(arr):
    """Calculate the mean of an array"""
    return sum(arr) / len(arr) if arr else 0

def array_stats(arr):
    """Calculate both sum and mean of an array"""
    arr_sum = array_sum(arr)
    arr_mean = array_mean(arr)
    return arr_sum, arr_mean

# Example usage
if __name__ == "__main__":
    print("Basic Array Operations in Python")
    print("=" * 30)

    # Create sample arrays
    sample_array1 = [1, 2, 3, 4, 5]
    sample_array2 = [10.5, 20.3, 15.7, 8.9, 12.1]
    sample_array3 = [100, 200, 300]

    print("\nSample Arrays:")
    print("Array 1:", sample_array1)
    print("Array 2:", sample_array2)
    print("Array 3:", sample_array3)

    # Calculate and display results
    print("\nResults:")
    sum1, mean1 = array_stats(sample_array1)
    print(f"Array 1 - Sum: {sum1}, Mean: {mean1}")

    sum2, mean2 = array_stats(sample_array2)
    print(f"Array 2 - Sum: {sum2}, Mean: {mean2}")

    sum3, mean3 = array_stats(sample_array3)
    print(f"Array 3 - Sum: {sum3}, Mean: {mean3}")

    # Additional operations
    print("\nAdditional Operations:")
    print("Maximum value in Array 1:", max(sample_array1))
    print("Minimum value in Array 2:", min(sample_array2))
    print("Length of Array 3:", len(sample_array3))