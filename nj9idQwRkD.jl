# Basic Array Operations in Julia

# Function to calculate the sum of an array
function array_sum(arr)
    return sum(arr)
end

# Function to calculate the mean of an array
function array_mean(arr)
    return mean(arr)
end

# Function to demonstrate various array operations
function demonstrate_operations()
    # Create sample arrays
    arr1 = [1, 2, 3, 4, 5]
    arr2 = [10.5, 20.3, 30.7, 40.1, 50.9]
    arr3 = reshape(1:12, 3, 4)  # 3x4 matrix

    println("Array Operations Demo")
    println("====================")
    
    # Display arrays
    println("Array 1: ", arr1)
    println("Array 2: ", arr2)
    println("Array 3 (3x4 matrix):")
    println(arr3)
    
    # Calculate sum and mean
    println("\nSum of Array 1: ", array_sum(arr1))
    println("Mean of Array 1: ", array_mean(arr1))
    
    println("\nSum of Array 2: ", array_sum(arr2))
    println("Mean of Array 2: ", array_mean(arr2))
    
    # Operations on multi-dimensional arrays
    println("\nSum of all elements in Array 3: ", array_sum(arr3))
    println("Mean of all elements in Array 3: ", array_mean(arr3))
    
    # Sum along dimensions
    println("\nSum along rows (dims=1) of Array 3: ", sum(arr3, dims=1))
    println("Sum along columns (dims=2) of Array 3: ", sum(arr3, dims=2))
    
    # Mean along dimensions
    println("Mean along rows (dims=1) of Array 3: ", mean(arr3, dims=1))
    println("Mean along columns (dims=2) of Array 3: ", mean(arr3, dims=2))
end

# Run the demonstration
demonstrate_operations()