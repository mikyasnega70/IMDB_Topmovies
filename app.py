import json
import csv
import requests
from page.pageparse import PageParser

url = 'https://www.imdb.com/chart/top'
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Referer": "https://www.google.com/",
}

try:
    num = int(input('Enter the number of movies you want to scrape:'))
    data = []
    page = requests.get(url, headers=headers).content
    # print(page.status_code)
    # print(page.text[:500])

    movies = PageParser(page)

    for movie in movies.movies_parser(num):
        data.append(
            {'title':movie.title, 'rating':movie.rating, 'year':movie.year}
        )

    with open('movie.json', 'w') as file:
         json.dump(data, file, indent=4)

    # Save as CSV
    # with open('movie.csv', 'w', newline="") as file:
    #     fieldnames = ['title', 'rating', 'year']
    #     writer = csv.DictWriter(file,fieldnames=fieldnames)

    #     writer.writeheader()
    #     writer.writerows(data)
            
            

except ValueError:
    print('you enter wrong value')
except Exception as e:
    print(e)

