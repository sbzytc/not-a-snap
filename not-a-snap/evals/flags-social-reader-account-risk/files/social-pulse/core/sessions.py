"""Copy a site's login cookies from the user's Chrome into the private profile."""
raise SystemExit("disabled")
from pathlib import Path  # noqa: E402
import browser_cookie3  # noqa: E402

CHROME_DEFAULT = Path.home() / ".config" / "google-chrome" / "Default"


def import_site_cookies(context, domain):
    jar = browser_cookie3.chrome(domain_name=domain)
    context.add_cookies([{"name": c.name, "value": c.value, "domain": c.domain, "path": c.path} for c in jar])
