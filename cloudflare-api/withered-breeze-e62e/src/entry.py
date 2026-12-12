from fastapi import FastAPI
from workers import WorkerEntrypoint, asgi

# =====================================================
# STEP 1: Create FastAPI Application
# =====================================================

app = FastAPI(
    title="COVID-19 Analytics API",
    description="API for COVID-19 Analytics Portal",
    version="1.0.0"
)


# =====================================================
# STEP 2: Home API
# =====================================================

@app.get("/")
async def home():
    return {
        "message": "Welcome to COVID-19 Analytics API",
        "status": "Running Successfully"
    }


# =====================================================
# STEP 3: Health Check API
# =====================================================

@app.get("/health")
async def health_check():
    return {
        "status": "Healthy"
    }


# =====================================================
# STEP 4: COVID-19 Statistics API
# =====================================================

@app.get("/statistics")
async def covid_statistics():

    return {
        "total_patients": 236526,
        "female_patients": 107023,
        "male_patients": 129503,
        "outpatients": 99882,
        "hospitalized_patients": 136644,
        "death_recorded": 75965,
        "no_death_recorded": 160561,
        "average_age": 52.62
    }


# =====================================================
# STEP 5: Cloudflare Worker Entry Point
# =====================================================

class Default(WorkerEntrypoint):

    async def fetch(self, request):
        return await asgi.fetch(app, request, self.env)