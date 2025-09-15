from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid
import json

app = FastAPI()

class PostData(BaseModel):
    name: str
    email: str
    message: str

@app.post("/submit")
async def submit_data(data: PostData):
    # Generate a random filename with .py extension
    filename = f"{uuid.uuid4().hex}.py"
    
    # Create content for the Python file
    content = f"""# Saved POST data
data = {json.dumps(data.dict(), indent=4)}
print(f"Data received: {{data}}")
"""
    
    # Save the data to the Python file
    try:
        with open(filename, "w") as f:
            f.write(content)
        return {"filename": filename, "message": "Data saved successfully to Python file"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving data: {str(e)}")

@app.get("/")
async def root():
    return {"message": "FastAPI POST endpoint - send POST data to /submit"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)