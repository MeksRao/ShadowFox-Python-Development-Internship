# Intermediate Task 1: Web Scraper

The primary scraper targets the official [ShadowFox website](https://shadowfox.in/).
It collects page headings, paragraphs, and same-site links into a UTF-8 CSV.
The original Quotes to Scrape exercise remains available as a separate demo.

## Requirements

- Python 3.10 or newer
- `requests`
- `beautifulsoup4`

Install the libraries from this folder:

```bash
python3 -m pip install -r requirements.txt
```

## Scrape ShadowFox

```bash
python3 shadowfox_scraper.py
```

By default, results are saved to `shadowfox_data.csv` beside the script. Choose
a different page or output file with `--url` and `--output`:

```bash
python3 shadowfox_scraper.py --url https://shadowfox.in/for-good --output data/shadowfox.csv
```

The CSV columns are `content_type`, `text`, and `url`. The scraper uses a
request timeout, checks HTTP status codes, and reports network and file errors.

## Optional Quotes to Scrape demo

```bash
python3 scraper.py
```

By default, the scraper writes `scraped_data.csv` beside `scraper.py`. You can
choose another destination with `--output`, or another starting page with
`--url`:

```bash
python3 scraper.py --output data/quotes.csv
```

This exercise uses a request timeout, checks HTTP status codes, reports network
and file errors, and waits briefly between paginated requests.
