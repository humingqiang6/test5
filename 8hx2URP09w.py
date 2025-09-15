# Python script demonstrating closure-like functionality for filtering lists
# File name: 8hx2URP09w.py

def create_filter_function(criteria):
    """Create a filter function based on the provided criteria."""
    def filter_function(item):
        return criteria(item)
    return filter_function

# Define a list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Create a filter function for even numbers (closure-like)
even_filter = create_filter_function(lambda x: x % 2 == 0)

# Apply the filter
even_numbers = list(filter(even_filter, numbers))

# Print the results
print("Original list:", numbers)
print("Even numbers:", even_numbers)

# Another example with strings
words = ["apple", "banana", "cherry", "date", "elderberry"]

# Create a filter function for long words (closure-like)
long_word_filter = create_filter_function(lambda x: len(x) > 5)

long_words = list(filter(long_word_filter, words))

print("\nOriginal words:", words)
print("Long words:", long_words)

# Using lambda directly
short_words = list(filter(lambda x: len(x) < 5, words))

print("Short words:", short_words)