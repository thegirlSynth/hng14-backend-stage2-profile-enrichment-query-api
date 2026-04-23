from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Integer, DateTime, Index
from database import Base

class Profile(Base):
    __tablename__ = "profiles"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)

    gender = Column(String)
    gender_probability = Column(Float)

    age = Column(Integer)
    age_group = Column(String)

    country_id = Column(String(2))
    country_name = Column(String)
    country_probability = Column(Float)

    created_at = Column(DateTime)


Index("idx_gender", Profile.gender)
Index("idx_country", Profile.country_id)
Index("idx_age", Profile.age)
