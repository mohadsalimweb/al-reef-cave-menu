import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
import numpy as np
import cv2

d = cv2.imread("incoming/karkadeh-src.jpeg")

# destination: the two watermark text lines
DX0, DY0, DX1, DY1 = 116, 538, 354, 625
pw, ph = DX1 - DX0, DY1 - DY0

# source: clean red drink + ice just above the cave illustration
SY0 = 392
patch = d[SY0:SY0 + ph, DX0:DX0 + pw].copy()

# feathered mask so the seam is not a hard edge
mask = np.zeros((ph, pw), np.uint8)
cv2.rectangle(mask, (4, 4), (pw - 5, ph - 5), 255, -1)
mask = cv2.GaussianBlur(mask, (9, 9), 0)

center = (DX0 + pw // 2, DY0 + ph // 2)
out = cv2.seamlessClone(patch, d, mask, center, cv2.NORMAL_CLONE)
cv2.imwrite("incoming/karkadeh-notext.png", out)
print("cloned", (pw, ph), "from y", SY0, "to", center)
