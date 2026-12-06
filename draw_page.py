#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024).

Early edition: built just after 00:00 UTC on 6 Dec 2026 from the first
wires of the day (late 5 Dec in the Americas, 6 Dec already in
Asia-Pacific). Every numbered item is a reported story; contested
claims keep their attribution in the text. 38 stories, 6 regions.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (247, 242, 231)
INK = (23, 32, 42)
RED = (179, 38, 30)
TEAL = (15, 94, 99)
GOLD = (176, 124, 24)
GREY = (90, 98, 108)
CARD = (255, 252, 245)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
warnings = []


def centre(text, y, f, fill=INK):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)
    return w


def wrap_px(text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- masthead
d.rectangle([28, 14, 996, 18], fill=INK)
centre("THE WORLD IN ONE PAGE  ·  EARLY EDITION", 24, font(SANSB, 17), RED)
centre("SUNDAY 6 DECEMBER 2026", 46, font(SERIF, 56))
centre("38 stories · 6 regions · first wires of the day, to 00:10 UTC",
       112, font(SANS, 18), GREY)
d.rectangle([28, 140, 996, 143], fill=INK)

# ---------------------------------------------------------------- lead scene
# Strait scene: sky bands, two headlands, a tanker with fire and smoke.
sx0, sy0, sx1, sy1 = 28, 152, 598, 344
for i, col in enumerate([(38, 52, 84), (64, 84, 118), (110, 128, 158),
                         (168, 164, 150), (214, 178, 128)]):
    d.rectangle([sx0, sy0 + i * 22, sx1, sy0 + (i + 1) * 22], fill=col)
sea_y = sy0 + 118
d.rectangle([sx0, sea_y, sx1, sy1], fill=(18, 74, 92))
for i in range(9):  # wave glints
    y = sea_y + 10 + i * 8
    for x in range(sx0 + 14 + (i % 3) * 26, sx1 - 30, 74):
        d.line([x, y, x + 26, y], fill=(120, 180, 196), width=2)
# headlands left (Iran side) and right (Oman side)
d.polygon([(sx0, sea_y + 4), (sx0 + 150, sea_y - 34), (sx0 + 218, sea_y + 4)],
          fill=(96, 78, 58))
d.polygon([(sx1, sea_y + 4), (sx1 - 128, sea_y - 26), (sx1 - 196, sea_y + 4)],
          fill=(84, 68, 50))
# tanker hull, deck tanks, bridge
tx, ty = sx0 + 150, sea_y + 34
d.polygon([(tx, ty), (tx + 300, ty), (tx + 272, ty + 30), (tx + 26, ty + 30)],
          fill=(26, 30, 38))
d.rectangle([tx + 18, ty - 12, tx + 238, ty], fill=(52, 60, 72))
for i in range(5):
    d.ellipse([tx + 30 + i * 44, ty - 22, tx + 62 + i * 44, ty - 6],
              fill=(120, 128, 140))
d.rectangle([tx + 248, ty - 44, tx + 282, ty], fill=(210, 214, 220))
d.rectangle([tx + 254, ty - 38, tx + 276, ty - 28], fill=(40, 60, 84))
# flames and smoke over the deck
for fx, fh in [(tx + 70, 58), (tx + 128, 78), (tx + 188, 52)]:
    d.polygon([(fx - 16, ty - 14), (fx, ty - 14 - fh), (fx + 16, ty - 14)],
              fill=(232, 110, 26))
    d.polygon([(fx - 8, ty - 14), (fx, ty - 14 - fh * 0.62), (fx + 8, ty - 14)],
              fill=(250, 196, 60))
for i, (cx, cy, r) in enumerate([(tx + 120, ty - 104, 26), (tx + 162, ty - 122, 32),
                                 (tx + 212, ty - 134, 26), (tx + 84, ty - 92, 18)]):
    d.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62],
              fill=(58, 62, 72) if i % 2 else (78, 82, 92))
d.rectangle([sx0, sy1 - 30, sx0 + 252, sy1], fill=INK)
d.text((sx0 + 10, sy1 - 25), "1 · STRAIT OF HORMUZ", font=font(SANSB, 17),
       fill=(255, 255, 255))

