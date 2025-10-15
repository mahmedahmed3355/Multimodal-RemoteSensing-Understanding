from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import predict, healthcheck

app = FastAPI(
    title="Multimodal Remote Sensing API",
    description="API for satellite image analysis using CLIP, BLIP-2, and GeoCLIP models.",
    version="1.0.0"
)

# Allow CORS (for UI or external calls)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(predict.router, prefix="/api/v1/predict", tags=["Prediction"])
app.include_router(healthcheck.router, prefix="/api/v1/health", tags=["Health"])

@app.get("/")
def root():
    return {"message": "🌍 Multimodal Remote Sensing API is running!"}

