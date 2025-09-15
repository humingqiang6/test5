# Basic Array Operations in Julia

# Function to calculate the sum of an array
function array_sum(arr)
    return sum(arr)
end

# Function to calculate the mean of an array
function array_mean(arr)
    return mean(arr)
end

# Function to calculate both sum and mean
function array_stats(arr)
    arr_sum = array_sum(arr)
    arr_mean = array_mean(arr)
    return arr_sum, arr_mean
end

# Example usage
println("Basic Array Operations in Julia")
println("="^30)

# Create sample arrays
sample_array1 = [1, 2, 3, 4, 5]
sample_array2 = [10.5, 20.3, 15.7, 8.9, 12.1]
sample_array3 = [100, 200, 300]

println("\nSample Arrays:")
println("Array 1: ", sample_array1)
println("Array 2: ", sample_array2)
println("Array 3: ", sample_array3)

# Calculate and display results
println("\nResults:")
sum1, mean1 = array_stats(sample_array1)
println("Array 1 - Sum: $sum1, Mean: $mean1")

sum2, mean2 = array_stats(sample_array2)
println("Array 2 - Sum: $sum2, Mean: $mean2")

sum3, mean3 = array_stats(sample_array3)
println("Array 3 - Sum: $sum3, Mean: $mean3")

# Additional operations
println("\nAdditional Operations:")
println("Maximum value in Array 1: ", maximum(sample_array1))
println("Minimum value in Array 2: ", minimum(sample_array2))
println("Length of Array 3: ", length(sample_array3))