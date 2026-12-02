from pydantic import BaseModel, Field


class Scores(BaseModel):
    need: float | None = Field(None, ge=0, le=100)
    supply: float | None = Field(None, ge=0, le=100)
    mismatch: float | None = Field(None, ge=0, le=100)
    mismatch_class: str | None = None
    resilience: float | None = Field(None, ge=0, le=100)


class DataQuality(BaseModel):
    score: float | None = Field(None, ge=0, le=100)
    confidence: float | None = Field(None, ge=0, le=100)


class Versions(BaseModel):
    run_id: str
    model_version: str
    feature_version: str
    data_version: str
    git_commit: str
    generated_at: str


class MunicipalityScores(BaseModel):
    psgc: str
    name: str | None
    population: int | None
    scores: Scores
    contributions: dict[str, float] = {}
    data_quality: DataQuality
    versions: Versions


class CompareRequest(BaseModel):
    psgc_codes: list[str] = Field(min_length=2, max_length=5)
