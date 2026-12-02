from fastapi import APIRouter, HTTPException

router = APIRouter()


@router.get("/facilities")
def list_facilities() -> list[dict]:
    return []


@router.get("/facilities/{facility_id}")
def get_facility(facility_id: str) -> dict:
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/municipalities/{psgc}/facilities")
def municipality_facilities(psgc: str) -> list[dict]:
    return []
