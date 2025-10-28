import requests
from bs4 import BeautifulSoup

URL = "https://www.imdb.com/chart/top"
headers = {"Accept-Language": "en-US,en;q=0.8"}  # helps get English titles

response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# Select all movie list items
movies = soup.select("li.ipc-metadata-list-summary-item")

print(f"Found {len(movies)} movies")

data = []

for movie in movies:
    title_tag = movie.select_one("h3")
    title = title_tag.get_text(strip=True) if title_tag else "N/A"

    year_tag = movie.select_one("span.sc-b189961a-8")
    year = year_tag.get_text(strip=True) if year_tag else "N/A"

    rating_tag = movie.select_one("span.ipc-rating-star")
    rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"

    data.append((title, year, rating))

# print first few results
for d in data[:5]:
    print(d)
