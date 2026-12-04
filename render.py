#!/usr/bin/env python3
"""Render the news-image-20261204 entry: a dense broadsheet, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (160, 30, 34)
NAVY = (31, 58, 95)
GREY = (90, 90, 90)
RULE = (26, 26, 26)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, max_w, fill=INK, spacing=2, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    x, y = xy
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def trunc(draw, text, fnt, max_w):
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + "...", font=fnt) > max_w:
        text = text[:-1]
    return text + "..."


# ---------------- data ----------------
MASTHEAD = "THE WORLD TODAY"
DATE_LINE = "Friday 4 December 2026"

LEADS = [
    ("HORMUZ", "Three tankers hit by mines in the Strait of Hormuz",
     "Iran's Revolutionary Guard Navy confirmed on Friday 4 December that three "
     "tankers were hit by explosions and fires after striking naval mines in the "
     "Strait of Hormuz since Thursday night; two more tankers left the area."),
    ("US JOBS SHOCK", "America loses 6,000 jobs in November",
     "US employers cut 6,000 jobs in November, far short of the 90,000 economists "
     "expected; unemployment fell to 4.0%; September and October gains were revised "
     "down by 78,000 combined; the Federal Reserve decides on rates on 9 December."),
    ("SAROV", "Five dead in fire at Russia's nuclear research centre",
     "Five staff were killed in a fire during an incident at the Russian Federal "
     "Nuclear Center in Sarov; officials say radiation levels are normal and there "
     "is no threat to the public."),
]

MEDIUM = [
    ("Kremlin's fake call transcript",
     "Moscow read out a bogus transcript of a call between UK PM Andy Burnham and France's Macron; London and Paris call it fake."),
    ("Nvidia chief grilled in the Senate",
     "Jensen Huang faced Senate questions over alleged Chinese espionage and chip transfers; Trump said he should not be shielded from scrutiny."),
    ("India's central bank hikes rates",
     "The Reserve Bank of India raised the repo rate by 50 basis points to 6.00% to curb inflation."),
    ("Papua riots kill 64",
     "Two days of riots linked to Papua independence killed 64 and displaced thousands across Indonesian cities."),
    ("Israel's unity scramble",
     "Netanyahu offered last-minute compromises for a unity government; Gadi Eisenkot vowed to announce a government next week."),
    ("Democrats reach 260 House seats",
     "Jake Johnson, a former maths teacher, won a Minnesota special election, taking Democrats to 260 seats in the US House."),
    ("Second judge blocks Memorial Arch",
     "A second federal judge blocked President Trump's proposed Memorial Arch."),
    ("Markets slide",
     "Oil fell more than 2% (Brent $92.94, WTI $84.36); Bitcoin hit a 28-month low on encryption fears; tech stocks slid."),
    ("Lahore chokes",
     "Lahore recorded AQI 520, the world's most polluted major city."),
    ("Andhra's maiden final",
     "Andhra chased 204 to beat Punjab by five wickets and reach their first Syed Mushtaq Ali Trophy final; South Africa posted 357/8 against Bangladesh."),
    ("Deadly crossings",
     "TikTok began removing migration content after Senegal police said it promoted deadly boat crossings to Spain's Canary Islands."),
    ("Haiti operation",
     "El Salvador's President Bukele said Haitian and Salvadoran troops secured a power facility and coast guard base near Port-au-Prince."),
]

LIST_ITEMS = [
    "Houthi strike on a Saudi base kills Syria's navy commander and three officers.",
    "Bessent calls Operation Economic Outcast the \"greatest campaign in history\"; Iran salaries cut 30%, Tehran blackouts.",
    "Iran hosts a summit of Eurasian neighbours to show sanctions' limits.",
    "Iran-linked Handala hackers stole US inmate data and sent bomb threats to jails.",
    "Rubio tells NATO diplomats Russia is not serious about a Ukraine peace deal.",
    "Three Britons charged over an attempt to enter Sheffield Forgemasters steel plant.",
    "French envoy arrives at Russia's foreign ministry in the transcript row.",
    "Germany urges transparency after Sarov; Chancellor Merz back at work after finger surgery.",
    "Allies to discuss targeting fuel supplies to Russia, France says.",
    "Zelensky: Ukraine hit a Russian explosives maker and other military targets.",
    "UN maritime agency delays a plan to decarbonise ships.",
    "Democrats reach 260 House seats after the Minnesota win.",
    "Second judge blocks Trump's Memorial Arch.",
    "Trump: Putin unlikely to attend G20 talks in Florida; Mar-a-Lago dinner ahead.",
    "Congress passes a bipartisan permitting overhaul.",
    "Challenger: US layoffs highest since 2022, 27% linked to AI.",
    "Tech stocks slide after OpenAI slowdown; Anthropic fast-tracked into the Nasdaq-100.",
    "Bitcoin at a 28-month low; big tech firms urge encryption upgrades.",
    "Oil falls over 2% as supply concerns ease.",
    "OECD: global growth to accelerate next year as the AI boom broadens.",
    "Eurozone retail sales rise; Canada jobless rate falls to 6.4%; US consumer mood climbs.",
    "Global food prices ease on cheaper sugar and cereal, UN says.",
    "Amarinder Singh quits the BJP and rejoins Congress.",
    "Amit Shah \"kathmullah\" remark row; MPs demand expunction and apology.",
    "Supreme Court to hear Bilkis Bano plea and a NEET-UG cut-off plea.",
    "Four security personnel killed in a separatist ambush in the Bangladesh hills.",
    "Indonesia Papua riots: 64 dead, thousands displaced.",
    "Lebanon's PM orders accountability over violence at Beirut protests.",
    "Netanyahu's unity bid; Eisenkot vows a government next week.",
    "British-Iranian pleads not guilty to assisting Iranian intelligence.",
    "Dutch court jails a Daesh member for 12 years.",
    "TikTok removes migration content after Senegal police request.",
]

# (label, lon, lat, dx, dy) label offset from pin
PINS = [
    ("Hormuz", 56.5, 26.5, 6, 10),
    ("Sarov", 43.3, 54.9, 6, -12),
    ("Kyiv", 30.5, 50.4, 6, 16),
    ("Tel Aviv", 34.8, 32.1, -52, 8),
    ("New Delhi", 77.2, 28.6, 6, -12),
    ("Jakarta", 106.8, -6.2, 6, 2),
    ("Lahore", 74.3, 31.5, -46, 2),
    ("London", -0.1, 51.5, -48, -12),
    ("Paris", 2.3, 48.9, -40, 10),
    ("Washington", -77.0, 38.9, 6, -12),
    ("Dakar", -17.4, 14.7, -44, 8),
    ("Port-au-Prince", -72.3, 18.5, -92, 6),
    ("Beirut", 35.5, 33.9, 6, -16),
    ("Dhaka", 90.4, 23.8, 6, 2),
    ("Moscow", 37.6, 55.8, -58, -12),
    ("Ottawa", -75.7, 45.4, -48, -12),
    ("Beijing", 116.4, 39.9, 6, -12),
    ("Florida", -81.5, 28.5, 6, 8),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-75, 73), (-60, 60), (-55, 47),
     (-70, 42), (-80, 32), (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
     (-150, 60), (-168, 66)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-55, -35), (-65, -45),
     (-70, -55), (-75, -40), (-80, -20), (-80, 10)],
    [(-17, 15), (-10, 30), (10, 37), (30, 32), (43, 12), (51, 10), (40, -5),
     (35, -20), (20, -35), (12, -18), (8, 4), (-8, 5), (-17, 15)],
    [(-10, 36), (-9, 43), (0, 48), (5, 58), (10, 57), (20, 55), (28, 60),
     (30, 70), (40, 68), (45, 60), (35, 45), (28, 40), (20, 40), (12, 44),
     (3, 43), (-2, 37), (-10, 36)],
    [(40, 68), (60, 70), (90, 75), (120, 73), (150, 70), (178, 66), (170, 60),
     (160, 55), (140, 40), (130, 35), (120, 25), (108, 10), (100, 8), (90, 15),
     (80, 8), (75, 20), (65, 25), (55, 26), (48, 29), (43, 12), (40, 45), (40, 68)],
    [(113, -22), (122, -14), (132, -12), (142, -11), (150, -22), (153, -27),
     (147, -38), (140, -38), (129, -32), (115, -33), (113, -22)],
]

MEDIUM_COLORS = [
    (122, 30, 34), (31, 58, 95), (46, 90, 60), (150, 80, 20),
    (90, 50, 110), (20, 90, 110), (120, 60, 20), (60, 60, 70),
    (100, 100, 30), (30, 80, 50), (140, 40, 60), (50, 70, 120),
]

# ---------------- lead illustrations ----------------
def lead_art(draw, box, kind):
    x0, y0, x1, y1 = box
    if kind == 0:  # Hormuz: tanker, sea, flames
        draw.rectangle(box, fill=(38, 70, 110))
        draw.rectangle([x0, y1 - 34, x1, y1], fill=(22, 45, 75))
        draw.polygon([(x0 + 30, y1 - 34), (x0 + 30, y1 - 62), (x0 + 250, y1 - 62),
                      (x0 + 270, y1 - 34)], fill=(20, 20, 22))
        for i in range(5):
            cx = x0 + 55 + i * 42
            draw.rectangle([cx, y1 - 78, cx + 30, y1 - 62], fill=(180, 60, 40))
        draw.polygon([(x0 + 120, y1 - 78), (x0 + 140, y1 - 118), (x0 + 160, y1 - 78)],
                     fill=(240, 150, 30))
        draw.polygon([(x0 + 200, y1 - 78), (x0 + 216, y1 - 108), (x0 + 232, y1 - 78)],
                     fill=(240, 190, 60))
        draw.ellipse([x0 + 128, y1 - 124, x0 + 152, y1 - 100], fill=(120, 120, 120))
        draw.ellipse([x0 + 200, y1 - 114, x0 + 220, y1 - 94], fill=(150, 150, 150))
    elif kind == 1:  # Jobs: falling bars
        draw.rectangle(box, fill=(238, 232, 218))
        base = y1 - 18
        heights = [62, 52, 44, 30, 14]
        for i, hgt in enumerate(heights):
            bx = x0 + 28 + i * 52
            col = (160, 30, 34) if i >= 3 else (31, 58, 95)
            draw.rectangle([bx, base - hgt, bx + 34, base], fill=col)
        draw.line([(x0 + 20, y1 - 78), (x0 + 280, y1 - 22)], fill=(160, 30, 34), width=4)
        draw.polygon([(x0 + 280, y1 - 22), (x0 + 258, y1 - 26), (x0 + 272, y1 - 4)],
                     fill=(160, 30, 34))
        draw.text((x0 + 178, y0 + 6), "-6,000", font=font(SANS_B, 26), fill=(160, 30, 34))
    else:  # Sarov: cooling tower + flame
        draw.rectangle(box, fill=(200, 205, 210))
        draw.polygon([(x0 + 90, y1 - 12), (x0 + 105, y1 - 95), (x0 + 195, y1 - 95),
                      (x0 + 210, y1 - 12)], fill=(120, 125, 130))
        draw.rectangle([x0 + 100, y1 - 100, x0 + 200, y1 - 88], fill=(90, 95, 100))
        draw.polygon([(x0 + 225, y1 - 12), (x0 + 245, y1 - 52), (x0 + 265, y1 - 12)],
                     fill=(240, 150, 30))
        draw.polygon([(x0 + 232, y1 - 12), (x0 + 245, y1 - 38), (x0 + 258, y1 - 12)],
                     fill=(240, 200, 60))
        draw.ellipse([x0 + 228, y1 - 66, x0 + 262, y1 - 40], fill=(110, 110, 110))
        draw.rectangle([x0 + 12, y0 + 10, x0 + 76, y0 + 30], fill=(160, 30, 34))
        draw.text((x0 + 18, y0 + 12), "5 DEAD", font=font(SANS_B, 13), fill=(255, 255, 255))


def medium_art(draw, box, idx):
    x0, y0, x1, y1 = box
    col = MEDIUM_COLORS[idx % len(MEDIUM_COLORS)]
    draw.rectangle(box, fill=col)
    motif = idx % 4
    if motif == 0:  # bars
        for i in range(5):
            hgt = 6 + ((i * 7 + idx * 3) % 14)
            draw.rectangle([x0 + 10 + i * 12, y1 - 6 - hgt, x0 + 18 + i * 12, y1 - 6],
                           fill=(255, 255, 255))
    elif motif == 1:  # circles
        for cx, cy, r in [(20, 14, 7), (46, 11, 5), (68, 17, 6)]:
            draw.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r],
                         outline=(255, 255, 255), width=2)
    elif motif == 2:  # waves
        for k in range(2):
            yy = y0 + 7 + k * 10
            draw.arc([x0 + 8, yy, x0 + 70, yy + 12], 180, 360, fill=(255, 255, 255), width=2)
    else:  # triangles
        for i in range(3):
            cx = x0 + 16 + i * 24
            draw.polygon([(cx, y0 + 6), (cx + 8, y0 + 22), (cx - 8, y0 + 22)],
                         outline=(255, 255, 255), width=2)


# ---------------- build ----------------
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 14  # margin

    # Masthead
    f_mast = font(SERIF_B, 56)
    f_date = font(SANS_B, 22)
    d.text((mx, 10), MASTHEAD, font=f_mast, fill=INK)
    dw = d.textlength(DATE_LINE, font=f_date)
    d.text((W - mx - dw, 26), DATE_LINE, font=f_date, fill=RED)
    d.line([(mx, 82), (W - mx, 82)], fill=RULE, width=3)
    d.line([(mx, 87), (W - mx, 87)], fill=RULE, width=1)

    # Leads: 3 columns
    col_w = (W - 2 * mx - 2 * 12) // 3
    lead_y = 96
    art_h = 92
    for i, (tag, head, summ) in enumerate(LEADS):
        x0 = mx + i * (col_w + 12)
        x1 = x0 + col_w
        lead_art(d, (x0, lead_y, x1, lead_y + art_h), i)
        d.rectangle([x0, lead_y + art_h, x1, lead_y + art_h + 22], fill=RED if i == 0 else NAVY)
        d.text((x0 + 6, lead_y + art_h + 3), tag, font=font(SANS_B, 13),
               fill=(255, 255, 255))
        y = lead_y + art_h + 28
        y = draw_wrapped(d, (x0, y), head, font(SERIF_B, 19), col_w, spacing=1, max_lines=3)
        y += 2
        draw_wrapped(d, (x0, y), summ, font(SANS, 12), col_w, spacing=1, max_lines=5)
        if i < 2:
            d.line([(x1 + 6, lead_y), (x1 + 6, lead_y + 218)], fill=(180, 170, 150), width=1)

    # Medium stories: 4 cols x 3 rows
    med_y = 330
    med_w = (W - 2 * mx - 3 * 10) // 4
    med_h = 88
    row_h = 96
    d.line([(mx, med_y - 6), (W - mx, med_y - 6)], fill=RULE, width=2)
    for i, (head, line) in enumerate(MEDIUM):
        r, c = divmod(i, 4)
        x0 = mx + c * (med_w + 10)
        y0 = med_y + r * row_h
        medium_art(d, (x0, y0, x0 + med_w, y0 + 30), i)
        y = y0 + 34
        y = draw_wrapped(d, (x0, y), head, font(SANS_B, 11), med_w, spacing=0, max_lines=2)
        draw_wrapped(d, (x0, y), line, font(SANS, 9), med_w, spacing=1, max_lines=3)

    # Map + date check
    map_y = 624
    map_h = 196
    map_x0, map_x1 = mx, 668
    d.line([(mx, map_y - 6), (W - mx, map_y - 6)], fill=RULE, width=2)
    d.text((mx, map_y), "THE WORLD IN ONE DAY", font=font(SANS_B, 14), fill=INK)
    map_box = (map_x0, map_y + 20, map_x1, map_y + 20 + 168)
    d.rectangle(map_box, fill=(214, 228, 240))
    d.rectangle(map_box, outline=RULE, width=1)
    mw = map_box[2] - map_box[0]
    mh = map_box[3] - map_box[1]

    def proj(lon, lat):
        return (map_box[0] + (lon + 180) / 360.0 * mw,
                map_box[1] + (90 - lat) / 180.0 * mh)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(150, 168, 140), outline=(90, 105, 85))
    f_pin = font(SANS_B, 9)
    for label, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
        lx, ly = px + dx, py + dy
        tw = d.textlength(label, font=f_pin)
        d.rectangle([lx - 1, ly - 1, lx + tw + 2, ly + 11], fill=(255, 255, 255))
        d.text((lx, ly), label, font=f_pin, fill=INK)

    # Date check box (right of map)
    dc_x0, dc_x1 = 682, W - mx
    dc_y0 = map_y + 20
    d.rectangle([dc_x0, dc_y0, dc_x1, map_y + 20 + 168], fill=(255, 255, 255),
                outline=RED, width=2)
    d.text((dc_x0 + 10, dc_y0 + 8), "DATE CHECK", font=font(SANS_B, 15), fill=RED)
    draw_wrapped(d, (dc_x0 + 10, dc_y0 + 32),
                 "Friday 4 December 2026. Verified today: the US jobs report "
                 "(BLS, Dec 4), the IRGC Hormuz confirmation (Dec 4), the Sarov "
                 "fire (Dec 4).",
                 font(SANS, 12), dc_x1 - dc_x0 - 20, spacing=3, max_lines=8)
    d.text((dc_x0 + 10, dc_y0 + 132), "47 STORIES  -  18 PLACES",
           font=font(SANS_B, 11), fill=NAVY)

    # Numbered list: 4 cols x 8 rows
    list_y = 838
    d.line([(mx, list_y - 6), (W - mx, list_y - 6)], fill=RULE, width=2)
    d.text((mx, list_y), "THE DAY IN 32 LINES", font=font(SANS_B, 13), fill=INK)
    list_top = list_y + 20
    col_w2 = (W - 2 * mx - 3 * 10) // 4
    f_list = font(SANS, 9)
    for i, item in enumerate(LIST_ITEMS):
        r, c = i % 8, i // 8
        x0 = mx + c * (col_w2 + 10)
        y0 = list_top + r * 17
        num = f"{i + 1}."
        d.text((x0, y0), num, font=font(SANS_B, 9), fill=RED)
        nw = d.textlength(num + " ", font=font(SANS_B, 9))
        txt = trunc(d, item, f_list, col_w2 - nw)
        d.text((x0 + nw, y0), txt, font=f_list, fill=INK)

    # Sources line
    src_y = 1004
    d.line([(mx, src_y - 6), (W - mx, src_y - 6)], fill=RULE, width=1)
    d.text((mx, src_y), "Sources: AP · Reuters · AFP · Dow Jones · The Hindu · WION · "
           "Al Jazeera · US Bureau of Labor Statistics",
           font=font(SANS, 10), fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
