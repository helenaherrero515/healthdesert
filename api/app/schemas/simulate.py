from typing import Literal

from pydantic import BaseModel, Field


class PlacementRequest(BaseModel):
    facility_type: Literal["BHS", "RHU", "Hospital L1"] = "RHU"
    count: int = Field(5, ge=1, le=20)
    objective: Literal["population", "vulnerable_population"] = "vulnerable_population"
    travel_threshold_minutes: int = Field(30, ge=5, le=180)
    region_psgc: str | None = None


class PlacementResult(BaseModel):
    recommended_psgc: list[str]
    population_newly_covered: int
    vulnerable_population_newly_covered: int
    assumptions: list[str]


class DisruptionRequest(BaseModel):
    scenario: Literal["nearest", "largest_nearby", "random_share", "facility_ids"]
    facility_ids: list[str] = []
    share: float = Field(0.2, gt=0, le=1)
    region_psgc: str | None = None


class DisruptionResult(BaseModel):
    population_affected: int
    affected_psgc: list[str]
    assumptions: list[str]
