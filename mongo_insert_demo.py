#!/usr/bin/env python3
"""
PyMongo script to insert a document into a MongoDB collection (simulated)
"""

import random
import string

def generate_random_string(length=10):
    """Generate a random string of fixed length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def insert_document():
    """Simulate inserting a document into MongoDB"""
    try:
        # In a real implementation, we would connect to MongoDB here:
        # client = pymongo.MongoClient("mongodb://localhost:27017/")
        # db = client["test_database"]
        # collection = db["test_collection"]
        
        # Create a sample document
        document = {
            "name": f"Test User {generate_random_string(5)}",
            "email": f"user.{generate_random_string(5)}@example.com",
            "age": random.randint(18, 80),
            "random_data": generate_random_string(15)
        }
        
        # Simulate insertion
        # In a real implementation: result = collection.insert_one(document)
        # Generate a fake ObjectId for demonstration
        fake_object_id = ''.join(random.choices(string.hexdigits.lower(), k=24))
        
        print("=== MongoDB Document Insertion Simulation ===")
        print(f"Document inserted with ID: {fake_object_id}")
        print(f"Document content: {document}")
        print("\nIn a real implementation, you would need:")
        print("1. pymongo installed (pip install pymongo)")
        print("2. A running MongoDB instance")
        print("3. Uncomment the MongoDB connection code")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    insert_document()