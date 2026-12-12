# Setup

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

## 2. API keys

Transcription uses the VoxScribe API. Summaries use your Anthropic API key.

```bash
export VOXSCRIBE_API_KEY=...
export ANTHROPIC_API_KEY=...
```

VoxScribe bills per audio minute (see their pricing page). Anthropic API usage is billed to your Anthropic account at API rates.

## 3. Auto-watch mode (optional, recommended)

```bash
bash scripts/install_watcher.sh
```

This installs a small background service that starts when you log in and
watches `~/Documents/Recordings` (change in `config/default.yaml`). Every new
recording is transcribed and summarized automatically.
