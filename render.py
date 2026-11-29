"""Draw the Saturday 28 November 2026 world-news page. Deterministic. No network."""

from PIL import Image, ImageDraw, ImageFont

L = 1024
S = 2
W = L * S

PAPER = (246, 241, 230)
INK = (24, 26, 31)
NAVY = (16, 36, 64)
NAVY2 = (28, 58, 96)
RED = (166, 36, 32)
GOLD = (154, 112, 42)
CREAM = (255, 252, 247)
GREEN = (18, 112, 74)
BLUE = (24, 78, 148)
TEAL = (14, 104, 118)
MUTED = (96, 88, 76)
RULE = (214, 202, 180)
OCEAN = (214, 228, 236)
LAND = (232, 214, 184)
LAND2 = (210, 186, 146)
CARD = (255, 252, 247)
SOFT = (236, 228, 212)

FB = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 1)
FR = r"C:\Windows\Fonts\segoeui.ttf"
FBB = r"C:\Windows\Fonts\segoeuib.ttf"
FI = r"C:\Windows\Fonts\segoeuii.ttf"
FG = r"C:\Windows\Fonts\georgia.ttf"
FGB = r"C:\Windows\Fonts\georgiab.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, int(size * S))


def px(n):
    return int(round(n * S))


def wrap(draw, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, xy, font, fill, leading, max_lines=None):
    x, y = xy
    shown = lines if max_lines is None else lines[:max_lines]
    for i, line in enumerate(shown):
        if max_lines and i == max_lines - 1 and len(lines) > max_lines:
            line = line.rstrip(".,;:") + "…"
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def fit(draw, text, font, width):
    if draw.textlength(text, font=font) <= width:
        return text
    ell = "…"
    lo, hi = 0, len(text)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if draw.textlength(text[:mid].rstrip() + ell, font=font) <= width:
            lo = mid
        else:
            hi = mid - 1
    return text[:lo].rstrip() + ell


def rr(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=px(radius), fill=fill, outline=outline, width=px(width) if outline else 1)


def pill(draw, xy, text, font, fg, bg):
    x, y = xy
    tw = draw.textlength(text, font=font)
    h = font.size + px(5)
    pad = px(5)
    rr(draw, (x, y, x + tw + pad * 2, y + h), 3, bg)
    draw.text((x + pad, y + px(1)), text, font=font, fill=fg)
    return tw + pad * 2


def scene_taipei(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(186, 214, 228))
    draw.rectangle((x0, y1 - px(28), x1, y1), fill=(120, 156, 96))
    # mountains
    draw.polygon([(x0, y1 - px(28)), (x0 + px(40), y0 + px(18)), (x0 + px(78), y1 - px(28))], fill=(120, 150, 168))
    draw.polygon([(x0 + px(50), y1 - px(28)), (x0 + px(100), y0 + px(8)), (x0 + px(150), y1 - px(28))], fill=(98, 132, 154))
    # 101-like tower
    cx = x0 + px(78)
    draw.rectangle((cx - px(7), y0 + px(36), cx + px(7), y1 - px(28)), fill=(40, 48, 62))
    draw.polygon([(cx - px(10), y0 + px(36)), (cx, y0 + px(8)), (cx + px(10), y0 + px(36))], fill=(40, 48, 62))
    draw.rectangle((cx - px(14), y0 + px(48), cx + px(14), y0 + px(54)), fill=(40, 48, 62))
    draw.rectangle((cx - px(16), y1 - px(40), cx + px(16), y1 - px(28)), fill=(54, 62, 74))
    for i in range(4):
        draw.rectangle((cx - px(4), y0 + px(58 + i * 12), cx + px(4), y0 + px(62 + i * 12)), fill=(220, 196, 120))
    # ballot
    bx = x1 - px(58)
    draw.rectangle((bx, y0 + px(18), bx + px(44), y0 + px(62)), fill=CREAM, outline=NAVY, width=px(1))
    draw.rectangle((bx + px(6), y0 + px(28), bx + px(16), y0 + px(38)), fill=GREEN)
    draw.text((bx + px(20), y0 + px(24)), "VOTE", font=fnt(FBB, 8), fill=NAVY)


