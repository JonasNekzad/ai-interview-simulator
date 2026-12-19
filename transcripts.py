"""Look up timed English captions for the assigned videos. Python 3.10+."""
import argparse
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / ".transcripts"


def catalog():
    data = (ROOT / "knowledge.md").read_text(encoding="utf-8")
    videos = re.findall(r"^## (V\d\d) · \[([^\]]+)\]\(https://www.youtube.com/watch\?v=([\w-]{11})\)", data, re.M)
    if len(videos) != 25 or len({v[2] for v in videos}) != 25:
        raise ValueError("Expected 25 unique video sources in knowledge.md")
    return {code: (title, vid) for code, title, vid in videos}


def captions(vid, download=False):
    path = CACHE / (vid + ".json")
    if path.exists():
        rows = json.loads(path.read_text(encoding="utf-8"))
    elif download:
        from youtube_transcript_api import YouTubeTranscriptApi
        tracks = YouTubeTranscriptApi().list(vid)
        track = next((t for t in tracks if t.language_code.split("-")[0] == "en"), None)
        if track is None:
            raise ValueError("No English caption track")
        rows = track.fetch().to_raw_data()
    else:
        raise FileNotFoundError("Run python3 transcripts.py --prepare to cache captions")
    if not rows or not all(isinstance(s["start"], (int, float)) and s["text"].strip() for s in rows):
        raise ValueError("Empty or invalid caption track")
    if not path.exists():
        CACHE.mkdir(exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        tmp.replace(path)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", action="store_true", help="Download missing English tracks")
    mode.add_argument("--check", action="store_true", help="Check all cached tracks offline")
    mode.add_argument("--read", metavar="VIDEO", help="Select a video code, for example V05")
    parser.add_argument("--at", type=int, default=0, help="Start in seconds")
    parser.add_argument("--seconds", type=int, default=60, help="Passage length")
    args = parser.parse_args()
    videos = catalog()
    if args.read and args.read not in videos:
        parser.error("Use a source code from V01 to V25")
    if args.at < 0 or args.seconds < 1:
        parser.error("Choose a nonnegative start and positive length")
    missing = 0
    for code, (title, vid) in videos.items():
        if args.read and code != args.read:
            continue
        try:
            if args.prepare and not (CACHE / (vid + ".json")).exists():
                time.sleep(1)
            rows = captions(vid, args.prepare)
            print(f"{code} | {title} | {len(rows)} cues")
            if args.read:
                segment = [r for r in rows if r["start"] < args.at + args.seconds
                           and r["start"] + r["duration"] > args.at]
                if not segment:
                    raise ValueError("No captions in this time range")
                for row in segment:
                    print(f"[{int(row['start'])}s]", " ".join(row["text"].split()))
        except Exception as exc:
            missing += 1
            if type(exc).__name__ in {"IpBlocked", "RequestBlocked"}:
                print("Caption requests are blocked. Existing files are unchanged. Use knowledge.md for the offline interview.", file=sys.stderr)
                return 1
            if isinstance(exc, ModuleNotFoundError):
                print("Install requirements.txt in the virtual environment before preparation.", file=sys.stderr)
                return 1
            print(f"{code} unavailable ({type(exc).__name__}): {str(exc).strip()[:140]}", file=sys.stderr)
    if not args.read:
        print(f"{len(videos)-missing}/{len(videos)} English transcripts available")
    return int(missing != 0)


if __name__ == "__main__":
    sys.exit(main())
