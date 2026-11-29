"""Set prices by item name, in both menus. Max price 2.000 OMR."""
import io
import re
import sys

PRICES = {
    # ---- drinks ----
    "The Cave Signature": "1.800",
    "Al Hamra Dawn": "2.000",
    "Mountain Mist": "1.800",
    "Valley Breeze": "1.900",
    "Jebel Sunset": "1.500",
    "Espresso": "0.800",
    "Americano": "1.000",
    "Rock Shadow": "1.200",
    "V60": "1.600",
    "Chemex": "2.000",
    "Cold Brew": "1.400",
    "Al Reef Cortado": "1.100",
    "Flat White": "1.300",
    "Cappuccino": "1.300",
    "Café Latte": "1.400",
    "Spanish Latte": "1.600",
    "Iced White Mocha": "1.800",
    "Omani Karak": "0.600",
    "Mountain Herb Tea": "1.000",
    "Matcha Latte": "1.700",
    "Lemon &amp; Mint": "1.200",
    # ---- sweets ----
    "Date Rock": "1.900",
    "Mountain Cloud": "1.800",
    "San Sebastian": "2.000",
    "Russian Honey": "1.800",
    "Belgian Cookies": "0.700",
    "Fudge Brownies": "1.200",
    "Cinnamon Roll": "1.100",
    "Croissant": "1.000",
    "Date / Banana Pudding": "1.400",
    "Mango / Berry Trifle": "1.500",
}

# price holders: print menu uses span.price / div.price / span.pr, phone uses div.pr
PRICE_RE = re.compile(r'(<(?:span|div)\s+class="(?:price|pr)">)(\d\.\d{3})(</(?:span|div)>)')


def reprice(path, names):
    s = io.open(path, encoding="utf-8").read()
    changed = []
    for name, new in names.items():
        # every place the item name appears as a displayed label
        hits = [m.start() for m in re.finditer(re.escape(">" + name), s)]
        if not hits:
            print("  !! name not found:", name)
            continue
        for h in hits:
            m = PRICE_RE.search(s, h)
            if not m:
                print("  !! no price after:", name)
                continue
            if m.group(2) != new:
                s = s[:m.start()] + m.group(1) + new + m.group(3) + s[m.end():]
                changed.append(f"{name} {m.group(2)}->{new}")
    io.open(path, "w", encoding="utf-8").write(s)
    return changed


for path in sys.argv[1:]:
    print(path)
    for line in reprice(path, PRICES):
        print("   ", line)

# ---- verify nothing exceeds 2.000 ----
bad = []
for path in sys.argv[1:]:
    s = io.open(path, encoding="utf-8").read()
    for m in PRICE_RE.finditer(s):
        if float(m.group(2)) > 2.0:
            bad.append((path, m.group(2)))
    for m in re.finditer(r'<div class="p">(\d\.\d{3})</div>', s):   # pairing band
        if float(m.group(1)) > 2.0:
            bad.append((path, "pairing " + m.group(1)))
    for m in re.finditer(r'<div class="pp">(\d\.\d{3})</div>', s):  # phone pairing
        if float(m.group(1)) > 2.0:
            bad.append((path, "pairing " + m.group(1)))
print("\nover 2.000 OMR:", bad if bad else "none")
