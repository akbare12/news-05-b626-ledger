#!/usr/bin/env python3
"""Render the 5 Dec 2026 daily news front page (1024x1024)."""
import math, os, textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (243, 236, 216); INK = (24, 28, 32); TEAL = (10, 58, 62)
GOLD = (232, 184, 92); RED = (178, 34, 44); PAPER = (252, 249, 240)
MUT = (96, 100, 104); LINE = (196, 186, 158)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F = lambda p, s: ImageFont.truetype(p, s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def pill(x, y, label):
    col = {"CONFIRMED": (22, 122, 74), "REPORTED": (176, 116, 18),
           "CLAIM": (150, 44, 92), "SCHEDULED": (44, 84, 160)}[label]
    f = F(BOLD, 10); w = d.textlength(label, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=col)
    d.text((x + 7, y + 3), label, font=f, fill=(255, 255, 255))
    return w

def scene(x, y, w, h, kind, sky, ground):
    d.rectangle([x, y, x + w, y + h], fill=sky)
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=ground)
    cx, cy = x + w / 2, y + h / 2
    if kind == "ballot":
        d.ellipse([cx - 34, cy - 42, cx + 34, cy + 26], fill=(250, 246, 232), outline=INK, width=3)
        d.rectangle([cx - 22, cy - 12, cx + 22, cy - 6], fill=INK)
        for i, c in enumerate([(200, 40, 40), (40, 90, 200), (240, 180, 40), (40, 160, 90)]):
            d.ellipse([x + 14 + i * (w - 40) / 3, y + h - 26, x + 34 + i * (w - 40) / 3, y + h - 6], fill=c, outline=INK)
    elif kind in ("barrage", "missile", "explosion"):
        for i in range(6):
            bx = x + 8 + i * (w - 16) / 6
            bh = h * (0.3 + 0.09 * ((i * 37) % 4))
            d.rectangle([bx, y + h * 0.72 - bh, bx + (w - 16) / 6 - 5, y + h * 0.72], fill=(38, 44, 58))
            for j in range(3):
                d.rectangle([bx + 4, y + h * 0.72 - bh + 6 + j * 13, bx + 10, y + h * 0.72 - bh + 12 + j * 13], fill=GOLD)
        for i in range(4):
            sx, sy = x + 16 + i * w / 4, y + 12 + (i % 2) * 16
            d.line([sx, sy, sx + 34, sy + 26], fill=(255, 150, 60), width=3)
            d.ellipse([sx + 30, sy + 22, sx + 44, sy + 36], fill=(255, 210, 90))
        d.ellipse([cx - 16, cy - 8, cx + 20, cy + 28], fill=(240, 120, 40))
    elif kind == "tunnel":
        d.rectangle([x + 8, y + 14, x + w - 8, y + h * 0.78], fill=(70, 66, 70))
        d.pieslice([cx - w * 0.34, y + 10, cx + w * 0.34, y + h * 1.1], 180, 360, fill=(20, 18, 20))
        d.rectangle([cx - w * 0.34, cy, cx + w * 0.34, y + h * 0.78], fill=(20, 18, 20))
        for i in range(5):
            fx = cx - 30 + i * 15
            d.polygon([(fx, y + h * 0.76), (fx + 8, y + h * 0.42 - (i % 3) * 8), (fx + 16, y + h * 0.76)], fill=(244, 130, 32) if i % 2 else (250, 190, 60))
    elif kind == "fort":
        d.rectangle([x + 14, cy - 6, x + w - 14, y + h * 0.74], fill=(196, 170, 128), outline=INK, width=2)
        for i in range(5):
            d.rectangle([x + 18 + i * (w - 44) / 4, cy - 22, x + 34 + i * (w - 44) / 4, cy - 6], fill=(196, 170, 128), outline=INK)
        d.rectangle([cx - 12, y + h * 0.74 - 34, cx + 12, y + h * 0.74], fill=(90, 64, 40))
        d.line([cx, cy - 22, cx, y + 4], fill=INK, width=3)
        d.rectangle([cx, y + 4, cx + 30, y + 18], fill=RED)
    elif kind == "jet":
        d.polygon([(x + 18, cy + 14), (cx + 10, cy - 26), (x + w - 16, cy - 34), (cx + 26, cy + 4), (x + w - 30, cy + 22)], fill=(210, 218, 226), outline=INK)
        d.polygon([(cx - 6, cy - 8), (cx - 34, cy + 26), (cx + 8, cy + 14)], fill=(150, 162, 178), outline=INK)
        d.ellipse([x + w - 62, cy - 34, x + w - 34, cy - 18], fill=(70, 140, 200))
        for i in range(3):
            d.arc([x + 10 + i * 26, y + h - 34, x + 44 + i * 26, y + h - 8], 180, 360, fill=(240, 248, 252), width=3)
    elif kind == "mine":
        d.polygon([(x + 6, y + h * 0.74), (cx - 20, y + 16), (cx + 34, y + h * 0.74)], fill=(150, 116, 84))
        d.polygon([(cx - 6, y + h * 0.74), (x + w - 30, y + 30), (x + w - 4, y + h * 0.74)], fill=(122, 92, 66))
        d.rectangle([cx - 20, y + h * 0.74 - 38, cx + 22, y + h * 0.74], fill=(30, 26, 24))
        d.line([cx, y + 16, cx, y + h * 0.74 - 38], fill=INK, width=3)
        d.ellipse([cx - 8, y + 34, cx + 8, y + 50], fill=GOLD, outline=INK)
    elif kind == "bitcoin":
        pts = [(x + 12 + i * (w - 24) / 6, y + 16 + (i * i) * h / 90) for i in range(7)]
        d.line(pts, fill=RED, width=4)
        for px, py in pts: d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
        d.ellipse([cx - 20, cy - 14, cx + 20, cy + 26], fill=(247, 166, 32), outline=(160, 100, 10), width=3)
        d.text((cx, cy + 6), "B", font=F(BOLD, 26), fill=(255, 255, 255), anchor="mm")
    elif kind == "power":
        for i in range(3):
            tx = x + 26 + i * (w - 52) / 2
            d.line([tx, y + h * 0.74, tx, y + 22], fill=INK, width=4)
            d.line([tx - 18, y + 30, tx + 18, y + 30], fill=INK, width=3)
        d.line([x + 8, y + 30, x + w - 8, y + 30], fill=INK, width=2)
        d.polygon([(cx + 6, y + 40), (cx - 12, cy + 16), (cx + 2, cy + 16), (cx - 8, y + h * 0.72), (cx + 18, cy + 6), (cx + 4, cy + 6)], fill=(120, 120, 128))
    elif kind == "forum":
        d.ellipse([cx - 42, y + 12, cx + 42, y + h * 0.62], fill=(226, 214, 186), outline=INK, width=2)
        d.rectangle([x + 16, y + h * 0.58, x + w - 16, y + h * 0.76], fill=(196, 178, 146), outline=INK)
        for i in range(6):
            px = x + 28 + i * (w - 56) / 5
            d.rectangle([px, y + h * 0.58, px + 7, y + h * 0.76], fill=(240, 232, 210))
        d.line([cx, y + 12, cx, y + 2], fill=INK, width=3)
    elif kind == "tanker":
        d.polygon([(x + 14, cy + 18), (x + w - 14, cy + 18), (x + w - 34, y + h * 0.74), (x + 34, y + h * 0.74)], fill=(52, 58, 68))
        d.rectangle([x + 30, cy - 8, x + w - 52, cy + 18], fill=(196, 84, 52))
        d.rectangle([x + w - 48, cy - 30, x + w - 24, cy + 18], fill=(232, 228, 218), outline=INK)
        for i in range(4):
            fx = x + 44 + i * 22
            d.polygon([(fx, cy - 8), (fx + 8, cy - 34 - (i % 2) * 10), (fx + 16, cy - 8)], fill=(244, 130, 32))
    elif kind == "protest":
        for i in range(6):
            px = x + 20 + i * (w - 40) / 5
            d.ellipse([px - 8, cy - 4, px + 8, cy + 12], fill=(238, 198, 160), outline=INK)
            d.rectangle([px - 9, cy + 12, px + 9, y + h * 0.76], fill=[(40, 90, 160), (178, 34, 44), (30, 130, 90)][i % 3])
            if i % 2 == 0:
                d.line([px, cy + 12, px + 12, y + 20], fill=INK, width=3)
                d.rectangle([px + 2, y + 4, px + 28, y + 20], fill=(252, 249, 240), outline=INK)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)

