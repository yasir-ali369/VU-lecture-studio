"""Slide drawing for VU lecture videos (1920x1080).

Every function returns a PIL Image. On-screen text is English (VU material is English);
the Urdu explanation is in the voice. Keep slides clean: few words, big text.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
W, H = 1920, 1080

# ---- themes (one per subject, owner rule: every subject looks different) ----
THEMES = {
    "midnight": dict(bg_top=(14, 21, 38), bg_bottom=(8, 12, 24), card=(24, 33, 56), card2=(31, 43, 72),
                     line=(52, 66, 99), text=(241, 245, 249), muted=(148, 163, 184), dim=(100, 116, 139),
                     accent=(251, 191, 36), accent2=(45, 212, 191), glow1=(45, 212, 191), glow2=(251, 191, 36),
                     motif="blobs", transition="fade", bullet="circle"),
    "ocean": dict(bg_top=(6, 30, 52), bg_bottom=(3, 16, 32), card=(12, 47, 77), card2=(18, 62, 99),
                  line=(40, 95, 140), text=(240, 249, 255), muted=(147, 197, 228), dim=(90, 135, 170),
                  accent=(56, 189, 248), accent2=(163, 230, 53), glow1=(56, 189, 248), glow2=(163, 230, 53),
                  motif="grid", transition="slide", bullet="square"),
    "forest": dict(bg_top=(10, 34, 26), bg_bottom=(5, 20, 15), card=(18, 52, 40), card2=(24, 68, 52),
                   line=(45, 100, 78), text=(240, 253, 244), muted=(160, 210, 185), dim=(100, 150, 125),
                   accent=(250, 204, 21), accent2=(52, 211, 153), glow1=(52, 211, 153), glow2=(250, 204, 21),
                   motif="dots", transition="zoom", bullet="diamond"),
    "plum": dict(bg_top=(38, 16, 48), bg_bottom=(20, 8, 28), card=(56, 28, 70), card2=(72, 38, 90),
                 line=(110, 70, 135), text=(253, 244, 255), muted=(216, 180, 226), dim=(160, 120, 175),
                 accent=(251, 146, 60), accent2=(244, 114, 182), glow1=(244, 114, 182), glow2=(251, 146, 60),
                 motif="diagonal", transition="up", bullet="circle"),
    "graphite": dict(bg_top=(28, 30, 34), bg_bottom=(14, 15, 18), card=(42, 45, 51), card2=(54, 58, 66),
                     line=(80, 85, 96), text=(245, 245, 245), muted=(170, 175, 185), dim=(115, 120, 130),
                     accent=(239, 68, 68), accent2=(96, 165, 250), glow1=(96, 165, 250), glow2=(239, 68, 68),
                     motif="blueprint", transition="wipe", bullet="square"),
    "sunrise": dict(bg_top=(255, 247, 237), bg_bottom=(254, 236, 214), card=(255, 255, 255), card2=(255, 237, 213),
                    line=(240, 200, 160), text=(30, 27, 46), muted=(87, 83, 110), dim=(150, 140, 160),
                    accent=(234, 88, 12), accent2=(37, 99, 235), glow1=(251, 146, 60), glow2=(96, 165, 250),
                    motif="circles", transition="fade", bullet="diamond"),
    "teal": dict(bg_top=(4, 47, 46), bg_bottom=(2, 26, 26), card=(10, 66, 64), card2=(15, 84, 81),
                 line=(40, 120, 115), text=(240, 253, 250), muted=(153, 220, 210), dim=(95, 160, 150),
                 accent=(251, 113, 133), accent2=(253, 224, 71), glow1=(45, 212, 191), glow2=(251, 113, 133),
                 motif="waves", transition="slide", bullet="circle"),
    "royal": dict(bg_top=(23, 25, 72), bg_bottom=(12, 13, 40), card=(36, 39, 100), card2=(48, 52, 124),
                  line=(80, 86, 170), text=(245, 246, 255), muted=(180, 186, 240), dim=(120, 126, 190),
                  accent=(250, 204, 21), accent2=(129, 140, 248), glow1=(129, 140, 248), glow2=(250, 204, 21),
                  motif="hex", transition="zoom", bullet="diamond"),
    "crimson": dict(bg_top=(62, 12, 24), bg_bottom=(34, 6, 14), card=(84, 22, 38), card2=(104, 30, 50),
                    line=(150, 60, 82), text=(255, 245, 247), muted=(240, 190, 200), dim=(185, 125, 140),
                    accent=(252, 211, 77), accent2=(34, 211, 238), glow1=(34, 211, 238), glow2=(252, 211, 77),
                    motif="dots", transition="wipe", bullet="square"),
    "aurora": dict(bg_top=(16, 18, 40), bg_bottom=(6, 8, 22), card=(28, 32, 62), card2=(38, 44, 80),
                   line=(70, 80, 130), text=(240, 253, 250), muted=(175, 200, 215), dim=(115, 130, 160),
                   accent=(52, 211, 153), accent2=(232, 121, 249), glow1=(232, 121, 249), glow2=(52, 211, 153),
                   motif="waves", transition="up", bullet="diamond"),
    "mint": dict(bg_top=(236, 253, 245), bg_bottom=(209, 250, 229), card=(255, 255, 255), card2=(220, 252, 231),
                 line=(150, 215, 185), text=(17, 24, 39), muted=(55, 80, 75), dim=(120, 150, 140),
                 accent=(16, 185, 129), accent2=(139, 92, 246), glow1=(52, 211, 153), glow2=(167, 139, 250),
                 motif="hex", transition="wipe", bullet="square"),
    "lavender": dict(bg_top=(245, 243, 255), bg_bottom=(233, 228, 252), card=(255, 255, 255), card2=(238, 233, 255),
                     line=(196, 181, 253), text=(30, 27, 50), muted=(80, 72, 110), dim=(140, 130, 170),
                     accent=(219, 39, 119), accent2=(14, 165, 233), glow1=(244, 114, 182), glow2=(125, 211, 252),
                     motif="circles", transition="up", bullet="diamond"),
    "sky": dict(bg_top=(240, 249, 255), bg_bottom=(219, 234, 254), card=(255, 255, 255), card2=(224, 242, 254),
                line=(147, 197, 253), text=(15, 23, 42), muted=(51, 65, 85), dim=(120, 140, 165),
                accent=(13, 148, 136), accent2=(225, 29, 72), glow1=(45, 212, 191), glow2=(251, 113, 133),
                motif="diagonal", transition="wipe", bullet="square"),
    "ember": dict(bg_top=(38, 24, 18), bg_bottom=(20, 12, 9), card=(58, 38, 28), card2=(74, 50, 37),
                  line=(120, 82, 60), text=(255, 247, 240), muted=(230, 200, 180), dim=(170, 135, 115),
                  accent=(251, 146, 60), accent2=(34, 211, 238), glow1=(251, 146, 60), glow2=(34, 211, 238),
                  motif="blueprint", transition="slide", bullet="circle"),
    "coral": dict(bg_top=(26, 30, 46), bg_bottom=(14, 16, 28), card=(40, 46, 68), card2=(52, 60, 86),
                  line=(92, 104, 140), text=(250, 250, 255), muted=(205, 212, 232), dim=(140, 150, 180),
                  accent=(251, 113, 133), accent2=(250, 204, 21), glow1=(251, 113, 133), glow2=(250, 204, 21),
                  motif="dots", transition="fade", bullet="square"),
    "olive": dict(bg_top=(30, 34, 20), bg_bottom=(16, 19, 10), card=(48, 54, 32), card2=(62, 70, 42),
                  line=(108, 118, 76), text=(252, 252, 240), muted=(220, 225, 195), dim=(160, 168, 130),
                  accent=(234, 179, 8), accent2=(125, 211, 252), glow1=(234, 179, 8), glow2=(125, 211, 252),
                  motif="circles", transition="zoom", bullet="circle"),
    "lemon": dict(bg_top=(254, 252, 232), bg_bottom=(254, 243, 199), card=(255, 255, 255), card2=(254, 249, 195),
                  line=(250, 204, 21), text=(28, 25, 23), muted=(87, 83, 78), dim=(150, 140, 120),
                  accent=(37, 99, 235), accent2=(219, 39, 119), glow1=(96, 165, 250), glow2=(244, 114, 182),
                  motif="dots", transition="up", bullet="circle"),
    "stone": dict(bg_top=(245, 245, 244), bg_bottom=(231, 229, 228), card=(255, 255, 255), card2=(241, 245, 249),
                  line=(168, 162, 158), text=(28, 25, 23), muted=(68, 64, 60), dim=(140, 134, 130),
                  accent=(79, 70, 229), accent2=(234, 88, 12), glow1=(129, 140, 248), glow2=(251, 146, 60),
                  motif="diagonal", transition="wipe", bullet="diamond"),
    "rose": dict(bg_top=(255, 241, 242), bg_bottom=(254, 226, 226), card=(255, 255, 255), card2=(255, 228, 230),
                 line=(251, 113, 133), text=(28, 25, 23), muted=(87, 83, 78), dim=(160, 130, 135),
                 accent=(13, 148, 136), accent2=(124, 58, 237), glow1=(45, 212, 191), glow2=(167, 139, 250),
                 motif="blobs", transition="zoom", bullet="square"),
    # CS402 (2026-12-15): deep indigo + cyan/lime — automata diagrams read well on it
    "indigo": dict(bg_top=(24, 22, 56), bg_bottom=(12, 11, 32), card=(38, 36, 84), card2=(50, 48, 104),
                   line=(96, 92, 168), text=(248, 248, 255), muted=(206, 204, 240), dim=(140, 136, 196),
                   accent=(34, 211, 238), accent2=(163, 230, 53), glow1=(34, 211, 238), glow2=(163, 230, 53),
                   motif="grid", transition="slide", bullet="diamond"),
    # MGT610 (2026-12-15): warm copper/brown + cream and teal — calm, "ethics/trust" feel
    "copper": dict(bg_top=(46, 30, 22), bg_bottom=(26, 16, 12), card=(70, 46, 34), card2=(88, 60, 44),
                   line=(150, 108, 80), text=(255, 248, 240), muted=(236, 214, 196), dim=(184, 150, 126),
                   accent=(240, 150, 80), accent2=(94, 214, 196), glow1=(240, 150, 80), glow2=(94, 214, 196),
                   motif="waves", transition="fade", bullet="circle"),
    # CS502 (2026-12-15): deep navy + electric magenta/amber — algorithms, crisp code look
    "neon": dict(bg_top=(16, 18, 34), bg_bottom=(8, 9, 20), card=(30, 32, 58), card2=(42, 44, 76),
                 line=(92, 96, 150), text=(250, 250, 255), muted=(210, 212, 240), dim=(140, 144, 196),
                 accent=(236, 72, 153), accent2=(251, 191, 36), glow1=(236, 72, 153), glow2=(251, 191, 36),
                 motif="hex", transition="up", bullet="square"),
    # CS401 (2026-12-15): dark green-black "terminal" + green/cyan — assembly language feel
    "terminal": dict(bg_top=(12, 26, 20), bg_bottom=(6, 14, 10), card=(22, 44, 34), card2=(30, 58, 44),
                     line=(70, 124, 98), text=(236, 255, 244), muted=(196, 232, 214), dim=(126, 176, 150),
                     accent=(74, 222, 128), accent2=(56, 189, 248), glow1=(74, 222, 128), glow2=(56, 189, 248),
                     motif="blueprint", transition="wipe", bullet="square"),
    # STA301 (2026-12-16): deep purple + gold/sky (own name; "plum" belongs to MGT502)
    "orchid": dict(bg_top=(40, 20, 44), bg_bottom=(22, 10, 26), card=(62, 34, 68), card2=(80, 46, 88),
                 line=(140, 98, 150), text=(255, 248, 255), muted=(232, 210, 236), dim=(176, 140, 184),
                 accent=(250, 204, 21), accent2=(125, 211, 252), glow1=(250, 204, 21), glow2=(125, 211, 252),
                 motif="dots", transition="zoom", bullet="circle"),
}
THEME_ORDER = list(THEMES)      # only lecture themes are auto-picked for new subjects

# FINAL TERM themes (owner rule 2026-12-22, PERMANENT): every FINAL video gets its OWN new theme — colours,
# background motif, transition and bullets never used by any subject or any other final. Name: f_<code>.
# tools/preqa.py refuses a FINAL whose theme is shared or too close to another theme.
FINAL_THEMES = {
    # CS501 final: red-orange + lilac on deep space-blue, circuit traces, iris transition, chevron bullets
    "f_cs501": dict(bg_top=(12, 14, 36), bg_bottom=(4, 5, 16), card=(26, 29, 64), card2=(36, 40, 84),
                    line=(78, 84, 140), text=(246, 246, 255), muted=(200, 202, 236), dim=(132, 136, 184),
                    accent=(255, 99, 64), accent2=(196, 181, 253), glow1=(255, 99, 64), glow2=(196, 181, 253),
                    motif="circuit", transition="iris", bullet="chevron"),
}
THEMES.update(FINAL_THEMES)
GOOD = (74, 222, 128)
BAD = (248, 113, 113)
RED = (229, 57, 53)
CODE_BG = (10, 14, 26)
HILITE = (56, 72, 40)
T = {}
BG_TOP = BG_BOTTOM = CARD = CARD_2 = LINE = TEXT = MUTED = DIM = ACCENT = ACCENT_2 = None


def set_theme(name):
    """Switch every colour/style for one subject's videos."""
    global BG_TOP, BG_BOTTOM, CARD, CARD_2, LINE, TEXT, MUTED, DIM, ACCENT, ACCENT_2, _bg
    T.clear()
    T.update(THEMES.get(name, THEMES["midnight"]), name=name)
    BG_TOP, BG_BOTTOM, CARD, CARD_2 = T["bg_top"], T["bg_bottom"], T["card"], T["card2"]
    LINE, TEXT, MUTED, DIM, ACCENT, ACCENT_2 = T["line"], T["text"], T["muted"], T["dim"], T["accent"], T["accent2"]
    _bg = None


