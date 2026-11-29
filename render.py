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
            line = line.rstrip(".,;:") + "..."
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def fit(draw, text, font, width):
    if draw.textlength(text, font=font) <= width:
        return text
    ell = "..."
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


def scene_funeral(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(232, 224, 208))
    draw.rectangle((x0, y1 - px(16), x1, y1), fill=(86, 140, 72))
    draw.rectangle((x0 + px(28), y0 + px(22), x0 + px(92), y1 - px(16)), fill=(214, 206, 190))
    draw.polygon([(x0 + px(22), y0 + px(22)), (x0 + px(60), y0 + px(6)), (x0 + px(98), y0 + px(22))], fill=(48, 72, 64))
    draw.rectangle((x0 + px(8), y0 + px(10), x0 + px(22), y0 + px(24)), fill=(0, 122, 77))
    draw.rectangle((x0 + px(8), y0 + px(24), x0 + px(22), y0 + px(32)), fill=(222, 186, 46))
    draw.rectangle((x0 + px(8), y0 + px(10), x0 + px(12), y0 + px(32)), fill=(0, 20, 80))
    draw.line((x0 + px(15), y0 + px(32), x0 + px(15), y1 - px(16)), fill=(90, 70, 48), width=px(2))


def scene_station(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(16, 24, 48))
    draw.ellipse((x0 - px(20), y1 - px(28), x1 + px(20), y1 + px(40)), fill=(48, 92, 150))
    draw.rectangle((x0 + px(28), y0 + px(28), x0 + px(78), y0 + px(42)), fill=(210, 214, 220))
    draw.rectangle((x0 + px(46), y0 + px(16), x0 + px(60), y0 + px(28)), fill=(186, 190, 198))
    draw.rectangle((x0 + px(78), y0 + px(32), x0 + px(108), y0 + px(40)), fill=(160, 168, 176))
    draw.polygon([(x0 + px(22), y0 + px(30)), (x0 + px(28), y0 + px(24)), (x0 + px(28), y0 + px(46))], fill=(72, 120, 180))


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
    "funeral": scene_funeral,
    "station": scene_station,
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
        (2, 71.1, 34.9),
        (3, 31.5, 50.5),
        (4, 144.9, -37.8),
        (5, 24.9, 35.2),
        (6, 97.1, 19.8),
        (7, 35.2, 31.8),
        (8, -118.4, 33.9),
        (9, -74.0, 40.7),
        (10, -59.0, -51.7),
        (11, -56.2, -34.9),
        (12, 27.0, -32.8),
    ]
    nf = fnt(FBB, 7)
    for num, lon, lat in pins:
        x = x0 + (lon + 180) / 360 * w
        y = y0 + (90 - lat) / 180 * h
        r = px(7)
        draw.ellipse((x - r, y - r, x + r, y + r), fill=RED, outline=CREAM, width=px(1))
        label = str(num)
        tw = draw.textlength(label, font=nf)
        draw.text((x - tw / 2, y - px(5)), label, font=nf, fill=CREAM)


def num_badge(draw, x, y, num, size=16):
    draw.ellipse((px(x), px(y), px(x + size), px(y + size)), fill=RED)
    label = str(num)
    font = fnt(FBB, 8 if int(num) < 10 else 7)
    tw = draw.textlength(label, font=font)
    draw.text((px(x) + (px(size) - tw) / 2, px(y + 2)), label, font=font, fill=CREAM)


def seats(draw, x, y):
    colors = [BLUE] * 11 + [(108, 108, 116)] + [GREEN] * 10
    side = 13
    for i, col in enumerate(colors):
        sx = x + i * (side + 2)
        draw.rounded_rectangle((px(sx), px(y), px(sx + side), px(y + side)), radius=px(2), fill=col)
    lab = fnt(FBB, 8)
    draw.rectangle((px(x), px(y + 18), px(x + 10), px(y + 28)), fill=BLUE)
    draw.text((px(x + 14), px(y + 17)), "KMT 11", font=lab, fill=BLUE)
    draw.rectangle((px(x + 78), px(y + 18), px(x + 88), px(y + 28)), fill=(108, 108, 116))
    draw.text((px(x + 92), px(y + 17)), "Ind. 1", font=lab, fill=INK)
    draw.rectangle((px(x + 148), px(y + 18), px(x + 158), px(y + 28)), fill=GREEN)
    draw.text((px(x + 162), px(y + 17)), "DPP 10, up from 5", font=lab, fill=GREEN)


