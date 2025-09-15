from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import random
import string

app = FastAPI()

class PostData(BaseModel):
    name: str
    email: str
    message: str

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_chars}.py"

@app.post("/submit")
async def submit_data(data: PostData):
    """Endpoint that accepts POST request and saves data to a random .py file"""
    try:
        # Generate random filename
        filename = generate_random_filename()
        
        # Prepare data to save
        data_dict = data.dict()
        data_dict['endpoint'] = '/submit'
        data_dict['method'] = 'POST'
        
        # Save to file
        with open(filename, 'w') as f:
            f.write(f"# Data received on POST request\n")
            f.write(f"data = {json.dumps(data_dict, indent=2)}\n")
        
        return {
            "message": "Data saved successfully",
            "filename": filename,
            "data": data_dict
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving data: {str(e)}")

@app.get("/")
async def root():
    return {"message": "FastAPI POST endpoint ready"}