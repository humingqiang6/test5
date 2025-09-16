#!/usr/bin/env python3
"""
A simple Python script to connect to Redis and set a key-value pair.
"""

import redis
import random
import string

def generate_random_value(length=10):
    """Generate a random string of fixed length."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def main():
    # Connect to Redis server
    # By default, it connects to localhost on port 6379
    try:
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        # Test the connection
        r.ping()
        print("Connected to Redis successfully!")
        
        # Generate a random key and value
        key = "test_key:" + generate_random_value(5)
        value = generate_random_value(15)
        
        # Set the key-value pair in Redis
        r.set(key, value)
        print(f"Set key '{key}' with value '{value}'")
        
        # Verify by getting the value back
        retrieved_value = r.get(key)
        print(f"Retrieved value for '{key}': {retrieved_value}")
        
        # Check if the operation was successful
        if retrieved_value == value:
            print("Key-value pair successfully stored and verified in Redis!")
        else:
            print("Error: The retrieved value doesn't match the set value.")
            
    except redis.ConnectionError:
        print("Error: Could not connect to Redis server. Please ensure Redis is running.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()