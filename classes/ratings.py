import csv

from fastapi import APIRouter, Depends
from sqlalchemy import Column, Integer, Float
from sqlalchemy.orm import Session

from database import Base, engine, get_db

router = APIRouter()

class Rating(Base):
    __tablename__ = "ratings"

    userId = Column(Integer, primary_key=True)
    movieId = Column(Integer)
    rating = Column(Float)
    timestamp = Column(Integer)


def initialize_ratings(db: Session):

    Rating.__table__.create(bind=engine, checkfirst=True)

    if db.query(Rating).first() is None:

        with open("database/ratings.csv", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:
                rating = Rating(
                    userId=int(row["userId"]),
                    movieId=int(row["movieId"]),
                    rating=float(row["rating"]),
                    timestamp=int(row["timestamp"])
                )

                db.add(rating)

        db.commit()


@router.get("/ratings")
def get_links(db: Session = Depends(get_db)):

    initialize_ratings(db)

    return db.query(Rating).all()