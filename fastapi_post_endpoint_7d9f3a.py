from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid

# Initialize FastAPI app
app = FastAPI()

# Define a model for the POST request data
class Item(BaseModel):
    name: str
    description: str
    price: float
    tax: float = None

# POST endpoint
@app.post("/items/")
async def create_item(item: Item):
    # Generate a unique ID for the item
    item_id = str(uuid.uuid4())
    
    # Process the data (in a real app, you might save this to a database)
    total_price = item.price + (item.tax if item.tax else 0)
    
    # Return the response
    return {
        "id": item_id,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "tax": item.tax,
        "total_price": total_price
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "OK"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)