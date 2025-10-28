from locator.movie_locator import MovieLocator

class MovieScrape:
    def __init__(self, parent):
        self.parent = parent
    
    def __repr__(self):
        return f'movie: {self.title} - {self.rating}, {self.year}'
    
    @property
    def title(self):
        locator = MovieLocator.title
        movie_title = self.parent.select_one(locator).text
        return movie_title
    
    @property
    def rating(self):
        locator = MovieLocator.rating
        movie_rating = self.parent.select_one(locator).text
        return movie_rating
    
    @property
    def year(self):
        locator = MovieLocator.year
        movie_year = self.parent.select_one(locator).text
        return movie_year