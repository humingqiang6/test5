import random
import string

def generate_random_string(length=10):
    """Generate a random string of specified length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def insert_document():
    """Simulate inserting a sample document into MongoDB"""
    # In a real implementation, we would connect to MongoDB like this:
    # from pymongo import MongoClient
    # client = MongoClient('mongodb://localhost:27017/')
    
    # Access database and collection
    # db = client['test_database']
    # collection = db['test_collection']
    
    # Create a sample document
    document = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "age": 30,
        "random_id": generate_random_string()
    }
    
    # In a real implementation, we would insert the document like this:
    # result = collection.insert_one(document)
    # print(f"Document inserted with ID: {result.inserted_id}")
    
    # For demonstration purposes, we'll just print the document
    print("Simulating MongoDB document insertion...")
    print(f"Document to insert: {document}")
    inserted_id = generate_random_string()  # Simulate generated ID
    print(f"Document inserted with ID: {inserted_id}")
    
    # In a real implementation, we would retrieve the document like this:
    # inserted_doc = collection.find_one({"_id": result.inserted_id})
    # print(f"Retrieved document: {inserted_doc}")
    
    # For demonstration purposes, we'll just show what would be retrieved
    document["_id"] = inserted_id  # Add the ID to simulate what MongoDB does
    print(f"Retrieved document: {document}")
    
    # In a real implementation, we would close the connection like this:
    # client.close()

if __name__ == "__main__":
    insert_document()