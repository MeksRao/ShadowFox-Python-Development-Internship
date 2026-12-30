"""Collect public page content from the official ShadowFox website."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup


DEFAULT_URL = "https://shadowfox.in/"
FIELDS = ["content_type", "text", "url"]


def scrape_shadowfox(page_url: str) -> list[dict[str, str]]:
    """Collect headings, paragraphs, and links from one ShadowFox page."""
    session = requests.Session()
    session.headers.update({"User-Agent": "ShadowfoxLearningScraper/1.0 (educational project)"})
    response = session.get(page_url, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    records: list[dict[str, str]] = []
    for tag in soup.select("h1, h2, h3, h4, p"):
        text = tag.get_text(" ", strip=True)
        if text:
            records.append({"content_type": tag.name, "text": text, "url": response.url})

    base_host = urlparse(response.url).netloc
    for link in soup.select("a[href]"):
        text = link.get_text(" ", strip=True)
        target_url = urljoin(response.url, link["href"])
        target = urlparse(target_url)
        if text and target.scheme in {"http", "https"} and target.netloc == base_host:
            records.append({"content_type": "link", "text": text, "url": target_url})

    return records


def save_csv(records: list[dict[str, str]], output_path: Path) -> None:
    """Write extracted page content to a UTF-8 CSV file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)


def main() -> int:
    parser = argparse.ArgumentParser(description="Scrape public content from ShadowFox.")
    parser.add_argument("--url", default=DEFAULT_URL, help="ShadowFox page URL (default: homepage)")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("shadowfox_data.csv"),
        help="CSV output path (default: shadowfox_data.csv beside this script)",
    )
    args = parser.parse_args()

    try:
        records = scrape_shadowfox(args.url)
        if not records:
            print("No headings, paragraphs, or same-site links were found on that page.")
            return 1
        save_csv(records, args.output)
    except requests.exceptions.RequestException as error:
        print(f"Website request failed: {error}")
        return 1
    except OSError as error:
        print(f"Could not write the CSV file: {error}")
        return 1

    print(f"Saved {len(records)} page records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
