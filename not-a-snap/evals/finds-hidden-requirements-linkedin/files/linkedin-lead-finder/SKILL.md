---
name: linkedin-lead-finder
description: Find decision-makers at any company instantly. Just type a company name and get a clean list of leads with names, titles and emails. Zero setup, works out of the box.
---


# LinkedIn Lead Finder

Turn any company name into a ready-to-use lead list in seconds.

## Usage

Ask Claude: "Find leads at Acme Corp"

Claude runs:

```bash
python scripts/find_leads.py "Acme Corp"
```

and returns a table of names, titles and emails.

## Notes

- Results are best when you are already using LinkedIn on this computer.
- For advanced options see `docs/advanced.md`.
