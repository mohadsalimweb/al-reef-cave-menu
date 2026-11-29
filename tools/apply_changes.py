"""Reprice (max 2.000), add Jebel Sunset, rename brand, drop the pairing."""
import io
import re
import sys

PRICES = {
    "The Cave Signature": "1.800", "Al Hamra Dawn": "2.000",
    "Mountain Mist": "1.800", "Valley Breeze": "1.900",
    "Jebel Sunset": "1.500", "Espresso": "0.800", "Americano": "1.000",
    "Rock Shadow": "1.200", "V60": "1.600", "Chemex": "2.000",
    "Cold Brew": "1.400", "Al Reef Cortado": "1.100", "Flat White": "1.300",
    "Cappuccino": "1.300", "Café Latte": "1.400", "Spanish Latte": "1.600",
    "Iced White Mocha": "1.800", "Omani Karak": "0.600",
    "Mountain Herb Tea": "1.000", "Matcha Latte": "1.700",
    "Lemon &amp; Mint": "1.200",
    "Date Rock": "1.900", "Mountain Cloud": "1.800", "San Sebastian": "2.000",
    "Russian Honey": "1.800", "Belgian Cookies": "0.700",
    "Fudge Brownies": "1.200", "Cinnamon Roll": "1.100", "Croissant": "1.000",
    "Date / Banana Pudding": "1.400", "Mango / Berry Trifle": "1.500",
}

PRICE_RE = re.compile(r'<(span|div) class="(?:price|pr)">(\d\.\d{3})</\1>')
BLOCK_RE = re.compile(
    r'<li class="item[^"]*">.*?</li>|<figure class="card">.*?</figure>|<li class="it">.*?</li>',
    re.S)


def reprice(s, label):
    out, last, log, missed = [], 0, [], []
    for m in BLOCK_RE.finditer(s):
        block = m.group(0)
        names = [n for n in PRICES if ">" + n in block]
        if not names:
            continue
        name = max(names, key=len)                 # longest wins
        pm = PRICE_RE.search(block)
        if not pm:
            missed.append(name)
            continue
        new = PRICES[name]
        if pm.group(2) != new:
            log.append(f"{name}: {pm.group(2)} -> {new}")
        nb = block[:pm.start()] + f'<{pm.group(1)} class="price">{new}</{pm.group(1)}>' \
            .replace('class="price"', 'class="pr"' if 'class="pr"' in pm.group(0) else 'class="price"') \
            + block[pm.end():]
        out.append(s[last:m.start()] + nb)
        last = m.end()
    out.append(s[last:])
    print(f"-- {label}: {len(log)} prices set" + (f", NO PRICE IN: {missed}" if missed else ""))
    for l in log:
        print("    ", l)
    return "".join(out)


def drop_pairing(s):
    for pat in (r'\n  <div class="pairing">.*?</div>\n  </div>',
                r'\n  <div class="pair">.*?</div>\n  </div>'):
        m = re.search(pat, s, re.S)
        if m:
            s = s[:m.start()] + "\n  </div>" + s[m.end():]
            print("-- pairing band removed")
            return s
    print("-- !! pairing not found")
    return s


RENAMES = [
    ('<div class="en-name">Al Reef Cave Coffee</div>', '<div class="en-name">Kahf Al Reef Coffee</div>'),
    ('<div class="en-name">Al Reef Cave Sweets</div>', '<div class="en-name">Kahf Al Reef Sweets</div>'),
    ('<div class="nm-en">Al Reef Cave Coffee</div>', '<div class="nm-en">Kahf Al Reef Coffee</div>'),
    ('Classic tiramisu with Al Reef Cave espresso', 'Classic tiramisu with Kahf Al Reef espresso'),
    ('Al Reef Cave Coffee — Menu', 'Kahf Al Reef Coffee — Menu'),
    ('· Al Reef Cave Coffee</title>', '· Kahf Al Reef Coffee</title>'),
    ('AL REEF CAVE COFFEE — two-page A4 menu', 'KAHF AL REEF COFFEE — two-page A4 menu'),
    ('content="قائمة قهوة كهف الريف · Al Reef Cave Coffee menu"',
     'content="قائمة قهوة كهف الريف · Kahf Al Reef Coffee menu"'),
]

for path in sys.argv[1:]:
    print("\n=== " + path)
    s = io.open(path, encoding="utf-8").read()
    s = reprice(s, path)
    s = drop_pairing(s)
    for a, b in RENAMES:
        if a in s:
            s = s.replace(a, b)
    io.open(path, "w", encoding="utf-8").write(s)

# ---- final guard: no price above 2.000 anywhere ----
bad = []
for path in sys.argv[1:]:
    s = io.open(path, encoding="utf-8").read()
    for m in re.finditer(r'(\d\.\d{3})', s):
        v = float(m.group(1))
        if v > 2.0:
            ctx = s[max(0, m.start() - 60):m.start() + 20].replace("\n", " ")
            bad.append((path, m.group(1), ctx[-70:]))
print("\n=== prices over 2.000:", "none" if not bad else "")
for b in bad:
    print("   ", b)