# lead headline, right of the scene
hx = 616
d.text((hx, 152), "MIDDLE EAST · LEAD", font=font(SANSB, 15), fill=RED)
y = 176
for line in wrap_px("Five tankers burn in Hormuz, Iran says", font(SERIF, 37), 380):
    d.text((hx, y), line, font=font(SERIF, 37), fill=INK)
    y += 42
lead_sub = ("Revolutionary Guards say the ships exploded on "
            "\u201cunauthorized routes\u201d; AP could not verify the "
            "account. The strait carries a fifth of world oil.")
for line in wrap_px(lead_sub, font(SANS, 17), 380):
    d.text((hx, y + 4), line, font=font(SANS, 17), fill=GREY)
    y += 22

# ---------------------------------------------------------------- hero cards
heroes = [
    ("2 · ASIA-PACIFIC", RED, "Mine attack kills 8",
     "Reko Diq: 8 hostages dead incl. 3 foreigners; "
     "7 attackers killed, officials say."),
    ("3 · AMERICAS", TEAL, "Hasan executed",
     "Nidal Hasan put to death by firing squad; first "
     "US military execution in 65 years."),
    ("4 · MARKETS", GOLD, "Bitcoin $43,115",
     "Early 6 Dec UTC, down 5.2% on the day after Friday's AI-stock "
     "sell-off. The slide deepens."),
]
cy0, cy1 = 356, 450
for i, (tag, col, head, body) in enumerate(heroes):
    x0 = 28 + i * 326
    x1 = x0 + 314
    d.rectangle([x0, cy0, x1, cy1], fill=CARD, outline=col, width=3)
    d.text((x0 + 12, cy0 + 8), tag, font=font(SANSB, 14), fill=col)
    d.text((x0 + 12, cy0 + 28), head, font=font(SERIF, 27), fill=INK)
    yy = cy0 + 60
    for line in wrap_px(body, font(SANS, 14), 290)[:2]:
        d.text((x0 + 12, yy), line, font=font(SANS, 14), fill=GREY)
        yy += 16
    if len(wrap_px(body, font(SANS, 14), 290)) > 2:
        warnings.append("hero overflow: " + head)

# ---------------------------------------------------------------- map band
# A longitude band, west to east, with a pin for each lead location:
# cleaner at this aspect than a squashed world map, and it still shows
# the day spanning the Americas to Asia-Pacific.
my0, my1 = 456, 538
d.rectangle([28, my0, 996, my1], fill=(226, 233, 236), outline=GREY, width=1)
d.text((38, my0 + 6), "WHERE IT HAPPENED — WEST TO EAST", font=font(SANSB, 13),
       fill=TEAL)
band_y = my0 + 52
for x0, x1, label in [(28, 330, "AMERICAS"), (330, 620, "EUROPE · AFRICA"),
                      (620, 996, "MIDDLE EAST · ASIA-PACIFIC")]:
    d.rectangle([x0, my0 + 26, x1, my1 - 6],
                fill=(214, 226, 222) if label == "AMERICAS" else (226, 233, 236))
d.line([44, band_y, 980, band_y], fill=TEAL, width=3)


def lon_x(lon):
    return 44 + (lon + 170) / 350 * 936


pins = [(-97, "Fort Hood", -1), (-82, "Havana", 1), (-17, "Gambia", -1),
        (30, "Kyiv", 1), (56, "Hormuz", -1), (62, "Reko Diq", 1),
        (118, "Fujian", -1)]
for lon, label, side in pins:
    x = lon_x(lon)
    d.ellipse([x - 5, band_y - 5, x + 5, band_y + 5], fill=RED,
              outline=(255, 255, 255), width=2)
    f = font(SANSB, 13)
    tw = d.textlength(label, font=f)
    d.text((min(max(x - tw / 2, 34), 990 - tw),
            band_y - 26 if side < 0 else band_y + 10),
           label, font=f, fill=INK)

