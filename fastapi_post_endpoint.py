from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid
import json
import os

app = FastAPI()

# Define a model for our POST request data
class Item(BaseModel):
    name: str
    description: str
    price: float
    tax: float = None

# POST endpoint that saves data to a file
@app.post("/items/")
async def create_item(item: Item):
    # Generate a random filename
    filename = f"item_{uuid.uuid4().hex}.json"
    
    # Convert item to dictionary and then to JSON
    item_dict = item.dict()
    
    # Save to file
    try:
        with open(filename, "w") as f:
            json.dump(item_dict, f)
        return {"message": "Item saved successfully", "filename": filename, "item": item_dict}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving item: {str(e)}")

# Health check endpoint
@app.get("/")
async def root():
    return {"message": "FastAPI server is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)