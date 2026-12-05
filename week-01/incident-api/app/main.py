from fastapi import FastAPI

app = FastAPI(
    title="Incident Mangement API",
    description="Application support and incident management",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Incident Management API is running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }