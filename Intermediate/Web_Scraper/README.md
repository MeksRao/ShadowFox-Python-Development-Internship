
# Intermediate Task 1: Web Scraper

This script collects quotes, authors, and tags from the Quotes to Scrape demo
site and saves them to a CSV file.

## Requirements

- Python 3.10 or newer
- `requests`
- `beautifulsoup4`

Install the libraries from this folder:

```bash
python3 -m pip install -r requirements.txt
```

## Run the scraper

```bash
python3 scraper.py
```

By default, the script saves results to `scraped_data.csv` beside `scraper.py`.
Choose a different starting page or output file with `--url` and `--output`:

```bash
python3 scraper.py --output data/quotes.csv
```

The CSV contains the columns `quote`, `author`, and `tags`. The scraper follows
the site's next-page links and waits briefly between paginated requests.
