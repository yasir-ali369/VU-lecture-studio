"""Animated concept slides (type "anim"). Owner: when a concept is explained (how a PC is built, serial vs
parallel...), show it as a moving picture so students stay engaged.

Each preset draws the picture at animation time t (0 = start of the narration piece, 1 = finished) for one
`stage` (= one narration step). t=1 is the still picture used for previews and transitions.

Presets (JSON: {"type": "anim", "preset": "...", "heading": "...", "steps": [{"say": ..., "stage": 0}, ...]}):
  serial_vs_parallel  stage 0 serial runs, 1 parallel runs, 2 race both    (opts: tasks, cores)
  split_problem       big problem -> parts -> processors -> combined result (opts: parts, labels)
  cores               build a chip: 0 single core, 1 multiprocessor, 2 multi-core, 3 multi-core + shared cache
  timeline            items appear one by one along a line, stage i = item i (opts: items [{label, sub}])
  load_balance        stage 0 unbalanced (idle CPUs), 1 work moves until all bars are equal (opts: loads)
"""
from PIL import ImageDraw

from studio import slides as S

PRESETS = {"serial_vs_parallel", "split_problem", "cores", "timeline", "load_balance"}


# ---------- helpers ----------
def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def seg(t, a, b):
    """0..1 progress of t inside [a, b]."""
    return ease((t - a) / (b - a)) if b > a else float(t >= b)


def mix(c1, c2, a):
    a = max(0.0, min(1.0, a))
    return tuple(int(c1[i] * (1 - a) + c2[i] * a) for i in range(3))


def box(d, xyxy, label=None, fill=None, outline=None, text=None, size=34, radius=18, width=3, sub=None):
    x1, y1, x2, y2 = [int(v) for v in xyxy]
    d.rounded_rectangle((x1, y1, x2, y2), radius, fill=fill or S.CARD, outline=outline, width=width if outline else 0)
    if label:
        f = S.fit_font(label, "bold", size, 18, max(20, x2 - x1 - 16), 2)
        lines = S.wrap(label, f, max(20, x2 - x1 - 16))
        asc, desc = f.getmetrics()
        lh = asc + desc + 2
        sf = S.font("regular", max(18, int(size * 0.62)))
        sub_h = (sf.getmetrics()[0] + sf.getmetrics()[1] + 4) if sub else 0
        y = (y1 + y2) / 2 - (lh * len(lines) + sub_h) / 2
        for ln in lines:
            d.text(((x1 + x2) / 2 - f.getlength(ln) / 2, y), ln, font=f, fill=text or S.TEXT)
            y += lh
        if sub:
            d.text(((x1 + x2) / 2 - sf.getlength(sub) / 2, y + 2), sub, font=sf, fill=S.MUTED)


def ctext(d, x, y, text, f, fill):
    d.text((x - f.getlength(text) / 2, y), text, font=f, fill=fill)


def arrow(d, x1, y1, x2, y2, fill, width=6, head=16):
    d.line((x1, y1, x2, y2), fill=fill, width=width)
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(ang - 0.5), y2 - head * math.sin(ang - 0.5))
    p2 = (x2 - head * math.cos(ang + 0.5), y2 - head * math.sin(ang + 0.5))
    d.polygon([(x2, y2), p1, p2], fill=fill)


def pop(a):
    """Size factor for an element that 'pops' in: 0 -> 1.08 -> 1."""
    if a <= 0:
        return 0.0
    if a < 0.7:
        return 1.08 * ease(a / 0.7)
    return 1.08 - 0.08 * ease((a - 0.7) / 0.3)


def scaled(cx, cy, w, h, k):
    return (cx - w * k / 2, cy - h * k / 2, cx + w * k / 2, cy + h * k / 2)


