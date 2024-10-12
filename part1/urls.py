from bs4 import BeautifulSoup
from urllib.parse import urljoin
from urllib.request import urlopen
import argparse
import sys
import subprocess

BASE_URL = "https://www.autoscout24.com"
CARS_LISTING_URL = "https://www.autoscout24.com/lst"

if __name__ == "__main__":
  parser = argparse.ArgumentParser()
  parser.add_argument("-n", "--num_urls", type=int, default=150, help="Number of urls to scrape")
  args = parser.parse_args()

  n_urls_needed = args.num_urls

  page_num = 1

  while n_urls_needed:
    url = urljoin(CARS_LISTING_URL, f"?page={page_num}") # each cycle go to the next page of the listing

    try:
      with urlopen(url) as response:
        html = response.read().decode()
    except:
      try:
        response = subprocess.run(["curl", url], capture_output=True, check=True)
        html = response.stdout.decode()
      except:
        print(f"WARNING: Unable to fetch URL: {url}", file=sys.stderr)
        break

    soup = BeautifulSoup(html, 'html.parser')
    a_tags = soup.find_all('a', class_='ListItem_title__ndA4s') # find all links to car offers
    car_urls =  [urljoin(BASE_URL, a['href']) for a in a_tags] # the links are relative, so we need to join them with the base URL

    n_scraped_urls = len(car_urls)
    n_urls_print = min(n_urls_needed, n_scraped_urls) # unsure that we print exactly the number of urls specified by -n option

    for car_url in car_urls[:n_urls_print]:
      print(car_url)

    n_urls_needed -= n_urls_print
    page_num += 1
