"""Set prices by item name in both menus, block by block.

Anchored to whole item blocks, never a bare name search: item names also
appear in photo captions and alt text, and matching those grabs the NEXT
item's price. Verifies the caps afterwards and exits non-zero on breach.
"""
import io
import re
import sys

DRINK_CAP, SWEET_CAP = 1.600, 1.500
EXCEPTION = {"San Sebastian": 1.800}          # premium basque cheesecake

DRINKS = {
    "The Cave Signature": "1.500", "Al Hamra Dawn": "1.600",
    "Mountain Mist": "1.500", "Valley Breeze": "1.500",
    "Jebel Sunset": "1.300",
    "Espresso": "0.700", "Americano": "0.900", "Rock Shadow": "1.100",
    "V60": "1.400", "Chemex": "1.600", "Cold Brew": "1.200",
    "Al Reef Cortado": "1.000", "Flat White": "1.200", "Cappuccino": "1.200",
    "Café Latte": "1.300", "Spanish Latte": "1.400",
    "Iced White Mocha": "1.600", "Iced Al Reef Latte": "1.400",
    "Iced Caramel Latte": "1.500",
    "Omani Karak": "0.500", "Mountain Herb Tea": "0.900",
    "Matcha Latte": "1.500", "Lemon &amp; Mint": "1.100",
}
SWEETS = {
    "Al Reef Cheesecake": "1.400", "Al Reef Ferrero": "1.500",
    "Al Reef Red Velvet": "1.500", "San Sebastian": "1.800",
    "Mountain Cloud": "1.400", "Russian Honey": "1.400",
    "Belgian Cookies": "0.600", "Fudge Brownies": "1.000",
    "Cinnamon Roll": "0.900", "Croissant": "0.800",
    "Date / Banana Pudding": "1.100", "Mango / Berry Trifle": "1.200",
}
PRICES = {**DRINKS, **SWEETS}

PRICE_RE = re.compile(r'<(span|div) class="(price|pr)">(\d\.\d{3})</\1>')
BLOCK_RE = re.compile(
    r'<li class="item[^"]*">.*?</li>|<figure class="card">.*?</figure>|<li class="it">.*?</li>',
    re.S)


def reprice(path):
    s = io.open(path, encoding="utf-8").read()
    out, last, log, seen = [], 0, [], set()
    for m in BLOCK_RE.finditer(s):
        block = m.group(0)
        names = [n for n in PRICES if ">" + n in block]
        if not names:
            continue
        name = max(names, key=len)
        pm = PRICE_RE.search(block)
        if not pm:
            print("  !! no price in block for", name)
            continue
        seen.add(name)
        new = PRICES[name]
        if pm.group(3) != new:
            log.append(f"{name}: {pm.group(3)} -> {new}")
        nb = (block[:pm.start()]
              + f'<{pm.group(1)} class="{pm.group(2)}">{new}</{pm.group(1)}>'
              + block[pm.end():])
        out.append(s[last:m.start()] + nb)
        last = m.end()
    out.append(s[last:])
    io.open(path, "w", encoding="utf-8").write("".join(out))
    missing = set(PRICES) - seen
    return log, missing


bad = []
for path in sys.argv[1:]:
    print("=== " + path)
    log, missing = reprice(path)
    for l in log:
        print("   ", l)
    if missing:
        print("    (not on this page:", ", ".join(sorted(missing)) + ")")

    s = io.open(path, encoding="utf-8").read()
    for m in BLOCK_RE.finditer(s):
        b = m.group(0)
        pm = PRICE_RE.search(b)
        if not pm:
            continue
        v = float(pm.group(3))
        names = [n for n in PRICES if ">" + n in b]
        if not names:
            continue
        name = max(names, key=len)
        cap = EXCEPTION.get(name, SWEET_CAP if name in SWEETS else DRINK_CAP)
        if v > cap + 1e-9:
            bad.append(f"{path}: {name} = {v:.3f} exceeds cap {cap:.3f}")

print("\n=== cap check:", "all within caps" if not bad else "BREACHES")
for b in bad:
    print("   ", b)
sys.exit(1 if bad else 0)
