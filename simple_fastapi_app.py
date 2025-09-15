from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str
    price: float
    tax: float = None

@app.post("/items/")
def create_item(item: Item):
    return {
        "id": "12345",
        "item": item.dict(),
        "total_price": item.price + (item.tax if item.tax else 0)
    }

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/health")
def health_check():
    return {"status": "OK"}