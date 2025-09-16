import pymongo
import random
import string

def generate_random_string(length=8):
    """Generate a random string of fixed length."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def insert_document():
    # For demonstration purposes, we'll show the code that would insert a document
    # without actually connecting to a database
    
    # Document to insert (example)
    document = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "age": 30,
        "random_id": generate_random_string()
    }
    
    print("Document that would be inserted:")
    print(document)
    
    # In a real application, you would use:
    """
    # MongoDB connection string
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    
    # Create or connect to a database
    db = client["test_database"]
    
    # Create or connect to a collection
    collection = db["test_collection"]
    
    # Insert the document
    result = collection.insert_one(document)
    
    print(f"Document inserted with ID: {result.inserted_id}")
    
    # Close the connection
    client.close()
    """
    
    print("\nNote: This script is for demonstration purposes.")
    print("To actually insert into MongoDB, ensure you have:")
    print("1. A MongoDB instance running")
    print("2. Correct connection credentials")
    print("3. Proper network access to the database")

if __name__ == "__main__":
    insert_document()