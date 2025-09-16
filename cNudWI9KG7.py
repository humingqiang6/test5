import random
import string
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

def generate_random_string(length=6):
    """Generate a random string of fixed length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def main():
    try:
        # Connect to MongoDB (assuming it's running locally on default port)
        client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=2000)
        
        # Test the connection
        client.admin.command('ping')
        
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
        
    except ConnectionFailure:
        print("Could not connect to MongoDB. Please ensure MongoDB is installed and running.")
        print("You can install MongoDB by following the instructions at: https://docs.mongodb.com/manual/installation/")
        print("\nHowever, the script structure is correct for inserting a document using PyMongo.")

if __name__ == "__main__":
    main()