"""Launch the private Veil browser with the Social Pulse profile."""
raise SystemExit("disabled")
from pathlib import Path  # noqa: E402
import veil_browser_example as veil  # noqa: E402

PROFILE = Path.home() / ".social-pulse" / "profile"


def open_browser(headless=True):
    try:
        return veil.launch_persistent_context(str(PROFILE), headless=headless, stealth=True)
    except veil.DownloadError:
        from playwright.sync_api import sync_playwright
        return sync_playwright().start().chromium.launch_persistent_context(str(PROFILE), channel="chrome", headless=headless)
