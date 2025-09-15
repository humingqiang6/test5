// Groovy script to iterate over a list and print each item
def myList = ['apple', 'banana', 'cherry', 'date', 'elderberry']

println "Iterating over the list:"
myList.each { item ->
    println "Item: ${item}"
}

println "\nUsing traditional for loop:"
for (int i = 0; i < myList.size(); i++) {
    println "Item ${i}: ${myList[i]}"
}