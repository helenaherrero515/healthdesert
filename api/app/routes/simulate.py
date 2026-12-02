from fastapi import APIRouter, HTTPException

from api.app.schemas.simulate import (
    DisruptionRequest,
    DisruptionResult,
    PlacementRequest,
    PlacementResult,
)
from api.app.services.runs import RunNotFound, current_run
from api.app.services.simulation import place_facilities

router = APIRouter()

# Results are "simulated potential improvement", never a guarantee (plan §63).


@router.post("/simulate/facility", response_model=PlacementResult)
def simulate_facility(req: PlacementRequest) -> PlacementResult:
    try:
        run = current_run()
    except RunNotFound as e:
        raise HTTPException(status_code=503, detail=str(e)) from e
    result = place_facilities(
        run.municipalities,
        count=req.count,
        threshold_minutes=req.travel_threshold_minutes,
        vulnerability_weighted=req.objective == "vulnerable_population",
        region_psgc=req.region_psgc,
    )
    return PlacementResult(**result)


@router.post("/simulate/disruption", response_model=DisruptionResult)
def simulate_disruption(req: DisruptionRequest) -> DisruptionResult:
    # TODO: wire to healthdesert.resilience.disruption
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/recommendations/facility-placement", response_model=PlacementResult)
def facility_placement() -> PlacementResult:
    raise HTTPException(status_code=501, detail="Not implemented yet")
