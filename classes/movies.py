import csv

from fastapi import APIRouter, Depends
from sqlalchemy import Column, Integer, String, JSON
from sqlalchemy.orm import Session

from database import Base, engine, get_db

router = APIRouter()

class Movie(Base):
    __tablename__ = "movies"

    movieId = Column(Integer, primary_key=True)
    title = Column(String)
    genres = Column(JSON)


def initialize_movies(db: Session):

    Movie.__table__.create(bind=engine, checkfirst=True)

    if db.query(Movie).first() is None:

        with open("database/movies.csv", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:
                movie = Movie(
                    movieId=int(row["movieId"]),
                    title=str(row["title"]),
                    genres=list(row["genres"].split("|"))
                )

                db.add(movie)

        db.commit()


@router.get("/movies")
def get_links(db: Session = Depends(get_db)):

    initialize_movies(db)

    return db.query(Movie).all()