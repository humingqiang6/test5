import random
import string
from pymongo import MongoClient

def generate_random_string(length=6):
    """Generate a random string of fixed length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def main():
    # Connect to MongoDB (assuming it's running locally on default port)
    client = MongoClient('mongodb://localhost:27017/')
    
    # Access database and collection (will be created if they don't exist)
    db = client['test_database']
    collection = db['test_collection']
    
    # Create a sample document
    document = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "age": 30,
        "random_id": generate_random_string(8)
    }
    
    # Insert the document
    result = collection.insert_one(document)
    
    print(f"Document inserted with ID: {result.inserted_id}")
    print(f"Document content: {document}")

if __name__ == "__main__":
    main()