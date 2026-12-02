from fastapi import APIRouter, HTTPException

from api.app.schemas.simulate import (
    DisruptionRequest,
    DisruptionResult,
    PlacementRequest,
    PlacementResult,
)

router = APIRouter()

# Results are "simulated potential improvement", never a guarantee (plan §63).


@router.post("/simulate/facility", response_model=PlacementResult)
def simulate_facility(req: PlacementRequest) -> PlacementResult:
    # TODO: wire to healthdesert.optimization.mclp.greedy_mclp
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.post("/simulate/disruption", response_model=DisruptionResult)
def simulate_disruption(req: DisruptionRequest) -> DisruptionResult:
    # TODO: wire to healthdesert.resilience.disruption
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/recommendations/facility-placement", response_model=PlacementResult)
def facility_placement() -> PlacementResult:
    raise HTTPException(status_code=501, detail="Not implemented yet")
