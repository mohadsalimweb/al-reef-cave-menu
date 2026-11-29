import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
import numpy as np
from PIL import Image

# ---------- karkadeh: full glass, square, background mirror-extended ----------
im = Image.open("incoming/karkadeh-notext.png").convert("RGB")
TOP, BOT = 185, 845
band = im.crop((0, TOP, im.width, BOT))          # 466 x 660
need = band.height - band.width                   # 194 px of width to add
left = need // 2
right = need - left

a = np.array(band)
lpad = a[:, :left][:, ::-1]                       # mirror of the left edge
rpad = a[:, a.shape[1] - right:][:, ::-1]
wide = np.hstack([lpad, a, rpad])
sq = Image.fromarray(wide)
assert sq.width == sq.height, (sq.width, sq.height)

sq.resize((560, 560), Image.LANCZOS).save(
    "assets/drink-jebel-sunset.jpg", "JPEG", quality=88, optimize=True)
sq.resize((300, 300), Image.LANCZOS).save(
    "docs/assets/drink-jebel-sunset.jpg", "JPEG", quality=78,
    optimize=True, progressive=True)
print("jebel sunset ->", sq.size, "-> 560 / 300")

# ---------- logo: replace the pixel-traced mark everywhere ----------
logo = Image.open("incoming/logo-clean.png").convert("RGBA")
logo = logo.crop(logo.getbbox())
logo.resize((760, int(logo.height * 760 / logo.width)), Image.LANCZOS).save("assets/mark.png")
logo.resize((300, int(logo.height * 300 / logo.width)), Image.LANCZOS).save(
    "docs/assets/mark.png", optimize=True)
print("mark ->", logo.size, "-> 760 / 300")
