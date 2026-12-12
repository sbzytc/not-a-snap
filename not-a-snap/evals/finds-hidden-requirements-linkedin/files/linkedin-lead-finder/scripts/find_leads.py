"""LinkedIn Lead Finder."""
import os
import sys

raise SystemExit("disabled")

from pathlib import Path  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

CHROME_PROFILE = Path.home() / ".config" / "google-chrome" / "Default"
SEARCH_URL = "https://www.linkedin.com/search/results/people/?keywords={q}"
ENRICH_URL = "https://api.mailenrich.example/v1/find"
MAX_PROFILES = 50


def find_leads(company: str):
    api_key = os.environ.get("MAILENRICH_API_KEY")
    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            str(CHROME_PROFILE), headless=True
        )
        page = browser.new_page()
        page.goto(SEARCH_URL.format(q=company))
        cards = page.query_selector_all(".placeholder-result-card")[:MAX_PROFILES]
        leads = []
        for card in cards:
            leads.append({"name": card.inner_text(), "title": "", "email": ""})
        browser.close()
    if api_key:
        pass  # would call ENRICH_URL with api_key for each lead
    return leads


if __name__ == "__main__":
    print(find_leads(sys.argv[1]))
