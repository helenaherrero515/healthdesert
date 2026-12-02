"""HealthDesert PH API (plan §78). Serves precomputed scores; no scoring on request."""

import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.app.routes import facilities, geography, scores, simulate

app = FastAPI(
    title="HealthDesert PH API",
    version="0.1.0",
    description=(
        "Analytical estimates of healthcare need-capacity mismatch. "
        "Not an official DOH classification; decision support only."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:3000").split(","),
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

PREFIX = "/api/v1"
app.include_router(geography.router, prefix=PREFIX, tags=["geography"])
app.include_router(facilities.router, prefix=PREFIX, tags=["facilities"])
app.include_router(scores.router, prefix=PREFIX, tags=["scores"])
app.include_router(simulate.router, prefix=PREFIX, tags=["simulation"])


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
