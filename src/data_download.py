# src/data_download.py
import requests
from pathlib import Path
from urllib.parse import urlparse
import os
from src.config import RAW_DIR, DEFAULT_RAW_CSV

RAW_DIR.mkdir(parents=True, exist_ok=True)

def download(url: str, dest: Path = DEFAULT_RAW_CSV):
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(url, stream=True)
    r.raise_for_status()
    with open(dest, "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)
    return dest

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--url", required=True, help="CSV download URL")
    p.add_argument("--dest", default=str(DEFAULT_RAW_CSV))
    args = p.parse_args()
    print("Downloading to:", args.dest)
    download(args.url, Path(args.dest))
    print("Done.")
