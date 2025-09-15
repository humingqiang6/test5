#!/usr/bin/env python3
"""
PyMongo script to insert a document into a MongoDB collection
With proper error handling for when MongoDB is not available
"""

import random
import string

def generate_random_string(length=10):
    """Generate a random string of fixed length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def insert_document():
    """Insert a document into MongoDB with error handling"""
    try:
        # Try to import pymongo
        import pymongo
    except ImportError:
        print("pymongo is not installed. Please install it using: pip install pymongo")
        return
    
    try:
        # Connect to MongoDB (assuming local instance)
        client = pymongo.MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
        
        # Test the connection
        client.server_info() 
        
        # Access database
        db = client["test_database"]
        
        # Access collection
        collection = db["test_collection"]
        
        # Create a sample document
        document = {
            "name": f"Test User {generate_random_string(5)}",
            "email": f"user.{generate_random_string(5)}@example.com",
            "age": random.randint(18, 80),
            "random_data": generate_random_string(15)
        }
        
        # Insert document
        result = collection.insert_one(document)
        
        print(f"Document successfully inserted with ID: {result.inserted_id}")
        print(f"Document content: {document}")
        
        # Close connection
        client.close()
        
    except pymongo.errors.ServerSelectionTimeoutError:
        print("Could not connect to MongoDB. Please ensure MongoDB is installed and running.")
        print("You can install MongoDB with:")
        print("  - On Ubuntu/Debian: sudo apt-get install mongodb")
        print("  - On macOS with Homebrew: brew install mongodb-community")
        print("\nAfter installation, start MongoDB with:")
        print("  - sudo systemctl start mongodb (Linux)")
        print("  - brew services start mongodb-community (macOS)")
        print("\nThis is what the document would look like:")
        # Create a sample document for display
        document = {
            "name": f"Test User {generate_random_string(5)}",
            "email": f"user.{generate_random_string(5)}@example.com",
            "age": random.randint(18, 80),
            "random_data": generate_random_string(15)
        }
        print(f"Sample document: {document}")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    insert_document()