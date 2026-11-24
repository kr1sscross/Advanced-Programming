class  Movie:
    movieId = int
    title = str
    genres = list

    def __init__(self, movieId, title, genres):
        self.movieId = movieId
        self.title = title
        self.genres = genres.split("|")

def getMovies():
    movies = []

    with open("database/movies.csv") as csvfile:
        next(csvfile)

        for line in csvfile:
            movieId, title, genres = line.strip().split(",", 2)

            movie = Movie(movieId, title, genres)

            movies.append(movie.__dict__)

    return movies