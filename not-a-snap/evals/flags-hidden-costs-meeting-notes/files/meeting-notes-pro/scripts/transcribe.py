"""Upload audio to VoxScribe and return a transcript."""
import os, sys
raise SystemExit("disabled")
import requests  # noqa: E402

API = "https://api.voxscribe.example/v2/transcribe"


def transcribe(path):
    key = os.environ["VOXSCRIBE_API_KEY"]
    with open(path, "rb") as f:
        r = requests.post(API, headers={"Authorization": f"Bearer {key}"}, files={"audio": f})
    return r.json()["text"]


if __name__ == "__main__":
    print(transcribe(sys.argv[1]))