def light():
    return sum(T["bg_top"]) > 600


def on_accent():
    """Text colour on top of the accent colour."""
    return (15, 20, 30)


_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _cache:
        files = {
            "display": "InterDisplay-ExtraBold.otf",
            "bold": "InterDisplay-Bold.otf",
            "semibold": "Inter-SemiBold.otf",
            "medium": "Inter-Medium.otf",
            "regular": "Inter-Regular.otf",
            "mono": "DejaVuSansMono.ttf",
            "monob": "DejaVuSansMono-Bold.ttf",
        }
        _cache[key] = ImageFont.truetype(str(FONTS / files[name]), size)
    return _cache[key]


def wrap(text, fnt, max_w):
    """Word-wrap text to a list of lines that fit max_w pixels."""
    lines = []
    for para in str(text).split("\n"):
        words, cur = para.split(" "), ""
        for w in words:
            test = (cur + " " + w).strip()
            if fnt.getlength(test) <= max_w or not cur:
                cur = test
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def text_block(d, xy, text, fnt, fill, max_w, gap=10):
    x, y = xy
    asc, desc = fnt.getmetrics()
    lh = asc + desc + gap
    for ln in wrap(text, fnt, max_w):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def block_height(text, fnt, max_w, gap=10):
    asc, desc = fnt.getmetrics()
    return len(wrap(text, fnt, max_w)) * (asc + desc + gap)


