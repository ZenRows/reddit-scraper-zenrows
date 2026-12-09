# How to Scrape Reddit Data as the RSS and API Shutdown Rolls Out

Python scripts that test which public Reddit retrieval methods still work after Reddit ended its RSS feeds and began closing public Data API access, then retrieve r/Python posts and comments with Zenrows Fetch and Extract.

Companion code for the Zenrows article [How to Scrape Reddit Data as the RSS and API Shutdown Rolls Out](https://www.zenrows.com/blog/how-to-scrape-reddit-data).

## Features

- Tests a subreddit's RSS feed, its unauthenticated `.json` endpoint and its Old Reddit listing, and prints the status, content type, any redirect and the posts found.
- Retrieves an r/Python discussion and the subreddit listing with Zenrows Fetch (`mode=auto`, `proxy_country=us`) and saves both as Markdown.
- Returns the discussion's post, comments and subreddit details as structured JSON with Zenrows Extract (`extract=auto`).
- Shows a before and after migration: an RSS parser and a Fetch-based replacement that returns the same `title` and `url` fields.
- Ships privacy-redacted copies of the captured outputs in `results/`.

## Prerequisites

- Python 3.10 or later
- A Zenrows API key for the Fetch and Extract scripts ([create a free account](https://app.zenrows.com/register))

`reddit_public_methods_test.py` and `rss_feed.py` need no API key.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/ZenRows/reddit-scraper-zenrows.git
cd reddit-scraper-zenrows
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

macOS and Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

The Zenrows scripts read the `ZENROWS_API_KEY` environment variable. `.env.example` documents the name; the scripts do not load a `.env` file, so set the variable in your terminal:

macOS and Linux:

```bash
export ZENROWS_API_KEY="your_zenrows_api_key"
```

Windows PowerShell:

```powershell
$env:ZENROWS_API_KEY="your_zenrows_api_key"
```

## Project structure

```text
.
├── results/
│   ├── fetch_listing.txt          # output of fetch_listing.py
│   ├── public_methods.txt         # output of reddit_public_methods_test.py
│   └── reddit_extracted.json      # Extract output, user details redacted
├── .env.example
├── .gitignore
├── fetch_listing.py               # after: subreddit posts through Zenrows Fetch
├── LICENSE
├── README.md
├── reddit_public_methods_test.py  # RSS, .json and Old Reddit checks
├── requirements.txt
├── rss_feed.py                    # before: subreddit posts through RSS
├── zenrows_extract.py             # discussion as structured JSON
└── zenrows_fetch.py               # discussion and listing as Markdown
```

## How it works

```text
r/Python URLs
  ↓
reddit_public_methods_test.py: RSS, .json and Old Reddit, called directly
  ↓
zenrows_fetch.py: the discussion and listing through Fetch, saved as Markdown
  ↓
zenrows_extract.py: the discussion through Fetch with extract=auto, saved as JSON
  ↓
rss_feed.py and fetch_listing.py: the same title and url fields, before and after
```

Fetch with `mode=auto` starts with the lowest-cost configuration and escalates only when a page needs it. `proxy_country=us` returns Reddit's pages with English labels.

## Running the project

Check the public methods:

```bash
python reddit_public_methods_test.py
```

Save the discussion and the listing as Markdown:

```bash
python zenrows_fetch.py
```

Extract the discussion as JSON:

```bash
python zenrows_extract.py
```

Run the migration pair:

```bash
python rss_feed.py
python fetch_listing.py
```

## Output

- `reddit_public_methods_test.py` prints each method's HTTP status, content type, redirect target and posts found. Since the RSS shutdown the feed returns HTTP 404.
- `zenrows_fetch.py` writes `reddit_post.md` and `reddit_listing.md` to the current directory.
- `zenrows_extract.py` writes `reddit_extracted.json` with three top-level fields: `comments`, `post` and `subreddit`.
- `rss_feed.py` now stops with `404 Client Error`; `fetch_listing.py` prints the posts it found with their titles and URLs.

The files in `results/` come from the run on December 9, 2026. Usernames, avatars, profile links, comment bodies, comment IDs and permalinks are redacted in `reddit_extracted.json`. A fresh run writes unredacted output to your working directory, so review it before sharing.

## Technologies

- Python
- Requests
- Beautiful Soup
- Zenrows Fetch and Extract

## Related article

This repository accompanies the Zenrows article [How to Scrape Reddit Data as the RSS and API Shutdown Rolls Out](https://www.zenrows.com/blog/how-to-scrape-reddit-data).
