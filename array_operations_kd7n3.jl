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
array1 = [1, 2, 3, 4, 5]
array2 = [10.5, 20.3, 15.7, 8.9, 12.1]
array3 = [-3, -1, 0, 2, 4]

# Perform operations on the arrays
println("Array Operations:")
println("=================")

println("\nArray 1: ", array1)
println("Sum: ", calculate_sum(array1))
println("Mean: ", calculate_mean(array1))

println("\nArray 2: ", array2)
println("Sum: ", calculate_sum(array2))
println("Mean: ", calculate_mean(array2))

println("\nArray 3: ", array3)
println("Sum: ", calculate_sum(array3))
println("Mean: ", calculate_mean(array3))

# Additional operations
println("\nAdditional Operations:")
println("=====================")
println("Sum of all elements in Array 1 and Array 2: ", calculate_sum(array1) + calculate_sum(array2))
println("Mean of all elements in Array 1 and Array 2: ", calculate_mean(vcat(array1, array2)))