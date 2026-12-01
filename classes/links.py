import csv

from fastapi import APIRouter, Depends
from sqlalchemy import Column, Integer
from sqlalchemy.orm import Session

from database import Base, engine, get_db

router = APIRouter()

class Link(Base):
    __tablename__ = "links"

    movieId = Column(Integer, primary_key=True)
    imdbId = Column(Integer)
    tmdbId = Column(Integer)


def initialize_links(db: Session):

    Link.__table__.create(bind=engine, checkfirst=True)

    if db.query(Link).first() is None:

        with open("database/links.csv", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:
                link = Link(
                    movieId=int(row["movieId"]),
                    imdbId=int(row["imdbId"]),
                    tmdbId=int(row["tmdbId"])
                )

                db.add(link)

        db.commit()


@router.get("/links")
def get_links(db: Session = Depends(get_db)):

    initialize_links(db)

    return db.query(Link).all()