STATS = (
    ("53.7%", "Chiang, Taipei", "CNA tally"),
    ("10 dead", "Kunar students", "110 hurt"),
    ("1,246", "drones claimed", "Moscow"),
    ("12 yrs", "Labor ends", "Victoria"),
    ("18-3", "sea court", "Falklands"),
    ("M6.7", "Kamchatka", "13:15 UTC"),
)

# Readable names for Saturday facts that otherwise sit only in the small also-list.
LEAD = (
    ("HOLODOMOR", "Zelensky lays wheat in Kyiv"),
    ("29 SEATS", "Sarawak: GPS unopposed"),
    ("26-8", "All Blacks beat England"),
    ("POLE", "Russell, Qatar GP"),
)

DATE_CHECK = (
    "Every story happened on Saturday 28 November 2026, or was first reported that day. "
    "Left out as other days: United Fidelity Bank and Black Friday (Fri 27), the Pacific Archer strike (Thu 26, announced Fri 27), Spain's election (Sun 29), and Sunday's Crete figure of about 1,700 people over 48 hours. "
    "No share closes: cash equity markets were shut. The 1,246 drones are Moscow's claim. The Gaza strike is disputed. "
    "Taiwan's seats and the Chiang-Shen split are a CNA tally, not a CEC certificate. The nuclear vote passed; no percent is printed. "
    "Kamchatka is the USGS figure, about 191 km deep. The New Zealand quake is 17:10 UTC, which is Sunday morning there. Times are UTC. All scenes are drawn for this page."
)


def draw_stats(draw, y, h=44):
    n = len(STATS)
    gap = 6
    width = (1024 - 20 - gap * (n - 1)) / n
    for i, (big, mid, small) in enumerate(STATS):
        x = 10 + i * (width + gap)
        rr(draw, (px(x), px(y), px(x + width), px(y + h)), 3, CREAM, RULE, 1)
        draw.text((px(x + 6), px(y + 2)), big, font=fnt(FGB, 20), fill=RED)
        caption = f"{mid} · {small}"
        draw.text((px(x + 6), px(y + 26)), fit(draw, caption, fnt(FBB, 8), px(width - 12)), font=fnt(FBB, 8), fill=INK)


def draw_lead(draw, rows, y, h=26):
    n = len(rows)
    gap = 6
    width = (1024 - 20 - gap * (n - 1)) / n
    for i, (big, small) in enumerate(rows):
        x = 10 + i * (width + gap)
        rr(draw, (px(x), px(y), px(x + width), px(y + h)), 3, NAVY, None, 0)
        draw.text((px(x + 8), px(y + 1)), big, font=fnt(FGB, 12), fill=GOLD)
        draw.text((px(x + 8), px(y + 15)), fit(draw, small, fnt(FBB, 8), px(width - 16)), font=fnt(FBB, 8), fill=CREAM)


def vote_bar(draw, x, y, w=500, h=16):
    """Chiang 53.7% and Shen 45.7% from the CNA tally. The sliver is everyone else."""
    draw.rounded_rectangle((px(x), px(y), px(x + w), px(y + h)), radius=px(3), fill=(214, 208, 198))
    blue_w = w * 0.537
    green_w = w * 0.457
    draw.rectangle((px(x), px(y), px(x + blue_w), px(y + h)), fill=BLUE)
    draw.rectangle((px(x + blue_w), px(y), px(x + blue_w + green_w), px(y + h)), fill=GREEN)
    lab = fnt(FBB, 8)
    draw.text((px(x + 6), px(y + 3)), "Chiang 53.7%", font=lab, fill=CREAM)
    draw.text((px(x + blue_w + 6), px(y + 3)), "Shen 45.7%", font=lab, fill=CREAM)


