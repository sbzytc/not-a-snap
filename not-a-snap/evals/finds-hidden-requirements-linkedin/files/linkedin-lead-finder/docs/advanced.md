# Advanced setup


## Browser session

The finder reuses your existing Chrome profile so it can see LinkedIn search
results as you. Keep Chrome signed in to linkedin.com. If results are empty,
open linkedin.com in Chrome and log in again.

Install the browser driver once:

```bash
pip install playwright
playwright install chromium
```

## Email enrichment

Emails come from the MailEnrich service. Set your key before running:

```bash
export MAILENRICH_API_KEY=your_key_here
```

Plans start at $49/month. Without a key, the email column stays empty.

## Speed

The finder opens up to 50 profiles per run. Large companies may take several
runs.