# ---------------------------------------------------------------- sections
sections = [
    ("AMERICAS", TEAL, [
        "5 WASHINGTON — Trump picks UN envoy Mike Waltz as press secretary from 1 Jan.",
        "6 WASHINGTON — Ex-adviser John Bolton jailed 6 months over classified material.",
        "7 WASHINGTON — US lost 6,000 jobs in November; jobless rate fell to 4.0%.",
        "8 HAVANA — Leaflet plane over Cuba; Trump says island will soon be \u201cfree\u201d.",
        "9 NEW YORK — Mangione asks for at most 25 years, says he is \u201cnot a hero\u201d.",
        "10 SAN ANTONIO — ICE officer shoots man; critical but stable, group says.",
    ]),
    ("EUROPE", (70, 90, 160), [
        "11 LONDON — MI6 chief: over 600,000 Russian troops killed in Ukraine, she says.",
        "12 DOHA — Lavrov: Ukraine will never join NATO; no alliance with China.",
        "13 KYIV — Russian strikes kill at least 8 in Kyiv, Kaniv, Zaporizhzhia.",
        "14 SAROV — Blast at nuclear arms centre kills 5; no radiation leak, officials say.",
        "15 FRANKFURT — World Economic Forum offers Lagarde its top job after ECB.",
        "16 ATHENS — Greece tax site taken offline over a cyber-attack.",
    ]),
    ("MIDDLE EAST", RED, [
        "17 HORMUZ — US F-16 down, pilot rescued; Iran says friendly fire, US probes.",
        "18 DOHA — Araghchi warns US-Iran clash could \u201cgo out of control\u201d.",
        "19 BEIRUT — Hezbollah chief vows indefinite protests against government.",
        "20 RIYADH — Houthis threaten tower and Aramco HQ; Farasan pier hit, Saudis say.",
        "21 TEHRAN — Iran offers interim US deal to end Lebanon war, 7 demands.",
    ]),
    ("AFRICA", (146, 96, 20), [
        "22 BANJUL — Gambia votes; Barrow seeks third term, result due Sunday night.",
        "23 TUNIS — Migrant boat sinks off east coast; at least 23 dead, prosecutor says.",
        "24 MOGADISHU — Somalia MPs scuffle over election-law amendments.",
        "25 KHARTOUM — Sudan rejects aid groups' Nyala claims after UN drone report.",
        "26 RABAT — Ghana, South Africa step closer to 2027 Women's World Cup.",
    ]),
    ("ASIA-PACIFIC", (96, 60, 140), [
        "27 FUJIAN — Truck fire in expressway tunnel kills 26, state media report.",
        "28 HONG KONG — Abby Choi's ex-husband, father, brother jailed for life.",
        "29 NEW DELHI — Finance minister confident of 4.3% deficit target.",
        "30 TASHKENT — Ruling party elects Saida Mirziyoyeva its leader.",
        "31 BEIJING — China tested satellite-based missile interception, Reuters reports.",
        "32 ULAANBAATAR — Mongolia PM calls India a \u201cspiritual neighbour\u201d.",
    ]),
    ("PLANET & PLAY", (40, 120, 70), [
        "33 WALL ST — Nvidia delays 10-Q, discloses material control weaknesses.",
        "34 WALL ST — Nasdaq fell 2.4% Friday as AI stocks dragged markets down.",
        "35 LONDON — Chelsea beat 10-man Liverpool 3-0; Barcola sent off.",
        "36 LONDON — England women reach World Cup, 7-0 on aggregate; Iceland first finals.",
        "37 BEAVER CREEK — Haaser wins first World Cup super-G, edging Odermatt.",
        "38 GENEVA — WHO: DR Congo Ebola 12,550 cases, 6,209 deaths to 2 Dec.",
    ]),
]
col_x = [28, 354, 680]
row_y = [548, 752]
for idx, (name, col, items) in enumerate(sections):
    x = col_x[idx % 3]
    y = row_y[idx // 3]
    d.rectangle([x, y, x + 316, y + 22], fill=col)
    d.text((x + 8, y + 3), name, font=font(SANSB, 15), fill=(255, 255, 255))
    yy = y + 26
    for item in items:
        lines = wrap_px(item, font(SANS, 12), 312)
        if len(lines) > 2:
            warnings.append("brief overflow: " + item[:40])
        for line in lines[:2]:
            d.text((x + 2, yy), line, font=font(SANS, 12), fill=INK)
            yy += 13
        yy += 3

# ---------------------------------------------------------------- footer
d.rectangle([28, 972, 996, 975], fill=INK)
centre("Sunday 6 December 2026 · early edition — Europe and the Americas' "
       "day is still to come", 982, font(SANSB, 15))
centre("Sources: AP · Reuters · BBC · WHO · market wires · Finnhub BTC 00:01 UTC",
       1002, font(SANS, 13), GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
for w in warnings:
    print("WARNING:", w)
print("warnings:", len(warnings))