def scene_drones(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(28, 36, 58))
    draw.rectangle((x0, y1 - px(22), x1, y1), fill=(18, 22, 32))
    # fire
    draw.polygon([(x0 + px(30), y1 - px(22)), (x0 + px(48), y0 + px(30)), (x0 + px(66), y1 - px(22))], fill=(214, 92, 28))
    draw.polygon([(x0 + px(40), y1 - px(22)), (x0 + px(50), y0 + px(46)), (x0 + px(58), y1 - px(22))], fill=(240, 186, 64))
    # drones
    for dx, dy in ((18, 16), (70, 22), (110, 12), (24, 48)):
        draw.ellipse((x0 + px(dx), y0 + px(dy), x0 + px(dx + 14), y0 + px(dy + 6)), fill=(210, 216, 224))
        draw.line((x0 + px(dx - 4), y0 + px(dy + 2), x0 + px(dx + 18), y0 + px(dy + 2)), fill=(210, 216, 224), width=px(1))
    draw.rectangle((x0 + px(90), y1 - px(48), x0 + px(130), y1 - px(22)), fill=(70, 78, 96))


def scene_school(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(255, 236, 214))
    draw.polygon([(x0 + px(16), y1 - px(8)), (x0 + px(46), y0 + px(10)), (x0 + px(76), y1 - px(8))], fill=(196, 92, 64))
    draw.rectangle((x0 + px(28), y0 + px(28), x0 + px(64), y1 - px(8)), fill=(232, 214, 190))
    draw.rectangle((x0 + px(36), y0 + px(36), x0 + px(46), y0 + px(46)), fill=(120, 170, 196))
    draw.rectangle((x0 + px(50), y0 + px(36), x0 + px(58), y1 - px(8)), fill=(90, 70, 54))


def scene_parliament(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(214, 228, 214))
    draw.rectangle((x0 + px(18), y0 + px(28), x0 + px(78), y1 - px(6)), fill=(236, 232, 220))
    draw.polygon([(x0 + px(12), y0 + px(28)), (x0 + px(48), y0 + px(8)), (x0 + px(84), y0 + px(28))], fill=(48, 72, 96))
    for i in range(4):
        draw.rectangle((x0 + px(26 + i * 12), y0 + px(36), x0 + px(32 + i * 12), y1 - px(6)), fill=(186, 156, 96))


def scene_strike(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(232, 216, 196))
    draw.polygon([(x0 + px(20), y1 - px(8)), (x0 + px(48), y0 + px(16)), (x0 + px(76), y1 - px(8))], fill=(120, 96, 72))
    draw.polygon([(x0 + px(40), y1 - px(8)), (x0 + px(52), y0 + px(8)), (x0 + px(64), y1 - px(8))], fill=(196, 64, 36))
    draw.line((x0 + px(8), y0 + px(8), x0 + px(36), y0 + px(28)), fill=(60, 60, 70), width=px(2))


def scene_talks(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(226, 232, 240))
    draw.ellipse((x0 + px(14), y0 + px(10), x0 + px(36), y0 + px(32)), fill=(232, 196, 160))
    draw.ellipse((x0 + px(52), y0 + px(10), x0 + px(74), y0 + px(32)), fill=(210, 170, 130))
    draw.rectangle((x0 + px(10), y0 + px(34), x0 + px(40), y1 - px(6)), fill=NAVY)
    draw.rectangle((x0 + px(48), y0 + px(34), x0 + px(78), y1 - px(6)), fill=(150, 40, 36))
    draw.arc((x0 + px(28), y0 + px(28), x0 + px(60), y0 + px(48)), 200, 340, fill=GOLD, width=px(2))


def scene_quake(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(236, 228, 216))
    draw.rectangle((x0 + px(8), y1 - px(18), x1 - px(8), y1 - px(8)), fill=(140, 140, 148))
    pts = []
    for i in range(12):
        yy = y0 + px(28) + (px(10) if i % 2 == 0 else -px(6 if i % 4 else 12))
        pts.append((x0 + px(8 + i * 7), yy))
    draw.line(pts, fill=RED, width=px(2))
    draw.rectangle((x0 + px(18), y0 + px(8), x0 + px(34), y1 - px(20)), fill=(180, 176, 168))
    draw.rectangle((x0 + px(40), y0 + px(18), x0 + px(52), y1 - px(20)), fill=(160, 156, 148))


