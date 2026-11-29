import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
import importlib.util, math
import cv2

spec = importlib.util.spec_from_file_location("mq", "tools/make_qr.py")
mq = importlib.util.module_from_spec(spec); spec.loader.exec_module(mq)
URL = "https://mohadsalimweb.github.io/al-reef-cave-menu/"
det = cv2.QRCodeDetector()
SIZES = (2000, 1000, 600, 300, 180, 120)

for frac, plate in [(0.21,1.46),(0.21,1.30),(0.19,1.34),(0.18,1.32),(0.17,1.30),(0.16,1.28)]:
    mq.LOGO_FRACTION, mq.PLATE_RATIO = frac, plate
    _, img = mq.build(URL, mq.INK, mq.PAPER, with_logo=True)
    img.save("sweep.png")
    cv = cv2.imread("sweep.png")
    res = []
    for px in SIZES:
        sm = cv2.resize(cv, (px, px), interpolation=cv2.INTER_AREA)
        data, _, _ = det.detectAndDecode(sm)
        res.append("OK" if data == URL else "--")
    cover = math.pi * (frac*plate/2)**2 * 100
    print(f"logo {int(frac*100):>2}%  plate x{plate}  covers {cover:4.1f}%  " +
          "  ".join(f"{p}:{r}" for p, r in zip(SIZES, res)) +
          ("   <== ALL PASS" if all(r=="OK" for r in res) else ""))
