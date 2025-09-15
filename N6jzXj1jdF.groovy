// Groovy script demonstrating a closure for filtering a list
// File generated on: Tue Sep 16 17:36:42 UTC 2025

// Define a sample list of numbers
def numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

// Create a closure for filtering even numbers
def evenFilter = { it % 2 == 0 }

// Apply the filter using the closure
def evenNumbers = numbers.findAll(evenFilter)

// Print the results
println "Original list: ${numbers}"
println "Even numbers: ${evenNumbers}"

// Another example with a more complex filter
def greaterThanFive = { it > 5 }
def filteredList = numbers.findAll(greaterThanFive)

println "Numbers greater than 5: ${filteredList}"

// Combining closures
def combinedFilter = { it > 5 && it % 2 == 0 }
def combinedResult = numbers.findAll(combinedFilter)

println "Even numbers greater than 5: ${combinedResult}"