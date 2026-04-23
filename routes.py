from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from database import get_db
from sqlalchemy.orm import Session
from uuid6 import uuid7
from schemas import CreateProfileRequest, ProfileResponse
from services.services import get_gender_data, get_age_data, get_nationality_data, classify_age, get_top_country
import services.crud_profile_service as profile
from models import Profile
from services.filter_services import filter_query
from services.nlp_services import parse_query


router = APIRouter(prefix="/api/profiles")


@router.post("", status_code=201)
async def create_profile(payload: CreateProfileRequest, db: Session = Depends(get_db)):
    name = payload.name.strip().lower()

    if not name:
        raise HTTPException(status_code=400, detail="Name is required")

    existing = profile.get_by_name(db, name)
    if existing:
        return {
            "status": "success",
            "message": "Profile already exists",
            "data": ProfileResponse.model_validate(existing)
        }

    try:
        gender_data = await get_gender_data(name)
        age_data = await get_age_data(name)
        nationality_data = await get_nationality_data(name)
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))

    age_group = classify_age(age_data["age"])
    country = get_top_country(nationality_data["country"])

    new_profile = Profile(
        id=str(uuid7()),
        name=name,
        gender=gender_data["gender"],
        gender_probability=gender_data["probability"],
        sample_size=gender_data["count"],
        age=age_data["age"],
        age_group=age_group,
        country_id=country["country_id"],
        country_probability=country["probability"]
    )

    created = profile.create(db, new_profile)

    return {
        "status": "success",
        "data": ProfileResponse.model_validate(created)
        }

@router.get("/search", status_code=200)
def natural_language_query(
    q: str = Query(...),
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
):
    if not q or not q.strip():
        raise HTTPException(status_code=400, detail="Missing or Empty parameter")

    try:
        filters = parse_query(q)
        print(filters)
    except ValueError:
        raise HTTPException(
            status_code=422,
            detail="Unable to interpret query"
        )

    total, results = filter_query(
        db,
        **filters,
        page=page,
        limit=limit
    )

    return {
        "status": "success",
        "page": page,
        "limit": limit,
        "total": total,
        "data": [ProfileResponse.model_validate(p) for p in results],
    }

@router.get("/{id}", status_code=200)
def get_profile(id: str, db: Session = Depends(get_db)):
    existing_profile = profile.get_by_id(db, id)

    if not existing_profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return {
        "status": "success",
        "data": ProfileResponse.model_validate(existing_profile)
        }

@router.get("", status_code=200)
def filter_and_sort(
    gender: str = None,
    country_id: str = None,
    age_group: str = None,
    min_age: int = None,
    max_age: int = None,
    min_gender_probability: float = None,
    min_country_probability: float = None,
    sort_by: str = None,
    order: str = "asc",
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    total, results = filter_query(
        db,
        gender=gender,
        age_group=age_group,
        country_id=country_id,
        min_age=min_age,
        max_age=max_age,
        min_gender_probability=min_gender_probability,
        min_country_probability=min_country_probability,
        sort_by=sort_by,
        order=order,
        page=page,
        limit=limit,
    )

    return {
        "status": "success",
        "page": page,
        "limit": limit,
        "total": total,
        "data": [ProfileResponse.model_validate(p) for p in results],
    }

@router.delete("/{id}", status_code=204)
def delete_profile(id: str, db: Session = Depends(get_db)):
    existing_profile = profile.get_by_id(db, id)

    if not existing_profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    profile.delete(db, existing_profile)
