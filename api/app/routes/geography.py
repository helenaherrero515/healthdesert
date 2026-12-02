from fastapi import APIRouter, HTTPException

router = APIRouter()

# TODO: back these with the PostGIS repository in api/app/services once data is loaded.


@router.get("/regions")
def list_regions() -> list[dict]:
    return []


@router.get("/provinces")
def list_provinces() -> list[dict]:
    return []


@router.get("/municipalities")
def list_municipalities() -> list[dict]:
    return []


@router.get("/municipalities/{psgc}")
def get_municipality(psgc: str) -> dict:
    raise HTTPException(status_code=501, detail="Not implemented yet")
