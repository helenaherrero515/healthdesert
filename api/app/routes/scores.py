from typing import Literal

from fastapi import APIRouter, HTTPException

from api.app.schemas.scores import (
    CompareRequest,
    DataQuality,
    MunicipalityScores,
    Scores,
    Versions,
)
from api.app.services.runs import Run, RunNotFound, current_run

router = APIRouter()

Layer = Literal["mismatch", "need", "supply", "resilience", "confidence"]
LAYER_FIELD = {
    "mismatch": "mismatch_score",
    "need": "need_score",
    "supply": "supply_score",
    "resilience": "resilience_score",
    "confidence": "confidence_score",
}


def _run() -> Run:
    try:
        return current_run()
    except RunNotFound as e:
        raise HTTPException(status_code=503, detail=str(e)) from e


def _to_model(run: Run, psgc: str) -> MunicipalityScores:
    r = run.scores.get(psgc)
    if r is None:
        raise HTTPException(status_code=404, detail=f"unknown PSGC {psgc}")
    m = run.manifest
    return MunicipalityScores(
        psgc=psgc,
        name=r.get("name"),
        population=r.get("population"),
        scores=Scores(
            need=r.get("need_score"),
            supply=r.get("supply_score"),
            mismatch=r.get("mismatch_score"),
            mismatch_class=r.get("mismatch_class"),
            resilience=r.get("resilience_score"),
        ),
        contributions={k[8:]: v for k, v in r.items() if k.startswith("contrib_") and v is not None},
        data_quality=DataQuality(score=r.get("data_quality_score"), confidence=r.get("confidence_score")),
        versions=Versions(**{k: m[k] for k in Versions.model_fields}),
    )


@router.get("/municipalities/{psgc}/scores", response_model=MunicipalityScores)
def municipality_scores(psgc: str) -> MunicipalityScores:
    return _to_model(_run(), psgc)


@router.get("/map/{layer}")
def map_layer(layer: Layer) -> dict:
    """GeoJSON points (municipality locations) carrying one score layer.

    Polygons replace points once boundaries are loaded into PostGIS.
    """
    run = _run()
    field = LAYER_FIELD[layer]
    features = []
    for row in run.municipalities.itertuples(index=False):
        rec = run.scores.get(row.psgc_code, {})
        features.append(
            {
                "type": "Feature",
                "geometry": {"type": "Point", "coordinates": [row.longitude, row.latitude]},
                "properties": {
                    "psgc": row.psgc_code,
                    "name": row.name,
                    layer: rec.get(field),
                    "confidence": rec.get("confidence_score"),
                },
            }
        )
    return {"type": "FeatureCollection", "features": features, "run_id": run.manifest["run_id"]}


@router.post("/compare", response_model=list[MunicipalityScores])
def compare(req: CompareRequest) -> list[MunicipalityScores]:
    run = _run()
    return [_to_model(run, p) for p in req.psgc_codes]
