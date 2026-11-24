class Rating:
    userId = int
    movieId = int
    rating = float
    timestamp = int

    def __init__(self, userId, movieId, rating, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.rating = rating
        self.timestamp = timestamp

def getRatings():
    ratings = []

    with open('database/ratings.csv') as csvfile:
        next(csvfile)

        for line in csvfile:
            userId, movieId, rating, timestamp = line.strip().split(",")

            rating = Rating(userId, movieId, rating, timestamp)

            ratings.append(rating)

    return ratings