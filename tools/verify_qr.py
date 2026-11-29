import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
import cv2
import numpy as np

det = cv2.QRCodeDetector()
expected = sys.argv[1]
ok_all = True
for path in sys.argv[2:]:
    img = cv2.imread(path)
    for px in (2000, 600, 300, 180, 120):
        small = cv2.resize(img, (px, px), interpolation=cv2.INTER_AREA)
        data, _, _ = det.detectAndDecode(small)
        hit = data == expected
        if not hit:
            ok_all = False
        print(f"{path.split('/')[-1]:>20}  @{px:>5}px  {'OK' if hit else 'FAIL  -> ' + repr(data[:40])}")
print("\nALL PASS" if ok_all else "\nSOME FAILED")
