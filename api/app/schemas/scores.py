from pydantic import BaseModel, Field


class Scores(BaseModel):
    need: float | None = Field(None, ge=0, le=100)
    capacity: float | None = Field(None, ge=0, le=100)
    access: float | None = Field(None, ge=0, le=100)
    supply_adequacy: float | None = Field(None, ge=0, le=100)
    mismatch: float | None = Field(None, ge=0, le=100)
    resilience: float | None = Field(None, ge=0, le=100)


class DataQuality(BaseModel):
    score: float | None = Field(None, ge=0, le=100)
    confidence: float | None = Field(None, ge=0, le=100)


class Versions(BaseModel):
    model_version: str
    feature_version: str
    data_version: str
    git_commit: str


class MunicipalityScores(BaseModel):
    psgc: str
    name: str
    population: int | None
    scores: Scores
    contributions: dict[str, float] = {}
    data_quality: DataQuality
    versions: Versions


class CompareRequest(BaseModel):
    psgc_codes: list[str] = Field(min_length=2, max_length=5)
