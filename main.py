from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="COVID-19 Analytics API",
    description="API for COVID-19 Analytics Portal",
    version="1.0.0"
)

# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to COVID-19 Analytics API",
        "status": "Running Successfully"
    }

# Health Check API
@app.get("/health")
def health_check():
    return {
        "status": "Healthy"
    }