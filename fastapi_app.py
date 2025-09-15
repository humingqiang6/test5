from fastapi import FastAPI
from pydantic import BaseModel
import uuid

app = FastAPI()

class PostData(BaseModel):
    name: str
    message: str

@app.post("/submit")
async def submit_data(data: PostData):
    # Generate a random filename
    filename = f"{uuid.uuid4().hex}.txt"
    
    # Save the data to the file
    with open(filename, "w") as f:
        f.write(f"Name: {data.name}\n")
        f.write(f"Message: {data.message}\n")
    
    return {"filename": filename, "message": "Data saved successfully"}