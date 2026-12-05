# قهوة كهف الريف · Kahf Al Reef Coffee — menu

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

**Print the QR at 25 mm or larger.** Verified to decode at 120, 180,
300, 600, 1000 and 2000 px (`tools/verify_qr.py`); error correction is H
(~30% redundancy) so the centre logo never costs you a scan.

**The centre badge.** The flat logo read as a brown lump at 20 mm, so
`logo_badge()` in `tools/make_qr.py` applies a gentle S-curve that widens
the gap between the rock and the void inside it, then sits the art on a
soft round plate with a thin ring. The curve is deliberately maskless —
thresholding the dark pixels also caught the rock's own shadows and
turned the whole thing black.

Two numbers control it, and **they interact with scanning**:

| | value | note |
|---|---|---|
| `LOGO_FRACTION` | 0.21 | logo width ÷ QR width |
| `PLATE_RATIO` | 1.30 | plate diameter ÷ logo width |

Together they cover 5.9% of the code. A plate of 1.46 looked better but
covered 7.4% and **stopped decoding at full resolution** — it still
scanned once downscaled, which is exactly the kind of bug that ships.
If you change either number, re-run `tools/qr_sweep.py`, which sweeps
combinations and prints coverage plus a pass/fail grid per size.

`qr/logo-size-options.png` compares the logo at 13% / 21% / 30% side by
side. All three scan; at 13% the arch is too small to read as a cave,
which is why 21% is the shipped default.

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
   price as `.. OMR`. Current caps, per your instruction:

   | | cap |
   |---|---|
   | all drinks | 1.600 |
   | all sweets | 1.500 |
   | San Sebastian | 1.800 (your stated exception) |

   The ladder runs 0.300 (karak) to 1.800. Re-apply or change the whole
   thing with `python3 -I tools/set_prices.py menu.html docs/index.html`
   — edit the `DRINKS` / `SWEETS` dicts at the top. It reprices block by
   block and **fails loudly if any item breaks its cap**.

   Two things to sanity check against your real costs:
   - **San Sebastian at 1.800 is now the single most expensive item on
     the menu**, above every drink and every other sweet. Deliberate?
   - **The Extras surcharges were left alone** (+0.200 alt milk, +0.150
     syrups, +0.300 saffron/rose, +0.300 extra shot). Against a 0.700
     espresso, an extra shot now costs 43% of the drink. Worth trimming.
2. **VAT line** says prices include VAT. Change or delete if you price
   ex-VAT.
3. **"Not Coffee"** (karak, matcha, herb tea, lemon & mint) was not on
   your boards — I added it so a non-coffee table isn't lost. Wrapped in
   `<!-- PROPOSED -->` in both files; delete if you don't serve it.
4. **"Cave Pairing" 4.500** is also new — an upsell you didn't list.
5. **Brand name — settled.** The carved wooden sign reads *KAHF AL REEF
   COFFEE*, matching the printed glassware, so both menus now say
   **Kahf Al Reef Coffee** / **Kahf Al Reef Sweets**. The draft boards'
   "Al Reef Cave Coffee" is gone everywhere.
6. **Logo — now the real artwork.** Your colour cave logo, white
   background keyed to transparent (`assets/mark.png` 760 px,
   `docs/assets/mark.png` 300 px). It replaced the version I had traced
   out of the board photo. Source was 266 × 151 px, so it is upscaled —
   still get the vector original before large-format print.
7. **Jebel Sunset / غروب الجبل** — the karkadeh (hibiscus) drink, 1.500,
   added as the fifth signature drink. Name is mine; karkadeh is dried
   hibiscus steeped and served iced, deep crimson and tart. Yours is
   served with mint, pineapple and strawberry. Tagged `No Coffee` since
   it is caffeine-free.
8. **Photo retouched.** The karkadeh shot had a watermark over the glass.
   I removed the two **text** lines by Poisson-cloning clean drink
   texture over them (`tools/fix_karkadeh.py`) and **kept the small cave
   logo**, since your other photos show the logo on the glass. Say if
   you want the logo gone too. Original is in `incoming/`.
9. **Cave Pairing removed.** It was my invention, not on your boards, and
   a drink-plus-sweet bundle cannot sit under a 2.000 cap without
   selling ~3.800 of product at a loss. The CSS is still there, so
   restoring the band is a paste job if you want it at ~3.200.

## Latest round (2 Dec)

**Date Rock removed** from both menus. `assets/sweet-date-rock.jpg` and
`docs/assets/sweet-date-rock.jpg` are now unused but kept.

**Three cakes added**, Arabic exactly as you gave it. Signature Sweets is
now six cards in a 3x2 grid on print, all photographed:

| EN label | AR | OMR |
|---|---|---|
| Al Reef Cheesecake | تشيزكيك كهف الريف | 1.900 |
| Al Reef Ferrero | فيريرو كهف الريف | 2.000 |
| Al Reef Red Velvet | سان سيباستيان رد فلفت الريف | 2.000 |

The English labels are shortened so they fit a 59 mm card; the Arabic is
verbatim. **The descriptions are my reading of the photographs**, not
your recipes — correct them: "chilled cream cheesecake, light and
smooth", "chocolate layers with hazelnut cream", "red velvet layers with
cream cheese frosting".

**Two cold drinks added** to Milk-Based, then mostly undone (5 Dec):
**Iced Al Reef Latte was removed** altogether, and **Iced Caramel Latte
kept but its photo dropped** — the two night cup shots did not match the
rest of the photography. Milk-Based is 7 items. All four derived crops
(`drink-iced-reef-latte.jpg`, `drink-iced-caramel-latte.jpg`, in both
`assets/` and `docs/assets/`) are deleted; the untouched originals are
still in `incoming/new-15.47.36.jpeg` and `incoming/new-15.48.34.jpeg`.

**Arabic fixed for Iced White Mocha** — was `آيس شيكن وايت موكا`, now
`آيس وايت موكا`, matching the English, which lost "Shaken" earlier.

### Three things to look at

1. **The cake photos don't match your other photography.** Your original
   nine are warm and rustic — cave stone, clay, wood, side light. The
   three new ones are bright studio shots on white linen and marble. In
   the 3x2 grid the top row reads as a different café from the bottom
   row. Worth reshooting them in the cave setup, or accepting it.
2. **Two items are now called San Sebastian.** You already had *San
   Sebastian Cheesecake* (basque, Belgian chocolate sauce, 2.000), and
   the new red velvet's Arabic is *سان سيباستيان رد فلفت الريف*. You also
   now have two cheesecakes (*Al Reef Cheesecake* and *San Sebastian*).
   Customers will ask what the difference is. I used your names as given.
3. **The takeaway cups carry a third logo.** The sticker on both drink
   cups is a palm-tree-and-sea sunset illustration reading *كهف الريف /
   AlReef Cave* — not the cave mark on the sign, the glassware and these
   menus. That is now three versions of the brand in circulation.

Also: the two drink photos are night phone shots taken on a service
counter, so they are much softer than the rest. I cropped tight to the
cups to keep the kettles and cabling out of frame, but they will not
hold up printed large.

## What was cut, and why

- **Cave Pairing** — see above.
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

## Can anyone change these files on GitHub?

No. The repo is public, so anyone can **read** and copy it, but only you
(and collaborators you add explicitly) can push. An outsider can fork it
or open a pull request — a suggestion that sits in a queue until you
merge it. Nobody can edit the live menu.

If you'd rather it not be publicly readable at all, GitHub Pages on a
private repo needs a paid plan; the alternative is any ordinary web host.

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