# ---- masthead ----
d.rectangle([0, 0, W, 112], fill=TEAL)
d.text((18, 12), "THE DAILY LEDGER  ·  WORLD EDITION", font=F(BOLD, 15), fill=GOLD)
d.text((16, 34), "Saturday 5 December 2026", font=F(SERIF, 46), fill=(252, 249, 240))
d.rounded_rectangle([856, 16, 1006, 96], 8, outline=GOLD, width=2)
d.text((931, 30), "31 STORIES", font=F(BOLD, 21), fill=GOLD, anchor="ma")
d.text((931, 58), "13 PICTURED", font=F(BOLD, 17), fill=(252, 249, 240), anchor="ma")

# ---- ticker ----
d.rectangle([0, 112, W, 140], fill=RED)
d.text((14, 117), "GAMBIA VOTES  •  KYIV BARRAGE  •  FUJIAN TUNNEL FIRE  •  BITCOIN BELOW $50K  •  FORT HOOD 1PM CST",
       font=F(BOLD, 15), fill=(255, 255, 255))

# ---- KPI strip ----
kpis = [("1.15M", "Gambia voters"), ("123", "drones"), ("25", "cruise missiles"),
        ("4", "killed Kyiv/Kaniv"), ("26", "Fujian dead"), ("5 + ~30", "Reko Diq toll/hostages"),
        ("1961", "last execution")]
