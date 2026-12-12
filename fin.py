from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
import time
options = webdriver.EdgeOptions()

driver = webdriver.Edge(options=options)


html_file = Path('imdb_top_250_1.html').resolve()
driver.get(html_file.as_uri())

#<h4 class="ipc-title__text">12 Angry Men</h4>

movies = driver.find_elements(By.CLASS_NAME, "ipc-title__text")
title = []
for movie in movies:
    #print(movie.text)
    title.append(movie.text)
print(title)
print('Number of titles :', len(title))

movies = driver.find_elements(By.CLASS_NAME, "ipc-rating-star--rating")
rating = []
for movie in movies:
    #print(movie.text)
    rating.append(movie.text)
print(rating)
print('Number of ratings :', len(rating))


metadata = driver.find_elements(By.CLASS_NAME, "ipc-inline-list__item")
year = []
duration = []
for meta in metadata:
    if meta.text.isdigit() and len(meta.text) == 4:
        year.append(int(meta.text))
    elif 'h' in meta.text or 'm' in meta.text:
        duration.append(meta.text)
    else:
        continue
print(year)
print('Number of years :', len(year))
print(duration)
print('Number of durations :', len(duration))

title = title[1:]
title = title[:-4]
duration = duration[:-2]
rating = rating[:-1]


time.sleep(10)
driver.quit()