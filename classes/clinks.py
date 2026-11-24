class Link:
    movieId = int
    imdbId = int
    tmdbId = int

    def __init__(self, movieId, imdbId, tmdbId):
        self.movieId = movieId
        self.idbId = imdbId
        self.tmdbId = tmdbId

def getLinks():
    links = []

    with open('database/links.csv') as csvfile:
        next(csvfile)

        for line in csvfile:
            movieId, imdbId, tmdbId = line.strip().split(",", 2)

            link = Link(movieId, imdbId, tmdbId)

            links.append(link)

    return links