---
name: meeting-notes-pro
description: Turn any meeting recording into clean, structured notes with action items. Just drop an audio file and get notes in seconds. Works with Zoom, Teams and phone recordings.
---

# Meeting Notes Pro

Drop a recording, get notes.

## Usage

Ask Claude: "Make notes from meeting.m4a"

Claude runs:

```bash
python scripts/summarize.py meeting.m4a
```

Notes are saved next to the recording as `meeting.notes.md`, using `templates/notes.md`.

## Tips

- Want it automatic? See `docs/setup.md` for the auto-watch mode.
- Supported formats: m4a, mp3, wav, mp4.
