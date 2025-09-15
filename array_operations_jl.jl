# Basic Array Operations in Julia
# This script demonstrates sum and mean calculations on arrays

using Statistics

# Function to calculate sum of array elements
function array_sum(arr)
    return sum(arr)
end

# Function to calculate mean of array elements
function array_mean(arr)
    return mean(arr)
end

# Example arrays
int_array = [1, 2, 3, 4, 5]
float_array = [1.5, 2.7, 3.2, 4.8, 5.1]

# Perform operations
println("Integer Array: ", int_array)
println("Sum of int_array: ", array_sum(int_array))
println("Mean of int_array: ", array_mean(int_array))

println("\nFloat Array: ", float_array)
println("Sum of float_array: ", array_sum(float_array))
println("Mean of float_array: ", array_mean(float_array))

# Additional operations
mixed_array = [1, 2.5, 3, 4.7, 5]
println("\nMixed Array: ", mixed_array)
println("Sum of mixed_array: ", array_sum(mixed_array))
println("Mean of mixed_array: ", array_mean(mixed_array))