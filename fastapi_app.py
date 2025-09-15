from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import json
import random
import string

app = FastAPI()

# Define a Pydantic model for the POST request body
class Item(BaseModel):
    name: str
    description: str
    price: float
    tax: float = None

# POST endpoint
@app.post("/items/")
async def create_item(item: Item):
    # Convert the Pydantic model to a dictionary
    item_dict = item.dict()
    
    # Add a computed field
    if item.tax:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    
    # Return the item with any additional processing
    return {
        "message": "Item created successfully",
        "item": item_dict
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)