#!/usr/bin/env python3
"""
A simple Python script to set a key-value pair in Redis.
"""

import redis
import sys

def connect_to_redis(host='localhost', port=6379, db=0):
    """Create a connection to Redis."""
    try:
        r = redis.Redis(host=host, port=port, db=db, decode_responses=True)
        # Test the connection
        r.ping()
        print("Successfully connected to Redis")
        return r
    except redis.ConnectionError:
        print("Error: Unable to connect to Redis")
        sys.exit(1)

def set_key_value(redis_conn, key, value):
    """Set a key-value pair in Redis."""
    try:
        redis_conn.set(key, value)
        print(f"Successfully set {key} = {value}")
    except Exception as e:
        print(f"Error setting key-value: {e}")

def main():
    # Connect to Redis (using default parameters)
    r = connect_to_redis()
    
    # Set a sample key-value pair
    sample_key = "greeting"
    sample_value = "Hello, Redis!"
    set_key_value(r, sample_key, sample_value)
    
    # Let's set another example key-value
    set_key_value(r, "counter", "100")
    set_key_value(r, "user:1000", "John Doe")
    
    # Verify by getting the values
    print("\nVerifying values:")
    print(f"{sample_key} = {r.get(sample_key)}")
    print(f"counter = {r.get('counter')}")
    print(f"user:1000 = {r.get('user:1000')}")

if __name__ == "__main__":
    main()