def scene_boats(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(186, 214, 228))
    draw.rectangle((x0, y0 + px(36), x1, y1), fill=(64, 122, 168))
    draw.polygon([(x0 + px(16), y0 + px(40)), (x0 + px(40), y0 + px(28)), (x0 + px(64), y0 + px(40))], fill=(240, 236, 220))
    draw.polygon([(x0 + px(48), y0 + px(46)), (x0 + px(70), y0 + px(34)), (x0 + px(90), y0 + px(46))], fill=CREAM)
    draw.rectangle((x0, y1 - px(10), x0 + px(30), y1), fill=(196, 176, 120))


def scene_court(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(226, 230, 236))
    draw.rectangle((x0 + px(22), y0 + px(24), x0 + px(74), y1 - px(6)), fill=CREAM)
    draw.polygon([(x0 + px(16), y0 + px(24)), (x0 + px(48), y0 + px(6)), (x0 + px(80), y0 + px(24))], fill=NAVY)
    for i in range(3):
        draw.rectangle((x0 + px(30 + i * 14), y0 + px(32), x0 + px(36 + i * 14), y1 - px(6)), fill=(186, 170, 130))
    # oil drop
    draw.ellipse((x0 + px(6), y0 + px(28), x0 + px(18), y0 + px(42)), fill=(40, 40, 48))


def scene_pitch(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(46, 130, 72))
    draw.rectangle((x0 + px(8), y0 + px(8), x1 - px(8), y1 - px(8)), outline=CREAM, width=px(1))
    draw.ellipse((x0 + px(36), y0 + px(16), x0 + px(60), y0 + px(40)), outline=CREAM, width=px(1))
    draw.polygon([(x1 - px(22), y0 + px(8)), (x1 - px(8), y0 + px(8)), (x1 - px(8), y0 + px(28))], fill=(212, 168, 48))


def scene_clinic(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(236, 228, 220))
    draw.rectangle((x0 + px(18), y0 + px(20), x0 + px(70), y1 - px(6)), fill=CREAM, outline=(180, 160, 140))
    draw.rectangle((x0 + px(38), y0 + px(8), x0 + px(50), y0 + px(36)), fill=RED)
    draw.rectangle((x0 + px(30), y0 + px(16), x0 + px(58), y0 + px(28)), fill=RED)


def scene_ship(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(198, 216, 228))
    draw.rectangle((x0, y0 + px(40), x1, y1), fill=(36, 78, 112))
    draw.polygon([(x0 + px(16), y0 + px(40)), (x0 + px(28), y0 + px(28)), (x0 + px(78), y0 + px(28)), (x0 + px(88), y0 + px(40))], fill=(70, 78, 88))
    draw.rectangle((x0 + px(40), y0 + px(12), x0 + px(52), y0 + px(28)), fill=(50, 56, 64))
    draw.polygon([(x0 + px(70), y0 + px(6)), (x0 + px(86), y0 + px(18)), (x0 + px(70), y0 + px(18))], fill=(180, 40, 36))


def scene_balloons(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(210, 226, 238))
    colors = [(196, 48, 52), (36, 92, 170), (212, 168, 40), (36, 130, 90)]
    for i, c in enumerate(colors):
        draw.ellipse((x0 + px(8 + i * 20), y0 + px(8), x0 + px(26 + i * 20), y0 + px(30)), fill=c)
        draw.line((x0 + px(16 + i * 20), y0 + px(30), x0 + px(16 + i * 20), y1 - px(8)), fill=MUTED, width=px(1))
    draw.rectangle((x0 + px(10), y1 - px(12), x1 - px(10), y1 - px(6)), fill=(120, 90, 60))


SCENES = {
    "taipei": scene_taipei,
    "drones": scene_drones,
    "school": scene_school,
    "parliament": scene_parliament,
    "strike": scene_strike,
    "talks": scene_talks,
    "quake": scene_quake,
    "boats": scene_boats,
    "court": scene_court,
    "pitch": scene_pitch,
    "clinic": scene_clinic,
    "ship": scene_ship,
    "balloons": scene_balloons,
}

BADGE = {
    "OFFICIAL": (NAVY, CREAM),
    "CONFIRMED": (GREEN, CREAM),
    "REPORTED": (BLUE, CREAM),
    "CLAIM": (RED, CREAM),
}


