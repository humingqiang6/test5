from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

# Initialize FastAPI app
app = FastAPI(title="Sample POST API", description="A simple API with a POST endpoint")

# Define a Pydantic model for the request body
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

# Define a POST endpoint
@app.post("/items/")
async def create_item(item: Item):
    """
    Create an item with the given details.
    
    - **name**: The name of the item
    - **description**: An optional description of the item
    - **price**: The price of the item
    - **tax**: An optional tax value
    """
    # In a real application, you would save this to a database
    # For now, we'll just return the item with a calculated total
    total_price = item.price + (item.tax if item.tax else 0)
    
    return {
        "item": item,
        "total_price": total_price,
        "message": f"Item '{item.name}' created successfully"
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)