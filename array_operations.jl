# Basic Array Operations in Julia
# This script demonstrates common array operations like sum and mean

using Statistics

# Create sample arrays
array1 = [1, 2, 3, 4, 5]
array2 = [10, 20, 30, 40, 50]
array3 = [2.5, 3.7, 1.2, 8.9, 5.1]

println("Array Operations Example")
println("========================")

# Display the arrays
println("Array 1: ", array1)
println("Array 2: ", array2)
println("Array 3: ", array3)
println()

# Calculate sum of arrays
sum1 = sum(array1)
sum2 = sum(array2)
sum3 = sum(array3)

println("Sum of Array 1: ", sum1)
println("Sum of Array 2: ", sum2)
println("Sum of Array 3: ", sum3)
println()

# Calculate mean of arrays
mean1 = mean(array1)
mean2 = mean(array2)
mean3 = mean(array3)

println("Mean of Array 1: ", mean1)
println("Mean of Array 2: ", mean2)
println("Mean of Array 3: ", mean3)
println()

# Additional operations
println("Additional Operations")
println("--------------------")

# Element-wise operations
println("Element-wise sum of array1 and array2: ", array1 + array2)
println("Element-wise multiplication of array1 and array2: ", array1 .* array2)
println()

# Maximum and minimum values
println("Maximum value in array3: ", maximum(array3))
println("Minimum value in array3: ", minimum(array3))
println()

# Standard deviation
println("Standard deviation of array3: ", std(array3))

# Multi-dimensional arrays
println()
println("Multi-dimensional Array Operations")
println("----------------------------------")

matrix = [1 2 3; 4 5 6; 7 8 9]
println("Matrix:")
println(matrix)
println("Sum of all elements: ", sum(matrix))
println("Mean of all elements: ", mean(matrix))
println("Sum along columns: ", sum(matrix, dims=1))
println("Sum along rows: ", sum(matrix, dims=2))