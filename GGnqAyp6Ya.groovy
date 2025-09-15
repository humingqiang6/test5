// Groovy script demonstrating a closure for filtering a list
// File name: GGnqAyp6Ya.groovy

// Define a list of numbers
def numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

// Create a closure to filter even numbers
def evenFilter = { it % 2 == 0 }

// Apply the filter using the closure
def evenNumbers = numbers.findAll(evenFilter)

// Print the results
println "Original list: $numbers"
println "Even numbers: $evenNumbers"

// Another example with strings
def words = ["apple", "banana", "cherry", "date", "elderberry"]

// Closure to filter words with more than 5 characters
def longWordFilter = { it.length() > 5 }

def longWords = words.findAll(longWordFilter)

println "\nOriginal words: $words"
println "Long words: $longWords"

// Inline closure example
def shortWords = words.findAll { it.length() < 5 }

println "Short words: $shortWords"