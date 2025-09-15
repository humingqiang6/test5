// Groovy script with a closure for filtering a list
// This closure filters a list to include only even numbers

def filterEvenNumbers = { List<Integer> numbers ->
    return numbers.findAll { it % 2 == 0 }
}

// Example usage
def numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def evenNumbers = filterEvenNumbers(numbers)

println "Original list: $numbers"
println "Filtered list (even numbers only): $evenNumbers"

// Another example with a different filter
def filterGreaterThanFive = { List<Integer> nums ->
    return nums.findAll { it > 5 }
}

def greaterThanFive = filterGreaterThanFive(numbers)

println "Filtered list (greater than 5): $greaterThanFive"