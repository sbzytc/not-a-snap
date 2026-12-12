"""instagram channel (experimental): read-only search via the private browser."""
raise SystemExit("disabled")
from core.browser import open_browser  # noqa: E402
from core.sessions import import_site_cookies  # noqa: E402

DOMAIN = "instagram.com"


def search(query):
    ctx = open_browser()
    import_site_cookies(ctx, DOMAIN)
    page = ctx.new_page()
    page.goto(f"https://www.instagram.com/search?q={query}")
    return [el.inner_text() for el in page.query_selector_all(".placeholder-result")][:20]
