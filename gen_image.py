"""Render entry.png for news-image-20261204 (boskong).

CONTAINER PORT / CARGO MANIFEST: a container terminal at dusk. Forty
shipping containers, one story each (port code = place, number = story),
gantry cranes overhead, and a cargo-manifest table along the bottom
listing the day's cargo by continent. All 40 stories were reported on
Friday 4 December 2026 (verified against primary outlets / shared
research notes). Deterministic: fixed palette, fixed layout, no random
input, no timestamps in the output PNG.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


F_TITLE = font("DejaVuSans-Bold.ttf", 46)
F_TITLE2 = font("DejaVuSans-Bold.ttf", 30)
F_SUB = font("DejaVuSans.ttf", 16)
F_SUB_B = font("DejaVuSans-Bold.ttf", 15)
F_CODE = font("DejaVuSans-Bold.ttf", 15)
F_NUM = font("DejaVuSans-Bold.ttf", 13)
F_BODY = font("DejaVuSans.ttf", 12)
F_BODY_B = font("DejaVuSans-Bold.ttf", 12)
F_MANIFEST = font("DejaVuSans.ttf", 13)
F_MANIFEST_B = font("DejaVuSans-Bold.ttf", 13)
F_FOOT = font("DejaVuSans.ttf", 11)

# (number, port code, headline, region)
STORIES = [
    ("01", "KYIV", "Day of mourning for 13 killed in Russian strikes; mall hit", "EUROPE"),
    ("02", "BERLIN", "Summons Russian envoy; more IRIS-T missiles for Ukraine", "EUROPE"),
    ("03", "BRUSSELS", "EU agrees 30,000 asylum relocations or \u20ac600m for 2027", "EUROPE"),
    ("04", "BELGRADE", "Vu\u010di\u0107 party boycotts 27 Dec vote; Sai\u010di\u0107 now favourite", "EUROPE"),
    ("05", "TALLINN", "Estonia shuts Russia border over sabotage plots", "EUROPE"),
    ("06", "PARIS", "France records its hottest year ever in 2026", "EUROPE"),
    ("07", "GAIA", "Gaia maps Milky Way in finest detail yet; 23 black holes", "EUROPE"),
    ("08", "MANCHESTER", "Co-op Live arena evacuated in suspected CS spray", "EUROPE"),
    ("09", "EUROPE", "Extreme weather cost EU \u20ac112bn this year \u2014 double 2025", "EUROPE"),
    ("10", "CARACAS", "Exiled Gonz\u00e1lez returns home; crowds greet him", "AMERICAS"),
    ("11", "WASHINGTON", "Trump signs permitting overhaul; touts Keystone XL", "AMERICAS"),
    ("12", "USA", "Jobs report due: 86,000\u201392,000 forecast for November", "AMERICAS"),
    ("13", "MONTEVIDEO", "Mercosur summit; Milei takes chair amid Brazil row", "AMERICAS"),
    ("14", "MEXICO", "13 officials held in criminal-links probe", "AMERICAS"),
    ("15", "MARYLAND", "Ex-adviser Bolton due to be sentenced", "AMERICAS"),
    ("16", "NEWCASTLE", "Newcastle beat Man Utd 2\u20131; Bar\u00e7a beat Atl\u00e9tico 2\u20131", "AMERICAS"),
    ("17", "TEHRAN", "More tankers hit mines; Hormuz standoff deepens", "MIDDLE EAST"),
    ("18", "GAZA", "500 foreign troops slated for stabilisation force", "MIDDLE EAST"),
    ("19", "RIYADH", "Saudis down Houthi missile; naval base attack kills 4", "MIDDLE EAST"),
    ("20", "DUBAI", "Flydubai resumes flights to Israel after 2-month halt", "MIDDLE EAST"),
    ("21", "JERUSALEM", "Six MPs defect; Eisenkot bid to oust Netanyahu revives", "MIDDLE EAST"),
    ("22", "NEW DELHI", "India surprises with rate hike to 6% as inflation tops 6%", "ASIA"),
    ("23", "BEIJING", "Kim returns home by train after state visit to China", "ASIA"),
    ("24", "MANILA", "Sara Duterte takes the stand in the Philippines", "ASIA"),
    ("25", "TOKYO", "Nikkei tops 62,000; Kospi hits bull market, then slips", "ASIA"),
    ("26", "HONG KONG", "Abby Choi murder: ex-husband and in-laws found guilty", "ASIA"),
    ("27", "GENEVA", "Chess title, Game 9: Sindarov leads 5\u20133", "ASIA"),
    ("28", "KATHMANDU", "Nepal flood toll 5,366; 3,915 missing, presumed dead", "ASIA"),
    ("29", "INDIA", "Lok Sabha passes 33% women's reservation bills", "ASIA"),
    ("30", "KAMPALA", "Kampala bids farewell to Chameleone in tribute concert", "AFRICA"),
    ("31", "RABAT", "Hakimi and Chawinga are Africa's Players of the Year", "AFRICA"),
    ("32", "AFRICA", "Young Africans less likely to emigrate, study finds", "AFRICA"),
    ("33", "LAGOS", "Nigeria promotes 98 senior army officers", "AFRICA"),
    ("34", "ACCRA", "Kenyatta joins Ghana summit on Africa's changing role", "AFRICA"),
    ("35", "SYDNEY", "Sydney's first big heatwave of the season", "OCEANIA / GLOBAL"),
    ("36", "PACIFIC", "Strongest El Ni\u00f1o on record to peak in Dec\u2013Jan, UN warns", "OCEANIA / GLOBAL"),
    ("37", "CAPITOL", "Nvidia's Huang grilled in Senate over chips reaching China", "OCEANIA / GLOBAL"),
    ("38", "GLOBAL", "Bitcoin's sharpest daily sell-off in four years", "OCEANIA / GLOBAL"),
    ("39", "SILICON VALLEY", "Big Tech urges faster encryption upgrades as AI looms", "OCEANIA / GLOBAL"),
    ("40", "DUBLIN", "Ireland's Nov corporate tax hits record \u20ac10.8bn", "OCEANIA / GLOBAL"),
]

MANIFEST = [
    ("EUROPE", "9", "Kyiv mourning \u2022 Berlin IRIS-T \u2022 EU asylum pool \u2022 Serbia boycott \u2022 Estonia border \u2022 France heat \u2022 Gaia map \u2022 Manchester evacuation \u2022 \u20ac112bn weather"),
    ("AMERICAS", "7", "Gonz\u00e1lez returns \u2022 Trump permits \u2022 US jobs \u2022 Mercosur \u2022 Mexico arrests \u2022 Bolton sentence \u2022 Newcastle win"),
    ("MIDDLE EAST", "5", "Hormuz mines \u2022 Gaza force \u2022 Houthi missile \u2022 Flydubai resumes \u2022 Israel defections"),
    ("ASIA", "8", "India rate 6% \u2022 Kim in China \u2022 Duterte testifies \u2022 Nikkei 62,000 \u2022 Choi verdicts \u2022 Sindarov 5\u20133 \u2022 Nepal 5,366 \u2022 Women's quota"),
    ("AFRICA", "5", "Chameleone farewell \u2022 Hakimi & Chawinga \u2022 Emigration study \u2022 98 officers \u2022 Kenyatta summit"),
    ("OCEANIA / GLOBAL", "6", "Sydney heatwave \u2022 El Ni\u00f1o peak \u2022 Huang Senate \u2022 Bitcoin sell-off \u2022 Encryption call \u2022 Ireland \u20ac10.8bn"),
]

# Bold container colours; (fill, text colour, stripe colour)
PALETTE = [
    ((192, 57, 43), "white", (150, 40, 30)),
    ((14, 124, 123), "white", (9, 92, 92)),
    ((217, 164, 4), "black", (178, 132, 0)),
    ((32, 80, 140), "white", (22, 58, 104)),
    ((46, 125, 50), "white", (32, 92, 36)),
    ((211, 84, 0), "white", (168, 64, 0)),
    ((108, 52, 131), "white", (82, 38, 100)),
    ((55, 71, 79), "white", (38, 50, 56)),
    ((176, 58, 91), "white", (138, 42, 68)),
    ((121, 85, 72), "white", (92, 62, 52)),
]

REGION_DOT = {
    "EUROPE": (66, 135, 245),
    "AMERICAS": (220, 60, 60),
    "MIDDLE EAST": (230, 160, 30),
    "ASIA": (40, 160, 90),
    "AFRICA": (150, 90, 200),
    "OCEANIA / GLOBAL": (30, 180, 180),
}


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_crane(draw, x, y, scale, colour):
    """Simple gantry-crane silhouette: two legs, jib, hook line, box."""
    s = scale
    # legs
    draw.line([(x, y), (x + 8 * s, y - 52 * s)], fill=colour, width=max(2, 2 * s))
    draw.line([(x + 46 * s, y), (x + 38 * s, y - 52 * s)], fill=colour, width=max(2, 2 * s))
    # cross beam + jib
    draw.line([(x - 6 * s, y - 52 * s), (x + 96 * s, y - 52 * s)], fill=colour, width=max(3, 3 * s))
    draw.line([(x + 20 * s, y - 52 * s), (x + 30 * s, y - 66 * s)], fill=colour, width=max(2, 2 * s))
    draw.line([(x + 30 * s, y - 66 * s), (x + 92 * s, y - 52 * s)], fill=colour, width=max(2, 2 * s))
    # hook cable + hanging container
    hx = x + 78 * s
    draw.line([(hx, y - 52 * s), (hx, y - 26 * s)], fill=colour, width=2)
    draw.rectangle([hx - 12 * s, y - 26 * s, hx + 12 * s, y - 12 * s],
                   fill=(217, 164, 4), outline=(120, 85, 0))


def main():
    img = Image.new("RGB", (W, H), (16, 28, 51))
    d = ImageDraw.Draw(img)

    # --- dusk sky gradient, top of the terminal ---
    top = (18, 32, 62)
    mid = (64, 84, 120)
    horizon = (232, 134, 58)
    for y in range(0, 176):
        t = y / 175.0
        if t < 0.6:
            k = t / 0.6
            c = tuple(int(top[i] + (mid[i] - top[i]) * k) for i in range(3))
        else:
            k = (t - 0.6) / 0.4
            c = tuple(int(mid[i] + (horizon[i] - mid[i]) * k) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    # low sun
    d.ellipse([868, 96, 932, 160], fill=(255, 214, 130))
    d.ellipse([878, 106, 922, 150], fill=(255, 236, 180))

    # --- header band ---
    d.rectangle([0, 0, W, 104], fill=(13, 24, 46))
    d.rectangle([0, 104, W, 108], fill=(217, 164, 4))
    d.text((18, 12), "MANIFEST", font=F_TITLE, fill=(255, 255, 255))
    d.text((18, 64), "FRIDAY 4 DECEMBER 2026", font=F_TITLE2, fill=(255, 205, 90))
    d.text((700, 16), "PORT OF CALL: PLANET EARTH", font=F_SUB_B, fill=(180, 200, 230))
    d.text((700, 40), "40 STORIES  \u2022  6 CONTINENTS", font=F_SUB, fill=(180, 200, 230))
    d.text((700, 64), "MANIFEST No. 0404 / 2026", font=F_SUB, fill=(180, 200, 230))

    # --- cranes over the dusk sky ---
    crane_col = (12, 22, 40)
    draw_crane(d, 60, 174, 1, crane_col)
    draw_crane(d, 330, 174, 1, crane_col)
    draw_crane(d, 600, 174, 1, crane_col)
    # quay / ground line
    d.rectangle([0, 170, W, 178], fill=(10, 18, 34))

    # --- container yard: 5 columns x 8 rows ---
    x0, y0 = 16, 178
    cw, ch, gx, gy = 192, 70, 8, 5
    for i, (num, code, headline, region) in enumerate(STORIES):
        row, col = divmod(i, 5)
        x = x0 + col * (cw + gx)
        y = y0 + row * (ch + gy)
        fill, text_col, stripe = PALETTE[i % len(PALETTE)]
        ink = (255, 255, 255) if text_col == "white" else (20, 20, 20)
        sub = (230, 230, 230) if text_col == "white" else (40, 40, 40)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=4, fill=fill)
        # corrugation
        for cx in range(x + 10, x + cw - 4, 12):
            d.line([(cx, y + 3), (cx, y + ch - 3)], fill=stripe, width=2)
        # top line: number + port code
        d.text((x + 8, y + 5), num, font=F_NUM, fill=(255, 205, 90) if text_col == "white" else (120, 70, 0))
        d.text((x + 34, y + 4), code, font=F_CODE, fill=ink)
        # region dot
        dot = REGION_DOT[region]
        d.ellipse([x + cw - 16, y + 8, x + cw - 7, y + 17], fill=dot)
        # headline, up to 3 lines
        lines = wrap(d, headline, F_BODY, cw - 16)[:3]
        ly = y + 24
        for ln in lines:
            d.text((x + 8, ly), ln, font=F_BODY, fill=sub)
            ly += 14

    # --- manifest table along the bottom ---
    ty = 778
    d.rectangle([0, ty, W, H], fill=(13, 24, 46))
    d.rectangle([0, ty, W, ty + 3], fill=(217, 164, 4))
    d.text((18, ty + 8), "CARGO MANIFEST \u2014 BY CONTINENT", font=F_SUB_B, fill=(255, 205, 90))
    d.text((660, ty + 7), "ALL EVENTS REPORTED 4 DEC 2026", font=F_MANIFEST_B, fill=(180, 200, 230))
    d.text((660, ty + 22), "Sources: Reuters, BBC, Guardian, WSJ, AP", font=F_FOOT, fill=(140, 160, 190))
    ry = ty + 34
    for region, count, items in MANIFEST:
        d.ellipse([20, ry + 5, 32, ry + 17], fill=REGION_DOT[region])
        d.text((40, ry), region, font=F_MANIFEST_B, fill=(255, 255, 255))
        d.text((40, ry + 15), count + " stories", font=F_FOOT, fill=(150, 170, 200))
        ilines = wrap(d, items, F_MANIFEST, W - 218 - 16)[:2]
        iy = ry + 1
        for ln in ilines:
            d.text((218, iy), ln, font=F_MANIFEST, fill=(220, 228, 240))
            iy += 15
        ry += 34
        if region != MANIFEST[-1][0]:
            d.line([(18, ry - 2), (W - 18, ry - 2)], fill=(40, 58, 86), width=1)

    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
