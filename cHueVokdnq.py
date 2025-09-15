#!/usr/bin/env python3
"""
Script to set a key-value pair in Redis
"""

import redis
import random
import string

def generate_random_value(length=10):
    """Generate a random string of fixed length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def main():
    # Connect to Redis
    # Assuming Redis is running on localhost with default port 6379
    try:
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        # Check if Redis is accessible
        r.ping()
        print("Connected to Redis successfully!")
        
        # Generate a random key and value
        key = "test_key_" + generate_random_value(5)
        value = generate_random_value(15)
        
        # Set the key-value pair in Redis
        r.set(key, value)
        print(f"Set key '{key}' with value '{value}'")
        
        # Verify by getting the value back
        retrieved_value = r.get(key)
        print(f"Retrieved value for '{key}': {retrieved_value}")
        
    except redis.ConnectionError:
        print("Error: Could not connect to Redis. Please ensure Redis is running.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()