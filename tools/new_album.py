"""Import a folder of photos, strip metadata, choose a cover, and rebuild the photo page."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unicodedata

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("folder", type=Path)
parser.add_argument("--title", required=True)
parser.add_argument("--cover", required=True, help="exact source filename")
parser.add_argument("--location", default="")
parser.add_argument("--date", default="", help="year or YYYY-MM-DD")
parser.add_argument("--description", default="")
parser.add_argument("--astro", action="store_true")
args = parser.parse_args()
slug = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", args.title).encode("ascii", "ignore").decode().lower()).strip("-")
if not slug:
    parser.error("Choose a title with at least one letter or number in the album's URL slug.")
dest = ROOT / "albums" / slug
if dest.exists():
    parser.error(f"{dest.name} already exists. Use a different title, or edit the existing album.")
if not args.folder.is_dir():
    parser.error("Pass a folder of images.")
formats = {".jpg", ".jpeg", ".png", ".webp", ".avif", ".tif", ".tiff"}
sources = sorted(path for path in args.folder.iterdir() if path.is_file() and path.suffix.lower() in formats)
if args.cover not in {path.name for path in sources}:
    parser.error("The cover must be the exact name of a supported image in the source folder.")
with tempfile.TemporaryDirectory(prefix="album-", dir=ROOT / "albums") as tmp:
    staging = Path(tmp) / slug
    thumb_dir = staging / "thumbs"
    thumb_dir.mkdir(parents=True)
    captions = {}
    cover = ""
    for index, file in enumerate(sources, 1):
        name = f"{index:03d}.webp"
        with Image.open(file) as original:
            image = ImageOps.exif_transpose(original).convert("RGB")
            image.thumbnail((2560, 2560), Image.Resampling.LANCZOS)
            image.save(staging / name, quality=91, method=5)
            image.thumbnail((720, 720), Image.Resampling.LANCZOS)
            image.save(thumb_dir / name, quality=82, method=5)
        captions[name] = ""
        if file.name == args.cover:
            cover = name
    metadata = dict(title=args.title, location=args.location, date=args.date,
                    category="Astrophotography" if args.astro else "Travel",
                    description=args.description, cover=cover, captions=captions)
    (staging / "album.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    staging.rename(dest)
subprocess.run([sys.executable, str(ROOT / "tools/build.py"), "--photos-only"], cwd=ROOT, check=True)
print(f"Published locally at photography.html#album-{slug}. The album settings are in albums/{slug}/album.json.")
