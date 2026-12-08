"""VU HUB channel logo (800x800) and YouTube banner (2560x1440). Original design (not the university's logo).
    python tools/branding.py   -> branding/vuhub-logo.png, branding/vuhub-banner.png
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
F = ROOT / "assets" / "fonts"
OUT = ROOT / "branding"
NAVY1, NAVY2 = (10, 16, 40), (34, 18, 72)
GOLD_TOP, GOLD_BOT = (255, 224, 102), (245, 158, 11)
TEAL = (45, 212, 191)
PINK = (244, 114, 182)
WHITE = (248, 250, 252)


def fnt(name, size):
    return ImageFont.truetype(str(F / name), size)


def radial_bg(w, h, c_in, c_out, center=(0.5, 0.45)):
    img = Image.new("RGB", (w, h), c_out)
    small = Image.new("RGB", (w // 8, h // 8))
    px = small.load()
    cx, cy = center[0] * small.width, center[1] * small.height
    rmax = math.hypot(max(cx, small.width - cx), max(cy, small.height - cy))
    for y in range(small.height):
        for x in range(small.width):
            t = min(1, math.hypot(x - cx, y - cy) / rmax) ** 1.2
            px[x, y] = tuple(int(c_in[i] * (1 - t) + c_out[i] * t) for i in range(3))
    return small.resize((w, h), Image.BICUBIC)


def glow(img, box, color, alpha, blur):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse(box, fill=color + (alpha,))
    lay = lay.filter(ImageFilter.GaussianBlur(blur))
    img.paste(lay, (0, 0), lay)


def gradient_fill(size, top, bot):
    w, h = size
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        g.putpixel((0, y), tuple(int(top[i] * (1 - t) + bot[i] * t) for i in range(3)))
    return g.resize((w, h))


def text3d(img, xy, text, font, top, bot, side, depth, shadow=True):
    """Extruded 3D text: side layers going down-right, gradient front face, light edge, soft shadow."""
    x, y = int(xy[0]), int(xy[1])
    l, t, r, b = [int(v) for v in ImageDraw.Draw(img).textbbox((x, y), text, font=font)]
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x + depth + 10, y + depth + 22), text, font=font, fill=(0, 0, 0, 170))
        sh = sh.filter(ImageFilter.GaussianBlur(depth * 0.9 + 6))
        img.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(img)
    for k in range(depth, 0, -1):
        f = 0.55 + 0.45 * (1 - k / depth)
        d.text((x + k * 0.6, y + k), text, font=font, fill=tuple(int(c * f) for c in side))
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).text((x, y), text, font=font, fill=255)
    face = Image.new("RGB", img.size)
    face.paste(gradient_fill((r - l + 4, b - t + 4), top, bot), (l - 2, t - 2))
    img.paste(face, (0, 0), mask)
    # glossy highlight on the upper half of the letters
    hl = Image.new("L", img.size, 0)
    ImageDraw.Draw(hl).rectangle((l, t, r, t + (b - t) * 0.42), fill=70)
    hl = Image.composite(hl, Image.new("L", img.size, 0), mask)
    img.paste(Image.new("RGB", img.size, (255, 255, 255)), (0, 0), hl)
    return (l, t, r, b)


def cap(img, cx, cy, s, color=WHITE, tassel=GOLD_BOT):
    """Simple graduation cap icon (original drawing)."""
    d = ImageDraw.Draw(img)
    d.polygon([(cx, cy - s * 0.45), (cx + s, cy), (cx, cy + s * 0.45), (cx - s, cy)], fill=color)
    d.polygon([(cx - s * 0.55, cy + s * 0.18), (cx + s * 0.55, cy + s * 0.18), (cx + s * 0.55, cy + s * 0.62),
               (cx - s * 0.55, cy + s * 0.62)], fill=tuple(int(c * 0.82) for c in color))
    d.line([(cx, cy), (cx + s * 0.82, cy + s * 0.12), (cx + s * 0.82, cy + s * 0.75)], fill=tassel, width=max(3, int(s * 0.07)))
    d.ellipse((cx + s * 0.72, cy + s * 0.68, cx + s * 0.92, cy + s * 0.92), fill=tassel)


def play_badge(img, cx, cy, r, fill, tri=WHITE):
    d = ImageDraw.Draw(img)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    d.polygon([(cx - r * 0.32, cy - r * 0.45), (cx + r * 0.5, cy), (cx - r * 0.32, cy + r * 0.45)], fill=tri)


def logo(size=800):
    S = size * 2   # draw at 2x, downscale for smooth edges
    img = radial_bg(S, S, (64, 36, 130), NAVY1, (0.5, 0.42))
    glow(img, (S * 0.15, S * 0.1, S * 0.85, S * 0.8), TEAL, 60, 160)
    # ring
    d = ImageDraw.Draw(img)
    m = S * 0.06
    d.ellipse((m, m, S - m, S - m), outline=GOLD_BOT, width=int(S * 0.018))
    d.ellipse((m + S * 0.035, m + S * 0.035, S - m - S * 0.035, S - m - S * 0.035), outline=TEAL, width=int(S * 0.008))
    # VU 3D
    f = fnt("ArchivoBlack-Regular.ttf", int(S * 0.36))
    tw = ImageDraw.Draw(img).textlength("VU", font=f)
    text3d(img, ((S - tw) / 2 - S * 0.015, S * 0.25), "VU", f, GOLD_TOP, GOLD_BOT, (150, 80, 10), int(S * 0.03))
    cap(img, S * 0.5, S * 0.2, S * 0.13)
    # HUB pill
    d = ImageDraw.Draw(img)
    hf = fnt("ArchivoBlack-Regular.ttf", int(S * 0.115))
    hw = d.textlength("HUB", font=hf)
    pw, ph = hw + S * 0.12, S * 0.16
    px, py = (S - pw) / 2, S * 0.66
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((px + 8, py + 20, px + pw + 8, py + ph + 20), ph / 2, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    img.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((px, py + S * 0.012, px + pw, py + ph + S * 0.012), ph / 2, fill=(12, 120, 110))
    d.rounded_rectangle((px, py, px + pw, py + ph), ph / 2, fill=TEAL)
    d.text(((S - hw) / 2, py + ph * 0.08), "HUB", font=hf, fill=NAVY1)
    return img.resize((size, size), Image.LANCZOS)


def banner():
    W, H = 2560, 1440
    img = radial_bg(W, H, (52, 30, 110), NAVY1, (0.5, 0.5))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(lay)
    for x in range(0, W, 64):
        g.line([(x, 0), (x, H)], fill=TEAL + (14,), width=1)
    for y in range(0, H, 64):
        g.line([(0, y), (W, y)], fill=TEAL + (14,), width=1)
    img.paste(lay, (0, 0), lay)
    glow(img, (300, 300, 1300, 1100), PINK, 55, 220)
    glow(img, (1300, 250, 2300, 1150), TEAL, 55, 220)
    # decorative chips outside the safe area (visible on TV/desktop)
    d = ImageDraw.Draw(img)
    for i, (x, y, t) in enumerate([(160, 380, "CS501"), (210, 980, "CS506"), (2180, 420, "MTH"), (2120, 1000, "ENG"),
                                   (420, 210, "STA"), (1980, 230, "CS301")]):
        cf = fnt("ArchivoBlack-Regular.ttf", 46)
        w = d.textlength(t, font=cf) + 50
        d.rounded_rectangle((x, y, x + w, y + 80), 22, outline=(GOLD_BOT if i % 2 else TEAL), width=4)
        d.text((x + 25, y + 12), t, font=cf, fill=(GOLD_BOT if i % 2 else TEAL))
    # safe area: 1546 x 423 centred -> x 507..2053, y 508..931
    lg = logo(380)
    mask = Image.new("L", lg.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, lg.width - 1, lg.height - 1), fill=255)
    img.paste(lg, (560, 530), mask)
    f = fnt("ArchivoBlack-Regular.ttf", 190)
    text3d(img, (990, 505), "VU", f, GOLD_TOP, GOLD_BOT, (150, 80, 10), 16)
    d = ImageDraw.Draw(img)
    vw = d.textlength("VU", font=f)
    text3d(img, (990 + vw + 40, 505), "HUB", f, (240, 253, 250), (153, 246, 228), (14, 116, 104), 16)
    d = ImageDraw.Draw(img)
    tf = fnt("InterDisplay-Bold.otf", 52)
    d.text((996, 760), "Virtual University Short Lectures in Urdu", font=tf, fill=WHITE)
    pf = fnt("InterDisplay-Bold.otf", 33)
    x = 996
    for t, c in [("Lecture by Lecture", TEAL), ("Midterm Prep", GOLD_BOT), ("Final Term Prep", PINK), ("MCQs", TEAL)]:
        w = d.textlength(t, font=pf) + 40
        d.rounded_rectangle((x, 848, x + w, 908), 30, fill=c)
        d.text((x + 20, 857), t, font=pf, fill=NAVY1)
        x += w + 14
    assert x - 14 < 2040, f"pills leave the YouTube safe area ({x})"
    return img


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    logo(800).save(OUT / "vuhub-logo.png")
    banner().save(OUT / "vuhub-banner.png", optimize=True)
    print("saved", list(OUT.iterdir()))