def blit_scene(base, name, box):
    x0, y0, x1, y1 = box
    tw, th = px(180), px(80)
    tile = Image.new("RGB", (tw, th), (236, 230, 218))
    sd = ImageDraw.Draw(tile)
    SCENES[name](sd, (0, 0, tw, th))
    tile = tile.resize((max(1, x1 - x0), max(1, y1 - y0)), Image.Resampling.LANCZOS)
    base.paste(tile, (x0, y0))


def world_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=OCEAN)
    w, h = x1 - x0, y1 - y0

    def P(pts, fill):
        draw.polygon([(x0 + pxn * w, y0 + pyn * h) for pxn, pyn in pts], fill=fill)

    # Americas
    P([(0.06, 0.16), (0.16, 0.10), (0.24, 0.14), (0.26, 0.28), (0.20, 0.40), (0.16, 0.46), (0.12, 0.34), (0.08, 0.24)], LAND)
    P([(0.18, 0.50), (0.26, 0.48), (0.28, 0.62), (0.26, 0.82), (0.20, 0.86), (0.18, 0.68), (0.16, 0.54)], LAND)
    # Europe / Africa
    P([(0.46, 0.16), (0.54, 0.14), (0.56, 0.24), (0.50, 0.32), (0.46, 0.28), (0.44, 0.20)], LAND2)
    P([(0.46, 0.34), (0.56, 0.32), (0.58, 0.50), (0.52, 0.70), (0.46, 0.62), (0.44, 0.44)], LAND)
    # Asia
    P([(0.56, 0.14), (0.78, 0.12), (0.86, 0.22), (0.78, 0.36), (0.62, 0.40), (0.56, 0.28)], LAND)
    # Australia
    P([(0.78, 0.58), (0.90, 0.56), (0.92, 0.70), (0.82, 0.74), (0.76, 0.64)], LAND2)
    # Greenland hint
    P([(0.30, 0.06), (0.38, 0.08), (0.36, 0.16), (0.30, 0.14)], LAND)
    lab = fnt(FBB, 7)
    for name, fx, fy in (("AM", 0.12, 0.28), ("SA", 0.22, 0.66), ("EU", 0.48, 0.20), ("AF", 0.50, 0.48), ("AS", 0.68, 0.28), ("AU", 0.82, 0.64)):
        draw.text((x0 + fx * w, y0 + fy * h), name, font=lab, fill=(90, 78, 60))

    pins = [
        (1, 121.5, 25.0),
        (2, 31.9, 51.0),
        (3, 71.1, 34.9),
        (4, 144.9, -37.8),
        (5, 97.1, 19.8),
        (6, 35.2, 31.8),
        (7, -118.4, 33.8),
        (8, 24.5, 35.2),
        (9, -59.0, -51.7),
        (10, -56.2, -34.9),
        (11, 34.4, 31.5),
        (12, 57.5, 25.0),
    ]
    for num, lon, lat in pins:
        x = x0 + (lon + 180) / 360 * w
        y = y0 + (90 - lat) / 180 * h
        r = px(6)
        draw.ellipse((x - r, y - r, x + r, y + r), fill=RED, outline=CREAM, width=px(1))
        draw.text((x - px(3), y - px(5)), str(num), font=fnt(FBB, 6), fill=CREAM)


