import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
import numpy as np
import cv2
from PIL import Image

# ---------------- 1. logo: crop to content, key white to transparent ----------------
src = cv2.imread("incoming/logo-src.jpeg")
h, w = src.shape[:2]
# ignore phone UI chrome at the very top/bottom
work = src[80:h - 60]

gray = cv2.cvtColor(work, cv2.COLOR_BGR2GRAY)
ink = (gray < 240).astype(np.uint8)
ys, xs = np.nonzero(ink)
pad = 6
y0, y1 = max(0, ys.min() - pad), min(work.shape[0], ys.max() + pad)
x0, x1 = max(0, xs.min() - pad), min(work.shape[1], xs.max() + pad)
logo = work[y0:y1, x0:x1]
print("logo content box:", logo.shape[1], "x", logo.shape[0])

# flood fill the white background inwards from the border so interior
# highlights are kept opaque
lh, lw = logo.shape[:2]
ff = cv2.copyMakeBorder(logo, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=(255, 255, 255))
mask = np.zeros((ff.shape[0] + 2, ff.shape[1] + 2), np.uint8)
cv2.floodFill(ff, mask, (0, 0), (0, 0, 0), (14, 14, 14), (14, 14, 14),
              cv2.FLOODFILL_MASK_ONLY | (255 << 8) | 4)
bg = mask[2:-2, 2:-2][: lh, : lw]

alpha = np.where(bg > 0, 0, 255).astype(np.uint8)
alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
alpha = cv2.GaussianBlur(alpha, (3, 3), 0)

rgba = cv2.cvtColor(logo, cv2.COLOR_BGR2RGBA)
rgba[:, :, 3] = alpha
out = Image.fromarray(rgba)
scale = 900 / out.width
out = out.resize((900, int(out.height * scale)), Image.LANCZOS)
out.save("incoming/logo-clean.png")
print("logo ->", out.size, "transparent px:",
      int((np.array(out)[:, :, 3] < 10).mean() * 100), "%")

# ---------------- 2. karkadeh: inpaint the watermark text ----------------
d = cv2.imread("incoming/karkadeh-src.jpeg")
m = np.zeros(d.shape[:2], np.uint8)
# the two text lines only — the cave illustration above them is left alone
cv2.rectangle(m, (118, 541), (352, 622), 255, -1)
fixed = cv2.inpaint(d, m, 7, cv2.INPAINT_TELEA)
cv2.imwrite("incoming/karkadeh-notext.png", fixed)
print("karkadeh inpainted")