# ---------- presets ----------
def serial_vs_parallel(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    n = int(s.get("tasks", 8))
    cores = int(s.get("cores", 4))
    mid = (x0 + x1) // 2
    panels = [(x0, y0, mid - 20, y1), (mid + 20, y0, x1, y1)]
    # clock: total timeline = n units; serial needs n, parallel needs ceil(n/cores)
    par_need = -(-n // cores)
    if stage == 0:
        clocks = [t * n, None]
    elif stage == 1:
        clocks = [n, t * par_need]
    else:
        clocks = [t * n, t * n]
    for pi, (a, b, c, e) in enumerate(panels):
        clock = clocks[pi]
        dim = clock is None
        d.rounded_rectangle((a, b, c, e), 26, fill=S.CARD if not dim else S.CARD, outline=S.LINE, width=2)
        title = "SERIAL  •  1 processor" if pi == 0 else f"PARALLEL  •  {cores} processors"
        tf = S.font("bold", 36)
        ctext(d, (a + c) / 2, b + 24, title, tf, S.ACCENT if pi == 0 else S.ACCENT_2)
        if dim:
            ctext(d, (a + c) / 2, (b + e) / 2 - 40, "?", S.font("display", 120), S.LINE)
            continue
        ncpu = 1 if pi == 0 else cores
        pw = c - a
        tsz = min(62, (pw - 60) // n - 10)
        # cpu boxes
        cw = min(230, (pw - 60 - (ncpu - 1) * 24) // ncpu)
        ch = 120
        cy = b + 330
        total_w = ncpu * cw + (ncpu - 1) * 24
        cx0 = (a + c) / 2 - total_w / 2
        done_count = 0
        waiting = []
        for j in range(n):
            core = 0 if ncpu == 1 else j % ncpu
            order = j if ncpu == 1 else j // ncpu
            start = order
            prog = clock - start
            cxl = cx0 + core * (cw + 24)
            if prog >= 1:
                done_count += 1
            elif prog > 0:
                # working inside the cpu: progress bar
                d.rounded_rectangle((cxl + 16, cy + ch - 34, cxl + 16 + (cw - 32) * prog, cy + ch - 18), 6,
                                    fill=S.ACCENT_2 if pi else S.ACCENT)
            else:
                waiting.append(j)
        for core in range(ncpu):
            cxl = cx0 + core * (cw + 24)
            busy = any(0 < clock - ((j if ncpu == 1 else j // ncpu)) < 1 and (ncpu == 1 or j % ncpu == core)
                       for j in range(n))
            d.rounded_rectangle((cxl, cy, cxl + cw, cy + ch), 18, fill=S.CARD_2,
                                outline=(S.ACCENT_2 if pi else S.ACCENT) if busy else S.LINE, width=4)
            ctext(d, cxl + cw / 2, cy + 22, "CPU" if ncpu == 1 else f"CPU {core + 1}", S.font("bold", 34), S.TEXT)
            # empty progress track
            d.rounded_rectangle((cxl + 16, cy + ch - 34, cxl + cw - 16, cy + ch - 18), 6, outline=S.LINE, width=2)
        # repaint progress over the track
        for j in range(n):
            core = 0 if ncpu == 1 else j % ncpu
            order = j if ncpu == 1 else j // ncpu
            prog = clock - order
            if 0 < prog < 1:
                cxl = cx0 + core * (cw + 24)
                d.rounded_rectangle((cxl + 16, cy + ch - 34, cxl + 16 + (cw - 32) * prog, cy + ch - 18), 6,
                                    fill=S.ACCENT_2 if pi else S.ACCENT)
        # waiting tasks (top row)
        lf = S.font("medium", 26)
        d.text((a + 30, b + 96), "Waiting tasks", font=lf, fill=S.MUTED)
        rx = a + 30
        for j in range(n):
            x = rx + j * (tsz + 10)
            if j in waiting:
                box(d, (x, b + 140, x + tsz, b + 140 + tsz), f"T{j + 1}", fill=S.CARD_2, size=24, radius=10)
            else:
                d.rounded_rectangle((x, b + 140, x + tsz, b + 140 + tsz), 10, outline=S.LINE, width=2)
        # done tasks (bottom row)
        d.text((a + 30, cy + ch + 40), "Done", font=lf, fill=S.MUTED)
        for j in range(n):
            x = rx + j * (tsz + 10)
            yb = cy + ch + 84
            if j < done_count:
                box(d, (x, yb, x + tsz, yb + tsz), "✓" if False else f"T{j + 1}", fill=S.GOOD, text=(15, 30, 20),
                    size=24, radius=10)
            else:
                d.rounded_rectangle((x, yb, x + tsz, yb + tsz), 10, outline=S.LINE, width=2)
        # clock
        need = n if pi == 0 else par_need
        shown = min(clock, need)
        ff = S.font("bold", 40)
        msg = f"Time: {shown:.1f} units" if shown < need else f"Finished in {need} units"
        ctext(d, (a + c) / 2, e - 70, msg, ff, S.GOOD if shown >= need else S.TEXT)


def split_problem(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    n = int(s.get("parts", 4))
    labels = s.get("labels") or {}
    big_label = labels.get("problem", "Large Problem")
    res_label = labels.get("result", "Combined Result")
    cx = (x0 + x1) / 2
    a_big = seg(t, 0.0, 0.15)
    a_split = seg(t, 0.15, 0.40)
    a_work = seg(t, 0.40, 0.75)
    a_join = seg(t, 0.75, 0.95)
    # big problem
    bw, bh = 620, 110
    if a_big > 0:
        k = pop(a_big) if a_split == 0 else 1
        box(d, scaled(cx, y0 + 70, bw, bh, k), big_label, fill=S.CARD_2, outline=S.ACCENT, size=44)
    # parts move down to processors
    pw = min(300, (x1 - x0 - 80 - (n - 1) * 40) // n)
    row_x0 = cx - (n * pw + (n - 1) * 40) / 2
    py_proc = y0 + 330
    for i in range(n):
        tx = row_x0 + i * (pw + 40)
        if a_split > 0:
            sx = cx - bw / 2 + i * (bw / n)
            px = sx + (tx - sx) * a_split
            py = (y0 + 70 - 35) + (py_proc - 110 - (y0 + 35)) * a_split
            box(d, (px, py, px + (pw if a_split > 0.5 else bw / n - 8), py + 70), f"Part {i + 1}",
                fill=mix(S.CARD_2, S.CARD, a_split), outline=S.ACCENT_2, size=30, radius=14)
            if a_split >= 1 and a_join == 0:
                arrow(d, tx + pw / 2, py + 74, tx + pw / 2, py_proc - 8, S.ACCENT_2, width=4, head=12)
        # processor
        if a_split > 0.3:
            box(d, (tx, py_proc, tx + pw, py_proc + 130), f"CPU {i + 1}", fill=S.CARD_2,
                outline=S.ACCENT if 0 < a_work < 1 else S.LINE, size=36)
            d.rounded_rectangle((tx + 18, py_proc + 96, tx + pw - 18, py_proc + 112), 6, outline=S.LINE, width=2)
            if a_work > 0:
                d.rounded_rectangle((tx + 18, py_proc + 96, tx + 18 + (pw - 36) * a_work, py_proc + 112), 6,
                                    fill=S.GOOD if a_work >= 1 else S.ACCENT)
        if a_join > 0:
            arrow(d, tx + pw / 2, py_proc + 136, tx + pw / 2 + (cx - tx - pw / 2) * a_join,
                  py_proc + 136 + 120 * a_join, S.GOOD, width=4, head=12)
    if a_join > 0.3:
        k = pop((a_join - 0.3) / 0.7)
        box(d, scaled(cx, py_proc + 330, 560, 100, k), res_label, fill=S.CARD_2, outline=S.GOOD, size=40)
    ff = S.font("medium", 34)
    phase = ("1. One big problem" if a_split == 0 else "2. Break it into smaller parts" if a_work == 0 else
             "3. All processors work at the same time" if a_join == 0 else "4. Combine the results")
    d.text((x0 + 10, y1 - 50), phase, font=ff, fill=S.MUTED)


def _chip(d, x, y, w, h, a, parts=None, shared=False, label=None):
    """One processor package. parts appear one by one with a (0..1)."""
    d.rounded_rectangle((x, y, x + w, y + h), 26, fill=mix(S.BG_BOTTOM, S.CARD, a), outline=mix(S.BG_BOTTOM, S.LINE, a),
                        width=3)
    if label:
        ctext(d, x + w / 2, y + h + 14, label, S.font("semibold", 30), mix(S.BG_BOTTOM, S.MUTED, a))
    return


def _core(d, x, y, w, h, a, with_cache=True):
    """CPU state + interrupt logic + execution units (+ own cache) building up with a."""
    rows = [("CPU State", 0.0), ("Interrupt Logic", 0.2), ("Execution Units", 0.4)]
    if with_cache:
        rows.append(("Cache", 0.6))
    rh = (h - 10 * (len(rows) + 1)) / len(rows)
    for i, (lab, st) in enumerate(rows):
        k = seg(a, st, st + 0.35)
        if k <= 0:
            continue
        yy = y + 10 + i * (rh + 10) + (1 - k) * 30
        col = S.ACCENT_2 if lab == "Cache" else S.CARD_2
        box(d, (x + 10, yy, x + w - 10, yy + rh), lab, fill=mix(S.CARD, col, k),
            text=mix(S.CARD, (15, 20, 30) if lab == "Cache" else S.TEXT, k), size=30, radius=12)


def cores(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    names = ["(a) Single core", "(b) Multiprocessor", "(c) Multi-core", "(d) Multi-core, shared cache"]
    explain = ["One CPU does everything", "2+ separate CPU chips work together",
               "2+ cores on ONE chip, each with its own cache", "Cores on one chip share ONE cache"]
    a = seg(t, 0.0, 0.8)
    h = 470
    top = y0 + 40
    if stage == 0:
        w = 420
        _chip(d, cx - w / 2 - 20, top - 20, w + 40, h + 40, 1.0)
        _core(d, cx - w / 2, top, w, h, a)
    elif stage == 1:
        w = 400
        for i, x in enumerate((cx - w - 70, cx + 70)):
            k = 1.0 if i == 0 else a
            _chip(d, x - 20, top - 20, w + 40, h + 40, k, None, label=f"Chip {i + 1}")
            _core(d, x, top, w, h, 1.0 if i == 0 else a)
    elif stage == 2:
        w = 360
        d.rounded_rectangle((cx - w - 70, top - 20, cx + w + 70, top + h + 20), 26, fill=S.CARD, outline=S.LINE,
                            width=3)
        ctext(d, cx, top + h + 34, "ONE chip", S.font("semibold", 30), S.MUTED)
        for i, x in enumerate((cx - w - 50, cx + 50)):
            _core(d, x, top, w, h, 1.0 if i == 0 else a)
        dl = int((top + h) * 1)
        for yy in range(int(top), dl, 28):
            d.line((cx, yy, cx, yy + 14), fill=S.LINE, width=4)
    else:
        w = 360
        d.rounded_rectangle((cx - w - 70, top - 20, cx + w + 70, top + h + 20), 26, fill=S.CARD, outline=S.LINE,
                            width=3)
        ch = 110
        for i, x in enumerate((cx - w - 50, cx + 50)):
            _core(d, x, top, w, h - ch - 20, 1.0, with_cache=False)
        k = seg(a, 0.2, 0.8)
        if k > 0:
            yy = top + h - ch + (1 - k) * 40
            box(d, (cx - w - 50 + 10, yy, cx + w + 50 - 10, yy + ch - 10), "Shared Cache",
                fill=mix(S.CARD, S.ACCENT_2, k), text=mix(S.CARD, (15, 20, 30), k), size=36, radius=14)
    stage = max(0, min(3, stage))
    nf = S.font("bold", 44)
    d.text((x0 + 10, y1 - 110), names[stage], font=nf, fill=S.ACCENT)
    d.text((x0 + 10, y1 - 52), explain[stage], font=S.font("medium", 34), fill=S.MUTED)
    # small step dots
    for i in range(4):
        xx = x1 - 4 * 46 + i * 46
        d.ellipse((xx, y1 - 86, xx + 26, y1 - 60), fill=S.ACCENT if i == stage else (S.LINE if i > stage else S.MUTED))


def timeline(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    items = s.get("items", [])
    n = max(1, len(items))
    ly = y0 + 200
    cw = min(380, (x1 - x0) / n - 30)
    lx0, lx1 = x0 + cw / 2 + 10, x1 - cw / 2 - 10
    step = (lx1 - lx0) / max(1, n - 1) if n > 1 else 0
    d.line((lx0, ly, lx1, ly), fill=S.LINE, width=8)
    prev_x = lx0 + step * max(0, stage - 1)
    cur_x = lx0 + step * stage
    dot_x = prev_x + (cur_x - prev_x) * seg(t, 0.0, 0.5) if stage > 0 else cur_x
    d.line((lx0, ly, dot_x, ly), fill=S.ACCENT, width=8)
    for i, it in enumerate(items):
        x = lx0 + step * i
        if i < stage or (i == stage and seg(t, 0.3, 0.8) > 0):
            k = 1.0 if i < stage else pop(seg(t, 0.3, 0.9))
            on = i == stage
            d.ellipse((x - 20, ly - 20, x + 20, ly + 20), fill=S.ACCENT if on else S.ACCENT_2)
            lab = it.get("label", "") if isinstance(it, dict) else str(it)
            sub = it.get("sub", "") if isinstance(it, dict) else ""
            bx = scaled(x, ly + 190, cw, 200, k)
            box(d, bx, lab, fill=S.CARD_2 if on else S.CARD, outline=S.ACCENT if on else S.LINE, size=40)
            if sub and k > 0.9:
                sf = S.font("regular", 30)
                yy = ly + 320
                for ln in S.wrap(sub, sf, cw):
                    ctext(d, x, yy, ln, sf, S.TEXT if on else S.MUTED)
                    yy += 38
        else:
            d.ellipse((x - 14, ly - 14, x + 14, ly + 14), outline=S.LINE, width=4, fill=S.BG_BOTTOM)
    d.ellipse((dot_x - 26, ly - 26, dot_x + 26, ly + 26), outline=S.ACCENT, width=6)


def load_balance(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    loads = s.get("loads", [9, 2, 6, 3])
    n = len(loads)
    avg = sum(loads) / n
    a = seg(t, 0.1, 0.85) if stage >= 1 else 0.0
    cur = [l + (avg - l) * a for l in loads]
    base = y1 - 150
    unit = (base - (y0 + 160)) / max(loads)
    bw = min(220, (x1 - x0 - 200) // n - 60)
    gx0 = (x0 + x1) / 2 - (n * bw + (n - 1) * 60) / 2
    d.line((gx0 - 30, base, gx0 + n * bw + (n - 1) * 60 + 30, base), fill=S.LINE, width=4)
    if stage == 0 or a < 1:
        d.line((gx0 - 30, base - avg * unit, gx0 + n * bw + (n - 1) * 60 + 30, base - avg * unit),
               fill=S.MUTED, width=2)
    for i, v in enumerate(cur):
        x = gx0 + i * (bw + 60)
        top = base - v * unit
        over = v > avg + 0.3
        idle = v < avg - 0.3
        col = S.BAD if over else (S.ACCENT_2 if idle else S.GOOD)
        d.rounded_rectangle((x, top, x + bw, base), 14, fill=col)
        ctext(d, x + bw / 2, top - 48, f"{v:.0f}" if abs(v - round(v)) < 0.05 else f"{v:.1f}", S.font("bold", 36),
              S.TEXT)
        ctext(d, x + bw / 2, base + 16, f"CPU {i + 1}", S.font("semibold", 32), S.TEXT)
        tag = "overloaded" if over else ("idle / waiting" if idle else "balanced")
        ctext(d, x + bw / 2, base + 58, tag, S.font("regular", 28), S.MUTED)
    msg = "Unequal work: some CPUs wait (idle)" if a == 0 else ("Moving work to idle CPUs..." if a < 1 else
                                                                "Balanced: all CPUs finish at the same time")
    d.text((x0 + 10, y0 + 10), msg, font=S.font("medium", 36), fill=S.GOOD if a >= 1 else S.MUTED)


FUNCS = dict(serial_vs_parallel=serial_vs_parallel, split_problem=split_problem, cores=cores, timeline=timeline,
             load_balance=load_balance)


def draw(img, s, stage, t, top):
    d = ImageDraw.Draw(img)
    area = (90, top, S.W - 90, S.H - 120)
    FUNCS[s["preset"]](d, area, s, stage, t)
    return img
