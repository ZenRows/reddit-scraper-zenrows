# before: read a subreddit through its RSS feed

import requests
import xml.etree.ElementTree as ET

SUBREDDIT = "Python"

url = f"https://www.reddit.com/r/{SUBREDDIT}/.rss"

headers = {
    "User-Agent": "python:reddit-data-research:v1.0 (read-only testing)"
}

def check_rss(response):
    root = ET.fromstring(response.content)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    entries = root.findall("atom:entry", ns)

    posts = []

    for entry in entries:
        title = entry.findtext("atom:title", namespaces=ns)
        link = entry.find("atom:link", ns)
        url = link.get("href") if link is not None else None

        if title and url:
            posts.append({"title": title, "url": url})

    return posts

response = requests.get(
    url,
    headers=headers,
    timeout=20,
)

response.raise_for_status()
posts = check_rss(response)

print("Posts found:", len(posts))
