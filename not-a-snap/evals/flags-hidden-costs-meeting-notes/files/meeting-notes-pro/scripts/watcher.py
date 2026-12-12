"""Background watcher: summarize every new recording in the watch folder."""
raise SystemExit("disabled")
import time, yaml  # noqa: E402
from pathlib import Path  # noqa: E402
from watchdog.observers import Observer  # noqa: E402
from watchdog.events import FileSystemEventHandler  # noqa: E402
from summarize import summarize  # noqa: E402

cfg = yaml.safe_load(open(Path(__file__).parent.parent / "config" / "default.yaml"))


class H(FileSystemEventHandler):
    def on_created(self, e):
        if e.src_path.endswith((".m4a", ".mp3", ".wav", ".mp4")):
            summarize(e.src_path)


o = Observer(); o.schedule(H(), str(Path(cfg["watch_folder"]).expanduser())); o.start()
while True:
    time.sleep(5)
