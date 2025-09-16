import random
import string
import json
from datetime import datetime

def generate_random_string(length=10):
    """Generate a random string of specified length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def save_to_file(data, filename):
    """Save data to a JSON file"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2, default=str)
    print(f"Data saved to {filename}")

def insert_document():
    """Create a sample document and save it to a file (mock MongoDB)"""
    # Create a sample document
    document = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "age": 30,
        "random_id": generate_random_string(),
        "created_at": datetime.now()
    }
    
    # Generate a random filename
    random_filename = f"document_{generate_random_string(8)}.json"
    
    # Save the document to a file
    save_to_file(document, random_filename)
    
    # Also save with a fixed name for easy access
    save_to_file(document, "last_inserted_document.json")
    
    print("Document created:", document)

if __name__ == "__main__":
    insert_document()