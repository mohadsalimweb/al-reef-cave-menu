# قهوة كهف الريف · Al Reef Cave Coffee — menu

Built from the 11 WhatsApp photos (9 food shots + your 2 draft menu boards).
Three deliverables that share one set of prices:

```
menu.html                 print menu, 2 × A4 — edit this
Al-Reef-Cave-Menu.pdf     print-ready export

docs/                     the phone menu the QR points at
  index.html              responsive, AR/EN toggle, light + dark
  assets/                 ~160 KB total, loads fast on café data
                          (named docs/ because GitHub Pages serves it)

qr/                       regenerate with tools/make_qr.py <url>
  menu-qr.png             2000 px, brand colours, cave mark in the centre
  menu-qr-plain.png       black on white, for stubborn printers
  menu-qr.svg             vector, for large format or engraving
  table-card.html         100 × 150 mm table card — open and print

tools/                    Python helpers (image crops, QR, QR verification)
```

Print page 1 — Signature Drinks, Black & Filter, Milk-Based, Not Coffee, Extras.
Print page 2 — Signature Sweets (2 × 2 photo cards), Pastries & Bites,
Chilled Desserts, Cave Pairing. Deliberately short.

## The QR code

A QR holds only a short string, so it holds a **URL** — the menu itself
has to live at that URL. Flow: deploy `docs/` → get a URL → run

```
python3 -I tools/make_qr.py "https://your-url-here"
```

which rewrites everything in `qr/`, table card included.

**Print the QR at 25 mm or larger.** Verified to decode from 120 px up
(`tools/verify_qr.py`); error correction is H (~30% redundancy) so the
centre logo never costs you a scan.

**Point the QR at a URL you will still control in three years.** Table
cards are expensive to reprint. If there is any chance of changing host,
put a redirect you own in the middle — then the menu can move and the
printed QR keeps working.

## Printing the A4 menu

Open `menu.html` → Print → **100% scale, margins `None`, background
graphics ON**, A4. Or just send the PDF.

No web fonts and no network calls — identical offline and at a print
shop. Serif falls back Cormorant Garamond → Baskerville → Hoefler Text →
Times; Arabic falls back Noto Naskh → Geeza Pro → Al Bayan.

## Editing

- **Prices** are inline in `<span class="price">` (print) and
  `<div class="pr">` (phone). Omani 3-decimal convention: `2.200` = 2
  rial 200 baisa. Change them in **both** files.
- Each print page is `height: 297mm; overflow: hidden`, so anything that
  no longer fits is **silently clipped** — re-render both pages after
  editing. The `.spacer` div absorbs leftover height.
- Photo crops are 560 px (print) and 300 px (phone). To re-cut one with a
  different vertical bias see `tools/build_assets.py` (`ybias`, 0 = top).

## Decisions to confirm

1. **Prices are my suggestions**, not yours — your boards left every
   price as `.. OMR`. Benchmarked against Omani specialty cafés. Sanity
   check the margins before printing.
2. **VAT line** says prices include VAT. Change or delete if you price
   ex-VAT.
3. **"Not Coffee"** (karak, matcha, herb tea, lemon & mint) was not on
   your boards — I added it so a non-coffee table isn't lost. Wrapped in
   `<!-- PROPOSED -->` in both files; delete if you don't serve it.
4. **"Cave Pairing" 4.500** is also new — an upsell you didn't list.
5. **Brand name conflicts in your own material**: the printed glassware
   says *KAHF AL REEF COFFEE*, the draft boards say *AL REEF CAVE
   COFFEE* / *AL REEF CAVE SWEETS*. I followed the boards. Pick one.
6. **The logo is pixel-traced** from the board photo (158 × 93 px,
   luminance-keyed to transparent). Fine at the sizes used here, but get
   the vector original before any large-format print.

## What was cut, and why

- **Cakes & Cheesecakes** as a section — your call. Carrot & Walnut and
  Fudge Chocolate went with it; San Sebastian and Russian Honey moved
  into Signature Sweets because they are photographed.
- **The four sweets with no photograph**, so that every sweet on the menu
  has one. Signature Sweets is now a 2 × 2 grid of large photo cards.
  Shoot these four in the same setup as the others and they slot
  straight back in:

  | Item | AR | OMR | Description |
  |---|---|---|---|
  | Saffron Hills | تلال الزعفران | 2.600 | Milk cake soaked in saffron and mountain rose water |
  | Cave Treasure | كنز الكهف | 2.700 | Dark chocolate fondant with a molten centre |
  | Valley Sand | رمل الوادي | 2.500 | Lotus caramel biscuit or pistachio cheesecake |
  | Al Hamra Pearl | لؤلؤة الحمراء | 2.200 | Chilled layered cup with cream and seasonal fruit |

- Names shortened to stop them wrapping in two-column sections:
  "Belgian Chocolate Cookies" → "Belgian Cookies", "Almond / Chocolate
  Croissant" → "Croissant" + an `Almond · Choc.` tag, "Iced Shaken White
  Mocha" → "Iced White Mocha". Arabic for the cookies became
  `كوكيز بلجيكية`.

One photo crop is unused: `assets/drink-latte.jpg`.

## On faking the missing four photos

I can't. There is no image generator in this session, so I cannot
produce them, and pulling a stranger's tiramisu photo off the web for a
commercial menu is someone else's copyright.

Permissively-licensed stock (Pexels, Unsplash) *is* legal and I can
fetch it — but I'd advise against it here. Your nine photos share one
very specific look: stone and cave backdrops, clay dishware, warm
side light. Generic stock dropped next to them reads as cheap
immediately, and a customer who orders the pictured dish and gets a
different-looking one complains. Four more shots in your existing setup
is a 20-minute job for whoever took the first nine.
