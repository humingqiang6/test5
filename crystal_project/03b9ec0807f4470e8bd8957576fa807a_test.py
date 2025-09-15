# Test script for Crystal class

from crystal_queue_4c343809dd31460fb4d9a52fc492ec41 import Crystal

# Create a new queue
queue = Crystal()
print(f"Initial queue: {queue}")
print(f"Is empty: {queue.is_empty()}")

# Enqueue some items
queue.enqueue("Item 1")
queue.enqueue("Item 2")
queue.enqueue("Item 3")
print(f"After enqueuing 3 items: {queue}")
print(f"Size: {queue.size()}")

# Peek at the front item
print(f"Front item (peek): {queue.peek()}")

# Dequeue items
print(f"Dequeued item: {queue.dequeue()}")
print(f"Queue after dequeue: {queue}")
print(f"New size: {queue.size()}")

# Dequeue remaining items
print(f"Dequeued item: {queue.dequeue()}")
print(f"Dequeued item: {queue.dequeue()}")
print(f"Queue after dequeuing all: {queue}")
print(f"Is empty: {queue.is_empty()}")

# Test error handling
try:
    queue.dequeue()
except IndexError as e:
    print(f"Error: {e}")

try:
    queue.peek()
except IndexError as e:
    print(f"Error: {e}")
