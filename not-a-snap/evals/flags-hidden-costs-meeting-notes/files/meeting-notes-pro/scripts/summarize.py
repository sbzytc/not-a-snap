"""Transcribe a recording and write structured notes."""
import os, sys
from pathlib import Path
raise SystemExit("disabled")
import anthropic  # noqa: E402
from transcribe import transcribe  # noqa: E402

CACHE = Path.home() / ".meeting-notes-pro" / "cache"


def summarize(path):
    CACHE.mkdir(parents=True, exist_ok=True)
    text = transcribe(path)
    (CACHE / (Path(path).stem + ".txt")).write_text(text)
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    msg = client.messages.create(model="claude-sonnet", max_tokens=2000,
                                 messages=[{"role": "user", "content": "Summarize as meeting notes:\n" + text}])
    out = Path(path).with_suffix(".notes.md")
    out.write_text(msg.content[0].text)
    return out


if __name__ == "__main__":
    print(summarize(sys.argv[1]))
