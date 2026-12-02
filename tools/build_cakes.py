import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
from PIL import Image

# (source, output stem, vertical bias of the square crop 0=top .5=centre)
JOBS = [
    ("incoming/new-09.47.27.jpeg", "sweet-reef-cheesecake", 0.50),
    ("incoming/new-09.47.43.jpeg", "sweet-reef-ferrero",    0.50),
    ("incoming/new-09.52.16.jpeg", "sweet-reef-redvelvet",  0.46),
]

for src, stem, bias in JOBS:
    im = Image.open(src).convert("RGB")
    w, h = im.size
    s = min(w, h)
    left = (w - s) // 2
    top = max(0, min(h - s, int((h - s) * bias)))
    sq = im.crop((left, top, left + s, top + s))
    sq.resize((560, 560), Image.LANCZOS).save(
        f"assets/{stem}.jpg", "JPEG", quality=88, optimize=True)
    sq.resize((300, 300), Image.LANCZOS).save(
        f"docs/assets/{stem}.jpg", "JPEG", quality=78, optimize=True, progressive=True)
    print(f"{stem}: source {w}x{h} -> square {s} -> 560 / 300")
