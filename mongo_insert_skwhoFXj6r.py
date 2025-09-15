#!/usr/bin/env python3
"""
PyMongo script to insert a document into a MongoDB collection
"""

from pymongo import MongoClient
from datetime import datetime
import random
import string
import sys

def get_random_string(length=6):
    """Generate a random string of fixed length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def main():
    try:
        # Connect to MongoDB (assuming local instance)
        client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=2000)
        
        # Test the connection
        client.server_info()  # Will raise an exception if cannot connect
        
        # Access database (will be created if it doesn't exist)
        db = client['test_database']
        
        # Access collection (will be created if it doesn't exist)
        collection = db['test_collection']
        
        # Create a sample document
        document = {
            "name": f"Test User {get_random_string()}",
            "email": f"user.{get_random_string()}@example.com",
            "created_at": datetime.now(),
            "score": random.randint(1, 100)
        }
        
        # Insert the document
        result = collection.insert_one(document)
        
        # Print the result
        print(f"Successfully inserted document with ID: {result.inserted_id}")
        print("Document content:")
        print(document)
        
        # Close the connection
        client.close()
        
    except Exception as e:
        print(f"Could not connect to MongoDB locally: {e}")
        print("Creating a sample document without database insertion:")
        
        # Create a sample document for demonstration
        document = {
            "name": f"Test User {get_random_string()}",
            "email": f"user.{get_random_string()}@example.com",
            "created_at": datetime.now(),
            "score": random.randint(1, 100)
        }
        
        print("Sample document that would be inserted:")
        print(document)

if __name__ == "__main__":
    main()