kw = (W - 28) / 7
for i, (num, lab) in enumerate(kpis):
    x = 14 + i * kw
    d.rectangle([x, 146, x + kw - 6, 190], fill=PAPER, outline=LINE)
    d.text((x + (kw - 6) / 2, 150), num, font=F(BOLD, 21), fill=TEAL, anchor="ma")
    for j, ln in enumerate(wrap(lab, F(SANS, 10), kw - 14)):
        d.text((x + (kw - 6) / 2, 174 + j * 0), ln, font=F(SANS, 10), fill=MUT, anchor="ma")
        break

HEROES = [
    (1, "GAMBIA · POLITICS", "Gambia votes as Barrow seeks a third term",
     "1.15 million voters choose among seven candidates, casting marbles into ballot drums in a closely watched poll.",
     "WHY: a third-term test for West African democracy.", "CONFIRMED", "ballot", (168, 206, 226), (96, 150, 84)),
    (2, "UKRAINE · WAR", "Kyiv and Kaniv hit in overnight barrage",
     "Russia fired 123 drones and 25 cruise missiles; four people were killed in the Kyiv and Kaniv strikes.",
     "WHY: the grid and the Kaniv dam face fresh pressure.", "CONFIRMED", "barrage", (30, 36, 58), (52, 56, 66)),
    (3, "CHINA · DISASTER", "Tunnel truck fire in Fujian kills 26",
     "A truck fire inside a Fujian tunnel left 26 people dead, officials confirmed, as rescue work continued.",
     "WHY: tunnel safety faces renewed scrutiny.", "CONFIRMED", "tunnel", (150, 168, 186), (88, 92, 96)),
]
hy = 198
for num, kick, head, body, why, label, kind, sky, gnd in HEROES:
    d.rectangle([14, hy, 646, hy + 124], fill=PAPER, outline=LINE)
    scene(14, hy, 206, 124, kind, sky, gnd)
    d.ellipse([24, hy + 10, 58, hy + 44], fill=RED, outline=(255, 255, 255), width=2)
    d.text((41, hy + 27), str(num), font=F(BOLD, 19), fill=(255, 255, 255), anchor="mm")
    tx = 232
    d.text((tx, hy + 8), kick, font=F(BOLD, 12), fill=RED)
    yy = hy + 26
    for ln in wrap(head, F(SERIF, 22), 402):
        d.text((tx, yy), ln, font=F(SERIF, 22), fill=INK); yy += 26
    for ln in wrap(body, F(SANS, 13), 402)[:2]:
        d.text((tx, yy), ln, font=F(SANS, 13), fill=(52, 56, 60)); yy += 15
    d.text((tx, hy + 108), why, font=F(BOLD, 12), fill=TEAL)
    pill(560, hy + 8, label)
    hy += 134

