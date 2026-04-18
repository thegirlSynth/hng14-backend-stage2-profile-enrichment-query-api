from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from uuid6 import uuid7
from schemas import CreateProfileRequest, ProfileResponse, ProfileSchema
from services import get_gender_data, get_age_data, get_nationality_data, classify_age, get_top_country
import crud_profile as profile
from models import Profile
from exceptions import http_exception_handler, validation_exception_handler, generic_exception_handler


app = FastAPI(root_path="/app1/api/profiles")

Base.metadata.create_all(bind=engine)

app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("", status_code=201)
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

@app.get("/{id}", status_code=200)
def get_profile(id: str, db: Session = Depends(get_db)):
    existing_profile = profile.get_by_id(db, id)

    if not existing_profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return {
        "status": "success",
        "data": ProfileResponse.model_validate(existing_profile)
        }

@app.get("", status_code=200)
def get_profiles(
    gender: str = None,
    country_id: str = None,
    age_group: str = None,
    db: Session = Depends(get_db)
):
    all_profiles = profile.get_all(db, gender, country_id, age_group)

    return {
        "status": "success",
        "count": len(all_profiles),
        "data": [ProfileSchema.model_validate(p) for p in all_profiles]
        }

@app.delete("/{id}", status_code=204)
def delete_profile(id: str, db: Session = Depends(get_db)):
    existing_profile = profile.get_by_id(db, id)

    if not existing_profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    profile.delete(db, existing_profile)
