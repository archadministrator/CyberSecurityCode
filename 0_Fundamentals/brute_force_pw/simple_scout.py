import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

BASE_URL = "http://localhost:3000"

visited = set()

queue = [BASE_URL]

while queue:
    url = queue.pop(0)
    if url in visited: 
        continue
    visited.add(url)

    try: 
        response = requests.get(url, timeout=3)
        soup = BeautifulSoup(response.text, "html.parser")
        print(response.status_code, url)

        for tag in soup.find_all("a", href=True):
            