// Groovy script with a closure for filtering a list
// File name: 4f2RzHJzBj.groovy

// Define a list of numbers
def numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

// Define a closure that filters even numbers
def filterEven = { it % 2 == 0 }

// Apply the filter closure to the list
def evenNumbers = numbers.findAll(filterEven)

// Print the results
println "Original list: ${numbers}"
println "Filtered list (even numbers): ${evenNumbers}"

// Define another closure that filters numbers greater than 5
def filterGreaterThanFive = { it > 5 }

// Apply this filter closure to the list
def greaterThanFive = numbers.findAll(filterGreaterThanFive)

// Print the results
println "Filtered list (greater than 5): ${greaterThanFive}"