# ---- world map ----
d.rectangle([656, 428, 1010, 592], fill=(196, 220, 232), outline=LINE)
d.text((666, 434), "WHERE IT HAPPENED", font=F(BOLD, 13), fill=TEAL)
land = [(672, 468, 726, 516), (712, 522, 748, 568), (792, 462, 838, 498), (800, 502, 844, 560),
        (846, 458, 952, 512), (906, 526, 962, 562), (700, 456, 760, 474)]
for x0, y0, x1, y1 in land:
    d.rounded_rectangle([x0, y0, x1, y1], 16, fill=(148, 184, 130), outline=(110, 150, 96))
pins = {1: (802, 526), 2: (852, 474), 3: (934, 498), 4: (866, 508), 5: (706, 492), 6: (888, 520),
        7: (902, 492), 8: (742, 482), 9: (858, 482), 10: (876, 516), 11: (894, 512), 12: (896, 468), 13: (862, 498)}
for n, (px, py) in pins.items():
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=1)
    d.text((px, py), str(n), font=F(BOLD, 9), fill=(255, 255, 255), anchor="mm")

ALSO_R = [
    (14, "Farasan pier hit, limited damage", "REPORTED"), (15, "Marbles cast ballots; 7 candidates run", "CONFIRMED"),
    (16, "First US military execution since 1961", "SCHEDULED"), (17, "Hasan killed 13 in 2009 Fort Hood attack", "CONFIRMED"),
    (18, "Pilot rescued by drone boat off Oman", "REPORTED"), (19, "Iran friendly-fire vs US SAM belief", "CLAIM"),
    (20, "Kaniv dam hit, traffic closed", "CLAIM"), (21, "Reko Diq: ~24-30 hostages incl. foreigners", "REPORTED"),
    (22, "950+ people secured at Reko Diq mine", "REPORTED"),
]
d.rectangle([656, 198, 1010, 420], fill=TEAL)
d.text((668, 206), "ALSO TODAY", font=F(BOLD, 15), fill=GOLD)
ay = 230
for n, txt, label in ALSO_R:
    d.text((668, ay), f"{n}.", font=F(BOLD, 12), fill=GOLD)
    d.text((694, ay), txt, font=F(SANS, 12), fill=(252, 249, 240))
    ay += 21

