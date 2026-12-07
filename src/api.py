#src/api.py -web API around our crew

from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field
from src.crew import run_crew

app=FastAPI(title="AI JOB APPLICATION ASSISTANT CREW")

class JobRequest(BaseModel):
    """The shape of data we accept. FastAPI rejects anything that doesn't fit."""
    resume: str = Field(min_length=50, max_length=8000)
    job_description: str = Field(min_length=30, max_length=8000)
    
@app.get("/health")
def health():
    """Simple check that the server is running."""
    return {"status": "ok"}


@app.post("/generate")
def generate(request: JobRequest):
    """Run the crew and return the results."""
    try:
        return run_crew(request.resume, request.job_description)
    except Exception as error:
        # Turn any crew crash into a clean HTTP 500 error message
        raise HTTPException(status_code=500, detail=f"Crew failed: {error}")
    

