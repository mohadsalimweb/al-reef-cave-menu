import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
import importlib.util
import cv2
from PIL import Image, ImageDraw

spec = importlib.util.spec_from_file_location("mq", "tools/make_qr.py")
mq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mq)

URL = "https://mohadsalimweb.github.io/al-reef-cave-menu/"
VARIANTS = [("small", 0.13), ("current", 0.21), ("large", 0.30)]

det = cv2.QRCodeDetector()
tiles = []
for label, frac in VARIANTS:
    mq.LOGO_FRACTION = frac
    _, img = mq.build(URL, mq.INK, mq.PAPER, with_logo=True)
    path = f"qr-{label}.png"
    img.save(path)

    # decode at realistic print/scan sizes
    cvimg = cv2.imread(path)
    results = []
    for px in (600, 300, 180, 120):
        small = cv2.resize(cvimg, (px, px), interpolation=cv2.INTER_AREA)
        data, _, _ = det.detectAndDecode(small)
        results.append("OK" if data == URL else "FAIL")
    print(f"{label:>8} ({int(frac*100)}%): " + "  ".join(
        f"{px}px={r}" for px, r in zip((600, 300, 180, 120), results)))
    tiles.append((label, frac, img.resize((520, 520), Image.LANCZOS), results))

# side-by-side comparison sheet
pad, cap = 26, 54
sheet = Image.new("RGB", (pad + (520 + pad) * len(tiles), 520 + pad + cap), (245, 235, 215))
d = ImageDraw.Draw(sheet)
for i, (label, frac, im, results) in enumerate(tiles):
    x = pad + i * (520 + pad)
    sheet.paste(im, (x, pad))
    ok = "scans at every size" if all(r == "OK" for r in results) else "FAILS at small size"
    d.text((x + 4, 520 + pad + 8), f"{label.upper()}  -  {int(frac*100)}% of width  -  {ok}",
           fill=(43, 26, 15))
sheet.save("qr-compare.png")
print("\nwrote qr-compare.png")