SMALL = [
    (4, "SAUDI · DEFENCE", "Missile downed over Riyadh, 3rd night", "REPORTED", "missile", (26, 32, 54), (70, 66, 60)),
    (5, "US · MILITARY", "Fort Hood firing squad set for 1pm CST", "SCHEDULED", "fort", (170, 204, 228), (150, 132, 96)),
    (6, "HORMUZ · AIR", "US F-16 down off Oman; cause disputed", "CLAIM", "jet", (150, 196, 224), (52, 118, 168)),
    (7, "PAKISTAN · SECURITY", "Reko Diq mine attack kills five", "REPORTED", "mine", (196, 178, 146), (128, 100, 72)),
    (8, "MARKETS · CRYPTO", "Bitcoin below $50,000", "REPORTED", "bitcoin", (36, 40, 64), (44, 48, 70)),
    (9, "UKRAINE · ENERGY", "All-day power cuts after grid strikes", "CONFIRMED", "power", (120, 140, 168), (80, 88, 96)),
    (10, "QATAR · DIPLOMACY", "Doha Forum opens amid Iran/US stalemate", "REPORTED", "forum", (168, 206, 226), (196, 178, 146)),
    (11, "UAE · SHIPPING", "Tankers hit and ablaze off Fujairah", "REPORTED", "tanker", (150, 196, 224), (52, 118, 168)),
    (12, "RUSSIA · INCIDENT", "Sarov explosion leaves five dead", "REPORTED", "explosion", (90, 100, 124), (70, 74, 80)),
    (13, "LEBANON · POLITICS", "Qassem launches protest campaign", "REPORTED", "protest", (176, 210, 230), (120, 140, 110)),
]
for i, (num, kick, head, label, kind, sky, gnd) in enumerate(SMALL):
    x = 14 + (i % 5) * 200; y = 600 + (i // 5) * 140
    d.rectangle([x, y, x + 192, y + 132], fill=PAPER, outline=LINE)
    scene(x, y, 192, 56, kind, sky, gnd)
    d.ellipse([x + 6, y + 6, x + 32, y + 32], fill=RED, outline=(255, 255, 255), width=2)
    d.text((x + 19, y + 19), str(num), font=F(BOLD, 13), fill=(255, 255, 255), anchor="mm")
    d.text((x + 8, y + 60), kick, font=F(BOLD, 10), fill=RED)
    yy = y + 74
    for ln in wrap(head, F(BOLD, 13), 176)[:3]:
        d.text((x + 8, yy), ln, font=F(BOLD, 13), fill=INK); yy += 16
    pill(x + 8, y + 112, label)

ALSO_B = [
    (23, "Bitcoin ~$41-45k intraday range", "REPORTED"), (24, "Quantum/AI encryption fears hit crypto", "REPORTED"),
    (25, "Araghchi at Doha; stalemate holds", "REPORTED"), (26, "Sarov radiation readings normal", "REPORTED"),
    (27, "Waltz named White House press secretary", "REPORTED"), (28, "Artex hack blamed on China-linked actors", "CLAIM"),
    (29, "China denies Artex hacking claim", "CLAIM"), (30, "Bolton gets 6 months prison (4 Dec)", "CONFIRMED"),
    (31, "US jobs fell 6,000 in November (4 Dec)", "CONFIRMED"),
]
d.rectangle([14, 880, 646, 1010], fill=(232, 222, 196), outline=LINE)
d.text((24, 886), "MORE HEADLINES", font=F(BOLD, 14), fill=TEAL)
for i, (n, txt, label) in enumerate(ALSO_B):
    x = 24 + (i % 2) * 316; y = 910 + (i // 2) * 19
    d.text((x, y), f"{n}. {txt}", font=F(SANS, 11), fill=INK)

d.rectangle([656, 880, 1010, 1010], fill=PAPER, outline=RED, width=2)
d.text((668, 886), "DATE CHECK", font=F(BOLD, 15), fill=RED)
dc = ["Bolton sentence, US jobs -6,000 and Tunisia",
      "migrants (23 dead) are 4 Dec finals, kept out",
      "of today's leads. Hormuz cause + Kaniv dam",
      "remain CLAIM, not settled fact."]
for i, ln in enumerate(dc):
    d.text((668, 908 + i * 17), ln, font=F(SANS, 12), fill=INK)
d.text((668, 980), "Sources: wire + aggregator consensus, 5 Dec.", font=F(SANS, 11), fill=MUT)
d.text((14, 1012 - 0), "", font=F(SANS, 10), fill=MUT)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)
