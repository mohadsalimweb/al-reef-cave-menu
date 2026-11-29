"""Generate the Al Reef Cave menu QR code.

    python3 -I tools/make_qr.py "https://your-menu-url"

Writes into qr/ :
  menu-qr.png        2000 px, brand ink on paper, cave mark in the centre
  menu-qr-plain.png  pure black on white — use this if a printer complains
  menu-qr.svg        vector, for large-format or engraving
  table-card.html    printable 100x150 mm table card, open and print it

Error correction is set to H (~30% redundancy) so the centre logo never
costs you a scan.
"""

import os
import sys

sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")

import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qr")
MARK = os.path.join(ROOT, "assets", "mark.png")

INK = (43, 26, 15)
PAPER = (245, 235, 215)
SIZE = 2000          # final png edge, px
LOGO_FRACTION = 0.21  # logo width as a share of the QR edge
PLATE_RATIO = 1.30    # plate diameter as a multiple of logo width.
                      # 1.46 looked better but covered 7.4% of the code and
                      # stopped decoding at full resolution; 1.30 is 5.9%
                      # and passes 120px-2000px. Re-run tools/qr_sweep.py
                      # if you change either number.


def build(url, ink, bg, with_logo, flatten=False):
    qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_H,
                       box_size=10, border=3)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color=ink, back_color=bg).convert("RGB")
    img = img.resize((SIZE, SIZE), Image.NEAREST)

    if with_logo and os.path.exists(MARK):
        lw = int(SIZE * LOGO_FRACTION)
        if flatten:                      # plain single-colour variant
            mark = Image.open(MARK).convert("RGBA")
            mark = mark.crop(mark.getbbox())
            lh = max(1, int(mark.height * lw / mark.width))
            mark = mark.resize((lw, lh), Image.LANCZOS)
            pad = int(lw * 0.16)
            plate = Image.new("RGB", (lw + pad * 2, lh + pad * 2), bg)
            px, py = (SIZE - plate.width) // 2, (SIZE - plate.height) // 2
            img.paste(plate, (px, py))
            art = Image.new("RGBA", mark.size, ink + (255,))
            art.putalpha(mark.split()[-1])
            img.paste(art, (px + pad, py + pad), art)
        else:
            badge = logo_badge(MARK, ink, bg, lw)
            img.paste(badge, ((SIZE - badge.width) // 2,
                              (SIZE - badge.height) // 2), badge)

    return qr, img


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: make_qr.py <url>")
    url = sys.argv[1].strip()
    if not url.startswith(("http://", "https://")):
        sys.exit("url must start with http:// or https:// — that is what phones open")

    os.makedirs(OUT, exist_ok=True)

    qr, img = build(url, INK, PAPER, with_logo=True)
    img.save(os.path.join(OUT, "menu-qr.png"), optimize=True)

    _, plain = build(url, (0, 0, 0), (255, 255, 255), with_logo=False)
    plain.save(os.path.join(OUT, "menu-qr-plain.png"), optimize=True)

    try:
        import qrcode.image.svg as svg
        v = qrcode.QRCode(error_correction=ERROR_CORRECT_H, border=3,
                          image_factory=svg.SvgPathImage)
        v.add_data(url)
        v.make(fit=True)
        v.make_image().save(os.path.join(OUT, "menu-qr.svg"))
        svg_ok = True
    except Exception as e:                        # noqa: BLE001
        svg_ok = False
        print("svg skipped:", e)

    card = CARD.replace("{{URL}}", url)
    with open(os.path.join(OUT, "table-card.html"), "w", encoding="utf-8") as f:
        f.write(card)

    print("url      :", url)
    print("version  :", qr.version, "(modules per side:", 17 + 4 * qr.version, ")")
    print("wrote    : qr/menu-qr.png, qr/menu-qr-plain.png,",
          "qr/menu-qr.svg," if svg_ok else "", "qr/table-card.html")


CARD = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>بطاقة الطاولة · Table card</title>
<style>
  @page{size:100mm 150mm;margin:0}
  *{box-sizing:border-box}
  body{margin:0;background:#19110b;font-family:-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif}
  .card{
    width:100mm;height:150mm;margin:0 auto;padding:11mm 9mm 9mm;
    display:flex;flex-direction:column;align-items:center;text-align:center;
    background:
      radial-gradient(120% 70% at 50% -10%, #fbf4e5 0%, rgba(251,244,229,0) 60%),
      linear-gradient(176deg,#f5ebd7 0%,#ecdfc4 100%);
    color:#2b1a0f;position:relative;overflow:hidden;
  }
  .card::after{
    content:"";position:absolute;inset:5mm;
    border:1px solid rgba(107,78,49,.45);
    outline:1px solid rgba(168,121,58,.38);outline-offset:1.3mm;
  }
  .in{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center;justify-content:center;flex:1}
  img.mark{width:24mm;margin-bottom:1.5mm}
  .nm{font-family:"Noto Naskh Arabic","Geeza Pro",serif;font-weight:700;font-size:16pt;line-height:1.2}
  .nm-en{
    font-family:"Cormorant Garamond",Baskerville,"Hoefler Text",serif;font-weight:600;
    font-size:8pt;letter-spacing:.34em;text-indent:.34em;text-transform:uppercase;
    color:#6b4e31;margin-top:.8mm;
  }
  .rule{width:28mm;height:1px;background:rgba(107,78,49,.4);margin:3.5mm 0}
  img.qr{width:48mm;height:48mm;display:block;border-radius:1.5mm}
  .cta{margin-top:4mm;font-family:"Noto Naskh Arabic","Geeza Pro",serif;font-size:13.5pt;font-weight:700}
  .cta-en{
    font-family:"Cormorant Garamond",Baskerville,serif;font-size:10.5pt;
    letter-spacing:.17em;text-transform:uppercase;color:#6b4e31;margin-top:1mm;
  }
  .url{
    margin-top:5mm;font-size:6.6pt;letter-spacing:.06em;color:#90724f;
    direction:ltr;word-break:break-all;
  }
  @media print{body{background:#fff}.card{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
</style>
</head>
<body>
  <div class="card"><div class="in">
    <img class="mark" src="../assets/mark.png" alt="">
    <div class="nm">قهوة كهف الريف</div>
    <div class="nm-en">Al Reef Cave Coffee</div>
    <div class="rule"></div>
    <img class="qr" src="menu-qr.png" alt="QR">
    <div class="cta">امسح الرمز لعرض القائمة</div>
    <div class="cta-en">Scan for the menu</div>
    <div class="url">{{URL}}</div>
  </div></div>
</body>
</html>
"""



def logo_badge(mark_path, ink, bg, logo_px):
    """Centre art for the QR: contrast-boosted cave on a soft round plate.

    The flat artwork reads as a brown lump at 20 mm, so the cave mouth is
    pushed to near-black and the rock lifted, which is what makes the arch
    legible once the code is small.
    """
    sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
    import numpy as np

    m = Image.open(mark_path).convert("RGBA")
    m = m.crop(m.getbbox())
    h = max(1, int(m.height * logo_px / m.width))
    m = m.resize((logo_px, h), Image.LANCZOS)

    a = np.array(m).astype(float)
    rgb = a[:, :, :3]

    # A gentle S-curve, applied to every pixel: no masks. Thresholding the
    # dark pixels looked obvious but caught the rock's own shadows too, so
    # the whole thing turned into a black lump. This keeps the warm browns
    # and just widens the gap between the rock and the void inside it.
    x = rgb / 255.0
    x = np.clip((x - 0.42) * 1.22 + 0.44, 0.0, 1.0)
    rgb = x * 255.0

    mean = rgb.mean(axis=2, keepdims=True)
    rgb = np.clip(mean + (rgb - mean) * 1.08, 0, 255)   # keep the greens green

    a[:, :, :3] = np.clip(rgb, 0, 255)
    art = Image.fromarray(a.astype("uint8"))

    # soft round plate, slightly wider than the art, with a thin ring
    d = int(logo_px * PLATE_RATIO)
    ss = 4                                       # supersample for smooth edges
    plate = Image.new("RGBA", (d * ss, d * ss), bg + (0,))
    dr = ImageDraw.Draw(plate)
    dr.ellipse([0, 0, d * ss - 1, d * ss - 1], fill=bg + (255,))
    ring = max(1, int(d * ss * 0.016))
    dr.ellipse([ring, ring, d * ss - 1 - ring, d * ss - 1 - ring],
               outline=ink + (90,), width=ring)
    plate = plate.resize((d, d), Image.LANCZOS)

    plate.paste(art, ((d - logo_px) // 2, (d - art.height) // 2), art)
    return plate

if __name__ == "__main__":
    main()
