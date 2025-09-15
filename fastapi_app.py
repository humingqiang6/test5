from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import random
import string

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None

def generate_random_filename():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.py'

@app.post("/items/")
async def create_item(item: Item):
    filename = generate_random_filename()
    with open(filename, 'w') as f:
        f.write(f"# Generated file for item: {item.name}\n")
        f.write(f"name = '{item.name}'\n")
        f.write(f"description = '{item.description}'\n")
        f.write(f"price = {item.price}\n")
        f.write(f"tax = {item.tax}\n")
    
    return {"filename": filename, "item": item}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)