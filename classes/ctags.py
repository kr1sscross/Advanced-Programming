class Tag:
    userId = int
    movieId = int
    tag = str
    timestamp = int

    def __init__(self, userId, movieId, tag, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.tag = tag
        self.timestamp = timestamp

def getTags():
    tags = []

    with open('database/tags.csv') as csvfile:
        next(csvfile)

        for line in csvfile:
            userId, movieId, tag, timestamp = line.strip().split(",")

            tag = Tag(userId, movieId, tag, timestamp)

            tags.append(tag)

    return tags