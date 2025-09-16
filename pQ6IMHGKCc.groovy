// Groovy script with closure for filtering a list
def numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

// Closure for filtering even numbers
def filterEven = { it % 2 == 0 }

// Using the closure to filter the list
def evenNumbers = numbers.findAll(filterEven)

println "Original list: $numbers"
println "Filtered list (even numbers): $evenNumbers"

// Another example with a more complex closure
def filterGreaterThan = { threshold -> { it -> it > threshold } }
def filterAboveFive = filterGreaterThan(5)
def numbersAboveFive = numbers.findAll(filterAboveFive)

println "Numbers greater than 5: $numbersAboveFive"