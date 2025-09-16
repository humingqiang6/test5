import redis
import random
import string

def generate_random_key():
    """Generate a random string for our Redis key"""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=10))

def main():
    # Connect to Redis (assuming it's running on localhost:6379)
    try:
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        # Generate a random key and set a value
        key = generate_random_key()
        value = "Hello, Redis!"
        
        # Set the key-value pair
        r.set(key, value)
        
        # Verify it was set
        retrieved_value = r.get(key)
        
        print(f"Set key: {key}")
        print(f"Value: {value}")
        print(f"Retrieved value: {retrieved_value}")
        
        # Let's set a few more examples
        r.set("user:1000:name", "Alice")
        r.set("user:1000:email", "alice@example.com")
        r.set("counter:page_views", 100)
        
        print("\nAdditional key-value pairs set:")
        print(f"user:1000:name = {r.get('user:1000:name')}")
        print(f"user:1000:email = {r.get('user:1000:email')}")
        print(f"counter:page_views = {r.get('counter:page_views')}")
        
    except Exception as e:
        print(f"Error connecting to Redis: {e}")
        print("Please ensure Redis is running on localhost:6379")

if __name__ == "__main__":
    main()