def main():
    im = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(im)
    clipped = []
    # Mast
    d.rectangle((0, 0, W, px(26)), fill=NAVY)
    d.text((px(12), px(5)), "THE WORLD IN ONE DAY", font=fnt(FBB, 12), fill=CREAM)
    right = "40 DATED STORIES   ·   14 REGIONS   ·   13 DRAWN SCENES"
    rf = fnt(FBB, 9)
    d.text((W - px(12) - d.textlength(right, font=rf), px(7)), right, font=rf, fill=(232, 214, 160))
    d.rectangle((0, px(26), W, px(30)), fill=GOLD)

    d.text((px(12), px(32)), "Saturday 28 November 2026", font=fnt(FGB, 26), fill=INK)
    draw_stats(d, 60, 44)
    draw_lead(d, LEAD, 106, 24)

    d.rectangle((px(10), px(134), W - px(10), px(150)), fill=NAVY)
    tf = fnt(FBB, 9)
    d.text((px(16), px(137)), "SATURDAY IN UTC", font=tf, fill=GOLD)
    times = "05:00 Kunar blast    08:00 Taiwan polls shut    morning Victoria concedes    13:15 Kamchatka M6.7    17:30 LA M5.0    evening Libertadores    night Macy's parade, two days late"
    d.text((px(148), px(137)), fit(d, times, tf, W - px(166)), font=tf, fill=CREAM)

    # Lead: Taiwan seat chart, plus the map of pictures 1-12.
    hy, hh = 154, 148
    rr(d, (px(10), px(hy), px(708), px(hy + hh)), 5, CARD, RULE, 1)
    blit_scene(im, "taipei", (px(16), px(hy + 28), px(168), px(hy + hh - 8)))
    num_badge(d, 20, hy + 32, 1)
    d.text((px(176), px(hy + 6)), "EAST ASIA  ·  LOCAL ELECTIONS", font=fnt(FBB, 8), fill=MUTED)
    pill(d, (px(560), px(hy + 4)), "OFFICIAL", fnt(FBB, 8), CREAM, NAVY)
    title = "KMT keeps Taipei. The DPP takes 10 of 22."
    ty = draw_lines(d, wrap(d, title, fnt(FGB, 14), px(510)), (px(176), px(hy + 20)), fnt(FGB, 14), INK, px(16), 2)
    seats(d, 176, hy + 50)
    vote_bar(d, 176, hy + 84, 500, 16)
    body = "99.5% of precincts in. The DPP flipped Taichung. Kao Hung-an held Hsinchu. The nuclear vote passed. No uncertified percent."
    ty = draw_lines(d, wrap(d, body, fnt(FR, 8), px(510)), (px(176), px(hy + 104)), fnt(FR, 8), INK, px(11), 2)
    d.text((px(176), px(hy + hh - 14)), "CNA tally, not yet the CEC certificate. Guardian, BBC, Focus Taiwan.", font=fnt(FI, 8), fill=MUTED)

    rr(d, (px(716), px(hy), px(1014), px(hy + hh)), 5, CARD, RULE, 1)
    d.text((px(724), px(hy + 6)), "WHERE IT HAPPENED", font=fnt(FBB, 8), fill=NAVY)
    d.text((px(870), px(hy + 6)), "pin = picture", font=fnt(FR, 8), fill=MUTED)
    world_map(d, (px(724), px(hy + 22), px(1006), px(hy + 118)))
    legend = "1 Taipei  2 Kunar  3 Ukraine  4 Melbourne  5 Crete  6 Moe Bye  7 Jerusalem  8 Los Angeles  9 New York  10 Falklands  11 Montevideo  12 Eastern Cape. Picture 13 is in orbit."
    draw_lines(d, wrap(d, legend, fnt(FR, 7), px(280)), (px(724), px(hy + 122)), fnt(FR, 7), MUTED, px(10), 3)

    cards = [
        ("2", "SOUTH ASIA", "SCHOOL BLAST", "CONFIRMED", "school",
         "Blast beside an Afghan school kills 10",
         "Ten students died and 110 were wounded in Asadabad. Officials blamed a mining firm's depot.",
         "AP, BBC, Guardian"),
        ("3", "UKRAINE", "DRONE CLAIM", "CLAIM", "drones",
         "Russia claims 1,246 drones downed",
         "At least nine people died, seven in Nizhyn. The 1,246 figure is Moscow's claim.",
         "CBS, SCMP, The Hindu"),
        ("4", "OCEANIA", "ELECTION", "CONFIRMED", "parliament",
         "Victoria ends 12 years of Labor",
         "Jess Wilson is set to be premier. Ben Carroll conceded and lost his seat.",
         "ABC, Guardian"),
        ("5", "EUROPE", "SEA RESCUE", "CONFIRMED", "boats",
         "About 1,000 people reach Crete",
         "Two bodies and 41 people rescued off Gavdos. About 1,000 ashore, not Sunday's total.",
         "Reuters"),
        ("6", "SE ASIA", "AIR STRIKE", "REPORTED", "strike",
         "Myanmar: wedding strike kills about 21",
         "A rescue group counted 21 dead at Moe Bye, five of them children.",
         "AFP, Guardian"),
        ("7", "MIDDLE EAST", "UNITY OFFER", "REPORTED", "talks",
         "Netanyahu offers Eisenkot the first turn",
         "A rotating premiership if they form a unity government. They meet Sunday.",
         "Guardian, NYT"),
        ("8", "NORTH AMERICA", "QUAKE", "OFFICIAL", "quake",
         "M5.0 quake off Los Angeles",
         "Saturday morning there, a few miles west of Manhattan Beach. Widely felt.",
         "USGS, CBS"),
        ("9", "NORTH AMERICA", "PARADE", "CONFIRMED", "balloons",
         "Macy's parade, two days late",
         "It stepped off Saturday in New York. First weather postponement in 100 years.",
         "Guardian"),
        ("10", "SOUTH ATLANTIC", "SEA COURT", "OFFICIAL", "court",
         "Sea court rejects Argentina, 18-3",
         "ITLOS will not halt the UK-Israeli Sea Lion project. No ruling on the islands.",
         "AFP, BBC"),
        ("11", "LATIN AMERICA", "FINAL", "OFFICIAL", "pitch",
         "Palmeiras win a fourth Libertadores",
         "1-0 against Estudiantes in Montevideo. Level with Flamengo.",
         "FIFA"),
        ("12", "AFRICA", "STATE FUNERAL", "OFFICIAL", "funeral",
         "South Africa buries Mlambo-Ngcuka",
         "At eXesi in the Eastern Cape. She was 71, the first woman deputy president.",
         "SAnews, SA government"),
        ("13", "ORBIT", "HANDOVER", "OFFICIAL", "station",
         "Tiangong crews hand over the station",
         "Shenzhou-23 and 24 met Saturday. Zeeshan Ali returns with Zhang Zhiyuan.",
         "CMSA, Xinhua"),
    ]

    cw = (1024 - 20 - 18) / 4
    ch = 108
    top = 306
    for i, (num, region, field, badge, scene, title, body, source) in enumerate(cards):
        col, row = i % 4, i // 4
        x = 10 + col * (cw + 6)
        y = top + row * (ch + 5)
        rr(d, (px(x), px(y), px(x + cw), px(y + ch)), 4, CARD, RULE, 1)
        blit_scene(im, scene, (px(x + 3), px(y + 3), px(x + cw - 3), px(y + 32)))
        num_badge(d, x + 5, y + 5, num, 13)
        fg, bg = BADGE[badge]
        pill(d, (px(x + cw - 68), px(y + 4)), badge, fnt(FBB, 7), bg, fg)
        d.text((px(x + 5), px(y + 34)), f"{region}  ·  {field}", font=fnt(FBB, 7), fill=MUTED)
        shown_title = wrap(d, title, fnt(FBB, 10), px(cw - 10))
        if len(shown_title) > 2:
            clipped.append(title)
        ty = draw_lines(d, shown_title, (px(x + 5), px(y + 44)), fnt(FBB, 10), INK, px(12), 2)
        shown_body = wrap(d, body, fnt(FR, 8), px(cw - 10))
        if len(shown_body) > 2:
            clipped.append(body)
        draw_lines(d, shown_body, (px(x + 5), ty), fnt(FR, 8), INK, px(10), 2)
        d.text((px(x + 5), px(y + ch - 12)), fit(d, source, fnt(FI, 7), px(cw - 10)), font=fnt(FI, 7), fill=MUTED)

    also_top = 644
    d.rectangle((px(10), px(also_top), W - px(10), px(also_top + 16)), fill=NAVY)
    d.text((px(16), px(also_top + 2)), "ALSO ON SATURDAY 28 NOVEMBER 2026", font=fnt(FBB, 9), fill=CREAM)
    d.text((px(360), px(also_top + 2)), "27 more. One line is one story, each with its source.", font=fnt(FR, 8), fill=(220, 210, 180))

    also = [
        ("14", "Kamchatka: USGS M6.7 at 13:15 UTC, 62 km NNW of Yelizovo, about 191 km deep.", "USGS"),
        ("15", "Gaza: a strike killed two MSF guards; Israel and MSF disagree who they were.", "Guardian"),
        ("16", "West Bank: settlers wound 6 and seize 3 homes near Ramallah.", "AA"),
        ("17", "Saudis intercept missiles; Houthis claim Riyadh airport and Jazan.", "Straits Times"),
        ("18", "Sarawak: 168 candidates nominated. GPS takes 29 of 82 seats unopposed.", "Bernama"),
        ("19", "Somali gunmen hijack the Panama-flagged Marsa Virgo off Yemen.", "AFP"),
        ("20", "Yemen: the government hits Houthis; the UN says 1.8m face hunger.", "Al Jazeera"),
        ("21", "Tirana: protesters demand Rama quit; at least 30 hurt, 3 arrested.", "AFP"),
        ("22", "Bangladesh: Awami League clashes, a petrol bomb, and homes burned.", "Daily Star"),
        ("23", "Honduras: a bus near Siguatepeque leaves 9 dead and 28 hurt.", "Reuters"),
        ("24", "Zelensky calls the Trump-Putin friendship \"strange\".", "BBC"),
        ("25", "A Paris march cites 149 femicides in France this year.", "France 24"),
        ("26", "Canada's top court largely upholds Quebec's Bill 21.", "DW"),
        ("27", "Britain's benefits department confirms a cyberattack.", "Guardian"),
        ("28", "London: the All Blacks beat England 26-8.", "BBC"),
        ("29", "Taiwan: a same-day vote to restore nuclear power passes.", "Focus Taiwan"),
        ("30", "Tokyo: Ilia Malinin wins the NHK Trophy with 305.31.", "Reuters"),
        ("31", "OpenAI countersues Apple over trade secrets.", "BBC"),
        ("32", "Russia extends its jet-fuel export ban to 31 March 2027.", "AA"),
        ("33", "Islamabad: the Mecca alliance's defense committee meets.", "AA"),
        ("34", "El Nino: rivers overflow in Peru and Ecuador.", "Guardian"),
        ("35", "EPA: no extra lead in Iowa water after a 25 Nov blast.", "Guardian"),
        ("36", "UEFA opens cases after violence at two European matches.", "AA"),
        ("37", "Kyiv marks Holodomor Remembrance Day. Zelensky lays wheat at the museum.", "Ukrinform"),
        ("38", "Algeria elects local councils. About 24.2 million can vote. No turnout percent here.", "APS"),
        ("39", "USGS: M5.5 at 17:10 UTC, 189 km north of Hicks Bay, New Zealand.", "USGS"),
        ("40", "Qatar GP: George Russell takes pole. Mercedes locks the front row.", "Reuters"),
    ]
    assert len(also) == 27
    col_w = (1024 - 28) / 2
    af = fnt(FR, 9)
    for i, (num, text, source) in enumerate(also):
        col, row = i % 2, i // 2
        x = 12 + col * (col_w + 8)
        y = also_top + 18 + row * 14
        d.rounded_rectangle((px(x), px(y), px(x + 18), px(y + 13)), radius=px(2), fill=NAVY)
        label = num
        lw = d.textlength(label, font=fnt(FBB, 7))
        d.text((px(x) + (px(18) - lw) / 2, px(y)), label, font=fnt(FBB, 7), fill=CREAM)
        line = f"{text}  {source}"
        shown = fit(d, line, af, px(col_w - 24))
        if shown != line:
            clipped.append(line)
        d.text((px(x + 22), px(y - 1)), shown, font=af, fill=INK)

    dy = 862
    rr(d, (px(10), px(dy), px(1014), px(972)), 4, (255, 248, 240), RED, 1)
    d.text((px(18), px(dy + 3)), "DATE CHECK", font=fnt(FBB, 10), fill=RED)
    check = DATE_CHECK
    shown_check = wrap(d, check, fnt(FR, 8), px(980))
    if len(shown_check) > 6:
        clipped.append(check)
    draw_lines(d, shown_check, (px(18), px(dy + 16)), fnt(FR, 8), INK, px(11), 6)

    lx = 12
    ly = 978
    lf = fnt(FBB, 8)
    for name, note in (
        ("OFFICIAL", "authority"),
        ("CONFIRMED", "two outlets"),
        ("REPORTED", "witnesses or one outlet"),
        ("CLAIM", "one side, unverified"),
    ):
        fg, bg = BADGE[name]
        lx += pill(d, (px(lx), px(ly)), name, lf, bg, fg) / S + 4
        d.text((px(lx), px(ly + 1)), note, font=fnt(FR, 8), fill=MUTED)
        lx += d.textlength(note, font=fnt(FR, 8)) / S + 10

    if clipped:
        print("CLIPPED", len(clipped))
        for c in clipped:
            print(" -", c)

    print("FACTS")
    for big, mid, small in STATS:
        print("STAT", big, mid, small)
    for big, small in LEAD:
        print("LEAD", big, small)
    print("VOTE", "Chiang 53.7%", "Shen 45.7%")
    for num, _region, _field, _badge, _scene, title, body, source in cards:
        print("CARD", num, title, body, source)
    for num, text, source in also:
        print("ALSO", num, text, source)
    print("CHECK", check)

    out = im.resize((L, L), Image.Resampling.LANCZOS)
    out.save("entry.png", "PNG", optimize=True)
    import os
    print("bytes", os.path.getsize("entry.png"), "size", out.size)


if __name__ == "__main__":
    main()
