"""Writes media.json: every file under panel/ and audio/ with its size and SHA-256, and where the launcher downloads it.

Run it with the commit that holds the files: python make_manifest.py <commit>. The file URLs are pinned to that
commit, so the edge (jsDelivr, then raw.githubusercontent.com) can cache them for good.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = "Galaxies-Reborn/launcher-media"
ALLOWED = {"panel": {".mp4", ".jpg"}, "audio": {".mp3", ".ogg", ".m4a"}}


def main():
    commit = sys.argv[1] if len(sys.argv) > 1 else ""
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        sys.exit("Give the full commit that holds the media files.")
    files = []
    for folder, extensions in ALLOWED.items():
        for path in sorted((ROOT / folder).iterdir()):
            if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,95}", path.name) or path.suffix not in extensions:
                sys.exit(f"Unsupported file name: {folder}/{path.name}")
            data = path.read_bytes()
            files.append({"path": f"{folder}/{path.name}", "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    manifest = {
        "schema": 1,
        "bases": [f"https://cdn.jsdelivr.net/gh/{REPO}@{commit}/", f"https://raw.githubusercontent.com/{REPO}/{commit}/"],
        "files": files,
    }
    (ROOT / "media.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"media.json: {len(files)} files, {sum(f['bytes'] for f in files) / 1048576:.1f} MiB, pinned to {commit[:12]}")


if __name__ == "__main__":
    main()
