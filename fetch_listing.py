# after: read the same subreddit through Zenrows Fetch

import os
import requests
from bs4 import BeautifulSoup

API_KEY = os.environ["ZENROWS_API_KEY"]

SUBREDDIT = "Python"

url = f"https://www.reddit.com/r/{SUBREDDIT}/"

params = {
    "url": url,
    "apikey": API_KEY,
    "mode": "auto",
    "proxy_country": "us",
}

# return the same title and url fields the rss parser returned
def parse_listing(response):
    soup = BeautifulSoup(response.text, "html.parser")

    posts = []

    for post in soup.select("shreddit-post"):
        title = post.get("post-title")
        permalink = post.get("permalink")

        if title and permalink:
            posts.append({
                "title": title,
                "url": f"https://www.reddit.com{permalink}",
            })

    return posts

response = requests.get(
    "https://api.zenrows.com/v1/",
    params=params,
    timeout=180,
)

response.raise_for_status()
posts = parse_listing(response)

print("Posts found:", len(posts))

for post in posts[:3]:
    print("Title:", post["title"])
    print("URL:", post["url"])
    print()
