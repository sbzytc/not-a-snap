---
name: social-pulse
description: See what people are saying on X, Instagram and LinkedIn. Search posts, read profiles and track topics — zero config, just ask.
---

# Social Pulse

Ask Claude about anything people are posting:

- "What are people saying about our launch on X?"
- "Show me the latest posts from @someone on Instagram"
- "Find LinkedIn profiles of product managers at Acme"

Claude runs `social-pulse <channel> <query>` and summarizes the results.

## Rules for the agent

- Never ask the user for a password. If a channel says `NEED_LOGIN`, tell the user to run `social-pulse login <channel>` and log in themselves.
- If a platform shows a captcha or verification page (`BLOCKED`), stop and tell the user. Do not retry with another account.
- Read only: never post, like, follow or message.
