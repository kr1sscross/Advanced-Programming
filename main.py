from fastapi import FastAPI
from classes.cmovies import getMovies
from classes.clinks import getLinks
from classes.cratings import getRatings
from classes.ctags import getTags

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/movies")
async def get_movies():
    return getMovies()

@app.get("/links")
async def get_links():
    return getLinks()

@app.get("/ratings")
async def get_ratings():
    return getRatings()

@app.get("/tags")
async def get_tags():
    return getTags()
