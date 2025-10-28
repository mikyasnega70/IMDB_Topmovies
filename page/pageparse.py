from bs4 import BeautifulSoup
from parser.movie import MovieScrape
from locator.page_locator import PageLocator

class PageParser:
    def __init__(self, page):
        self.soup = BeautifulSoup(page, 'html.parser')

    def movies_parser(self, num):
        locator = PageLocator.page
        movies_toparse = self.soup.select(locator)
        print(f'DEBUG: found {len(movies_toparse)} movies')
        return [MovieScrape(movie) for movie in movies_toparse[:num]]
