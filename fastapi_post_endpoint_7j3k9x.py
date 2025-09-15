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
    
    # In a real application, you would save to a database
    # For this example, we'll just return the item with its ID
    return {
        "id": item_id,
        "item": item.dict(),
        "total_price": item.price + (item.tax if item.tax else 0)
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "OK"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)