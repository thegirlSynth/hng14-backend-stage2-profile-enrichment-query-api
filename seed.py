from datetime import datetime, timezone
import json
import uuid6
from sqlalchemy.dialects.sqlite import insert
from models import Profile
from database import SessionLocal, Base, engine


def seed_profiles():
    db = SessionLocal()

    Base.metadata.create_all(bind=engine)

    try:
        with open("seed_profiles.json") as f:
            data = json.load(f)

        profiles = data["profiles"]

        # attach IDs and time created
        for profile in profiles:
            profile["id"] = str(uuid6.uuid7())
            profile["created_at"] = datetime.now(timezone.utc)

        stmt = insert(Profile.__table__).values(profiles)

        stmt = stmt.on_conflict_do_nothing(
            index_elements=["name"]
        )

        db.execute(stmt)
        db.commit()

    finally:
        db.close()

    print("Database seeded successfully!")


if __name__ == "__main__":
    seed_profiles()