def main():
    im = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(im)

    # Mast
    d.rectangle((0, 0, W, px(28)), fill=NAVY)
    d.text((px(12), px(6)), "THE SATURDAY LEDGER", font=fnt(FBB, 12), fill=CREAM)
    right = "42 DATED STORIES  ·  12 REGIONS  ·  20 FIELDS  ·  13 DRAWN SCENES"
    rf = fnt(FBB, 9)
    d.text((W - px(12) - d.textlength(right, font=rf), px(8)), right, font=rf, fill=(232, 214, 160))
    d.rectangle((0, px(28), W, px(32)), fill=GOLD)

    # Date
    d.text((px(14), px(38)), "Saturday 28 November 2026", font=fnt(FGB, 32), fill=INK)
    deck = "KMT keeps Taipei as the DPP takes 10 of 22  ·  Kunar school blast kills 10  ·  Russia claims 1,246 drones  ·  Victoria ends 12 years of Labor"
    d.text((px(14), px(84)), deck, font=fnt(FI, 11), fill=RED)

    # Region chips
    regions = [
        ("E. ASIA 2", NAVY),
        ("SE ASIA 1", (120, 64, 28)),
        ("S. ASIA 3", (140, 72, 36)),
        ("OCEANIA 1", (20, 110, 90)),
        ("EUROPE 12", (30, 70, 130)),
        ("UKRAINE 2", (40, 70, 120)),
        ("MID EAST 7", (150, 50, 40)),
        ("GULF 2", (20, 90, 110)),
        ("N. AM. 6", (60, 70, 120)),
        ("LATAM 4", (30, 110, 70)),
        ("AFRICA 1", (120, 80, 30)),
        ("S. ATL. 1", (20, 80, 120)),
    ]
    x = px(12)
    y = px(106)
    cf = fnt(FBB, 8)
    for label, col in regions:
        x += pill(d, (x, y), label, cf, CREAM, col) + px(4)

    # Timeline
    d.rectangle((px(10), px(128), W - px(10), px(148)), fill=NAVY)
    tf = fnt(FBB, 9)
    d.text((px(16), px(132)), "SATURDAY IN UTC", font=tf, fill=GOLD)
    times = "05:00 Kunar blast   ·   08:00 Taiwan polls shut   ·   morning Victoria concedes   ·   17:30 LA quake M5.0   ·   evening Libertadores final   ·   night Macy’s parade, two days late"
    d.text((px(150), px(132)), fit(d, times, tf, W - px(170)), font=tf, fill=CREAM)

    # Stats
    stats = [
        ("10", "students killed, Kunar"),
        ("110", "wounded beside the school"),
        ("1,246", "drones Russia says it downed"),
        ("10 of 22", "local posts to the DPP"),
        ("12 yrs", "of Victorian Labor, ended"),
        ("M5.0", "off Los Angeles, USGS"),
    ]
    gap = 6
    sw = (1024 - 20 - gap * 5) / 6
    for i, (big, small) in enumerate(stats):
        x0 = 10 + i * (sw + gap)
        rr(d, (px(x0), px(154), px(x0 + sw), px(196)), 4, CREAM, RULE, 1)
        d.text((px(x0 + 8), px(156)), big, font=fnt(FGB, 16), fill=RED)
        d.text((px(x0 + 8), px(178)), fit(d, small, fnt(FR, 8), px(sw - 14)), font=fnt(FR, 8), fill=MUTED)

    # Hero panels
    hero_y = 202
    hero_h = 196
    panels = [
        (10, 392, "1", "E. ASIA  ·  LOCAL ELECTIONS", "OFFICIAL",
         "KMT keeps Taipei. DPP takes 10 of 22.",
         "Chiang Wan-an (KMT) led Puma Shen about 53.7% to 45.7% with 99.5% of precincts in. The DPP took 10 local governments, up from 5 in 2022, including Taichung. The KMT took 11, down from 14. Independent Kao Hung-an held Hsinchu City. A same-day referendum to reopen nuclear power passed.",
         "CNA tally, not yet the CEC certificate. Guardian, BBC, Focus Taiwan.",
         "taipei"),
        (408, 300, "2", "UKRAINE  ·  WAR", "CLAIM",
         "Russia claims 1,246 drones downed. At least nine killed.",
         "Moscow said the overnight barrage was near a record. At least nine people were killed across Ukraine, seven of them at an enterprise in Nizhyn. Kyiv restricted reporting on damage to key sites.",
         "Deaths: CBS, SCMP, The Hindu. The 1,246 figure is Russia’s claim.",
         "drones"),
    ]
    for x, w, num, kicker, badge, title, body, source, scene in panels:
        rr(d, (px(x), px(hero_y), px(x + w), px(hero_y + hero_h)), 5, CARD, RULE, 1)
        d.text((px(x + 8), px(hero_y + 4)), kicker, font=fnt(FBB, 8), fill=MUTED)
        fg, bg = BADGE[badge]
        pill(d, (px(x + w - 78), px(hero_y + 4)), badge, fnt(FBB, 7), bg, fg)
        blit_scene(im, scene, (px(x + 6), px(hero_y + 18), px(x + 118), px(hero_y + hero_h - 8)))
        d.ellipse((px(x + 10), px(hero_y + 22), px(x + 28), px(hero_y + 40)), fill=RED)
        d.text((px(x + 15), px(hero_y + 24)), num, font=fnt(FBB, 10), fill=CREAM)
        tx = x + 124
        tw = w - 134
        ty = draw_lines(d, wrap(d, title, fnt(FGB, 12), px(tw)), (px(tx), px(hero_y + 20)), fnt(FGB, 12), INK, px(15), 3)
        ty = draw_lines(d, wrap(d, body, fnt(FR, 9), px(tw)), (px(tx), ty + px(2)), fnt(FR, 9), INK, px(12), 7)
        draw_lines(d, wrap(d, source, fnt(FI, 8), px(tw)), (px(tx), ty + px(1)), fnt(FI, 8), MUTED, px(10), 3)

    # Map panel
    mx = 714
    rr(d, (px(mx), px(hero_y), px(1014), px(hero_y + hero_h)), 5, CARD, RULE, 1)
    d.text((px(mx + 8), px(hero_y + 6)), "WHERE IT HAPPENED", font=fnt(FBB, 8), fill=NAVY)
    d.text((px(mx + 150), px(hero_y + 6)), "pin = story", font=fnt(FR, 8), fill=MUTED)
    world_map(d, (px(mx + 8), px(hero_y + 22), px(1006), px(hero_y + 128)))
    legend = "1 Taipei  2 Ukraine  3 Kunar  4 Melbourne  5 Mobye  6 Jerusalem  7 Los Angeles  8 Crete  9 Falklands  10 Montevideo  11 Gaza  12 Gulf of Oman"
    draw_lines(d, wrap(d, legend, fnt(FR, 7), px(284)), (px(mx + 8), px(hero_y + 132)), fnt(FR, 7), MUTED, px(10), 4)

    cards = [
        ("3", "S. ASIA", "DISASTER", "CONFIRMED", "school",
         "Blast beside an Afghan school kills 10",
         "Ten students died and 110 people were wounded at a school in Asadabad, Kunar. Officials blamed a mining-explosives depot.",
         "AP, BBC, Guardian"),
        ("4", "OCEANIA", "ELECTION", "CONFIRMED", "parliament",
         "Victoria’s Coalition ends 12 years of Labor",
         "Jess Wilson is set to be premier. Ben Carroll conceded and lost his own seat. First woman to win the job at an election.",
         "ABC, Guardian"),
        ("5", "SE ASIA", "CONFLICT", "REPORTED", "strike",
         "Myanmar strikes kill more than 60",
         "Four airstrikes in three days hit Mobye, Rakhine and Magway. A rights group said at least 21 died at a wedding.",
         "AFP, Al Jazeera, Guardian"),
        ("6", "MID EAST", "POLITICS", "CONFIRMED", "talks",
         "Netanyahu offers Eisenkot the first turn as PM",
         "A rotating premiership, if they form a unity government. They were due to meet Sunday. Eisenkot’s mandate runs to 6 Dec.",
         "Guardian, NYT, CBC"),
        ("7", "N. AMERICA", "QUAKE", "OFFICIAL", "quake",
         "M5.0 quake off Los Angeles",
         "Saturday morning local time, a few miles west of Manhattan Beach. Widely felt. Followed by aftershocks.",
         "USGS, CBS"),
        ("8", "EUROPE", "MIGRATION", "CONFIRMED", "boats",
         "Crete: about 1,000 ashore. Two dead off Gavdos",
         "Saturday’s coast guard count: two bodies and 41 survivors on Gavdos, and about 1,000 brought in off Crete. Not Sunday’s 48-hour total.",
         "Reuters"),
        ("9", "S. ATLANTIC", "LAW", "OFFICIAL", "court",
         "Sea court rejects Argentina, 18–3",
         "ITLOS said it cannot halt the UK–Israeli Sea Lion oil project on a sovereignty question. Argentina said it would press on.",
         "AFP, BBC"),
        ("10", "LATAM", "SPORT", "OFFICIAL", "pitch",
         "Palmeiras win a fourth Libertadores",
         "1–0 against Estudiantes in Montevideo. Level with Flamengo as Brazil’s most successful club in the competition.",
         "FIFA"),
        ("11", "MID EAST", "CONFLICT", "CLAIM", "clinic",
         "Israeli strike kills two MSF guards in Gaza",
         "Doctors Without Borders said they were its staff at a Gaza City clinic. Israel said they were Hamas. The WHO chief condemned it.",
         "Guardian, France 24"),
        ("12", "GULF", "SECURITY", "REPORTED", "ship",
         "US fires on a ship it says broke the Iran blockade",
         "The Palau-flagged Pacific Archer lost propulsion in the Gulf of Oman, the US said. Iran’s rial was near 3 million to the dollar.",
         "PBS, Japan Times"),
    ]

    # 2 rows x 5
    cw = (1024 - 20 - 16) / 5
    ch = 122
    top = 406
    for i, (num, region, field, badge, scene, title, body, source) in enumerate(cards):
        col, row = i % 5, i // 5
        x = 10 + col * (cw + 4)
        y = top + row * (ch + 4)
        rr(d, (px(x), px(y), px(x + cw), px(y + ch)), 4, CARD, RULE, 1)
        blit_scene(im, scene, (px(x + 4), px(y + 4), px(x + cw - 4), px(y + 42)))
        d.ellipse((px(x + 8), px(y + 8), px(x + 24), px(y + 24)), fill=RED)
        d.text((px(x + 11 if int(num) < 10 else x + 8), px(y + 9)), num, font=fnt(FBB, 8), fill=CREAM)
        fg, bg = BADGE[badge]
        pill(d, (px(x + cw - 62), px(y + 6)), badge, fnt(FBB, 6), bg, fg)
        d.text((px(x + 6), px(y + 42)), f"{region}  ·  {field}", font=fnt(FBB, 7), fill=MUTED)
        ty = draw_lines(d, wrap(d, title, fnt(FBB, 9), px(cw - 12)), (px(x + 6), px(y + 54)), fnt(FBB, 9), INK, px(11), 2)
        ty = draw_lines(d, wrap(d, body, fnt(FR, 8), px(cw - 12)), (px(x + 6), ty), fnt(FR, 8), INK, px(10), 3)
        d.text((px(x + 6), px(y + ch - 14)), fit(d, source, fnt(FI, 7), px(cw - 12)), font=fnt(FI, 7), fill=MUTED)

    # Also
    also_top = 662
    d.rectangle((px(10), px(also_top), W - px(10), px(also_top + 16)), fill=NAVY)
    d.text((px(16), px(also_top + 2)), "ALSO ON SATURDAY 28 NOVEMBER 2026", font=fnt(FBB, 9), fill=CREAM)
    d.text((px(420), px(also_top + 2)), "30 more, each with a source. One line is one story.", font=fnt(FR, 8), fill=(220, 210, 180))

    also = [
        ("13", "West Bank: settlers wound 6, seize 3 homes near Ramallah.", "AA"),
        ("14", "Saudis intercept missiles; Houthis claim Riyadh airport and Jazan.", "Straits Times"),
        ("15", "Somali gunmen hijack Panama-flagged Marsa Virgo off Yemen.", "AFP"),
        ("16", "Yemen: government hits Houthis; UN says 1.8m face hunger.", "Al Jazeera"),
        ("17", "Tirana: protesters demand Rama quit; 30 hurt, 3 arrested.", "AFP"),
        ("18", "Bangladesh: Awami League clashes; petrol bomb; homes burned.", "Daily Star"),
        ("19", "Honduras: bus near Siguatepeque, 9 dead and 28 hurt.", "Reuters"),
        ("20", "Zelensky calls the Trump–Putin friendship “strange”.", "BBC"),
        ("21", "Paris march cites 149 femicides in France this year.", "France 24"),
        ("22", "Canada’s top court largely upholds Quebec’s Bill 21.", "DW"),
        ("23", "UK benefits department confirms a cyberattack.", "Guardian"),
        ("24", "Norse Atlantic files for bankruptcy over fuel costs.", "DW"),
        ("25", "Taiwan: a same-day vote to restore nuclear power passes.", "Focus Taiwan"),
        ("26", "Brent near $91 as Houthi attacks tighten supply.", "CNBC"),
        ("27", "OpenAI countersues Apple over trade secrets.", "BBC"),
        ("28", "Report: Iran used Starlink against the US.", "TechCrunch"),
        ("29", "Experts fear unconfirmed AI progress on encryption math.", "Guardian"),
        ("30", "Woman says a Sainsbury’s face scan banned her in error.", "Guardian"),
        ("31", "LVMH: talk of who succeeds Arnault, 77. None named.", "Guardian"),
        ("32", "Google told to halt a Belgian data centre, no permit.", "Guardian"),
        ("33", "EPA: no extra lead in Iowa water after a 25 Nov blast.", "Guardian"),
        ("34", "US holiday travelers wary after aviation problems.", "NYT"),
        ("35", "Halk TV owner says officials “destroyed” the channel.", "BBC"),
        ("36", "Southampton abuse inquiry: police cite 33 arrests.", "Guardian"),
        ("37", "El Niño: rivers overflow in Peru and Ecuador.", "Guardian"),
        ("38", "Trump crackdown hits climate-displaced Guatemalans.", "Guardian"),
        ("39", "Islamabad: Mecca alliance defense committee meets.", "AA"),
        ("40", "Russia extends its jet-fuel export ban to 31 Mar 2027.", "AA"),
        ("41", "Macy’s parade marches Saturday, first delay in 100 years.", "Guardian"),
        ("42", "UEFA opens cases after violence at two European matches.", "AA"),
    ]
    assert len(also) == 30
    col_w = (1024 - 24) / 3
    af = fnt(FR, 8)
    ab = fnt(FBB, 8)
    clipped = []
    for i, (num, text, source) in enumerate(also):
        col, row = i % 3, i // 3
        x = 12 + col * col_w
        y = also_top + 20 + row * 22
        d.rounded_rectangle((px(x), px(y), px(x + 16), px(y + 13)), radius=px(2), fill=NAVY)
        label = num
        lw = d.textlength(label, font=fnt(FBB, 7))
        d.text((px(x) + (px(16) - lw) / 2, px(y)), label, font=fnt(FBB, 7), fill=CREAM)
        line = f"{text}  {source}"
        shown = fit(d, line, af, px(col_w - 22))
        if shown != line:
            clipped.append(line)
        d.text((px(x + 18), px(y)), shown, font=af, fill=INK)
    if clipped:
        print("CLIPPED", len(clipped))
        for c in clipped:
            print(" -", c)

    # Date check
    dy = 904
    rr(d, (px(10), px(dy), px(1014), px(1014)), 4, (255, 248, 240), RED, 1)
    d.text((px(18), px(dy + 4)), "DATE CHECK", font=fnt(FBB, 10), fill=RED)
    check = (
        "Every story above happened on Saturday 28 November 2026, or was first reported that day. "
        "Left out on purpose, because they belong to other days: the United Fidelity Bank failure (Friday 27); "
        "Black Friday sales totals (Friday 27); Spain’s general election (Sunday 29); Sunday’s Crete update of about 1,700 people over 48 hours. "
        "No share-market closes are shown: cash equity markets were shut. "
        "The drone total of 1,246 is Moscow’s claim. The Gaza strike is disputed: MSF says staff, Israel says Hamas. "
        "Taiwan’s seat count is CNA’s tally, ahead of the Central Election Commission’s certificate. Times above are UTC."
    )
    draw_lines(d, wrap(d, check, fnt(FR, 8), px(980)), (px(18), px(dy + 20)), fnt(FR, 8), INK, px(11), 6)

    # legend
    lx = 18
    ly = 992
    lf = fnt(FBB, 7)
    for name in ("OFFICIAL", "CONFIRMED", "REPORTED", "CLAIM"):
        fg, bg = BADGE[name]
        lx += pill(d, (px(lx), px(ly)), name, lf, bg, fg) / S + 8
    d.text((px(lx), px(ly)), "an authority’s own word   ·   two outlets   ·   witnesses or one outlet   ·   one side, unverified     All scenes drawn for this page.", font=fnt(FR, 7), fill=MUTED)

    out = im.resize((L, L), Image.Resampling.LANCZOS)
    out.save("entry.png", "PNG", optimize=True)
    import os
    print("bytes", os.path.getsize("entry.png"), "size", out.size)


if __name__ == "__main__":
    main()
