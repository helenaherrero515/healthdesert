from typing import Literal

from fastapi import APIRouter, HTTPException

from api.app.schemas.scores import CompareRequest, MunicipalityScores

router = APIRouter()

Layer = Literal["mismatch", "need", "capacity", "access", "resilience"]


@router.get("/municipalities/{psgc}/scores", response_model=MunicipalityScores)
def municipality_scores(psgc: str) -> MunicipalityScores:
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/map/{layer}")
def map_layer(layer: Layer) -> dict:
    """GeoJSON FeatureCollection for one score layer (precomputed and cached)."""
    return {"type": "FeatureCollection", "features": []}


@router.post("/compare")
def compare(req: CompareRequest) -> list[MunicipalityScores]:
    return []
