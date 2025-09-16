import redis
import random
import string

# Connect to Redis server
r = redis.Redis(host='localhost', port=6379, db=0)

# Generate a random key name
key_name = "key_" + ''.join(random.choices(string.ascii_letters + string.digits, k=8))
value = "Hello, Redis!"

# Set the key-value pair
r.set(key_name, value)

print(f"Set {key_name} -> {value}")

# Retrieve and print the value to confirm
retrieved_value = r.get(key_name)
print(f"Retrieved {key_name} -> {retrieved_value.decode('utf-8')}")