#!/usr/bin/env python3
"""Attach a downloaded Gemini cover to a GadgetQuant news story.

  python3 desks/attach_cover.py <slug> <~/Downloads/Gemini_Generated_Image_xxx.jpeg|png>

Centre-crops to 16:9, resizes to 1200x675 JPEG at public/images/<slug[:60]>.jpg, sets the story's
"image" field and removes any imageCredit (a generated illustration carries no photo credit).
Moves the original out of ~/Downloads into ~/.gq-desk/covers/ so other newsroom sessions can't grab it.
ALWAYS Read the file before attaching: ~/Downloads is shared with other newsrooms.
"""
import json, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEWS = ROOT / "src/data/news.json"
slug, src = sys.argv[1], Path(sys.argv[2]).expanduser()
assert src.exists(), f"no file {src}"
news = json.load(open(NEWS))
art = next((a for a in news if a["slug"] == slug), None)
assert art, f"no story {slug}"

w, h = (int(x) for x in subprocess.check_output(
    ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(src)], text=True).split()[-3::2])
if not 1.6 <= w / h <= 1.9:
    sys.exit(f"not 16:9 ({w}x{h}); regenerate as 16:9 landscape")
if w < 1200:
    sys.exit(f"too small ({w}x{h}); need >= 1200px wide")

name = f"{slug[:60]}.jpg"
out = ROOT / "public/images" / name
with tempfile.TemporaryDirectory() as td:
    tmp = Path(td) / "c.jpg"
    subprocess.check_call(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "85",
                           "--resampleWidth", "1200", str(src), "--out", str(tmp)], stdout=subprocess.DEVNULL)
    subprocess.check_call(["sips", "-c", "675", "1200", str(tmp), "--out", str(out)], stdout=subprocess.DEVNULL)

art["image"] = f"/images/{name}"
art.pop("imageCredit", None)
json.dump(news, open(NEWS, "w"), ensure_ascii=False, indent=2)

keep = Path.home() / ".gq-desk/covers"
keep.mkdir(parents=True, exist_ok=True)
shutil.move(str(src), keep / f"{time.strftime('%Y%m%d-%H%M')}-{slug[:60]}{src.suffix}")
print(f"attached public/images/{name} (from {w}x{h}) -> {slug}")
