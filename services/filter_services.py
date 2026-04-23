from fastapi import HTTPException
from models import Profile
from sqlalchemy.orm import Session


def filter_query(
        db: Session,
        gender=None,
        age_group=None,
        country_id=None,
        min_age=None,
        max_age=None,
        min_gender_probability=None,
        min_country_probability=None,
        sort_by=None,
        order="asc",
        page=1,
        limit=10,    
):
    query = db.query(Profile)

    #Filters
    if gender:
        if isinstance(gender, list):
            query = query.filter(Profile.gender.in_(gender))
        else:
            query = query.filter(Profile.gender.ilike(gender))
    if age_group:
        query = query.filter(Profile.age_group.ilike(age_group))
    if country_id:
        if isinstance(country_id, list):
            query = query.filter(Profile.country_id.in_(country_id))
        else:
            query = query.filter(Profile.country_id.ilike(country_id))
    if min_age is not None:
        query = query.filter(Profile.age >= min_age)
    if max_age is not None:
        query = query.filter(Profile.age <= max_age)
    if min_gender_probability is not None:
        query = query.filter(Profile.gender_probability >= min_gender_probability)
    if min_country_probability is not None:
        query = query.filter(Profile.country_probability >= min_country_probability)

    # Sorting
    sort_map = {
        "age": Profile.age,
        "created_at": Profile.created_at,
        "gender_probability": Profile.gender_probability,
    }

    if sort_by in sort_map:
        column = sort_map[sort_by]
        query = query.order_by(column.desc() if order == "desc" else column.asc())

    # Pagination
    if limit > 50 or limit < 1:
        raise HTTPException(status_code=422, detail="Invalid query parameters")
    if page < 1:
        raise HTTPException(status_code=422, detail="Invalid query parameters")
    
    limit = min(limit or 10, 50)
    page = page or 1
    offset = (page - 1) * limit

    total = query.count()
    results = query.offset(offset).limit(limit).all()

    return total, results
