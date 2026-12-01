import csv

from fastapi import APIRouter, Depends
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Session

from database import Base, engine, get_db

router = APIRouter()

class Tag(Base):
    __tablename__ = "tags"
    userId = Column(Integer, primary_key=True)
    movieId = Column(Integer)
    tag = Column(String)
    timestamp = Column(Integer)


def initialize_tags(db: Session):

    Tag.__table__.create(bind=engine, checkfirst=True)

    if db.query(Tag).first() is None:

        with open("database/tags.csv", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:
                tag = Tag(
                    userId=int(row["userId"]),
                    movieId=int(row["movieId"]),
                    tag=str(row["tag"]),
                    timestamp=int(row["timestamp"])
                )

                db.add(tag)

        db.commit()


@router.get("/tags")
def get_links(db: Session = Depends(get_db)):

    initialize_tags(db)

    return db.query(Tag).all()