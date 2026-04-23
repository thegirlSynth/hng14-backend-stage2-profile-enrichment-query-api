from datetime import datetime
from typing import List
from pydantic import BaseModel, field_serializer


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
    country_name: str
    country_probability: float
    created_at: datetime

    @field_serializer("created_at")
    def serialize_created_at(self, value: datetime) -> str:
        return value.strftime("%Y-%m-%dT%H:%M:%SZ")

    class Config:
        from_attributes = True

class AllProfiles(BaseModel):
    data: List[ProfileSchema]
