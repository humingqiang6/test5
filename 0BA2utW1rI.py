from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import json
import uuid

app = FastAPI()

# Define a Pydantic model for the POST request body
class PostData(BaseModel):
    name: str
    value: Any

# POST endpoint
@app.post("/submit-data/")
async def submit_data(data: PostData):
    # Generate a unique ID for this submission
    unique_id = str(uuid.uuid4())
    
    # Process the data (in this example, just returning it with an ID)
    response_data = {
        "id": unique_id,
        "received_data": data.dict(),
        "message": "Data received successfully"
    }
    
    return response_data

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "OK"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)