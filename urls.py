from bs4 import BeautifulSoup
from urllib.parse import urljoin
from urllib.request import urlopen

BASE_URL = "https://www.autoscout24.com"
CARS_LISTING_URL = "https://www.autoscout24.com/lst"

page_num = 1
min_urls_needed = 150

while min_urls_needed > 0:
  url = urljoin(CARS_LISTING_URL, f"?page={page_num}")
  
  with urlopen(url) as response:
    html = response.read().decode('utf-8')
  
  soup = BeautifulSoup(html, 'html.parser')
  a_tags = soup.find_all('a', class_='ListItem_title__ndA4s')
  car_urls =  [urljoin(BASE_URL, a['href']) for a in a_tags]

  for car_url in car_urls:
      print(car_url)
      
  min_urls_needed -= len(car_urls)
  page_num += 1
