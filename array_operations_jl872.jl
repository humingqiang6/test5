# Basic Array Operations in Julia
# This script demonstrates sum and mean calculations on arrays

using Statistics

# Function to calculate sum of array elements
function calculate_sum(arr)
    return sum(arr)
end

# Function to calculate mean of array elements
function calculate_mean(arr)
    return mean(arr)
end

# Example arrays
integer_array = [1, 2, 3, 4, 5]
float_array = [1.5, 2.7, 3.2, 4.8, 5.1]

# Perform operations on integer array
println("Integer Array: ", integer_array)
println("Sum of integer array: ", calculate_sum(integer_array))
println("Mean of integer array: ", calculate_mean(integer_array))

# Perform operations on float array
println("\nFloat Array: ", float_array)
println("Sum of float array: ", calculate_sum(float_array))
println("Mean of float array: ", calculate_mean(float_array))

# Perform operations on a randomly generated array
random_array = rand(1:100, 10)
println("\nRandom Array: ", random_array)
println("Sum of random array: ", calculate_sum(random_array))
println("Mean of random array: ", calculate_mean(random_array))