def fit_font(text, name, start, min_size, max_w, max_lines):
    size = start
    while size > min_size:
        if len(wrap(text, font(name, size), max_w)) <= max_lines:
            break
        size -= 2
    return font(name, size)


def unit_word(meta):
    return "Week" if meta.get("unit") == "week" else "Lecture"


def lecture_label(meta):
    n = meta["lecture"]
    if isinstance(n, int) or str(n).isdigit():
        return f"{unit_word(meta)} {int(n)}"
    return {"MID": "Midterm Prep", "FINAL": "Final Term Prep"}.get(str(n).upper(), str(n))


# ---- base canvas ----
_bg = None


def _motif(img):
    m = T.get("motif", "blobs")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(lay)
    c1, c2 = T["glow1"], T["glow2"]
    a = 26 if light() else 18
    if m == "grid":
        for x in range(0, W, 80):
            g.line([(x, 0), (x, H)], fill=c1 + (a,), width=1)
        for y in range(0, H, 80):
            g.line([(0, y), (W, y)], fill=c1 + (a,), width=1)
    elif m == "blueprint":
        for x in range(0, W, 40):
            g.line([(x, 0), (x, H)], fill=c1 + (a // 2 if x % 200 else a,), width=1 if x % 200 else 2)
        for y in range(0, H, 40):
            g.line([(0, y), (W, y)], fill=c1 + (a // 2 if y % 200 else a,), width=1 if y % 200 else 2)
    elif m == "dots":
        for y in range(30, H, 56):
            for x in range(30 + (28 if (y // 56) % 2 else 0), W, 56):
                g.ellipse((x - 3, y - 3, x + 3, y + 3), fill=c1 + (a + 14,))
    elif m == "diagonal":
        for x in range(-H, W, 70):
            g.line([(x, H), (x + H, 0)], fill=c1 + (a,), width=14)
    elif m == "circles":
        for i, r in enumerate(range(160, 1400, 120)):
            g.ellipse((W - 200 - r, -200 - r, W - 200 + r, -200 + r), outline=c1 + (a + 10,), width=3)
    elif m == "waves":
        import math
        for k in range(9):
            pts = [(x, H - 120 - k * 70 + 26 * math.sin(x / 140 + k)) for x in range(0, W + 20, 20)]
            g.line(pts, fill=c1 + (a + 6,), width=3)
    elif m == "hex":
        import math
        r = 60
        for row in range(0, 14):
            for col in range(0, 22):
                cx = col * r * 1.75 + (r * 0.87 if row % 2 else 0)
                cy = row * r * 1.5
                pts = [(cx + r * math.cos(math.radians(60 * i + 30)), cy + r * math.sin(math.radians(60 * i + 30)))
                       for i in range(6)]
                g.polygon(pts, outline=c1 + (a,))
    elif m == "circuit":
        import random
        rnd = random.Random(501)
        for _ in range(34):
            x, y = rnd.randrange(0, W, 40), rnd.randrange(0, H, 40)
            pts = [(x, y)]
            for _k in range(rnd.randint(2, 4)):
                L = rnd.randrange(80, 320, 40)
                x, y = (x + rnd.choice((-1, 1)) * L, y) if len(pts) % 2 else (x, y + rnd.choice((-1, 1)) * L)
                pts.append((x, y))
            g.line(pts, fill=c1 + (a + 4,), width=3)
            for px, py in (pts[0], pts[-1]):
                g.ellipse((px - 7, py - 7, px + 7, py + 7), outline=c1 + (a + 16,), width=3)
    img.paste(lay, (0, 0), lay)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gg = ImageDraw.Draw(glow)
    ga = 50 if light() else 38
    gg.ellipse((1350, -300, 2300, 550), fill=c1 + (ga,))
    gg.ellipse((-400, 700, 500, 1500), fill=c2 + (ga - 12,))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img.paste(glow, (0, 0), glow)


def background():
    global _bg
    if not T:
        set_theme("midnight")
    if _bg is None:
        img = Image.new("RGB", (W, H), BG_TOP)
        d = ImageDraw.Draw(img)
        for y in range(H):
            t = y / H
            c = tuple(int(BG_TOP[i] * (1 - t) + BG_BOTTOM[i] * t) for i in range(3))
            d.line([(0, y), (W, y)], fill=c)
        _motif(img)
        _bg = img
    return _bg.copy()


def bullet(d, x, y, size, fill):
    b = T.get("bullet", "circle")
    if b == "square":
        d.rounded_rectangle((x, y, x + size, y + size), max(2, size // 5), fill=fill)
    elif b == "diamond":
        h = size / 2
        d.polygon([(x + h, y), (x + size, y + h), (x + h, y + size), (x, y + h)], fill=fill)
    elif b == "chevron":
        w = max(3, size // 4)
        d.line([(x, y), (x + size * 0.7, y + size / 2), (x, y + size)], fill=fill, width=w, joint="curve")
    else:
        d.ellipse((x, y, x + size, y + size), fill=fill)


def chrome(img, meta, progress):
    """Top bar (subject + lecture), channel name, progress bar, subscribe pill."""
    d = ImageDraw.Draw(img)
    tag = f"{meta['subject']}  •  {lecture_label(meta)}"
    f = font("semibold", 30)
    tw = f.getlength(tag)
    d.rounded_rectangle((60, 40, 60 + tw + 48, 96), 28, fill=CARD_2)
    d.ellipse((80, 60, 96, 76), fill=ACCENT)
    d.text((106, 49), tag, font=f, fill=TEXT)
    if meta.get("handout"):            # owner: students should always know which handout topic this is
        hx = 60 + tw + 48 + 16
        hf = font("semibold", 26)
        ht = "HANDOUT"
        tt = meta["handout"]
        while hf.getlength(tt) > 900 and len(tt) > 8:
            tt = tt[:-2]
        if tt != meta["handout"]:
            tt = tt.rstrip() + "…"
        w1 = hf.getlength(ht) + 28
        w2 = hf.getlength(tt) + 32
        d.rounded_rectangle((hx, 44, hx + w1 + w2, 92), 24, fill=CARD)
        d.rounded_rectangle((hx, 44, hx + w1, 92), 24, fill=ACCENT_2)
        d.text((hx + 14, 53), ht, font=hf, fill=on_accent())
        d.text((hx + w1 + 14, 53), tt, font=hf, fill=TEXT)
    ch = meta.get("channel", "")
    if ch:
        f2 = font("medium", 28)
        d.text((W - 60 - f2.getlength(ch), 54), ch, font=f2, fill=MUTED)
    # progress
    d.rectangle((0, H - 10, W, H), fill=CARD)
    d.rectangle((0, H - 10, int(W * max(0.0, min(1.0, progress))), H), fill=ACCENT)
    # subscribe pill
    sf = font("bold", 24)
    s = "SUBSCRIBE"
    sw = sf.getlength(s)
    x1 = W - 60 - sw - 70
    d.rounded_rectangle((x1, H - 82, W - 60, H - 36), 23, fill=RED)
    # small bell
    bx, by = x1 + 22, H - 68
    d.pieslice((bx, by, bx + 22, by + 26), 180, 360, fill=TEXT)
    d.rectangle((bx, by + 12, bx + 22, by + 20), fill=TEXT)
    d.ellipse((bx + 7, by + 19, bx + 15, by + 27), fill=TEXT)
    d.text((x1 + 54, H - 75), s, font=sf, fill=TEXT)
    return img


def heading(d, text, y=150):
    f = fit_font(text, "display", 64, 40, W - 160, 2)
    end = text_block(d, (80, y), text, f, TEXT, W - 160, gap=6)
    d.rounded_rectangle((80, end + 6, 200, end + 14), 4, fill=ACCENT)
    return end + 50


# ---- slide types ----

def slide_title(meta, s, progress):
    img = background()
    d = ImageDraw.Draw(img)
    d.text((120, 300), lecture_label(meta).upper(), font=font("bold", 44), fill=ACCENT)
    f = fit_font(s["heading"], "display", 104, 60, W - 240, 3)
    y = text_block(d, (120, 370), s["heading"], f, TEXT, W - 240, gap=8)
    if s.get("sub"):
        text_block(d, (120, y + 30), s["sub"], font("medium", 44), MUTED, W - 240)
    d.rounded_rectangle((120, 250, 300, 262), 6, fill=ACCENT_2)
    wm = font("display", 260)
    wmc = tuple(int(BG_BOTTOM[i] * 0.85 + ACCENT[i] * 0.15) for i in range(3))
    d.text((W - 80 - wm.getlength(meta["subject"]), H - 380), meta["subject"], font=wm, fill=wmc)
    return chrome(img, meta, progress)


def slide_points(meta, s, progress, visible, active):
    img = background()
    d = ImageDraw.Draw(img)
    y = heading(d, s["heading"])
    pts = s["points"]
    max_w = W - 300
    big = len(pts) <= 4
    f = font("semibold", 46 if big else 40)
    fd = font("regular", 32 if big else 30)
    for i, p in enumerate(pts[:visible]):
        txt = p["text"] if isinstance(p, dict) else p
        detail = p.get("detail") if isinstance(p, dict) else None
        is_active = i == active
        h = block_height(txt, f, max_w) + (block_height(detail, fd, max_w) if detail else 0) + 30
        if is_active:
            d.rounded_rectangle((70, y - 18, W - 80, y + h - 12), 22, fill=CARD)
            d.rounded_rectangle((70, y - 18, 82, y + h - 12), 6, fill=ACCENT)
        # number badge
        bullet(d, 110, y + 2, 56, ACCENT if is_active else CARD_2)
        n = str(i + 1)
        nf = font("bold", 30)
        d.text((138 - nf.getlength(n) / 2, y + 11), n, font=nf, fill=on_accent() if is_active else MUTED)
        col = TEXT if is_active else tuple(int(TEXT[i] * 0.8 + MUTED[i] * 0.2) for i in range(3))
        yy = text_block(d, (200, y + 2), txt, f, col, max_w, gap=6)
        if detail:
            yy = text_block(d, (200, yy), detail, fd, ACCENT_2 if is_active else MUTED, max_w, gap=6)
        y = yy + (34 if big else 18)
    return chrome(img, meta, progress)


def slide_definition(meta, s, progress):
    img = background()
    d = ImageDraw.Draw(img)
    y = heading(d, s.get("heading", "Definition"))
    d.rounded_rectangle((80, y, W - 80, y + 560), 28, fill=CARD)
    d.rounded_rectangle((80, y, 96, y + 560), 8, fill=ACCENT_2)
    tf = fit_font(s["term"], "display", 76, 44, W - 300, 2)       # long terms wrap to 2 lines (never cut off)
    ty = text_block(d, (140, y + 50), s["term"], tf, ACCENT, W - 300, gap=6)
    yy = text_block(d, (140, max(y + 170, ty + 30)), s["meaning"], fit_font(s["meaning"], "medium", 48, 34, W - 300, 4),
                    TEXT, W - 300, gap=10)
    if s.get("example"):
        d.text((140, yy + 30), "Example", font=font("bold", 32), fill=ACCENT_2)
        text_block(d, (140, yy + 80), s["example"], font("regular", 36), MUTED, W - 300)
    return chrome(img, meta, progress)


def slide_flow(meta, s, progress, visible, active):
    img = background()
    d = ImageDraw.Draw(img)
    y = heading(d, s["heading"])
    steps = s["steps"]
    n = len(steps)
    gap = 70
    bw = min(380, (W - 160 - gap * (n - 1)) // n)
    total = n * bw + (n - 1) * gap
    x0 = (W - total) // 2
    top = max(y + 60, 430)
    bh = 300
    for i, st in enumerate(steps[:visible]):
        x = x0 + i * (bw + gap)
        on = i == active
        d.rounded_rectangle((x, top, x + bw, top + bh), 26, fill=CARD_2 if on else CARD,
                            outline=ACCENT if on else LINE, width=4)
        lab = st["label"] if isinstance(st, dict) else st
        sub = st.get("sub") if isinstance(st, dict) else None
        lf = fit_font(lab, "bold", 40, 26, bw - 40, 3)
        lines = wrap(lab, lf, bw - 40)
        asc, desc = lf.getmetrics()
        ty = top + 70
        for ln in lines:
            d.text((x + (bw - lf.getlength(ln)) / 2, ty), ln, font=lf, fill=ACCENT if on else TEXT)
            ty += asc + desc + 4
        if sub:
            sf = font("regular", 30)
            for ln in wrap(sub, sf, bw - 40):
                d.text((x + (bw - sf.getlength(ln)) / 2, ty + 14), ln, font=sf, fill=MUTED)
                ty += 38
        if i > 0:
            ax = x - gap + 10
            ay = top + bh // 2
            d.line((ax, ay, x - 14, ay), fill=ACCENT, width=6)
            d.polygon([(x - 10, ay), (x - 30, ay - 14), (x - 30, ay + 14)], fill=ACCENT)
    if s.get("caption"):
        cf = font("medium", 36)
        text_block(d, (120, top + bh + 70), s["caption"], cf, MUTED, W - 240)
    return chrome(img, meta, progress)


def slide_compare(meta, s, progress):
    img = background()
    d = ImageDraw.Draw(img)
    y = heading(d, s["heading"])
    cw = (W - 160 - 40) // 2
    for k, side in enumerate(("left", "right")):
        c = s[side]
        x = 80 + k * (cw + 40)
        col = ACCENT if k == 0 else ACCENT_2
        f = font("medium", 42)
        body = sum(block_height(it, f, cw - 120, 6) + 18 for it in c["items"])
        d.rounded_rectangle((x, y, x + cw, y + 170 + body), 26, fill=CARD)
        d.rounded_rectangle((x, y, x + cw, y + 100), 26, fill=CARD_2)
        d.rectangle((x, y + 70, x + cw, y + 100), fill=CARD_2)
        tf = fit_font(c["title"], "bold", 46, 30, cw - 60, 1)
        d.text((x + 36, y + 22), c["title"], font=tf, fill=col)
        yy = y + 140
        for it in c["items"]:
            bullet(d, x + 40, yy + 18, 18, col)
            yy = text_block(d, (x + 76, yy), it, f, TEXT, cw - 120, gap=6) + 18
    return chrome(img, meta, progress)


# ---- code ----
TOKEN_COLORS = {
    "Keyword": (198, 120, 221),
    "Name.Builtin": (97, 175, 239),
    "Name.Function": (97, 175, 239),
    "Name.Class": (229, 192, 123),
    "Literal.String": (152, 195, 121),
    "Literal.Number": (209, 154, 102),
    "Comment": (110, 125, 145),
    "Operator": (86, 182, 194),
    "Name.Tag": (224, 108, 117),
    "Name.Attribute": (209, 154, 102),
    "Name.Decorator": (229, 192, 123),
}


def _tok_color(ttype):
    t = str(ttype).replace("Token.", "")
    while t:
        if t in TOKEN_COLORS:
            return TOKEN_COLORS[t]
        if "." not in t:
            break
        t = t.rsplit(".", 1)[0]
    return (220, 223, 228)


def _highlight(code, lang):
    from pygments.lexers import get_lexer_by_name, TextLexer
    try:
        lex = get_lexer_by_name(lang)
    except Exception:
        lex = TextLexer()
    lines, cur = [], []
    for ttype, val in lex.get_tokens(code):
        parts = val.split("\n")
        for j, part in enumerate(parts):
            if j > 0:
                lines.append(cur)
                cur = []
            if part:
                cur.append((part, _tok_color(ttype)))
    if cur:
        lines.append(cur)
    # drop trailing empty line pygments adds
    while lines and not lines[-1]:
        lines.pop()
    return lines


def slide_code(meta, s, progress, step):
    img = background()
    d = ImageDraw.Draw(img)
    y = heading(d, s["heading"], y=140)
    lines = _highlight(s["code"].rstrip("\n"), s.get("lang", "java"))
    st = s["steps"][step] if s.get("steps") else {}
    hl = set()
    for a in st.get("lines", []):
        if isinstance(a, list):
            hl.update(range(a[0], a[1] + 1))
        else:
            hl.add(a)
    show_out = st.get("output") or None
    note = st.get("note")
    side = bool(note or show_out)
    panel_r = 1240 if side else W - 80
    n = len(lines)
    avail = H - 130 - y - 60
    size = max(18, min(46, int(avail / max(n, 1) / 1.45)))
    longest = max((sum(len(t.replace("\t", "    ")) for t, _ in toks) for toks in lines), default=1)
    size = max(16, min(size, int((panel_r - 40 - 180) / (max(longest, 1) * 0.61))))
    mf, mb = font("mono", size), font("monob", size)
    lh = int(size * 1.45)
    ph = n * lh + 60
    d.rounded_rectangle((80, y, panel_r, y + ph), 22, fill=CODE_BG, outline=LINE, width=2)
    for i, toks in enumerate(lines, start=1):
        ly = y + 30 + (i - 1) * lh
        if i in hl:
            d.rectangle((82, ly - 6, panel_r - 2, ly + lh - 6), fill=HILITE)
            d.rectangle((82, ly - 6, 90, ly + lh - 6), fill=ACCENT)
        num = str(i)
        d.text((150 - mf.getlength(num), ly), num, font=mf, fill=DIM)
        x = 180
        dim = bool(hl) and i not in hl
        for txt, col in toks:
            if dim:
                col = tuple(int(c * 0.45 + 20) for c in col)
            ff = mb if i in hl else mf
            d.text((x, ly), txt.replace("\t", "    "), font=ff, fill=col)
            x += ff.getlength(txt.replace("\t", "    "))
    if side:
        sx = panel_r + 40
        sw = W - 80 - sx
        yy = y
        if note:
            d.rounded_rectangle((sx, yy, W - 80, yy + 60 + block_height(note, font("medium", 36), sw - 60, 8) + 10),
                                22, fill=CARD)
            d.text((sx + 30, yy + 24), "WHAT'S HAPPENING", font=font("bold", 24), fill=ACCENT)
            yy = text_block(d, (sx + 30, yy + 70), note, font("medium", 36), TEXT, sw - 60, gap=8) + 40
        if show_out:
            of = font("mono", 30)
            oh = 80 + block_height(show_out, of, sw - 60, 6)
            d.rounded_rectangle((sx, yy, W - 80, yy + oh), 22, fill=(6, 30, 22), outline=(34, 120, 80), width=2)
            d.text((sx + 30, yy + 20), "OUTPUT", font=font("bold", 24), fill=GOOD)
            text_block(d, (sx + 30, yy + 64), show_out, of, (190, 255, 210), sw - 60, gap=6)
    return chrome(img, meta, progress)


def slide_mcq(meta, s, progress, reveal):
    img = background()
    d = ImageDraw.Draw(img)
    d.text((80, 150), "QUICK QUIZ", font=font("bold", 36), fill=ACCENT_2)
    qf = fit_font(s["question"], "bold", 54, 36, W - 160, 3)
    y = text_block(d, (80, 210), s["question"], qf, TEXT, W - 160, gap=8) + 40
    letters = "ABCD"
    ow = (W - 160 - 40) // 2
    of = fit_font(max(s["options"], key=len), "medium", 40, 28, ow - 140, 2)
    for i, opt in enumerate(s["options"]):
        x = 80 + (i % 2) * (ow + 40)
        oy = y + (i // 2) * 190
        right = reveal and i == s["answer"]
        wrong = reveal and i != s["answer"]
        fill = ((210, 245, 220) if light() else (20, 70, 45)) if right else CARD
        outline = GOOD if right else LINE
        d.rounded_rectangle((x, oy, x + ow, oy + 160), 24, fill=fill, outline=outline, width=4 if right else 2)
        d.ellipse((x + 30, oy + 45, x + 100, oy + 115), fill=GOOD if right else CARD_2)
        lf = font("bold", 36)
        d.text((x + 65 - lf.getlength(letters[i]) / 2, oy + 57), letters[i], font=lf,
               fill=(10, 20, 14) if right else TEXT)
        lines = wrap(opt, of, ow - 140)
        asc, desc = of.getmetrics()
        ty = oy + 80 - len(lines) * (asc + desc) / 2
        for ln in lines:
            d.text((x + 125, ty), ln, font=of, fill=DIM if wrong else TEXT)
            ty += asc + desc
    if not reveal:
        hf = font("semibold", 34)
        msg = "Pause the video and think!"
        d.text(((W - hf.getlength(msg)) / 2, H - 150), msg, font=hf, fill=ACCENT)
    return chrome(img, meta, progress)


def slide_summary(meta, s, progress, visible):
    img = background()
    d = ImageDraw.Draw(img)
    y = heading(d, s.get("heading", "Quick Revision"))
    f = font("semibold", 42)
    for i, p in enumerate(s["points"][:visible]):
        d.rounded_rectangle((90, y + 4, 140, y + 54), 12, fill=GOOD)
        d.line((102, y + 30, 113, y + 42, 130, y + 16), fill=(10, 30, 18), width=7)
        y = text_block(d, (175, y + 2), p, f, TEXT, W - 300, gap=6) + 30
    return chrome(img, meta, progress)


def slide_outro(meta, s, progress):
    img = background()
    d = ImageDraw.Draw(img)
    t = s.get("heading", "Thanks for watching!")
    tf = fit_font(t, "display", 96, 56, W - 240, 2)
    y = 300
    for ln in wrap(t, tf, W - 240):
        d.text(((W - tf.getlength(ln)) / 2, y), ln, font=tf, fill=TEXT)
        y += 120
    if s.get("next"):
        nf = font("medium", 44)
        msg = "Next: " + s["next"]
        for ln in wrap(msg, nf, W - 300):
            d.text(((W - nf.getlength(ln)) / 2, y + 20), ln, font=nf, fill=ACCENT_2)
            y += 60
    # big subscribe button
    bf = font("display", 56)
    b = "SUBSCRIBE"
    bw = bf.getlength(b) + 120
    bx = (W - bw) / 2
    by = y + 90
    d.rounded_rectangle((bx, by, bx + bw, by + 120), 60, fill=RED)
    d.text((bx + 60, by + 26), b, font=bf, fill=TEXT)
    hf = font("medium", 34)
    h = "Like • Share with your VU class group • Comment your questions"
    d.text(((W - hf.getlength(h)) / 2, by + 170), h, font=hf, fill=MUTED)
    return chrome(img, meta, progress)


def _shadow_text(img, xy, text, fnt, fill, shadow=(0, 0, 0), blur=8, offset=(0, 6), alpha=170, stroke=0,
                 stroke_fill=None):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((xy[0] + offset[0], xy[1] + offset[1]), text, font=fnt, fill=shadow + (alpha,),
                             stroke_width=stroke, stroke_fill=shadow + (alpha,))
    lay = lay.filter(ImageFilter.GaussianBlur(blur))
    img.paste(lay, (0, 0), lay)
    ImageDraw.Draw(img).text(xy, text, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)


def thumbnail(meta, topic, subject_name=""):
    """1280x720 YouTube thumbnail. Same layout + theme colours for every lecture of a subject (= playlist look);
    only the lecture number and topic change. Focus: subject code, subject name, lecture number."""
    TW, TH = 1280, 720
    img = background().resize((TW, TH), Image.LANCZOS).convert("RGB")
    d = ImageDraw.Draw(img)
    n0 = meta["lecture"]
    prep = not (isinstance(n0, int) or str(n0).isdigit())
    acc, acc2 = (ACCENT_2, ACCENT) if prep else (ACCENT, ACCENT_2)   # prep videos: colours swapped
    # big diagonal accent panel on the right
    panel = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    pd = ImageDraw.Draw(panel)
    pd.polygon([(800, 0), (TW, 0), (TW, TH), (660, TH)], fill=acc + (255,))
    pd.polygon([(770, 0), (800, 0), (660, TH), (630, TH)], fill=acc2 + (255,))
    img.paste(panel, (0, 0), panel)
    d = ImageDraw.Draw(img)
    # lecture number block
    n = meta["lecture"]
    is_n = isinstance(n, int) or str(n).isdigit()
    label = unit_word(meta).upper() if is_n else "EXAM PREP"
    big = f"{int(n)}" if is_n else {"MID": "MID", "FINAL": "FINAL"}.get(str(n).upper(), str(n))
    dark = (14, 18, 30)
    lf = font("display", 54)
    cx = 1000
    d.text((cx - lf.getlength(label) / 2, 120), label, font=lf, fill=dark)
    nf = font("display", 300 if len(big) <= 2 else 150)
    bw = nf.getlength(big)
    asc, desc = nf.getmetrics()
    _shadow_text(img, (cx - bw / 2, 170 if len(big) <= 2 else 260), big, nf, (255, 255, 255), shadow=dark,
                 blur=10, offset=(0, 10), alpha=150, stroke=6, stroke_fill=dark)
    d = ImageDraw.Draw(img)
    # left side: subject code (hero), subject name, topic
    code = meta["subject"]
    cf = font("display", 168)
    _shadow_text(img, (54, 40), code, cf, acc, blur=12, offset=(0, 10), alpha=190, stroke=3, stroke_fill=(0, 0, 0))
    d = ImageDraw.Draw(img)
    name = subject_name or ""
    y = 245
    if name:
        nf2 = fit_font(name, "display", 64, 40, 600, 2)
        for ln in wrap(name, nf2, 600):
            _shadow_text(img, (60, y), ln, nf2, TEXT if not light() else (20, 20, 30), blur=6, offset=(0, 4), alpha=160)
            y += int(nf2.size * 1.12)
        d = ImageDraw.Draw(img)
    if topic:
        tf = fit_font(topic, "bold", 40, 28, 580, 2)
        y += 14
        d.rounded_rectangle((54, y - 6, 62, y + int(tf.size * 1.15) * len(wrap(topic, tf, 580)) - 6), 4, fill=acc2)
        for ln in wrap(topic, tf, 580):
            d.text((78, y), ln, font=tf, fill=acc2)
            y += int(tf.size * 1.15)
    # bottom: easy + detailed explanation, Urdu badge
    bf = font("display", 40)
    b1 = "EASY & DETAILED" if not prep else ("MIDTERM PREPARATION" if str(n).upper() == "MID" else "FINAL TERM PREPARATION")
    b1w = bf.getlength(b1) + 44
    d.rounded_rectangle((54, 600, 54 + b1w, 670), 16, fill=TEXT if not light() else (20, 20, 30))
    d.text((76, 612), b1, font=bf, fill=dark if not light() else (255, 255, 255))
    rx = 54 + b1w + 16
    u = "URDU"
    uw = bf.getlength(u) + 44
    d.rounded_rectangle((rx, 600, rx + uw, 670), 16, fill=RED)
    d.text((rx + 22, 612), u, font=bf, fill=(255, 255, 255))
    # small "VU" tag on the accent panel
    vf = font("bold", 34)
    vt = "Virtual University"
    d.text((cx - vf.getlength(vt) / 2, 620), vt, font=vf, fill=dark)
    return img


def slide_anim(meta, s, progress, stage, t=1.0):
    """Animated concept picture (studio/anims.py). t = 0..1 inside the narration piece."""
    from studio import anims
    img = background()
    d = ImageDraw.Draw(img)
    y = heading(d, s["heading"])
    anims.draw(img, s, stage, t, y)
    if s.get("caption"):
        d.text((90, H - 150), s["caption"], font=font("medium", 32), fill=MUTED)
    return chrome(img, meta, progress)


# ---------------- exam-prep MCQs (owner rule 2026-12-09) ----------------
def slide_section(meta, s, progress):
    """Divider before a group of prep MCQs: big label (e.g. WEEK 3) + what it covers."""
    img = background()
    d = ImageDraw.Draw(img)
    lab = s.get("label", "")
    lf = font("display", 150)
    _shadow_text(img, ((W - lf.getlength(lab)) / 2, 300), lab, lf, ACCENT, blur=12, offset=(0, 8), alpha=170)
    d = ImageDraw.Draw(img)
    hf = fit_font(s.get("heading", ""), "bold", 60, 40, W - 300, 2)
    y = 520
    for ln in wrap(s.get("heading", ""), hf, W - 300):
        d.text(((W - hf.getlength(ln)) / 2, y), ln, font=hf, fill=TEXT)
        y += int(hf.size * 1.2)
    if s.get("sub"):
        sf = font("medium", 38)
        for ln in wrap(s["sub"], sf, W - 360):
            d.text(((W - sf.getlength(ln)) / 2, y + 20), ln, font=sf, fill=MUTED)
            y += 52
    return chrome(img, meta, progress)


def slide_mcq_prep(meta, s, progress, phase, t=1.0):
    """phase 'q': question, options slide in one by one (t); 'think': 3-2-1 ring; 'a': answer + WHY box."""
    import math
    img = background()
    d = ImageDraw.Draw(img)
    n, total = s.get("n"), s.get("total")
    tag = f"MCQ {n}/{total}" if n else "MCQ"
    tf = font("display", 40)
    d.rounded_rectangle((80, 140, 80 + tf.getlength(tag) + 40, 200), 16, fill=ACCENT)
    d.text((100, 147), tag, font=tf, fill=on_accent())
    if total and n:      # progress dots through the 50 questions
        bx0, bx1 = 80 + tf.getlength(tag) + 70, W - 90
        d.rounded_rectangle((bx0, 164, bx1, 176), 6, fill=CARD)
        d.rounded_rectangle((bx0, 164, bx0 + (bx1 - bx0) * n / total, 176), 6, fill=ACCENT_2)
    qf = fit_font(s["question"], "bold", 50, 34, W - 160, 3)
    y = text_block(d, (80, 225), s["question"], qf, TEXT, W - 160, gap=8) + 30
    letters = "ABCD"
    ow = (W - 160 - 40) // 2
    oh = 120
    of = fit_font(max(s["options"], key=len), "medium", 38, 26, ow - 130, 2)
    reveal = phase == "a"
    for i, opt in enumerate(s["options"]):
        k = 1.0
        if phase == "q":
            k = max(0.0, min(1.0, (t - 0.12 - i * 0.16) / 0.12))
        if k <= 0:
            continue
        x = 80 + (i % 2) * (ow + 40) + (1 - k) * 60
        oy = y + (i // 2) * (oh + 22)
        right = reveal and i == s["answer"]
        wrong = reveal and i != s["answer"]
        fill = ((210, 245, 220) if light() else (20, 70, 45)) if right else CARD
        d.rounded_rectangle((x, oy, x + ow, oy + oh), 22, fill=fill, outline=GOOD if right else LINE,
                            width=5 if right else 2)
        d.ellipse((x + 24, oy + 28, x + 88, oy + 92), fill=GOOD if right else CARD_2)
        lf = font("bold", 34)
        d.text((x + 56 - lf.getlength(letters[i]) / 2, oy + 39), letters[i], font=lf,
               fill=(10, 20, 14) if right else TEXT)
        lines = wrap(opt, of, ow - 130)
        asc, desc = of.getmetrics()
        ty = oy + oh / 2 - len(lines) * (asc + desc) / 2
        for ln in lines:
            d.text((x + 110, ty), ln, font=of, fill=DIM if wrong else TEXT)
            ty += asc + desc
    by = y + 2 * (oh + 22) + 10
    if phase == "think":
        cx, cy, r = W / 2, by + 95, 70
        left = max(0.0, 1 - t)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=CARD, width=14)
        if left > 0:
            d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * left, fill=ACCENT, width=14)
        num = str(max(1, math.ceil(left * 3))) if left > 0 else "?"
        nf = font("display", 70)
        d.text((cx - nf.getlength(num) / 2, cy - 44), num, font=nf, fill=TEXT)
        hf = font("semibold", 32)
        msg = "Think... pause the video if you need more time"
        d.text(((W - hf.getlength(msg)) / 2, cy + r + 18), msg, font=hf, fill=MUTED)
    elif reveal:
        boxes = [("WHY", s.get("why"), ACCENT_2)]
        if s.get("twist"):
            boxes.append(("EXAM\nTWIST", s["twist"], ACCENT))
        for lab, txt, col in boxes:
            if not txt:
                continue
            wf = fit_font(txt, "medium", 32, 24, W - 340, 3)
            lines = wrap(txt, wf, W - 340)
            asc, desc = wf.getmetrics()
            h = max(104, len(lines) * (asc + desc + 4) + 34)
            d.rounded_rectangle((80, by, W - 80, by + h), 22, fill=CARD_2, outline=col, width=3)
            d.rounded_rectangle((80, by, 230, by + h), 22, fill=col)
            lf = font("display", 30 if "\n" in lab else 36)
            parts = lab.split("\n")
            ly = by + h / 2 - len(parts) * 19
            for ptxt in parts:
                d.text((155 - lf.getlength(ptxt) / 2, ly), ptxt, font=lf, fill=on_accent())
                ly += 38
            ty = by + h / 2 - len(lines) * (asc + desc + 4) / 2
            for ln in lines:
                d.text((258, ty), ln, font=wf, fill=TEXT)
                ty += asc + desc + 4
            by += h + 16
    return chrome(img, meta, progress)


def thumbnail_prep(meta, subject_name="", range_text="", count=50):
    """Exam-prep thumbnail: a different design from lecture thumbnails (owner): huge bold subject code,
    MIDTERM PREPARATION, the lecture/week range in bold, and an '50 MOST IMPORTANT MCQs' stamp."""
    TW, TH = 1280, 720
    img = background().resize((TW, TH), Image.LANCZOS).convert("RGB")
    d = ImageDraw.Draw(img)
    dark = (14, 18, 30)
    mid = str(meta["lecture"]).upper() == "MID"
    # top ribbon
    rib = "MIDTERM PREPARATION" if mid else "FINAL TERM PREPARATION"
    d.rectangle((0, 0, TW, 96), fill=ACCENT)
    rf = font("display", 60)
    d.text(((TW - rf.getlength(rib)) / 2, 12), rib, font=rf, fill=on_accent())
    # huge code
    code = meta["subject"]
    cf = font("display", 250)
    while cf.getlength(code) > 760 and cf.size > 120:
        cf = font("display", cf.size - 10)
    _shadow_text(img, (54, 120), code, cf, (255, 255, 255), shadow=(0, 0, 0), blur=14, offset=(0, 12), alpha=200,
                 stroke=5, stroke_fill=dark)
    d = ImageDraw.Draw(img)
    y = 120 + int(cf.size * 1.02)
    if subject_name:
        nf = fit_font(subject_name, "bold", 44, 30, 780, 2)
        for ln in wrap(subject_name, nf, 780):
            _shadow_text(img, (62, y), ln, nf, ACCENT_2, blur=6, offset=(0, 4), alpha=170)
            y += int(nf.size * 1.15)
        d = ImageDraw.Draw(img)
    # range in a bold block
    if range_text:
        gf = font("display", 64)
        gw = gf.getlength(range_text) + 60
        d.rounded_rectangle((54, 560, 54 + gw, 680), 20, fill=TEXT if not light() else dark)
        d.text((84, 578), range_text, font=gf, fill=dark if not light() else (255, 255, 255))
        ux = 54 + gw + 18
        uf = font("display", 44)
        d.rounded_rectangle((ux, 588, ux + uf.getlength("URDU") + 40, 652), 14, fill=RED)
        d.text((ux + 20, 594), "URDU", font=uf, fill=(255, 255, 255))
    # stamp: 50 MOST IMPORTANT MCQs
    cx, cy, R = 1040, 400, 200
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=ACCENT_2, outline=TEXT if not light() else dark, width=10)
    d.ellipse((cx - R + 22, cy - R + 22, cx + R - 22, cy + R - 22), outline=on_accent(), width=4)
    big = str(count)
    bf = font("display", 170)
    d.text((cx - bf.getlength(big) / 2, cy - 165), big, font=bf, fill=on_accent())
    for i, (txt, sz) in enumerate((("MOST IMPORTANT", 34), ("MCQs", 64))):
        f = font("display", sz)
        d.text((cx - f.getlength(txt) / 2, cy + 30 + (0 if i == 0 else 42)), txt, font=f, fill=on_accent())
    return img


def thumbnail_final(meta, subject_name="", range_text="", count=100):
    """FINAL TERM thumbnail (owner rule 2026-12-22): its own layout, not the midterm one — big bold
    'FINAL TERM' + 'PREPARATION' stacked on the left, subject code on an accent slab, a '100 MCQs' badge,
    the lecture range and URDU chip. Colours come from the video's own f_<code> theme."""
    TW, TH = 1280, 720
    img = background().resize((TW, TH), Image.LANCZOS).convert("RGB")
    dark = (10, 12, 24)
    # left dark gradient so the big words read on any motif
    sh = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    for x in range(0, 820):
        sd.line([(x, 0), (x, TH)], fill=dark + (int(150 * (1 - x / 820)),))
    img.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(img)
    # subject code slab (top-left), tilted feel with a second colour edge
    code = meta["subject"]
    cf = font("display", 118)
    cw = cf.getlength(code)
    d.rounded_rectangle((44, 34, 44 + cw + 64, 34 + 150), 26, fill=ACCENT_2)
    d.rounded_rectangle((36, 26, 36 + cw + 64, 26 + 150), 26, fill=ACCENT)
    d.text((68, 34), code, font=cf, fill=on_accent())
    # FINAL TERM / PREPARATION — the boldest words
    f1 = font("display", 150)
    while f1.getlength("FINAL TERM") > 790:
        f1 = font("display", f1.size - 4)
    _shadow_text(img, (40, 186), "FINAL TERM", f1, (255, 255, 255), shadow=(0, 0, 0), blur=12, offset=(0, 10),
                 alpha=220, stroke=6, stroke_fill=dark)
    f2 = font("display", 92)
    _shadow_text(img, (46, 352), "PREPARATION", f2, ACCENT, shadow=(0, 0, 0), blur=10, offset=(0, 8), alpha=220,
                 stroke=5, stroke_fill=dark)
    d = ImageDraw.Draw(img)
    y = 470
    if subject_name:
        nf = fit_font(subject_name, "bold", 40, 28, 720, 1)
        _shadow_text(img, (50, y), wrap(subject_name, nf, 720)[0], nf, ACCENT_2, blur=6, offset=(0, 4), alpha=200)
        d = ImageDraw.Draw(img)
    # bottom chips: range + URDU
    x = 46
    if range_text:
        gf = font("display", 50)
        gw = gf.getlength(range_text) + 48
        d.rounded_rectangle((x, 572, x + gw, 668), 18, fill=(255, 255, 255))
        d.text((x + 24, 586), range_text, font=gf, fill=dark)
        x += gw + 16
    uf = font("display", 50)
    d.rounded_rectangle((x, 572, x + uf.getlength("URDU") + 44, 668), 18, fill=RED)
    d.text((x + 22, 586), "URDU", font=uf, fill=(255, 255, 255))
    # 100 MCQs badge: rotated square (diamond) on the right
    cx, cy, R = 1070, 400, 196
    lay = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.polygon([(cx, cy - R - 14), (cx + R + 14, cy), (cx, cy + R + 14), (cx - R - 14, cy)], fill=ACCENT_2 + (255,))
    ld.polygon([(cx, cy - R), (cx + R, cy), (cx, cy + R), (cx - R, cy)], fill=ACCENT + (255,))
    ld.polygon([(cx, cy - R + 26), (cx + R - 26, cy), (cx, cy + R - 26), (cx - R + 26, cy)],
               outline=on_accent() + (255,), width=5)
    img.paste(lay, (0, 0), lay)
    d = ImageDraw.Draw(img)
    big = str(count)
    bf = font("display", 92)
    d.text((cx - bf.getlength(big) / 2, cy - 104), big, font=bf, fill=on_accent())
    for txt, sz, dy in (("MOST IMPORTANT", 22, 6), ("MCQs", 46, 32)):
        f = font("display", sz)
        d.text((cx - f.getlength(txt) / 2, cy + dy), txt, font=f, fill=on_accent())
    return img
