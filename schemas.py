from datetime import datetime
from typing import List

from pydantic import BaseModel


class CreateProfileRequest(BaseModel):
    name: str


class ProfileSchema(BaseModel):
    id: str
    name: str
    gender: str
    age: int
    age_group: str
    country_id: str

    class Config:
        from_attributes = True


class ProfileResponse(ProfileSchema):
    gender_probability: float
    sample_size: int
    country_probability: float
    created_at: datetime

    class Config:
        from_attributes = True

class AllProfiles(BaseModel):
    data: List[ProfileSchema]
