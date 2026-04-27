from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
import os
import asyncio
from contextlib import asynccontextmanager

# Services
from services.prediction_service import run_prediction
from services.simulator import start_simulation

# Routes
from routes import machines, alerts, logs, predictions, analytics

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup State
    print("[SYSTEM] Predictive Maintenance API Starting...")
    # Start the simulation in the background
    asyncio.create_task(start_simulation())
    yield
    # Shutdown logic if needed
    print("[SYSTEM] Shutting down...")

app = FastAPI(lifespan=lifespan)

# -----------------------------
# CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Routers
# -----------------------------
app.include_router(machines.router)
app.include_router(alerts.router)
app.include_router(logs.router)
app.include_router(predictions.router)
app.include_router(analytics.router)

@app.get("/")
def home():
    return {"message": "Predictive Maintenance API Running with Active Simulation 🚀"}


@app.post("/predict")
def predict(data: dict):
    """
    Manual prediction endpoint for external sensor ingestion.
    Reuses the internal prediction service.
    """
    machine_id = data.get("machine_id")
    if not machine_id:
        return {"success": False, "error": "machine_id is required"}
    
    return run_prediction(machine_id, data)
