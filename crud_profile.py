from sqlalchemy.orm import Session
from models import Profile


def get_by_name(db: Session, name: str):
    return db.query(Profile).filter(Profile.name == name).first()

def get_by_id(db: Session, id: str):
    return db.query(Profile).filter(Profile.id == id).first()

def get_all(db:Session, gender=None, country_id=None, age_group=None):
    query = db.query(Profile)

    if gender:
        query = query.filter(Profile.gender.ilike(gender))

    if country_id:
        query = query.filter(Profile.country_id.ilke(country_id))

    if age_group:
        query = query.filter(Profile.age_group.ilike(age_group))

    return query.all()


def create(db: Session, profile: Profile):
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


def delete(db: Session, profile:Profile):
    db.delete(profile)
    db.commit()

