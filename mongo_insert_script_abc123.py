#!/usr/bin/env python3
"""
PyMongo script to insert a document into a MongoDB collection
"""

import pymongo
import random
import string

def generate_random_string(length=10):
    """Generate a random string of fixed length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def insert_document():
    """Insert a document into MongoDB"""
    try:
        # Connect to MongoDB (assuming local instance)
        client = pymongo.MongoClient("mongodb://localhost:27017/")
        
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
        
        print(f"Document inserted with ID: {result.inserted_id}")
        print(f"Document content: {document}")
        
        # Close connection
        client.close()
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    insert_document()