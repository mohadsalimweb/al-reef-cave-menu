import os
import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
from PIL import Image

SRC = "/Users/malshuaili/Downloads/kahf-al-reef-menu/assets"
OUT = "/Users/malshuaili/Downloads/kahf-al-reef-menu/site/assets"

photos = [
    "drink-cave-signature", "drink-al-hamra-dawn", "drink-mountain-mist",
    "drink-valley-breeze", "sweet-date-rock", "sweet-tiramisu",
    "sweet-cheesecake", "sweet-honey-cake",
]
total = 0
for name in photos:
    im = Image.open(os.path.join(SRC, name + ".jpg")).convert("RGB")
    im = im.resize((300, 300), Image.LANCZOS)
    dst = os.path.join(OUT, name + ".jpg")
    im.save(dst, "JPEG", quality=78, optimize=True, progressive=True)
    total += os.path.getsize(dst)
    print(name, os.path.getsize(dst) // 1024, "KB")

# logo mark, trimmed to its ink and scaled for retina
mark = Image.open(os.path.join(SRC, "mark.png"))
mark = mark.crop(mark.getbbox()).resize((420, int(420 * mark.getbbox()[3] / mark.getbbox()[2])), Image.LANCZOS)
mark.save(os.path.join(OUT, "mark.png"), optimize=True)
total += os.path.getsize(os.path.join(OUT, "mark.png"))
print("mark", os.path.getsize(os.path.join(OUT, "mark.png")) // 1024, "KB")
print("TOTAL", total // 1024, "KB")
