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
  distributed_system  0 separate computers (own memory), 1 message passing, 2 looks like ONE system to the user,
                      3 one computer fails, the rest keep working (opts: nodes [names])
  wora                0 C++: compiled per OS (Linux needs recompile), 1 Java: .java -> javac -> bytecode -> any JVM
  layers              stack builds from the bottom; stage i = item i drops in (opts: items [{label, sub}] bottom first)
  cycle               items around a circle with a moving arrow; stage i = item i lights up (opts: items
                      [{label, sub}], center)
  categories          columns of cards; stage i = column i fills in (opts: groups [{title, items: [..]}])
  commit_2pc          0 VOTE_REQUEST to all, 1 VOTE_COMMIT back, 2 GLOBAL_COMMIT, 3 coordinator crashes → blocked
  reliable_multicast  0 #25 multicast (receiver 3 missed #24), 1 NACK back, 2 #24 retransmitted from history buffer
  recovery            states on a line with a checkpoint; error state; 0 backward (jump to checkpoint),
                      1 forward (move to a new correct state)
  class_objects       0 the class = blueprint (fields + methods), 1 objects are stamped out of it (opts: cls,
                      fields [..], methods [..], objects [{name, values [..]}])
  static_counter      0 new object → shared static counter 1, 1 second object → 2, 2 s1 = null + System.gc()
                      → object removed, finalize() → counter 1 (opts: cls, counter)
  ability_job_fit     bars "employee ability" vs "job requirement": 0 high fit (performance up), 1 ability far
                      below → likely to fail, 2 ability far above → adequate work but inefficiency + low satisfaction
  array_distribution  16 blocks with growing work → 4 processes: 0 block (P3 overloaded), 1 block-cyclic round robin
                      (balanced), 2 randomized blocks (balanced)
  master_slave        0 idle slave takes a task from the master's pool, 1 chunk scheduling, 2 many slaves → master
                      bottleneck, 3 distributed scheme: processes exchange work
  concurrency         0 one CPU: A/B interleave (context switch), 1 two CPUs same instant, 2 shared balance without
                      control → corruption (150), 3 with a lock → 200
  memory_pyramid      0 registers → cache → main memory → disk → archival build up, 1 capacity/access time ↓, cost ↑
  fire_hose           0 latency (water front takes 2 s), 1 bandwidth (5 gallons/s flow)
  cache_effect        0 no cache: 100-cycle wait per word, 1 cache: first DRAM fetch then 1-cycle hits,
                      2 block size 4 words: one access fetches 4 consecutive words
  topology            shape star (0 build, 1 centre bottleneck) | mesh (0 linear, 1 ring, 2 2-D mesh, 3 torus) |
                      hypercube (0 1-D, 1 2-D, 2 3-D, 3 distance = differing bits) | tree (0 tree, 1 routing, 2 fat tree)
  switching           0 circuit switching (establish, transfer, disconnect), 1 packet switching (store and forward)
  interconnect        0 single bus (one at a time), 1 crossbar p×m (non-blocking), 2 omega network self-routing
  ops_timeline        data-driven consistency diagram: stages [{rows: [[name, [[pos, label, mark]]]], path, verdict,
                      good}] — ops appear in time order, dashed path = same process, verdict at the end
  replication         0 copies sent to replicas, 1 users read the nearest replica, 2 update propagates to all
  register_bus        0 point-to-point n(n-1) links, 1 shared bus + tri-state buffers (R1out → LR5), 2 R4 ← R3 + R2
                      in 3 steps (A, adder, C), 3 barrel shifter: rotate right 2 in one clock (opts: rotate)
  cpu_vs_gpu          0 few big CPU cores vs hundreds of small GPU cores, 1 CPU offloads the kernel to the GPU
  gpu_hierarchy       0 grid of blocks, 1 threads (registers, local memory), 2 shared / global / constant / texture + host
  code_migration      0 code/resource/execution segments, 1 weak mobility, 2 strong mobility, 3 dynamic client config
  vm_migration        0 push pages (+ resend modified), 1 stop-and-copy, 2 pull pages on demand
  msg_modes           0 message parts + matching receive, 1 synchronous (blocked till ack), 2 standard send,
                      3 buffered send, 4 ready send (dropped if receiver not ready)
  thread_models       0 many-to-one, 1 one-to-one, 2 many-to-many (user → kernel threads)
  thread_sync         0 best_cost race (→ 75, wrong), 1 with a mutex (→ 50), 2 condition variable wait / signal
  task_graph          handout DB query TDG with ID#s: 0 build level by level, 1 critical path
  granularity         matrix-vector: 0 fine-grained (task per row), 1 coarse-grained (4 tasks)
  recursive_min       {4,9,1,7,8,11,2,12}: 0 divide, 1 combine mins → 1
  parallel_vs_distributed  0 one computer: processors + shared memory on a bus, 1 many computers + network
                      messages, 2 both
"""
from PIL import ImageDraw

from studio import slides as S

PRESETS = {"serial_vs_parallel", "split_problem", "cores", "timeline", "load_balance", "distributed_system",
           "parallel_vs_distributed", "wora", "layers", "cycle", "categories", "commit_2pc",
           "reliable_multicast", "recovery", "class_objects",
           "static_counter", "ability_job_fit", "array_distribution", "master_slave",
           "concurrency", "memory_pyramid", "fire_hose", "cache_effect",
           "topology", "switching", "interconnect",
           "ops_timeline", "replication", "register_bus", "falcon_a", "falcon_formats", "rtl_fetch", "eagle_formats", "unibus_src", "falcon_unibus", "reg_select", "con_logic", "cu_blackbox", "cu_gates", "twobus_src", "threebus_src", "reset_sub", "exc_flow", "src_interrupt", "pipe_gantt", "pipe_src", "fwd_paths", "hazard_detect", "superscalar", "vliw_word", "micro_cu", "micro_run", "horiz_vert", "pole_sliders", "evln_matrix", "dissonance", "satisfaction_links", "io_share", "io_modules", "io_space", "bus_timing", "serial_parallel", "serial_frames", "io_bus", "falcon_e",
           "cpu_vs_gpu", "gpu_hierarchy", "code_migration", "vm_migration",
           "msg_modes", "thread_models", "thread_sync",
           "task_graph", "granularity", "recursive_min",
           "io_patterns", "lustre", "stripe_layout", "mpiio_modes", "buffered_io",
           "overhead_profile", "tree_sum", "speedup_curve", "superlinear_cache",
           "word_count", "hadoop_cluster", "gfs_arch", "hdfs_nodes"}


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
        sf = S.font("medium", max(22, int(size * 0.74)))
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


def computer(d, cx, cy, k=1.0, label=None, sub=None, failed=False, on=False):
    """Simple PC icon (monitor + stand), scale k (0..1.08)."""
    if k <= 0:
        return
    w, h = 170 * k, 112 * k
    col = S.BAD if failed else (S.ACCENT if on else S.LINE)
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(14 * k), fill=S.CARD_2, outline=col,
                        width=4)
    d.rounded_rectangle((cx - w / 2 + 10 * k, cy - h / 2 + 10 * k, cx + w / 2 - 10 * k, cy + h / 2 - 10 * k),
                        int(8 * k), fill=mix(S.CARD, S.BAD, 0.35) if failed else mix(S.CARD, S.ACCENT_2, 0.25))
    d.rectangle((cx - 10 * k, cy + h / 2, cx + 10 * k, cy + h / 2 + 22 * k), fill=S.LINE)
    d.rounded_rectangle((cx - 50 * k, cy + h / 2 + 20 * k, cx + 50 * k, cy + h / 2 + 32 * k), 5, fill=S.LINE)
    if failed and k > 0.5:
        d.line((cx - 34, cy - 34, cx + 34, cy + 34), fill=S.BAD, width=12)
        d.line((cx - 34, cy + 34, cx + 34, cy - 34), fill=S.BAD, width=12)
    if label and k > 0.6:
        ctext(d, cx, cy + h / 2 + 44 * k, label, S.font("bold", 30), S.TEXT)
    if sub and k > 0.6:
        ctext(d, cx, cy + h / 2 + 82 * k, sub, S.font("regular", 24), S.MUTED)


def envelope(d, x, y, col):
    d.rounded_rectangle((x - 22, y - 15, x + 22, y + 15), 4, fill=col)
    d.line((x - 22, y - 15, x, y + 2, x + 22, y - 15), fill=S.BG_BOTTOM, width=3)


def dashed_round_rect(d, box_, col, dash=24, gap=14, width=5, frac=1.0):
    x1, y1, x2, y2 = box_
    per = 2 * ((x2 - x1) + (y2 - y1))
    pts = [(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)]
    limit = per * frac
    pos = 0.0
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L = abs(bx - ax) + abs(by - ay)
        u = 0.0
        while u < L and pos + u < limit:
            v = min(L, u + dash)
            f1, f2 = u / L, v / L
            d.line((ax + (bx - ax) * f1, ay + (by - ay) * f1, ax + (bx - ax) * f2, ay + (by - ay) * f2), fill=col,
                   width=width)
            u = v + gap
        pos += L


def distributed_system(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    names = s.get("nodes") or ["Computer 1", "Computer 2", "Computer 3", "Computer 4"]
    n = len(names)
    cy = y0 + 290
    xs = [x0 + (x1 - x0) * (i + 0.5) / n for i in range(n)]
    failed = n - 2 if stage >= 3 and seg(t, 0.1, 0.3) > 0 else -1
    # network links
    if stage >= 1 or seg(t, 0.6, 1.0) > 0:
        lk = 1.0 if stage >= 1 else seg(t, 0.6, 1.0)
        for i in range(n - 1):
            col = S.BAD if failed in (i, i + 1) else S.ACCENT_2
            xa, xb = xs[i] + 100, xs[i + 1] - 100
            d.line((xa, cy, xa + (xb - xa) * lk, cy), fill=mix(S.BG_BOTTOM, col, 0.8), width=6)
        if n > 2 and lk >= 1:      # an extra path so traffic can go around a failed computer
            d.line((xs[0], cy + 175, xs[0], cy + 215, xs[-1], cy + 215, xs[-1], cy + 175), fill=S.LINE, width=4)
    for i, name in enumerate(names):
        k = 1.0 if stage > 0 else pop(seg(t, i * 0.12, i * 0.12 + 0.35))
        computer(d, xs[i], cy, k, name, "own memory", failed=(i == failed))
    # message passing
    if stage >= 1:
        for j in range(n - 1):
            if failed in (j, j + 1):
                continue
            ph = (t * 2.5 + j * 0.37) % 1.0
            fwd = j % 2 == 0
            xa, xb = xs[j] + 110, xs[j + 1] - 110
            x = xa + (xb - xa) * (ph if fwd else 1 - ph)
            envelope(d, x, cy - 46, S.ACCENT)
        if failed >= 0:     # rerouted message on the extra path
            ph = (t * 1.6) % 1.0
            envelope(d, xs[0] + (xs[-1] - xs[0]) * ph, cy + 215, S.GOOD)
    # one coherent system
    if stage >= 2:
        k = seg(t, 0.0, 0.6) if stage == 2 else 1.0
        dashed_round_rect(d, (x0 + 10, cy - 150, x1 - 10, cy + 250), S.GOOD, frac=k)
        if k > 0.5:
            ux, uy = (x0 + x1) / 2, y0 + 30
            d.ellipse((ux - 22, uy - 22, ux + 22, uy + 22), fill=S.TEXT)
            d.pieslice((ux - 42, uy + 24, ux + 42, uy + 100), 180, 360, fill=S.TEXT)
            ctext(d, ux + 330, uy - 6, "User sees ONE system", S.font("bold", 36), S.GOOD)
    msg = ["Independent computers, each with its OWN memory (no shared memory)",
           "They talk by MESSAGE PASSING over the network",
           "To the user it looks like a single coherent system",
           "One computer fails -> the system keeps working (resiliency)"][max(0, min(3, stage))]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def parallel_vs_distributed(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    mid = (x0 + x1) // 2
    L = (x0, y0, mid - 20, y1 - 70)
    R = (mid + 20, y0, x1, y1 - 70)
    for pi, (a, b, c, e) in enumerate((L, R)):
        show = stage >= 2 or stage == pi
        k = 1.0 if (stage >= 2 or stage != pi) else seg(t, 0.0, 0.5)
        d.rounded_rectangle((a, b, c, e), 26, fill=S.CARD, outline=S.LINE, width=2)
        ctext(d, (a + c) / 2, b + 20, "PARALLEL: one computer" if pi == 0 else "DISTRIBUTED: many computers",
              S.font("bold", 34), S.ACCENT if pi == 0 else S.ACCENT_2)
        if not show and stage < pi:
            ctext(d, (a + c) / 2, (b + e) / 2 - 50, "?", S.font("display", 120), S.LINE)
            continue
        cx = (a + c) / 2
        if pi == 0:
            d.rounded_rectangle((a + 40, b + 90, c - 40, e - 30), 22, outline=mix(S.CARD, S.ACCENT, k), width=4)
            by = b + 330
            d.line((a + 80, by, c - 80, by), fill=mix(S.CARD, S.TEXT, k), width=8)
            d.text((c - 140, by + 12), "BUS", font=S.font("bold", 26), fill=S.MUTED)
            pw = (c - a - 160 - 3 * 24) / 4
            for i in range(4):
                px = a + 80 + i * (pw + 24)
                kk = 1.0 if k >= 1 else seg(k, i * 0.15, i * 0.15 + 0.4)
                if kk > 0:
                    box(d, (px, b + 150, px + pw, b + 270), f"P{i + 1}", fill=S.CARD_2, outline=S.ACCENT, size=36)
                    d.line((px + pw / 2, b + 270, px + pw / 2, by), fill=S.LINE, width=4)
            if k > 0.6:
                box(d, (cx - 200, by + 60, cx + 200, by + 150), "Shared Memory", fill=S.CARD_2, outline=S.ACCENT_2,
                    size=34)
                d.line((cx, by, cx, by + 60), fill=S.LINE, width=4)
                if stage == 0:
                    ph = (t * 3) % 1.0
                    d.ellipse((a + 80 + (c - a - 160) * ph - 12, by - 12, a + 80 + (c - a - 160) * ph + 12, by + 12),
                              fill=S.ACCENT)
        else:
            pts = [(a + 140, b + 170), (c - 140, b + 170), (a + 140, e - 150), (c - 140, e - 150)]
            (ax_, ay_), (bx_, _), (_, cy_) = pts[0], pts[1], pts[2]
            segs = [((ax_ + 80, ay_ - 20), (bx_ - 80, ay_ - 20)),          # top
                    ((ax_ + 80, cy_ - 20), (bx_ - 80, cy_ - 20)),          # bottom
                    ((ax_, ay_ + 90), (ax_, cy_ - 80)),                    # left
                    ((bx_, ay_ + 90), (bx_, cy_ - 80))]                    # right
            if k > 0.5:
                for (p1, p2) in segs:
                    d.line((*p1, *p2), fill=mix(S.CARD, S.ACCENT_2, k), width=5)
            for i, (px, py) in enumerate(pts):
                kk = 1.0 if k >= 1 else pop(seg(k, i * 0.15, i * 0.15 + 0.4))
                computer(d, px, py - 20, kk * 0.8, f"PC {i + 1}")
            if stage >= 1 and k > 0.5:
                for li, (p1, p2) in enumerate(segs):
                    ph = (t * 2 + li * 0.25) % 1.0
                    envelope(d, p1[0] + (p2[0] - p1[0]) * ph, p1[1] + (p2[1] - p1[1]) * ph, S.ACCENT)
            ctext(d, cx, (b + e) / 2 - 10, "network", S.font("semibold", 28), S.MUTED)
    msg = ["Processors talk through a BUS and share memory", "Computers talk by MESSAGE PASSING, no shared memory",
           "Parallel = speed  •  Distributed = scalability, fault tolerance, sharing"][max(0, min(2, stage))]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def wora(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    f_small = S.font("medium", 28)
    if stage == 0:
        ys = y0 + 150
        a1, a2, a3, a4 = seg(t, 0, .15), seg(t, .15, .35), seg(t, .35, .55), seg(t, .6, .9)
        if a1 > 0:
            box(d, scaled(x0 + 190, ys, 300, 110, pop(a1)), "program.cpp", sub="C++ source", fill=S.CARD_2,
                outline=S.ACCENT, size=36)
        if a2 > 0:
            arrow(d, x0 + 345, ys, x0 + 345 + 120 * a2, ys, S.LINE)
            box(d, scaled(x0 + 640, ys, 330, 110, pop(a2)), "Windows compiler", fill=S.CARD_2, size=34)
        if a3 > 0:
            arrow(d, x0 + 810, ys, x0 + 810 + 120 * a3, ys, S.LINE)
            box(d, scaled(x0 + 1150, ys, 330, 110, pop(a3)), "Windows machine code", fill=S.CARD_2,
                outline=S.GOOD, size=32)
            if a3 >= 1:
                ctext(d, x0 + 1150, ys + 70, "runs on Windows ✓".replace("✓", ""), f_small, S.GOOD)
        if a4 > 0:
            yl = ys + 300
            arrow(d, x0 + 1150, ys + 110, x0 + 1150, ys + 110 + 110 * a4, S.BAD)
            box(d, scaled(x0 + 1150, yl, 330, 110, pop(a4)), "Linux?", fill=S.CARD_2, outline=S.BAD, size=40)
            if a4 > 0.6:
                d.line((x0 + 1010, yl - 40, x0 + 1290, yl + 40), fill=S.BAD, width=8)
                d.text((x0 + 20, yl - 30), "Does not run → recompile with a Linux compiler", font=S.font("bold", 38),
                       fill=S.BAD)
                d.text((x0 + 20, yl + 24), "(and sometimes you must change the code)", font=f_small, fill=S.MUTED)
    else:
        ys = y0 + 110
        a1, a2, a3, a4 = seg(t, 0, .15), seg(t, .15, .3), seg(t, .3, .5), seg(t, .5, .9)
        if a1 > 0:
            box(d, scaled(x0 + 170, ys, 290, 110, pop(a1)), "Hello.java", sub="source code", fill=S.CARD_2,
                outline=S.ACCENT, size=36)
        if a2 > 0:
            arrow(d, x0 + 320, ys, x0 + 320 + 110 * a2, ys, S.LINE)
            box(d, scaled(x0 + 590, ys, 260, 110, pop(a2)), "javac", sub="compiler", fill=S.CARD_2, size=40)
        if a3 > 0:
            arrow(d, x0 + 725, ys, x0 + 725 + 110 * a3, ys, S.LINE)
            box(d, scaled(x0 + 1010, ys, 300, 110, pop(a3)), "Hello.class", sub="bytecode", fill=S.CARD_2,
                outline=S.ACCENT_2, size=36)
        oss = ["Windows", "Linux", "Mac"]
        for i, osn in enumerate(oss):
            k = seg(a4, i * 0.2, i * 0.2 + 0.5)
            if k <= 0:
                continue
            xj = x0 + 230 + i * ((x1 - x0 - 460) / 2)
            yj = ys + 310
            arrow(d, x0 + 1010, ys + 58, x0 + 1010 + (xj - x0 - 1010) * k, ys + 58 + (yj - 60 - ys - 58) * k,
                  S.ACCENT_2, width=5)
            box(d, scaled(xj, yj, 300, 100, pop(k)), f"JVM for {osn}", fill=S.CARD_2, outline=S.ACCENT_2, size=34)
            if k >= 1:
                box(d, (xj - 150, yj + 80, xj + 150, yj + 150), f"{osn} ✓".replace(" ✓", ""), sub="runs ✓".replace(" ✓", ""),
                    fill=mix(S.CARD, S.GOOD, 0.35), size=30)
        if a4 >= 1:
            ctext(d, (x0 + x1) / 2, y1 - 60, "Write Once, Run Anywhere: the SAME bytecode runs on every JVM",
                  S.font("bold", 36), S.GOOD)


def layers(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    items = s.get("items", [])
    n = max(1, len(items))
    gap = 14
    lh = min(120, (y1 - y0 - 40 - gap * (n - 1)) / n)
    w0 = min(1300, x1 - x0 - 100)
    cx = (x0 + x1) / 2
    for i, it in enumerate(items):
        if i > stage:
            break
        yb = y1 - 20 - i * (lh + gap)
        k = 1.0 if i < stage else seg(t, 0, 0.5)
        drop = (1 - k) * 220
        w = w0 - i * 90
        on = i == stage
        lab = it.get("label", "") if isinstance(it, dict) else str(it)
        sub = it.get("sub") if isinstance(it, dict) else None
        col = [S.ACCENT, S.ACCENT_2, S.GOOD][i % 3]
        box(d, (cx - w / 2, yb - lh - drop, cx + w / 2, yb - drop), lab, sub=sub,
            fill=mix(S.CARD, col, 0.35 if on else 0.15), outline=col if on else S.LINE, size=36)


def cycle(d, area, s, stage, t):
    import math
    x0, y0, x1, y1 = area
    items = s.get("items", [])
    n = max(1, len(items))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 10
    R = min((y1 - y0) / 2 - 90, 330)
    bw, bh = 360, 150
    rx = (x1 - x0) / 2 - bw / 2 - 20
    d.ellipse((cx - rx, cy - R, cx + rx, cy + R), outline=S.LINE, width=6)
    # moving arc dot from previous item to current
    def pos(i):
        a = -math.pi / 2 + 2 * math.pi * i / n
        return cx + rx * math.cos(a), cy + R * math.sin(a)
    if stage > 0:
        u = seg(t, 0, 0.45)
        a0 = -math.pi / 2 + 2 * math.pi * (stage - 1) / n
        a1 = -math.pi / 2 + 2 * math.pi * stage / n
        for j in range(0, 21):
            aa = a0 + (a1 - a0) * u * j / 20
            px, py = cx + rx * math.cos(aa), cy + R * math.sin(aa)
            d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=S.ACCENT)
    if s.get("center"):
        box(d, (cx - 200, cy - 70, cx + 200, cy + 70), s["center"], fill=S.CARD_2, outline=S.ACCENT_2, size=36)
    for i, it in enumerate(items):
        px, py = pos(i)
        lab = it.get("label", "") if isinstance(it, dict) else str(it)
        sub = it.get("sub") if isinstance(it, dict) else None
        if i < stage or (i == stage and seg(t, 0.35, 0.8) > 0):
            k = 1.0 if i < stage else pop(seg(t, 0.35, 0.85))
            on = i == stage
            box(d, scaled(px, py, bw, bh, k), lab, sub=sub if k > 0.9 else None,
                fill=mix(S.CARD, S.ACCENT, 0.3) if on else S.CARD_2, outline=S.ACCENT if on else S.LINE, size=38)
        else:
            d.ellipse((px - 16, py - 16, px + 16, py + 16), outline=S.LINE, width=4, fill=S.BG_BOTTOM)


def categories(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    groups = s.get("groups", [])
    n = max(1, len(groups))
    gap = 30
    cw = (x1 - x0 - gap * (n - 1)) / n
    for gi, g in enumerate(groups):
        if gi > stage:
            continue
        xa = x0 + gi * (cw + gap)
        on = gi == stage
        col = [S.ACCENT, S.ACCENT_2, S.GOOD][gi % 3]
        hk = 1.0 if gi < stage else seg(t, 0, 0.25)
        d.rounded_rectangle((xa, y0 + 10, xa + cw, y1 - 10), 24, fill=S.CARD, outline=col if on else S.LINE,
                            width=4 if on else 2)
        box(d, (xa + 16, y0 + 26, xa + cw - 16, y0 + 116), g.get("title", ""), fill=mix(S.CARD, col, 0.35 * hk + 0.05),
            size=36, radius=16)
        its = g.get("items", [])
        m = max(1, len(its))
        ih = min(130, (y1 - y0 - 170 - 16 * (m - 1)) / m)
        for ii, it in enumerate(its):
            st_ = 0.15 + ii * (0.6 / m)
            k = 1.0 if gi < stage else seg(t, st_, st_ + 0.22)
            if k <= 0:
                continue
            lab = it.get("label", "") if isinstance(it, dict) else str(it)
            sub = it.get("sub") if isinstance(it, dict) else None
            yy = y0 + 140 + ii * (ih + 16) + (1 - k) * 40
            box(d, (xa + 16, yy, xa + cw - 16, yy + ih), lab, sub=sub, fill=mix(S.CARD, S.CARD_2, k),
                text=mix(S.CARD, S.TEXT, k), size=38, radius=14)


def _msg(d, x, y, label, col):
    """Moving message: envelope + its label above."""
    envelope(d, x, y, col)
    f = S.font("bold", 24)
    w = f.getlength(label) + 18
    d.rounded_rectangle((x - w / 2, y - 52, x + w / 2, y - 22), 8, fill=S.BG_BOTTOM)
    d.text((x - f.getlength(label) / 2, y - 50), label, font=f, fill=col)


def commit_2pc(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    cy = y0 + 90
    n = 3
    pys = y0 + 470
    pxs = [x0 + (x1 - x0) * (i + 0.5) / n for i in range(n)]
    crashed = stage >= 3 and t > 0.15
    # links
    for px in pxs:
        d.line((cx, cy + 60, px, pys - 70), fill=S.LINE, width=3)
    box(d, (cx - 190, cy - 60, cx + 190, cy + 60), "Coordinator", fill=S.CARD_2,
        outline=S.BAD if crashed else S.ACCENT, size=40)
    if crashed:
        d.line((cx - 60, cy - 45, cx + 60, cy + 45), fill=S.BAD, width=12)
        d.line((cx - 60, cy + 45, cx + 60, cy - 45), fill=S.BAD, width=12)
    k = seg(t, 0.1, 0.75)
    for i, px in enumerate(pxs):
        state = ""
        col = S.LINE
        if stage == 1 and k >= 1 or stage >= 2:
            state, col = "voted COMMIT", S.ACCENT_2
        if stage == 2 and k >= 1:
            state, col = "COMMITTED", S.GOOD
        if stage >= 3 and crashed:
            state, col = "BLOCKED: waiting...", S.BAD
        box(d, (px - 170, pys - 70, px + 170, pys + 70), f"Participant {i + 1}", fill=S.CARD_2, outline=col, size=34)
        if state:
            ctext(d, px, pys + 84, state, S.font("bold", 32), col)
        # messages
        if stage in (0, 2) and 0 < k < 1:
            mx, my = cx + (px - cx) * k, (cy + 60) + (pys - 70 - cy - 60) * k
            _msg(d, mx, my, "VOTE_REQUEST" if stage == 0 else "GLOBAL_COMMIT", S.ACCENT if stage == 0 else S.GOOD)
        if stage == 1 and 0 < k < 1:
            mx, my = px + (cx - px) * k, (pys - 70) + (cy + 60 - pys + 70) * k
            _msg(d, mx, my, "VOTE_COMMIT", S.ACCENT_2)
    msg = ["Phase 1 (voting): coordinator sends VOTE_REQUEST to all participants",
           "Each participant replies VOTE_COMMIT (or VOTE_ABORT if it cannot commit)",
           "Phase 2 (decision): all voted commit → GLOBAL_COMMIT (one abort → GLOBAL_ABORT)",
           "Coordinator crashes → participants cannot decide and BLOCK (so 2PC = blocking)"][max(0, min(3, stage))]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 32), fill=S.BAD if stage == 3 else S.MUTED)


def reliable_multicast(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    sx, sy = x0 + 230, (y0 + y1) / 2 - 30
    # sender + history buffer
    box(d, (sx - 190, sy - 230, sx + 190, sy - 130), "Sender", fill=S.CARD_2, outline=S.ACCENT, size=40)
    d.text((sx - 180, sy - 105), "History buffer", font=S.font("semibold", 28), fill=S.MUTED)
    for j, num in enumerate((22, 23, 24, 25)):
        yy = sy - 60 + j * 70
        hot = stage == 2 and num == 24
        box(d, (sx - 180, yy, sx + 180, yy + 58), f"message #{num}", fill=mix(S.CARD, S.ACCENT, 0.4) if hot else S.CARD,
            size=28, radius=10)
    rx = x1 - 260
    rys = [sy - 180, sy + 40, sy + 260]
    k = seg(t, 0.1, 0.75)
    for i, ry in enumerate(rys):
        last = "received #25"
        col = S.GOOD
        if i == 2:
            last, col = "has #23 → expecting #24!", S.BAD
            if stage == 2 and k >= 1:
                last, col = "got #24 and #25", S.GOOD
        if stage == 0 and k < 1:
            last, col = ("has #24" if i < 2 else "has #23"), S.LINE
        box(d, (rx - 230, ry - 70, rx + 230, ry + 10), f"Receiver {i + 1}", fill=S.CARD_2, outline=col, size=34)
        ctext(d, rx, ry + 18, last, S.font("bold", 30), col if col != S.LINE else S.MUTED)
        d.line((sx + 190, sy - 180, rx - 230, ry), fill=S.LINE, width=3)
        if stage == 0 and 0 < k < 1:
            _msg(d, sx + 190 + (rx - 230 - sx - 190) * k, sy - 180 + (ry - sy + 180) * k, "#25", S.ACCENT)
    if stage == 1 and 0 < k < 1:
        _msg(d, rx - 230 + (sx + 190 - rx + 230) * k, rys[2] + (sy - 180 - rys[2]) * k, "NACK: missing #24", S.BAD)
    if stage == 2 and 0 < k < 1:
        _msg(d, sx + 190 + (rx - 230 - sx - 190) * k, sy - 180 + (rys[2] - sy + 180) * k, "#24 (again)", S.GOOD)
    msg = ["Each message has a sequence number and is kept in the sender's history buffer",
           "Receiver 3 sees #25 but never got #24 → sends a negative acknowledgment",
           "Sender retransmits #24 from its history buffer → everyone has every message"][max(0, min(2, stage))]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 32), fill=S.MUTED)


def recovery(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    n = 6
    bw, gap = 200, 40
    lx0 = x0 + 40
    yy = y0 + 230
    xs = [lx0 + i * (bw + gap) for i in range(n)]
    labels = ["S1", "S2", "S3", "S4", "S5", "ERROR"]
    for i, lab in enumerate(labels):
        err = i == n - 1
        good_back = stage == 0 and i == 3 and seg(t, 0.5, 0.8) > 0
        box(d, (xs[i], yy, xs[i] + bw, yy + 120), lab, fill=mix(S.CARD, S.BAD, 0.45) if err else
            (mix(S.CARD, S.GOOD, 0.4) if good_back else S.CARD_2), outline=S.BAD if err else S.LINE, size=40)
        if i < n - 1:
            arrow(d, xs[i] + bw + 4, yy + 60, xs[i + 1] - 6, yy + 60, S.LINE, width=4, head=12)
    # checkpoint flag on S4
    fx = xs[3] + bw / 2
    d.line((fx, yy - 90, fx, yy - 4), fill=S.ACCENT, width=6)
    d.polygon([(fx, yy - 90), (fx + 70, yy - 70), (fx, yy - 50)], fill=S.ACCENT)
    d.text((fx - 80, yy - 140), "checkpoint", font=S.font("bold", 30), fill=S.ACCENT)
    ex = xs[5] + bw / 2
    if stage == 0:
        k = seg(t, 0.1, 0.6)
        if k > 0:      # dotted arc going back under the line
            pts = []
            import math
            for j in range(31):
                u = j / 30 * k
                px = ex + (fx - ex) * u
                py = yy + 130 + math.sin(u * math.pi) * 150
                pts.append((px, py))
            for (ax_, ay_), (bx_, by_) in zip(pts, pts[1:]):
                d.line((ax_, ay_, bx_, by_), fill=S.GOOD, width=7)
        d.text((x0 + 10, y1 - 50), "BACKWARD: go back to the last checkpoint (S4) and continue — general but costly",
               font=S.font("medium", 32), fill=S.MUTED)
    else:
        k = seg(t, 0.1, 0.6)
        nx = ex - 120
        ny = yy + 210
        if k > 0:
            arrow(d, ex, yy + 124, ex + (nx - ex) * k * 0 + 0, yy + 124 + (ny - yy - 130) * k, S.GOOD, width=7, head=18)
        if k >= 1:
            box(d, (nx - 60, ny, nx + 260, ny + 120), "New correct state", fill=mix(S.CARD, S.GOOD, 0.4), outline=S.GOOD,
                size=34)
        d.text((x0 + 10, y1 - 50), "FORWARD: jump to a NEW correct state — low overhead, but errors must be known in advance",
               font=S.font("medium", 32), fill=S.MUTED)


def _class_card(d, x, y, w, cls, fields, methods, k=1.0, col=None):
    col = col or S.ACCENT
    fh = 46
    h = 90 + fh * (len(fields) + len(methods)) + 30
    d.rounded_rectangle((x, y, x + w, y + h), 20, fill=S.CARD_2, outline=mix(S.CARD, col, k), width=4)
    d.rounded_rectangle((x, y, x + w, y + 76), 20, fill=mix(S.CARD, col, k))
    ctext(d, x + w / 2, y + 16, f"class {cls}", S.font("bold", 38), S.on_accent())
    yy = y + 94
    mf = S.font("mono", 28)
    for f_ in fields:
        d.text((x + 24, yy), f_, font=mf, fill=S.TEXT)
        yy += fh
    d.line((x + 16, yy + 4, x + w - 16, yy + 4), fill=S.LINE, width=2)
    yy += 14
    for m_ in methods:
        d.text((x + 24, yy), m_, font=mf, fill=S.ACCENT_2)
        yy += fh
    return h


def class_objects(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    cls = s.get("cls", "Student")
    fields = s.get("fields", ["- name : String", "- rollNo : int"])
    methods = s.get("methods", ["+ setName()", "+ getRollNo()", "+ print()"])
    objs = s.get("objects", [{"name": "s1", "values": ["ali", "15"]}, {"name": "s2", "values": ["not set", "100"]},
                             {"name": "s3", "values": ["usman", "20"]}])
    cw = 520
    cx = x0 + 40
    cy = y0 + 40
    k0 = 1.0 if stage > 0 else seg(t, 0, 0.4)
    h = _class_card(d, cx, cy, cw, cls, fields, methods, k0)
    d.text((cx, cy + h + 16), "blueprint on paper (no memory used)", font=S.font("medium", 30), fill=S.MUTED)
    if stage == 0:
        return
    ox = x1 - 560
    for i, o in enumerate(objs):
        k = seg(t, 0.1 + i * 0.22, 0.4 + i * 0.22)
        if k <= 0:
            continue
        oy = y0 + 20 + i * 210
        sx_, sy_ = cx + cw + 10, cy + 60
        if k < 1:
            arrow(d, sx_, sy_, sx_ + (ox - 20 - sx_) * k, sy_ + (oy + 80 - sy_) * k, S.ACCENT, width=5)
        else:
            arrow(d, sx_, sy_, ox - 20, oy + 80, mix(S.BG_BOTTOM, S.ACCENT, 0.5), width=4)
        bx = scaled(ox + 270, oy + 85, 540, 170, pop(k))
        d.rounded_rectangle(bx, 20, fill=S.CARD, outline=S.GOOD, width=4)
        if k > 0.6:
            d.text((bx[0] + 24, bx[1] + 14), f"{o['name']} = new {cls}(...)", font=S.font("bold", 32), fill=S.GOOD)
            for j, (fn, v) in enumerate(zip(fields, o["values"])):
                nm = fn.split(":")[0].replace("-", "").replace("+", "").strip()
                d.text((bx[0] + 24, bx[1] + 62 + j * 44), f"{nm} = {v}", font=S.font("medium", 30), fill=S.TEXT)
    if stage >= 1 and t > 0.8:
        d.text((x0 + 10, y1 - 50), "Objects live on the HEAP, created with new; each has its own copy of the fields",
               font=S.font("medium", 32), fill=S.MUTED)


def static_counter(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    cls = s.get("cls", "Student")
    var = s.get("counter", "countStudents")
    # class box with the shared static variable
    cx0, cy0 = x0 + 40, y0 + 60
    d.rounded_rectangle((cx0, cy0, cx0 + 600, cy0 + 300), 22, fill=S.CARD_2, outline=S.ACCENT, width=4)
    d.rounded_rectangle((cx0, cy0, cx0 + 600, cy0 + 76), 22, fill=S.ACCENT)
    ctext(d, cx0 + 300, cy0 + 16, f"class {cls}", S.font("bold", 38), S.on_accent())
    d.text((cx0 + 30, cy0 + 100), f"static {var}", font=S.font("bold", 34), fill=S.TEXT)
    d.text((cx0 + 30, cy0 + 146), "ONE copy, shared by all objects", font=S.font("medium", 28), fill=S.MUTED)
    k = seg(t, 0.15, 0.6)
    counts = {0: (0, 1), 1: (1, 2), 2: (2, 1)}[max(0, min(2, stage))]
    val = counts[1] if k >= 0.5 else counts[0]
    d.rounded_rectangle((cx0 + 210, cy0 + 196, cx0 + 390, cy0 + 286), 18, fill=mix(S.CARD, S.GOOD, 0.5 if k > 0.4 else 0.2))
    ctext(d, cx0 + 300, cy0 + 196, str(val), S.font("display", 72), S.TEXT)
    # objects
    ox = x1 - 620
    show1 = True
    gone = stage == 2 and k > 0.5
    for i, (nm, vals) in enumerate((("s1", "ali, 15"), ("s2", "usman, 49"))):
        if i == 1 and stage == 0:
            continue
        kk = 1.0 if (stage > i) else seg(t, 0.1, 0.45)
        oy = y0 + 40 + i * 260
        if i == 0 and gone:
            d.rounded_rectangle((ox, oy, ox + 560, oy + 180), 20, outline=S.LINE, width=3)
            ctext(d, ox + 280, oy + 60, "reclaimed by GC", S.font("bold", 34), S.MUTED)
            continue
        bx = scaled(ox + 280, oy + 90, 560, 180, pop(kk))
        dying = i == 0 and stage == 2
        d.rounded_rectangle(bx, 20, fill=mix(S.CARD, S.BAD, 0.35) if dying else S.CARD, outline=S.BAD if dying else S.GOOD,
                            width=4)
        if kk > 0.6:
            d.text((bx[0] + 24, bx[1] + 18), f"{nm} = new {cls}(\"{vals.split(',')[0]}\", ...)", font=S.font("bold", 30),
                   fill=S.TEXT)
            d.text((bx[0] + 24, bx[1] + 70), f"constructor: {var} += 1", font=S.font("medium", 28), fill=S.GOOD)
            if dying:
                d.text((bx[0] + 24, bx[1] + 116), f"{nm} = null; System.gc();  → finalize(): {var} -= 1",
                       font=S.font("medium", 26), fill=S.BAD)
        arrow(d, ox - 10, oy + 90, cx0 + 610, cy0 + 240, mix(S.BG_BOTTOM, S.ACCENT_2, 0.7), width=4)
    msg = ["Every constructor adds 1 to the shared static counter",
           "Second object → the SAME counter becomes 2 (not a separate copy)",
           "No reference left → garbage collector MAY reclaim it; finalize() subtracts 1 (no guarantee when)"][
        max(0, min(2, stage))]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 32), fill=S.MUTED)


def ability_job_fit(d, area, s, stage, t):
    x0, y0, x1, y1 = area
    stage = max(0, min(2, stage))
    req = 0.6
    abil = [0.62, 0.28, 0.95][stage]
    prev = [0.62, 0.62, 0.28][stage]
    k = seg(t, 0.05, 0.5)
    a = prev + (abil - prev) * k if stage else abil * seg(t, 0.0, 0.4)
    r = req * (seg(t, 0.0, 0.4) if stage == 0 else 1.0)
    base = y1 - 140
    hmax = base - (y0 + 60)
    bw = 200
    cols = [(x0 + 120, "EMPLOYEE", "ability", S.ACCENT_2, a), (x0 + 420, "JOB", "requirement", S.ACCENT, r)]
    d.line((x0 + 60, base, x0 + 700, base), fill=S.LINE, width=4)
    for x, t1, t2, c, v in cols:
        h = int(hmax * v)
        if h > 4:
            d.rounded_rectangle((x, base - h, x + bw, base), 14, fill=c)
        ctext(d, x + bw / 2, base + 14, t1, S.font("bold", 34), S.TEXT)
        ctext(d, x + bw / 2, base + 56, t2, S.font("medium", 30), S.MUTED)
    # requirement line across both bars
    ry = base - int(hmax * r)
    for xx in range(x0 + 90, x0 + 660, 28):
        d.line((xx, ry, xx + 14, ry), fill=S.ACCENT, width=3)
    # verdict card
    titles = ["HIGH FIT", "POOR FIT: ability too low", "POOR FIT: ability far too high"]
    lines = [["Employee performance is enhanced", "Performance depends on BOTH, together"],
             ["Employee is likely to fail", "Fix: select, place, or train"],
             ["Performance adequate, but", "inefficiency + lower satisfaction"]]
    good = [S.GOOD, S.BAD, S.ACCENT_2][stage]
    kv = seg(t, 0.45, 0.75)
    if kv > 0:
        cx0, cy0 = x0 + 800, y0 + 120
        bx = scaled(cx0 + 420, cy0 + 170, 840, 340, pop(kv))
        d.rounded_rectangle(bx, 24, fill=mix(S.CARD, good, 0.22), outline=good, width=5)
        if kv > 0.6:
            d.text((bx[0] + 36, bx[1] + 34), titles[stage], font=S.font("bold", 46), fill=good)
            for i, ln in enumerate(lines[stage]):
                d.text((bx[0] + 36, bx[1] + 130 + i * 70), ln, font=S.font("medium", 38), fill=S.TEXT)



# ---------- Week 5 (CS621): data distributions & dynamic load balancing schemes ----------
def _pcols():
    return [S.ACCENT, S.ACCENT_2, S.GOOD, (245, 158, 11)]


def array_distribution(d, area, s, stage, t):
    """16 blocks whose work grows to the right (like a triangular matrix) are mapped onto 4 processes.
    0 block (contiguous) → last process overloaded, 1 block-cyclic (round robin) → balanced,
    2 randomized blocks → balanced too."""
    x0, y0, x1, y1 = area
    nb, npr = 16, 4
    work = list(range(1, nb + 1))
    rnd = [2, 0, 3, 1, 1, 3, 0, 2, 3, 2, 1, 0, 0, 1, 2, 3]
    owner = [[i // (nb // npr) for i in range(nb)], [i % npr for i in range(nb)], rnd][max(0, min(2, stage))]
    cols = _pcols()
    title = ["Block distribution: each process gets ONE contiguous block",
             "Block-cyclic: many blocks, given out round-robin (wraparound)",
             "Randomized blocks: blocks given out uniformly at random"][max(0, min(2, stage))]
    d.text((x0 + 10, y0 + 6), title, font=S.font("medium", 36), fill=S.MUTED)
    # the array: one cell per block, bar = work in that block
    cw = (x1 - x0 - 40) / nb
    base = y0 + 360
    unit = 13
    fill_k = seg(t, 0.05, 0.7)
    for i in range(nb):
        cx = x0 + 20 + i * cw
        shown = fill_k * nb > i
        col = cols[owner[i]] if shown else S.CARD_2
        hgt = work[i] * unit
        d.rounded_rectangle((cx + 4, base - hgt, cx + cw - 4, base), 8, fill=mix(S.CARD_2, col, 0.9 if shown else 0.0))
        d.rounded_rectangle((cx + 4, base + 10, cx + cw - 4, base + 70), 8, fill=col if shown else S.CARD_2,
                            outline=S.LINE, width=2)
        if shown:
            ctext(d, cx + cw / 2, base + 22, f"P{owner[i]}", S.font("bold", 28), S.BG_BOTTOM)
    d.text((x0 + 20, base - nb * unit - 50), "work in each block grows →", font=S.font("regular", 28), fill=S.MUTED)
    # total work per process
    tot_k = seg(t, 0.7, 0.95)
    totals = [sum(work[i] for i in range(nb) if owner[i] == p) for p in range(npr)]
    by = y1 - 70
    bw = (x1 - x0 - 300) / npr
    mx = 58
    for p in range(npr):
        bx = x0 + 150 + p * bw
        L = (bw - 90) * totals[p] / mx * tot_k
        d.text((bx - 70, by - 128), f"P{p}", font=S.font("bold", 32), fill=cols[p])
        d.rounded_rectangle((bx, by - 130, bx + max(6, L), by - 90), 10, fill=cols[p])
        if tot_k > 0.9:
            d.text((bx + L + 10, by - 132), str(totals[p]), font=S.font("bold", 32), fill=S.TEXT)
    if tot_k > 0.9:
        ok = max(totals) - min(totals) <= 14
        msg = "Balanced: every process gets light AND heavy blocks" if ok else \
            "Imbalanced: P3 has 58 units of work, P0 only 10 → P0 waits idle"
        d.text((x0 + 10, y1 - 50), msg, font=S.font("bold", 34), fill=S.GOOD if ok else S.BAD)


def master_slave(d, area, s, stage, t):
    """0 idle slave takes work from the master's pool, 1 chunk scheduling (several tasks at once),
    2 many slaves → master becomes the bottleneck, 3 distributed scheme: processes exchange work directly."""
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    n = 6 if stage == 2 else 4
    sy = y1 - 190
    xs = [x0 + (x1 - x0) * (i + 0.5) / n for i in range(n)]
    my = y0 + 120
    if stage <= 2:
        # master + task pool
        box(d, (cx - 200, my - 70, cx + 200, my + 70), "Master", sub="pool of tasks", fill=S.CARD_2,
            outline=S.BAD if (stage == 2 and t > 0.3) else S.ACCENT, size=40)
        pool = 6 - (int(seg(t, 0.2, 0.8) * (3 if stage == 1 else 1)) if stage < 2 else 0)
        for j in range(max(0, pool)):
            d.rounded_rectangle((cx + 230 + j * 44, my - 30, cx + 264 + j * 44, my + 30), 6, fill=S.ACCENT_2)
        for i, x in enumerate(xs):
            d.line((cx, my + 70, x, sy - 60), fill=S.LINE, width=3)
            busy = (stage == 0 and i != 1) or stage == 1 and i != 2 or stage == 2
            if stage == 0 and i == 1 and t > 0.8:
                busy = True
            if stage == 1 and i == 2 and t > 0.8:
                busy = True
            box(d, (x - 120, sy - 60, x + 120, sy + 60), f"Slave {i + 1}", sub="busy" if busy else "idle!",
                fill=S.CARD_2, outline=S.GOOD if busy else S.ACCENT_2, size=32)
        k = seg(t, 0.15, 0.8)
        if stage in (0, 1) and 0 < k < 1:
            tx = xs[1 if stage == 0 else 2]
            for c in range(1 if stage == 0 else 3):
                px, py = cx + (tx - cx) * k + c * 40 - (40 if stage == 1 else 0), my + 70 + (sy - 130 - my) * k
                d.rounded_rectangle((px - 17, py - 22, px + 17, py + 22), 6, fill=S.ACCENT_2)
        if stage == 2:
            for i, x in enumerate(xs):
                ph = (t * 1.8 + i * 0.17) % 1.0
                _msg(d, x + (cx - x) * ph * 0.85, sy - 60 + (my + 70 - sy + 60) * ph * 0.85, "need work", S.ACCENT_2)
            if t > 0.3:
                ctext(d, cx, my - 130, "BOTTLENECK", S.font("bold", 44), S.BAD)
    else:
        # distributed: no master, processes pair up and send work to each other
        ys = (y0 + y1) / 2 - 30
        loads = [5, 1, 4, 2]
        k = seg(t, 0.2, 0.8)
        cur = [loads[0] - 2 * k, loads[1] + 2 * k, loads[2] - k, loads[3] + k]
        for i, x in enumerate(xs):
            box(d, (x - 140, ys - 70, x + 140, ys + 70), f"Process {i + 1}", sub=f"{cur[i]:.0f} tasks",
                fill=S.CARD_2, outline=S.ACCENT, size=34)
        for a, b in [(0, 1), (2, 3)]:
            xa, xb = xs[a] + 150, xs[b] - 150
            d.line((xa, ys, xb, ys), fill=S.LINE, width=4)
            if 0 < k < 1:
                d.rounded_rectangle((xa + (xb - xa) * k - 17, ys - 60, xa + (xb - xa) * k + 17, ys - 16), 6,
                                    fill=S.ACCENT_2)
        ctext(d, cx, y0 + 60, "No master: each process can SEND or RECEIVE work", S.font("bold", 38), S.TEXT)
    msg = ["Centralized: an idle slave takes work from the master's pool",
           "Chunk scheduling: a process picks up several tasks at once",
           "More and more processes → the master becomes the bottleneck",
           "Distributed scheme: processes exchange work at run time"][max(0, min(3, stage))]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.BAD if stage == 2 else S.MUTED)


# ---------- Week 6 (CS621): concurrency, memory hierarchy, latency/bandwidth, caches ----------
def concurrency(d, area, s, stage, t):
    """0 single CPU: tasks A and B interleave by context switching, 1 two CPUs: same instant,
    2 two activities update a shared balance without control → data corruption, 3 with a lock → correct."""
    x0, y0, x1, y1 = area
    ca, cb = S.ACCENT, S.ACCENT_2
    if stage <= 1:
        lx, rx = x0 + 260, x1 - 60
        rows = [("CPU", None)] if stage == 0 else [("CPU 1", "A"), ("CPU 2", "B")]
        k = seg(t, 0.05, 0.9)
        ys = [y0 + 220] if stage == 0 else [y0 + 170, y0 + 330]
        # time axis
        ay = ys[-1] + 130
        arrow(d, lx, ay, rx, ay, S.MUTED, width=4)
        d.text((rx - 300, ay + 14), "same time interval →", font=S.font("regular", 30), fill=S.MUTED)
        for (name, only), yy in zip(rows, ys):
            d.text((x0 + 20, yy + 18), name, font=S.font("bold", 38), fill=S.TEXT)
            d.rounded_rectangle((lx, yy, rx, yy + 90), 14, outline=S.LINE, width=2)
            nsl = 10
            w = (rx - lx) / nsl
            for i in range(nsl):
                if (i + 1) / nsl > k + 1e-6:
                    break
                who = only or ("A" if i % 2 == 0 else "B")
                col = ca if who == "A" else cb
                d.rounded_rectangle((lx + i * w + 3, yy + 6, lx + (i + 1) * w - 3, yy + 84), 10, fill=col)
                ctext(d, lx + i * w + w / 2, yy + 22, who, S.font("bold", 38), S.BG_BOTTOM)
        msg = ["One processor: A and B take turns (context switching) → concurrent, not simultaneous",
               "Enough free processors: A and B run at the same instant"][stage]
        d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)
        return
    # shared balance
    cx = (x0 + x1) / 2
    lock = stage == 3
    box(d, (cx - 200, y0 + 60, cx + 200, y0 + 200), None, fill=S.CARD_2, outline=S.LINE)
    k = seg(t, 0.05, 0.9)
    if not lock:
        val = 100 if k < 0.55 else 150
        steps = [("A reads 100", 0.1), ("B reads 100", 0.25), ("A writes 100+50", 0.45), ("B writes 100+50", 0.65)]
    else:
        val = 100 if k < 0.35 else (150 if k < 0.75 else 200)
        steps = [("A locks, reads 100", 0.1), ("A writes 150, unlocks", 0.3), ("B locks, reads 150", 0.55),
                 ("B writes 200, unlocks", 0.75)]
    ctext(d, cx, y0 + 78, "shared balance", S.font("medium", 30), S.MUTED)
    ctext(d, cx, y0 + 116, str(val), S.font("bold", 56), S.TEXT)
    if lock and 0.05 < k < 0.95:
        holder = "A" if k < 0.45 else "B"
        ctext(d, cx + 300, y0 + 110, f"LOCK: {holder}", S.font("bold", 36), S.GOOD)
    for j, (who, xx) in enumerate([("A", x0 + 260), ("B", x1 - 260)]):
        box(d, (xx - 170, y0 + 300, xx + 170, y0 + 400), f"Activity {who}", sub="adds +50", fill=S.CARD_2,
            outline=ca if who == "A" else cb, size=34)
        d.line((xx, y0 + 300, cx + (-120 if who == "A" else 120), y0 + 200), fill=S.LINE, width=3)
    row = {"A": 0, "B": 0}
    for i, (txt, at) in enumerate(steps):
        if k >= at:
            who = txt[0]
            d.text((x0 + 60 if who == "A" else x1 - 520, y0 + 430 + row[who] * 52), f"{i + 1}. {txt}",
                   font=S.font("medium", 32), fill=ca if who == "A" else cb)
            row[who] += 1
    if k >= 0.9:
        if lock:
            msg, col = "Synchronization (ordered, exclusive access) → 200, correct", S.GOOD
        else:
            msg, col = "No control: expected 200, got 150 → data corruption", S.BAD
        d.text((x0 + 10, y1 - 50), msg, font=S.font("bold", 34), fill=col)


def memory_pyramid(d, area, s, stage, t):
    """0 the five memory levels build from the top (fastest) down, 1 arrows: capacity & access time grow
    downwards, cost per bit grows upwards."""
    x0, y0, x1, y1 = area
    lv = [("Registers", "in the CPU, fastest"), ("Cache", "very fast, small"),
          ("Main Memory", "program data + instructions"), ("Disk Storage", "much slower, much bigger"),
          ("Archival Storage", "offline: tapes, CD-ROM jukebox")]
    cx = x0 + 540
    top_y = y0 + 10
    h = int((y1 - 150 - top_y) / 5) - 10
    cols = [S.ACCENT, mix(S.ACCENT, S.ACCENT_2, 0.25), mix(S.ACCENT, S.ACCENT_2, 0.5),
            mix(S.ACCENT, S.ACCENT_2, 0.75), S.ACCENT_2]
    for i, (name, sub) in enumerate(lv):
        a = 1.0 if stage >= 1 else seg(t, i * 0.14, i * 0.14 + 0.3)
        if a <= 0:
            continue
        hw = 170 + i * 80
        yy = top_y + i * (h + 10)
        k = pop(a)
        d.rounded_rectangle((cx - hw * k, yy, cx + hw * k, yy + h), 14, fill=mix(S.CARD_2, cols[i], 0.85))
        if a > 0.6:
            ctext(d, cx, yy + h / 2 - 40, name, S.font("bold", 38), S.BG_BOTTOM)
            ctext(d, cx, yy + h / 2 + 6, sub, S.font("medium", 26), S.BG_BOTTOM)
    if stage >= 1:
        k = seg(t, 0.05, 0.6)
        ax = [x1 - 560, x1 - 340, x1 - 120]
        labels = [("Capacity", True), ("Access time", True), ("Cost per bit", False)]
        yb, ye = top_y + 10, top_y + 5 * (h + 10) - 90
        for (lab, down), xx in zip(labels, ax):
            if down:
                arrow(d, xx, yb, xx, yb + (ye - yb) * k, S.ACCENT_2, width=8, head=26)
            else:
                arrow(d, xx, ye, xx, ye - (ye - yb) * k, S.ACCENT, width=8, head=26)
            if k > 0.5:
                ctext(d, xx, ye + 14, lab, S.font("bold", 30), S.TEXT)
                ctext(d, xx, ye + 52, "increases ↓" if down else "increases ↑", S.font("medium", 26), S.MUTED)
    msg = "Five levels: fastest & smallest at the top, slowest & biggest at the bottom" if stage == 0 else \
        "Going DOWN: more capacity, longer access time • going UP: higher cost per bit"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def fire_hose(d, area, s, stage, t):
    """0 latency: water front needs 2 s to come out after the hydrant opens, 1 bandwidth: rate of flow."""
    x0, y0, x1, y1 = area
    hy = y0 + 260
    hx0, hx1 = x0 + 260, x1 - 300
    # hydrant
    d.rounded_rectangle((x0 + 120, hy - 120, x0 + 240, hy + 160), 20, fill=S.BAD)
    d.rounded_rectangle((x0 + 100, hy - 140, x0 + 260, hy - 100), 14, fill=S.BAD)
    ctext(d, x0 + 180, hy + 175, "hydrant", S.font("medium", 28), S.MUTED)
    wide = 34 if stage == 0 else 70
    d.rounded_rectangle((hx0, hy - wide / 2 - 10, hx1, hy + wide / 2 + 10), 20, outline=S.LINE, width=4)
    water = (56, 189, 248)
    if stage == 0:
        k = seg(t, 0.05, 0.75)
        d.rounded_rectangle((hx0 + 6, hy - wide / 2, hx0 + 6 + (hx1 - hx0 - 12) * k, hy + wide / 2), 12, fill=water)
        secs = 2.0 * k
        d.text((x0 + 10, y0 + 6), f"time since hydrant opened: {secs:.1f} s", font=S.font("bold", 38), fill=S.TEXT)
        if k >= 1:
            for j in range(6):
                d.ellipse((hx1 + 20 + j * 40, hy - 14 + (j % 2) * 18, hx1 + 46 + j * 40, hy + 12 + (j % 2) * 18),
                          fill=water)
            msg, col = "LATENCY = 2 s: time from turning it on until water comes out", S.GOOD
        else:
            msg, col = "Water is still on its way...", S.MUTED
    else:
        d.rounded_rectangle((hx0 + 6, hy - wide / 2, hx1 - 6, hy + wide / 2), 14, fill=water)
        ph = (t * 3) % 1
        for j in range(14):
            xx = hx1 + 20 + ((j * 0.07 + ph) % 1) * 260
            d.ellipse((xx, hy - 30 + (j % 3) * 22, xx + 30, hy + (j % 3) * 22), fill=water)
        gal = int(5 * 6 * seg(t, 0.0, 1.0))
        d.text((x0 + 10, y0 + 6), f"water delivered: {gal} gallons", font=S.font("bold", 38), fill=S.TEXT)
        msg, col = "BANDWIDTH = 5 gallons/second: the RATE once the water flows", S.GOOD
    tip = ["Want an immediate response? → reduce latency", "Want to fight big fires? → high bandwidth"][min(stage, 1)]
    d.text((x0 + 10, y1 - 110), tip, font=S.font("medium", 32), fill=S.MUTED)
    d.text((x0 + 10, y1 - 50), msg, font=S.font("bold", 34), fill=col)


def cache_effect(d, area, s, stage, t):
    """0 no cache: every word waits 100 cycles from DRAM, 1 cache: first fetch from DRAM, repeats hit in 1 cycle,
    2 block size 4 words: one access brings 4 consecutive words."""
    x0, y0, x1, y1 = area
    cpu = (x0 + 40, y0 + 140, x0 + 330, y0 + 320)
    dram = (x1 - 330, y0 + 140, x1 - 40, y0 + 320)
    box(d, cpu, "CPU", sub="1 GHz", fill=S.CARD_2, outline=S.ACCENT, size=44)
    box(d, dram, "DRAM", sub="100 ns latency", fill=S.CARD_2, outline=S.ACCENT_2, size=44)
    cyy = (cpu[1] + cpu[3]) / 2
    if stage >= 1:
        cache = ((x0 + x1) / 2 - 150, y0 + 160, (x0 + x1) / 2 + 150, y0 + 300)
        box(d, cache, "Cache", sub="1 ns (1 cycle)", fill=S.CARD_2, outline=S.GOOD, size=40)
        d.line((cpu[2], cyy, cache[0], cyy), fill=S.LINE, width=4)
        d.line((cache[2], cyy, dram[0], cyy), fill=S.LINE, width=4)
    else:
        d.line((cpu[2], cyy, dram[0], cyy), fill=S.LINE, width=4)
    k = seg(t, 0.05, 0.95)
    if stage == 0:
        ph = 1.0 if k >= 1 else (k * 3) % 1
        x = dram[0] + (cpu[2] - dram[0]) * ph
        d.rounded_rectangle((x - 30, cyy - 22, x + 30, cyy + 22), 8, fill=S.ACCENT_2)
        d.text((x0 + 10, y0 + 400), f"CPU waiting: {int(ph * 100)} of 100 cycles", font=S.font("bold", 40),
               fill=S.BAD)
        msg = "No cache, 1-word blocks: every memory request = wait 100 cycles"
    elif stage == 1:
        hits = int(k * 12)
        if k < 0.25:
            ph = k / 0.25
            x = dram[0] + ((x0 + x1) / 2 + 150 - dram[0]) * ph
            d.rounded_rectangle((x - 30, cyy - 22, x + 30, cyy + 22), 8, fill=S.ACCENT_2)
        else:
            ph = 1.0 if k >= 1 else ((k - 0.25) * 8) % 1
            x = (x0 + x1) / 2 - 150 + (cpu[2] - (x0 + x1) / 2 + 150) * ph
            d.rounded_rectangle((x - 30, cyy - 22, x + 30, cyy + 22), 8, fill=S.GOOD)
        d.text((x0 + 10, y0 + 400), f"first fetch from DRAM, then cache hits: {max(0, hits - 2)}",
               font=S.font("bold", 40), fill=S.GOOD)
        msg = "Repeated use of the same data (temporal locality) → served by the cache"
    else:
        ph = 1.0 if k >= 1 else (k * 2) % 1
        x = dram[0] - 120 + (cpu[2] + 120 - dram[0]) * ph
        for j in range(4):
            d.rounded_rectangle((x - 100 + j * 52, cyy - 22, x - 56 + j * 52, cyy + 22), 8, fill=S.ACCENT_2)
        d.text((x0 + 10, y0 + 400), "one access = 4 consecutive words (128-bit wide bus)", font=S.font("bold", 40),
               fill=S.TEXT)
        msg = "Bigger block → more bandwidth (latency unchanged) • uses spatial locality"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


# ---------- Week 7 (CS621): topologies, switching, buses / crossbar / omega ----------
def _node(d, x, y, r, label=None, col=None, k=1.0, fs=26):
    if k <= 0:
        return
    rr = r * k
    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=S.CARD_2, outline=col or S.ACCENT, width=4)
    if label and k > 0.6:
        ctext(d, x, y - fs * 0.62, label, S.font("bold", fs), S.TEXT)


def _link(d, a, b, col=None, w=4, frac=1.0):
    if frac <= 0:
        return
    d.line((a[0], a[1], a[0] + (b[0] - a[0]) * frac, a[1] + (b[1] - a[1]) * frac), fill=col or S.LINE, width=w)


def topology(d, area, s, stage, t):
    """shape = star | mesh | hypercube | tree. Stages:
    star: 0 build, 1 all traffic through the centre (bottleneck)
    mesh: 0 linear array, 1 ring (1-D torus), 2 2-D mesh, 3 2-D torus (wraparound)
    hypercube: 0 1-D, 1 2-D, 2 3-D (binary labels), 3 distance = differing bits (000 → 101 = 2 hops)
    tree: 0 complete binary tree, 1 message goes up to the root of the smallest common subtree, 2 fat tree"""
    x0, y0, x1, y1 = area
    shape = s.get("shape", "star")
    cx, cy = (x0 + x1) / 2, (y0 + y1 - 60) / 2
    k = seg(t, 0.05, 0.6)
    msg = ""
    if shape == "star":
        n = 8
        import math
        R = min(300, (y1 - y0 - 140) / 2)
        pts = [(cx + R * math.cos(2 * math.pi * i / n), cy + R * math.sin(2 * math.pi * i / n)) for i in range(n)]
        for i, p_ in enumerate(pts):
            _link(d, (cx, cy), p_, frac=1.0 if stage else k)
        busy = stage >= 1 and t > 0.3
        _node(d, cx, cy, 70, "centre", col=S.BAD if busy else S.ACCENT_2, fs=28)
        for i, p_ in enumerate(pts):
            _node(d, p_[0], p_[1], 44, str(i + 1), k=1.0 if stage else pop(seg(t, i * 0.06, i * 0.06 + 0.3)))
        if stage >= 1:
            for j in range(4):
                ph = (t * 1.5 + j * 0.25) % 1
                a, b = pts[j], pts[(j + 4) % n]
                if ph < 0.5:
                    x, y = a[0] + (cx - a[0]) * ph * 2, a[1] + (cy - a[1]) * ph * 2
                else:
                    x, y = cx + (b[0] - cx) * (ph - 0.5) * 2, cy + (b[1] - cy) * (ph - 0.5) * 2
                envelope(d, x, y, S.ACCENT)
            msg = "Any two nodes: just 2 hops = O(1) • but the centre node is the BOTTLENECK"
        else:
            msg = "Every node is connected only to one common node at the centre (master-slave)"
    elif shape == "mesh":
        if stage <= 1:
            n = 6
            gap = (x1 - x0 - 240) / (n - 1)
            pts = [(x0 + 120 + i * gap, cy) for i in range(n)]
            for i in range(n - 1):
                _link(d, pts[i], pts[i + 1], frac=1.0 if stage else k)
            if stage == 1:
                kk = seg(t, 0.1, 0.6)
                if kk > 0:
                    yb = cy + 130
                    d.line((pts[0][0], cy + 44, pts[0][0], yb), fill=S.ACCENT_2, width=5)
                    d.line((pts[0][0], yb, pts[0][0] + (pts[-1][0] - pts[0][0]) * kk, yb), fill=S.ACCENT_2, width=5)
                    if kk >= 1:
                        d.line((pts[-1][0], yb, pts[-1][0], cy + 44), fill=S.ACCENT_2, width=5)
            for i, p_ in enumerate(pts):
                _node(d, p_[0], p_[1], 44, str(i), k=1.0 if stage else pop(seg(t, i * 0.06, i * 0.06 + 0.3)))
            msg = ["Linear array: each node has 2 neighbours (left and right)",
                   "Connect the two ends → 1-D torus, also called a RING"][stage]
        else:
            n = 4
            gap = min(150, (y1 - y0 - 260) / (n - 1))
            gx0, gy0 = cx - gap * (n - 1) / 2, cy - gap * (n - 1) / 2
            pts = [[(gx0 + c * gap, gy0 + r * gap) for c in range(n)] for r in range(n)]
            for r in range(n):
                for c in range(n):
                    if c < n - 1:
                        _link(d, pts[r][c], pts[r][c + 1])
                    if r < n - 1:
                        _link(d, pts[r][c], pts[r + 1][c])
            if stage == 3:
                kk = seg(t, 0.1, 0.6)
                off = 70
                for r in range(n):
                    a, b = pts[r][0], pts[r][-1]
                    d.arc((a[0] - off, a[1] - 34, b[0] + off, a[1] + 34), 180, 360, fill=mix(S.BG_BOTTOM, S.ACCENT_2, kk),
                          width=3)
                for c in range(n):
                    a, b = pts[0][c], pts[-1][c]
                    d.arc((a[0] - 34, a[1] - off, a[0] + 34, b[1] + off), 90, 270, fill=mix(S.BG_BOTTOM, S.ACCENT_2, kk),
                          width=3)
            for r in range(n):
                for c in range(n):
                    _node(d, pts[r][c][0], pts[r][c][1], 30, k=1.0 if stage == 3 else pop(seg(t, (r * n + c) * 0.03,
                                                                                         (r * n + c) * 0.03 + 0.3)))
            msg = ["2-D mesh: a linear array extended to two dimensions • easy to lay out in 2-D",
                   "2-D torus: wraparound links join the ends of every row and column"][stage - 2]
    elif shape == "hypercube":
        dim = min(stage, 2) + 1
        L = min(230, (y1 - y0 - 220) / 2)
        base = {0: (0, 0), 1: (L, 0), 2: (0, L), 3: (L, L)}
        off3 = (L * 0.55, -L * 0.45)
        nodes = {}
        for i in range(2 ** dim):
            b0, b1, b2 = i & 1, (i >> 1) & 1, (i >> 2) & 1
            x = cx - L / 2 + b0 * L + (b2 * off3[0] if dim == 3 else 0) - (off3[0] / 2 if dim == 3 else 0)
            y = cy - (L / 2 if dim > 1 else 0) + b1 * L + (b2 * off3[1] if dim == 3 else 0) - (off3[1] / 2 if dim == 3 else 0)
            nodes[i] = (x, y)
        path = []
        if stage == 3:
            path = [(0b000, 0b001), (0b001, 0b101)]
        kk = seg(t, 0.1, 0.6)
        for i in nodes:
            for bit in range(dim):
                j = i ^ (1 << bit)
                if j > i:
                    hot = (i, j) in path or (j, i) in path
                    newest = (bit == dim - 1 and stage < 3 and stage == dim - 1)
                    _link(d, nodes[i], nodes[j], col=S.GOOD if hot else (S.ACCENT_2 if newest else S.LINE),
                          w=8 if hot else 4, frac=kk if newest else 1.0)
        for i, (x, y) in nodes.items():
            lab = format(i, f"0{dim}b")[::-1][::-1]
            lab = "".join(str((i >> b) & 1) for b in range(dim - 1, -1, -1))
            hot = stage == 3 and i in (0b000, 0b101)
            _node(d, x, y, 46, lab, col=S.GOOD if hot else S.ACCENT, fs=26)
        msg = ["1-D hypercube: 2 nodes, addresses 0 and 1",
               "2-D: two 1-D cubes joined; neighbours differ in exactly ONE bit",
               "3-D: two 2-D cubes joined • p = 8 nodes, each has log p = 3 neighbours",
               "Distance = number of differing bits: 000 → 101 differ in 2 bits = 2 hops"][min(stage, 3)]
    elif shape == "tree":
        levels = 4
        H = (y1 - y0 - 160) / (levels - 1)
        pos = {}
        for lv in range(levels):
            cnt = 2 ** lv
            for j in range(cnt):
                pos[(lv, j)] = (x0 + 60 + (x1 - x0 - 120) * (j + 0.5) / cnt, y0 + 40 + lv * H)
        fat = stage == 2
        for (lv, j), p_ in pos.items():
            if lv < levels - 1:
                for c in (2 * j, 2 * j + 1):
                    w = (2 ** (levels - 1 - lv)) * 2 + 2 if fat else 4
                    _link(d, p_, pos[(lv + 1, c)], col=S.ACCENT_2 if fat else S.LINE, w=int(w))
        route = [(3, 1), (2, 0), (1, 0), (2, 1), (3, 2)]
        if stage == 1:
            for a, b in zip(route, route[1:]):
                _link(d, pos[a], pos[b], col=S.GOOD, w=8)
            seglen = len(route) - 1
            ph = seg(t, 0.1, 0.9) * seglen
            i = min(int(ph), seglen - 1)
            f = ph - i
            a, b = pos[route[i]], pos[route[i + 1]]
            envelope(d, a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f - 40, S.ACCENT)
        for (lv, j), p_ in pos.items():
            leaf = lv == levels - 1
            hot = stage == 1 and (lv, j) in (route[0], route[-1], route[2])
            _node(d, p_[0], p_[1], 30 if not leaf else 34, f"P{j}" if leaf else None,
                  col=S.GOOD if hot else (S.ACCENT if leaf else S.ACCENT_2), fs=24)
        msg = ["Tree: only ONE path between any pair of nodes • distance ≤ 2 log p",
               "Message goes UP to the root of the smallest subtree containing both nodes, then down",
               "Fat tree: links get fatter going up, because upper links carry more traffic"][min(stage, 2)]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def switching(d, area, s, stage, t):
    """0 circuit switching: establish → transfer → disconnect on a dedicated path,
    1 packet switching: message split into packets, store-and-forward hop by hop."""
    x0, y0, x1, y1 = area
    cy = (y0 + y1 - 60) / 2
    xs = [x0 + 120 + i * (x1 - x0 - 240) / 4 for i in range(5)]
    names = ["Station A", "Node 1", "Node 2", "Node 3", "Station B"]
    for i in range(4):
        d.line((xs[i] + 60, cy, xs[i + 1] - 60, cy), fill=S.LINE, width=5)
    if stage == 0:
        est = seg(t, 0.05, 0.3)
        xfer = seg(t, 0.35, 0.75)
        disc = seg(t, 0.8, 0.95)
        lit = 1 - disc
        if est > 0:
            xe = xs[0] + (xs[-1] - xs[0]) * est
            d.line((xs[0], cy, xe, cy), fill=mix(S.BG_BOTTOM, S.GOOD, lit), width=14)
        if 0 < xfer < 1:
            for j in range(6):
                ph = (xfer * 2 + j / 6) % 1
                d.ellipse((xs[0] + (xs[-1] - xs[0]) * ph - 10, cy - 10, xs[0] + (xs[-1] - xs[0]) * ph + 10, cy + 10),
                          fill=S.ACCENT)
        phase = "1. ESTABLISH the complete path" if xfer == 0 else ("2. TRANSFER on the dedicated path" if disc == 0
                                                                     else "3. DISCONNECT")
        d.text((x0 + 10, y0 + 10), phase, font=S.font("bold", 40), fill=S.GOOD)
        msg = "Circuit switching: complete dedicated path set up BEFORE communication starts"
    else:
        k = seg(t, 0.05, 0.95)
        npk = 3
        for j in range(npk):
            pk = max(0.0, min(1.0, k * 1.6 - j * 0.3))
            pos = pk * 4
            hop = int(pos)
            f = pos - hop
            f = max(0.0, (f - 0.35) / 0.65)       # wait (stored / buffered) at each node, then forward
            if hop >= 4:
                x = xs[4]
            else:
                x = xs[hop] + (xs[hop + 1] - xs[hop]) * ease(f)
            d.rounded_rectangle((x - 34, cy - 80 - j * 0, x + 34, cy - 36), 8, fill=[S.ACCENT, S.ACCENT_2, S.GOOD][j])
            ctext(d, x, cy - 74, f"P{j + 1}", S.font("bold", 26), S.BG_BOTTOM)
        d.text((x0 + 10, y0 + 10), "Message → packets (≈1000 octets) + control info (address)", font=S.font("bold", 36),
               fill=S.TEXT)
        msg = "Packet switching: each packet is received, stored briefly, then passed on (store and forward)"
    for i, x in enumerate(xs):
        st = i in (0, 4)
        box(d, (x - 70, cy - 32, x + 70, cy + 32), None, fill=S.CARD_2, outline=S.ACCENT_2 if st else S.LINE)
        ctext(d, x, cy + 46, names[i], S.font("semibold", 28), S.TEXT)
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def interconnect(d, area, s, stage, t):
    """0 single bus: one processor at a time (bottleneck), 1 crossbar p×m grid of switches: many simultaneous
    connections, 2 omega network (8 inputs, log p = 3 stages of 2×2 switches, perfect shuffle, self-routing)."""
    x0, y0, x1, y1 = area
    if stage == 0:
        n = 5
        by = y0 + 330
        xs = [x0 + 140 + i * (x1 - x0 - 560) / (n - 1) for i in range(n)]
        d.rounded_rectangle((x0 + 60, by - 14, x1 - 60, by + 14), 10, fill=S.LINE)
        ctext(d, (x0 + x1) / 2, by + 26, "shared BUS", S.font("bold", 30), S.MUTED)
        box(d, (x1 - 300, by + 90, x1 - 80, by + 200), "Memory", fill=S.CARD_2, outline=S.ACCENT_2, size=34)
        d.line((x1 - 190, by + 14, x1 - 190, by + 90), fill=S.LINE, width=5)
        turn = int(seg(t, 0.0, 0.999) * n * 2) % n
        for i, x in enumerate(xs):
            on = i == turn
            d.line((x, y0 + 200, x, by - 14), fill=S.GOOD if on else S.LINE, width=6 if on else 3)
            box(d, (x - 80, y0 + 110, x + 80, y0 + 200), f"P{i + 1}", sub="using bus" if on else "waiting",
                fill=S.CARD_2, outline=S.GOOD if on else S.LINE, size=32)
        msg = "Single bus: only ONE processor can use the bus at a time → bandwidth bottleneck"
    elif stage == 1:
        p, m = 4, 4
        gx0, gy0 = x0 + 330, y0 + 60
        cw = min(300, (x1 - gx0 - 160) / m)
        ch = min(118, (y1 - gy0 - 120) / p)
        for i in range(p):
            yy = gy0 + i * ch + ch / 2
            box(d, (x0 + 120, yy - 40, x0 + 280, yy + 40), f"P{i}", fill=S.CARD_2, outline=S.ACCENT, size=32)
            d.line((x0 + 280, yy, gx0 + m * cw, yy), fill=S.LINE, width=3)
        for j in range(m):
            xx = gx0 + j * cw + cw / 2
            d.line((xx, gy0, xx, gy0 + p * ch), fill=S.LINE, width=3)
            ctext(d, xx, gy0 + p * ch + 10, f"M{j}", S.font("bold", 30), S.ACCENT_2)
        conn = [(0, 2), (1, 0), (2, 3), (3, 1)]
        kk = seg(t, 0.1, 0.6)
        for i in range(p):
            for j in range(m):
                xx, yy = gx0 + j * cw + cw / 2, gy0 + i * ch + ch / 2
                on = (i, j) in conn and kk > 0.2
                r = 14 if on else 9
                d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=S.GOOD if on else S.CARD_2, outline=S.LINE, width=2)
        msg = "Crossbar: p × m grid of switches, all pairs at once (non-blocking) • cost grows as O(p²)"
    else:
        p, st = 8, 3
        colx = [x0 + 180 + c * (x1 - x0 - 400) / (st * 2) for c in range(st * 2 + 1)]
        rows = [y0 + 40 + r * (y1 - y0 - 160) / (p - 1) for r in range(p)]
        src, dst = 2, 6
        pos = src
        hot = []
        for c in range(st):
            sh = ((pos << 1) | (pos >> 2)) & 7
            bit = (dst >> (st - 1 - c)) & 1
            out = (sh & ~1) | bit
            hot.append((c, pos, sh, out))
            pos = out
        for c in range(st):
            xa, xb = colx[2 * c], colx[2 * c + 1]
            for i in range(p):
                j = ((i << 1) | (i >> 2)) & 7
                is_hot = any(h[0] == c and h[1] == i for h in hot)
                d.line((xa, rows[i], xb, rows[j]), fill=S.GOOD if is_hot else S.LINE, width=6 if is_hot else 2)
            for k2 in range(p // 2):
                yt, yb2 = rows[2 * k2] - 22, rows[2 * k2 + 1] + 22
                d.rounded_rectangle((xb, yt, colx[2 * c + 2] - 10, yb2), 10, fill=S.CARD_2, outline=S.ACCENT, width=3)
            for h in hot:
                if h[0] == c:
                    d.line((xb, rows[h[2]], colx[2 * c + 2] - 10, rows[h[3]]), fill=S.GOOD, width=6)
        for i in range(p):
            ctext(d, colx[0] - 70, rows[i] - 16, format(i, "03b"), S.font("bold", 26),
                  S.GOOD if i == src else S.TEXT)
            ctext(d, colx[-1] + 50, rows[i] - 16, format(i, "03b"), S.font("bold", 26),
                  S.GOOD if i == dst else S.TEXT)
        msg = "Omega: log p = 3 stages of 2×2 switches • perfect shuffle • route by destination bits 1-1-0"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


# ---------- Week 8 (CS621): replication & consistency models ----------
def ops_timeline(d, area, s, stage, t):
    """Process / local-copy timelines with read/write operations appearing in time order (the handout's
    consistency diagrams). s["stages"][stage] = {rows: [[name, [[pos 0..1, label, mark?], ...]], ...],
    path: [[row, op], ...] (dashed line = same process), verdict, good: true/false}."""
    x0, y0, x1, y1 = area
    st = s["stages"][max(0, min(stage, len(s["stages"]) - 1))]
    rows = st["rows"]
    n = len(rows)
    lx, rx = x0 + 190, x1 - 40
    top = y0 + 50
    gap = min(130 if n > 2 else 220, (y1 - y0 - 220) / max(1, n - 1)) if n > 1 else 0
    top = top + (60 if n == 2 else 0)
    ys = [top + i * gap + (0 if n > 1 else 120) for i in range(n)]
    d.text((rx - 140, ys[-1] + 54), "time →", font=S.font("regular", 28), fill=S.MUTED)
    pos_xy = {}
    for i, (name, ops) in enumerate(rows):
        y = ys[i]
        ctext(d, x0 + 90, y - 20, name, S.font("bold", 36), S.TEXT)
        d.line((lx, y, rx, y), fill=S.LINE, width=3)
        for j, op in enumerate(ops):
            pos, label = op[0], op[1]
            mark = op[2] if len(op) > 2 else ""
            x = lx + 60 + (rx - lx - 180) * pos
            a = seg(t, pos * 0.75, pos * 0.75 + 0.12)
            pos_xy[(i, j)] = (x, y, a)
            if a <= 0:
                continue
            f = S.font("bold", 32)
            w = f.getlength(label) + 36
            col = S.BAD if mark == "bad" else (S.GOOD if mark == "good" else ((245, 158, 11) if label.startswith("W") else S.ACCENT_2))
            k = pop(a)
            d.rounded_rectangle((x - w / 2 * k, y - 30 * k, x + w / 2 * k, y + 30 * k), 10, fill=S.CARD_2,
                                outline=col, width=4)
            if a > 0.5:
                ctext(d, x, y - 19, label, f, col)
    path = st.get("path") or []
    for (ra, oa), (rb, ob) in zip(path, path[1:]):
        if (ra, oa) in pos_xy and (rb, ob) in pos_xy:
            xa, ya, aa = pos_xy[(ra, oa)]
            xb, yb, ab = pos_xy[(rb, ob)]
            if ab > 0.5:
                dashed = 18
                import math
                L = math.hypot(xb - xa, yb - ya)
                for q in range(int(L // (dashed * 2)) + 1):
                    f0, f1 = q * 2 * dashed / L, min(1, (q * 2 + 1) * dashed / L)
                    if f0 < 1:
                        d.line((xa + (xb - xa) * f0, ya + 32 + (yb - ya) * f0, xa + (xb - xa) * f1,
                                ya + 32 + (yb - ya) * f1), fill=S.GOOD, width=4)
    if t >= 0.85 and st.get("verdict"):
        good = st.get("good", True)
        d.text((x0 + 10, y1 - 50), ("✓ " if good else "✗ ") + st["verdict"], font=S.font("bold", 34),
               fill=S.GOOD if good else S.BAD)


def replication(d, area, s, stage, t):
    """0 data copied from the original to replicas in other places, 1 users read from the NEAREST replica,
    2 an update at one replica must be propagated to all others (the consistency overhead)."""
    x0, y0, x1, y1 = area
    cx, cy = (x0 + x1) / 2, y0 + 120
    reps = [(x0 + 260, y0 + 360, "Lahore"), (cx, y0 + 360, "Karachi"), (x1 - 260, y0 + 360, "Dubai")]
    k = seg(t, 0.05, 0.7)
    box(d, (cx - 170, cy - 60, cx + 170, cy + 60), "Original data", sub="server", fill=S.CARD_2, outline=S.ACCENT,
        size=34)
    for i, (x, y, name) in enumerate(reps):
        a = 1.0 if stage else seg(t, 0.1 + i * 0.15, 0.4 + i * 0.15)
        d.line((cx, cy + 60, x, y - 50), fill=S.LINE, width=3)
        if stage == 0 and 0 < a < 1:
            envelope(d, cx + (x - cx) * a, cy + 60 + (y - 50 - cy - 60) * a, S.ACCENT)
        if a >= 1 or stage:
            box(d, (x - 150, y - 50, x + 150, y + 50), f"Replica: {name}", fill=S.CARD_2,
                outline=S.BAD if (stage == 2 and i == 0 and t > 0.1) else S.ACCENT_2, size=30)
    if stage == 1:
        for i, (x, y, name) in enumerate(reps):
            ux, uy = x + 200, y + 110
            d.ellipse((ux - 16, uy - 16, ux + 16, uy + 16), fill=S.TEXT)
            d.pieslice((ux - 30, uy + 18, ux + 30, uy + 72), 180, 360, fill=S.TEXT)
            if k > 0:
                d.line((ux, uy - 18, x + 40, y + 50), fill=S.GOOD, width=5)
        msg = "Users read from the replica CLOSEST to them → faster (scaling in geographical area)"
    elif stage == 2:
        src = reps[0]
        ctext(d, src[0], src[1] - 110, "update!", S.font("bold", 34), S.BAD)
        for i, (x, y, name) in enumerate(reps[1:], 1):
            ph = seg(t, 0.15, 0.85)
            if 0 < ph < 1:
                envelope(d, src[0] + (x - src[0]) * ph, src[1] + (y - src[1]) * ph, S.BAD)
        msg = "One replica changes → all others must be updated: keeping replicas consistent = overhead"
    else:
        msg = "Data is continuously copied to secondary servers (replicas)"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


# ---------- Week 9 (CS621): GPUs, code migration, VM migration ----------
def cpu_vs_gpu(d, area, s, stage, t):
    """0 CPU: few big fast cores, one long thread each • GPU: hundreds of small cores, many slow threads (throughput),
    1 CPU hands the heavy data-parallel kernel to the GPU (coprocessor) and the GPU's many cores light up."""
    x0, y0, x1, y1 = area
    mid = x0 + (x1 - x0) * 0.36
    top, bot = y0 + 70, y1 - 110
    # CPU panel
    d.rounded_rectangle((x0 + 10, top, mid - 30, bot), 24, outline=S.LINE, width=2)
    ctext(d, (x0 + mid) / 2, top + 14, "CPU  •  a few big cores", S.font("bold", 34), S.ACCENT)
    cw = (mid - x0 - 120) / 2
    ch = (bot - top - 130) / 2
    k = seg(t, 0.05, 0.9)
    for i in range(4):
        cx = x0 + 50 + (i % 2) * (cw + 20)
        cy = top + 70 + (i // 2) * (ch + 20)
        d.rounded_rectangle((cx, cy, cx + cw, cy + ch), 14, fill=S.CARD_2, outline=S.ACCENT, width=3)
        prog = min(1.0, k * 1.15)
        d.rounded_rectangle((cx + 14, cy + ch - 34, cx + 14 + (cw - 28) * prog, cy + ch - 18), 6, fill=S.ACCENT)
        ctext(d, cx + cw / 2, cy + ch / 2 - 30, "fast", S.font("bold", 30), S.TEXT)
    # GPU panel
    gx0 = mid + 10
    d.rounded_rectangle((gx0, top, x1 - 10, bot), 24, outline=S.LINE, width=2)
    ctext(d, (gx0 + x1) / 2, top + 14, "GPU  •  hundreds of small cores", S.font("bold", 34), S.ACCENT_2)
    cols, rows = 24, 10
    gw = (x1 - gx0 - 80) / cols
    gh = (bot - top - 110) / rows
    lit = k if stage >= 1 else 0.55 * k
    for r in range(rows):
        for c in range(cols):
            on = ((r * 7 + c * 13) % 100) / 100 < lit
            xx, yy = gx0 + 40 + c * gw, top + 70 + r * gh
            d.rounded_rectangle((xx + 3, yy + 3, xx + gw - 3, yy + gh - 3), 4,
                                fill=S.ACCENT_2 if on else S.CARD_2)
    if stage >= 1:
        a = seg(t, 0.0, 0.35)
        if 0 < a < 1:
            xx = mid - 40 + 80 * a
            d.rounded_rectangle((xx - 70, (top + bot) / 2 - 30, xx + 70, (top + bot) / 2 + 30), 10, fill=S.GOOD)
            ctext(d, xx, (top + bot) / 2 - 20, "kernel", S.font("bold", 28), S.BG_BOTTOM)
        msg = "CPU offloads the heavy floating-point kernel → GPU works as a parallel COPROCESSOR"
    else:
        msg = "CPU: one long thread very fast • GPU: many threads slowly = high THROUGHPUT"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def gpu_hierarchy(d, area, s, stage, t):
    """0 grid of blocks, 1 threads inside each block (own registers + local memory), 2 memories: shared per block,
    global / constant / texture for the whole grid, host (CPU) outside."""
    x0, y0, x1, y1 = area
    gx0, gy0, gx1, gy1 = x0 + 40, y0 + 40, x1 - 360, y1 - 130
    d.rounded_rectangle((gx0, gy0, gx1, gy1), 22, outline=S.ACCENT, width=4)
    d.text((gx0 + 20, gy0 + 10), "GRID (device)", font=S.font("bold", 32), fill=S.ACCENT)
    bw = (gx1 - gx0 - 90) / 2
    k = seg(t, 0.05, 0.7)
    for b in range(2):
        bx0 = gx0 + 30 + b * (bw + 30)
        by0, by1 = gy0 + 70, gy1 - (150 if stage >= 2 else 30)
        a = 1.0 if stage else pop(seg(t, b * 0.2, b * 0.2 + 0.4))
        if a <= 0:
            continue
        d.rounded_rectangle((bx0, by0, bx0 + bw * a, by1), 16, fill=S.CARD_2, outline=S.ACCENT_2, width=3)
        if a < 0.8:
            continue
        d.text((bx0 + 16, by0 + 10), f"Block ({b}, 0)", font=S.font("bold", 30), fill=S.ACCENT_2)
        if stage >= 1:
            tw = (bw - 60) / 2
            for th in range(2):
                ta = 1.0 if stage >= 2 else seg(t, 0.1 + th * 0.15, 0.4 + th * 0.15)
                if ta <= 0:
                    continue
                tx0 = bx0 + 20 + th * (tw + 20)
                ty0 = by0 + 60
                d.rounded_rectangle((tx0, ty0, tx0 + tw, by1 - 70 if stage >= 2 else by1 - 20), 12,
                                    fill=S.BG_BOTTOM, outline=S.LINE, width=2)
                ctext(d, tx0 + tw / 2, ty0 + 10, f"Thread ({th}, 0)", S.font("bold", 24), S.TEXT)
                ctext(d, tx0 + tw / 2, ty0 + 50, "registers", S.font("medium", 22), S.MUTED)
                ctext(d, tx0 + tw / 2, ty0 + 80, "local memory", S.font("medium", 22), S.MUTED)
            if stage >= 2:
                d.rounded_rectangle((bx0 + 20, by1 - 58, bx0 + bw - 20, by1 - 14), 10, fill=mix(S.CARD_2, S.GOOD, 0.35))
                ctext(d, bx0 + bw / 2, by1 - 52, "shared memory (per block)", S.font("bold", 24), S.TEXT)
    if stage >= 2:
        mems = ["Global memory", "Constant memory", "Texture memory"]
        for i, m in enumerate(mems):
            a = seg(t, 0.2 + i * 0.12, 0.45 + i * 0.12)
            if a <= 0:
                continue
            yy = gy1 - 135 + i * 42
            d.rounded_rectangle((gx0 + 30, yy, gx1 - 30, yy + 36), 8, fill=mix(S.CARD_2, S.ACCENT, 0.4 * a))
            ctext(d, (gx0 + gx1) / 2, yy + 3, m + " (whole grid)", S.font("semibold", 24), S.TEXT)
        box(d, (x1 - 310, (gy0 + gy1) / 2 - 70, x1 - 20, (gy0 + gy1) / 2 + 70), "Host", sub="CPU + its memory",
            fill=S.CARD_2, outline=S.GOOD, size=36)
        d.line((x1 - 310, (gy0 + gy1) / 2, gx1, (gy0 + gy1) / 2), fill=S.GOOD, width=4)
    msg = ["A GRID of BLOCKS • blocks map to cores (multiprocessors) on the GPU",
           "Each block runs many THREADS of the same code (SIMD / SPMD), each with its own registers",
           "Shared memory per block • global, constant & texture memory for all • host = CPU"][min(stage, 2)]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def code_migration(d, area, s, stage, t):
    """0 a process = code + resource + execution segments, 1 weak mobility: only the code moves (restarts),
    2 strong mobility: code + execution state move (continues where it stopped),
    3 dynamically configuring a client: fetch code from a repository, then invoke the server."""
    x0, y0, x1, y1 = area
    A = (x0 + 330, y0 + 260)
    B = (x1 - 330, y0 + 260)
    seg_names = [("Code segment", "the instructions"), ("Resource segment", "refs to files, printer..."),
                 ("Execution segment", "current state: stack, PC")]
    cols = [S.ACCENT, (245, 158, 11), S.ACCENT_2]
    if stage <= 2:
        for (cx, cy), name in [(A, "Machine A"), (B, "Machine B")]:
            d.rounded_rectangle((cx - 250, cy - 210, cx + 250, cy + 230), 22, outline=S.LINE, width=3)
            ctext(d, cx, cy - 200, name, S.font("bold", 32), S.MUTED)
        k = seg(t, 0.15, 0.75)
        for i, (n, sub) in enumerate(seg_names):
            yy = A[1] - 140 + i * 120
            moving = (stage == 1 and i == 0) or stage == 2
            x = A[0] + (B[0] - A[0]) * (k if moving else 0)
            if stage == 0:
                a = pop(seg(t, i * 0.15, i * 0.15 + 0.35))
            else:
                a = 1.0
            if a <= 0:
                continue
            d.rounded_rectangle((x - 215 * a, yy, x + 215 * a, yy + 96), 14, fill=mix(S.CARD_2, cols[i], 0.75))
            if a > 0.7:
                ctext(d, x, yy + 12, n, S.font("bold", 32), S.BG_BOTTOM)
                ctext(d, x, yy + 56, sub, S.font("medium", 24), S.BG_BOTTOM)
            if moving and k >= 1 and stage == 1 and i == 0:
                ctext(d, B[0], yy + 108, "starts from the beginning", S.font("bold", 26), S.GOOD)
        if stage == 2 and k >= 1:
            ctext(d, B[0], A[1] + 236, "continues where it stopped", S.font("bold", 26), S.GOOD)
        msg = ["A process has three segments (Fuggetta et al., 1998)",
               "WEAK mobility: only the code segment moves",
               "STRONG mobility: execution + resource segments move with the code"][stage]
    else:
        cl, sv, rp = (x0 + 220, y0 + 330), (x1 - 220, y0 + 330), ((x0 + x1) / 2, y0 + 90)
        box(d, (cl[0] - 160, cl[1] - 60, cl[0] + 160, cl[1] + 60), "Client", fill=S.CARD_2, outline=S.ACCENT, size=36)
        box(d, (sv[0] - 160, sv[1] - 60, sv[0] + 160, sv[1] + 60), "Server", fill=S.CARD_2, outline=S.ACCENT_2,
            size=36)
        box(d, (rp[0] - 200, rp[1] - 55, rp[0] + 200, rp[1] + 55), "Code repository", sub="client-side code",
            fill=S.CARD_2, outline=S.GOOD, size=32)
        d.line((cl[0], cl[1] - 60, rp[0] - 120, rp[1] + 55), fill=S.LINE, width=3)
        d.line((cl[0] + 160, cl[1], sv[0] - 160, sv[1]), fill=S.LINE, width=3)
        a1, a2 = seg(t, 0.1, 0.45), seg(t, 0.55, 0.9)
        if 0 < a1 < 1:
            px = rp[0] - 120 + (cl[0] - rp[0] + 120) * a1
            py = rp[1] + 55 + (cl[1] - 60 - rp[1] - 55) * a1
            d.rounded_rectangle((px - 40, py - 22, px + 40, py + 22), 8, fill=S.GOOD)
        if a1 >= 1:
            ctext(d, cl[0], cl[1] + 72, "1. code downloaded + initialized", S.font("bold", 26), S.GOOD)
        if 0 < a2 < 1:
            envelope(d, cl[0] + 160 + (sv[0] - cl[0] - 320) * a2, cl[1], S.ACCENT)
        if a2 >= 1:
            ctext(d, sv[0], sv[1] + 72, "2. client invokes the server", S.font("bold", 26), S.ACCENT)
        msg = "Dynamically configuring a client: fetch the code only when binding to the server"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def vm_migration(d, area, s, stage, t):
    """Migrating a VM's memory image: 0 push pages (resend the ones modified meanwhile), 1 stop the VM, copy,
    start the new one, 2 new VM starts at once and pulls pages on demand."""
    x0, y0, x1, y1 = area
    L, R = (x0 + 340, y0 + 260), (x1 - 340, y0 + 260)
    n = 12
    k = seg(t, 0.05, 0.9)
    for (cx, cy), name in [(L, "Old machine"), (R, "New machine")]:
        d.rounded_rectangle((cx - 260, cy - 200, cx + 260, cy + 200), 22, outline=S.LINE, width=3)
        ctext(d, cx, cy - 190, name, S.font("bold", 32), S.MUTED)

    def pages(cx, cy, have, col, dirty=()):
        for i in range(n):
            xx = cx - 200 + (i % 4) * 104
            yy = cy - 120 + (i // 4) * 96
            fill = col if i in have else S.CARD_2
            if i in dirty:
                fill = S.BAD
            d.rounded_rectangle((xx, yy, xx + 88, yy + 80), 10, fill=fill, outline=S.LINE, width=2)
    if stage == 0:
        moved = set(range(int(k * n)))
        dirty = {3, 7} if 0.4 < k < 0.85 else set()
        pages(L[0], L[1], set(range(n)), S.ACCENT_2, dirty)
        pages(R[0], R[1], moved - dirty if k < 0.95 else moved, S.ACCENT_2)
        state, msg = "old VM keeps RUNNING", "PUSH pages to the new machine, resend pages modified meanwhile (red)"
    elif stage == 1:
        stopped = k > 0.05
        moved = set(range(int(seg(t, 0.15, 0.8) * n)))
        pages(L[0], L[1], set(range(n)), S.MUTED if stopped else S.ACCENT_2)
        pages(R[0], R[1], moved, S.ACCENT_2)
        state, msg = ("VM STOPPED" if k < 0.85 else "new VM started"), \
            "STOP the VM, copy the whole memory, then START the new VM"
    else:
        need = [0, 5, 9, 2, 11, 6]
        moved = set(need[:int(k * len(need))])
        pages(L[0], L[1], set(range(n)), S.ACCENT_2)
        pages(R[0], R[1], moved, S.GOOD)
        state, msg = "new VM RUNS at once", "New VM starts immediately and PULLS pages on demand"
    ctext(d, (L[0] + R[0]) / 2, L[1] - 30, state, S.font("bold", 32), S.BAD if "STOP" in state else S.GOOD)
    arrow(d, L[0] + 270, L[1] + 20, R[0] - 270, R[1] + 20, S.LINE, width=6, head=22)
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


# ---------- Week 10 (CS621): message passing modes ----------
def msg_modes(d, area, s, stage, t):
    """0 two processes with OWN memory; a message (6 parts) goes from send to the matching receive,
    1 synchronous: sender BLOCKED until the receiver has it and the ack comes back,
    2 standard send: completes once the message has been sent, sender continues,
    3 buffered send: copied into a local buffer, sender continues at once, delivered later,
    4 ready send: receiver not ready → message dropped silently."""
    x0, y0, x1, y1 = area
    A = (x0 + 260, y0 + 230)
    B = (x1 - 260, y0 + 230)
    k = seg(t, 0.05, 0.92)
    recv_ready = stage != 4
    for (cx, cy), name, sub in [(A, "Process 0", "sender"), (B, "Process 1", "receiver")]:
        d.rounded_rectangle((cx - 200, cy - 150, cx + 200, cy + 150), 22, fill=S.CARD_2, outline=S.LINE, width=3)
        ctext(d, cx, cy - 140, name, S.font("bold", 36), S.TEXT)
        ctext(d, cx, cy - 96, sub, S.font("medium", 26), S.MUTED)
        d.rounded_rectangle((cx - 150, cy + 60, cx + 150, cy + 120), 12, fill=S.BG_BOTTOM, outline=S.LINE, width=2)
        ctext(d, cx, cy + 72, "own local memory", S.font("medium", 26), S.MUTED)
    lane = A[1] - 10
    d.line((A[0] + 200, lane, B[0] - 200, lane), fill=S.LINE, width=4)
    sx, ex = A[0] + 200, B[0] - 200

    def env(f, col, label=None):
        x = sx + (ex - sx) * f
        envelope(d, x, lane, col)
        if label:
            ctext(d, x, lane - 70, label, S.font("bold", 24), col)

    status_a, status_b, col_a = "", "", S.MUTED
    if stage == 0:
        env(k, S.ACCENT)
        status_a, status_b = "send(...)", ("receive(...) ✓" if k >= 1 else "receive(...)")
        parts = ["sender address", "start address of data (sender)", "data type", "data size",
                 "receiver address", "start address for data (receiver)"]
        shown = int(seg(t, 0.0, 0.9) * len(parts) + 0.999)
        for i, ptxt in enumerate(parts[:shown]):
            d.text((x0 + 40 + (i // 3) * 760, y1 - 250 + (i % 3) * 44), f"{i + 1}. {ptxt}",
                   font=S.font("medium", 30), fill=S.TEXT)
        msg = "A message carries the data + 6 parts • every send needs a matching receive"
    elif stage == 1:
        go, ack = seg(t, 0.05, 0.5), seg(t, 0.55, 0.9)
        if 0 < go < 1:
            env(go, S.ACCENT, "message")
        if 0 < ack < 1:
            x = ex + (sx - ex) * ack
            envelope(d, x, lane + 60, S.GOOD)
            ctext(d, x, lane + 92, "ack", S.font("bold", 24), S.GOOD)
        done = ack >= 1
        status_a, col_a = ("send complete ✓", S.GOOD) if done else ("BLOCKED: waiting...", S.BAD)
        status_b = "received ✓" if go >= 1 else "receive(...)"
        msg = "Synchronous: not complete until received + ack • blocking, unbuffered, delays both"
    elif stage == 2:
        env(k, S.ACCENT)
        status_a, col_a = ("send complete ✓", S.GOOD) if k > 0.35 else ("sending...", S.MUTED)
        status_b = "received ✓" if k >= 1 else "not yet..."
        msg = "Standard send: completes once the message is SENT (maybe not yet arrived)"
    elif stage == 3:
        cp = seg(t, 0.05, 0.3)
        bx = A[0]
        d.rounded_rectangle((bx - 130, A[1] + 170, bx + 130, A[1] + 230), 12, outline=(245, 158, 11), width=3)
        ctext(d, bx, A[1] + 180, "MPI buffer", S.font("bold", 26), (245, 158, 11))
        if cp < 1:
            envelope(d, bx, A[1] + 40 + 160 * cp, S.ACCENT)
        dl = seg(t, 0.55, 0.92)
        if cp >= 1 and dl <= 0:
            envelope(d, bx, A[1] + 200, S.ACCENT)
        if 0 < dl:
            env(dl, S.ACCENT)
        status_a, col_a = ("send complete ✓ (continues)", S.GOOD) if cp >= 1 else ("copying to buffer", S.MUTED)
        status_b = "received ✓" if dl >= 1 else "not ready yet"
        msg = "Buffered send: completes immediately, MPI keeps the message in a local buffer"
    else:
        f = seg(t, 0.05, 0.6)
        if f < 1:
            env(f, S.ACCENT)
        else:
            drop = seg(t, 0.6, 0.9)
            x = ex - 30
            envelope(d, x, lane + 200 * drop, S.BAD)
            d.line((x - 40, lane - 30, x + 40, lane + 30), fill=S.BAD, width=8)
            d.line((x - 40, lane + 30, x + 40, lane - 30), fill=S.BAD, width=8)
        status_a, col_a = "send complete ✓", S.GOOD
        status_b = "NOT ready → lost" if f >= 1 else "not ready"
        msg = "Ready send: if the receiver is not ready, the message is dropped SILENTLY"
    ctext(d, A[0], A[1] - 40, status_a, S.font("bold", 28), col_a)
    ctext(d, B[0], B[1] - 40, status_b, S.font("bold", 28), S.GOOD if "✓" in status_b else
          (S.BAD if "lost" in status_b else S.MUTED))
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


# ---------- Week 11 (CS621): threads ----------
def thread_models(d, area, s, stage, t):
    """User threads mapped to kernel threads: 0 many-to-one, 1 one-to-one, 2 many-to-many."""
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    uy, ky = y0 + 120, y1 - 220
    nu = 4
    nk = [1, 4, 3][min(stage, 2)]
    ux = [cx + (i - (nu - 1) / 2) * 260 for i in range(nu)]
    kx = [cx + (i - (nk - 1) / 2) * 300 for i in range(nk)]
    d.text((x0 + 10, uy - 20), "user threads", font=S.font("bold", 30), fill=S.ACCENT_2)
    d.text((x0 + 10, ky - 20), "kernel threads", font=S.font("bold", 30), fill=S.ACCENT)
    k = seg(t, 0.1, 0.7)
    for i, x in enumerate(ux):
        if stage == 0:
            j = 0
        elif stage == 1:
            j = i
        else:
            j = [0, 1, 1, 2][i]
        tx, ty = kx[j], ky - 50
        d.line((x, uy + 50, x + (tx - x) * k, uy + 50 + (ty - uy - 50) * k), fill=S.GOOD, width=5)
    for x in ux:
        box(d, (x - 90, uy - 50, x + 90, uy + 50), "thread", fill=S.CARD_2, outline=S.ACCENT_2, size=30)
    for x in kx:
        box(d, (x - 110, ky - 50, x + 110, ky + 50), "kernel", fill=S.CARD_2, outline=S.ACCENT, size=30)
    name = ["MANY TO ONE: all user threads share one kernel thread",
            "ONE TO ONE: every user thread gets its own kernel thread",
            "MANY TO MANY: many user threads on a smaller or equal set of kernel threads"][min(stage, 2)]
    d.text((x0 + 10, y1 - 50), name, font=S.font("medium", 34), fill=S.MUTED)


def thread_sync(d, area, s, stage, t):
    """0 race on best_cost (100) by t1 = 50 and t2 = 75 → wrong result 75, 1 the same with a mutex lock → 50,
    2 condition variable: consumer waits on an empty buffer, producer adds a task and signals, consumer wakes."""
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    k = seg(t, 0.05, 0.92)
    T1, T2 = (x0 + 260, y0 + 330), (x1 - 260, y0 + 330)
    if stage <= 1:
        lock = stage == 1
        if not lock:
            steps = [(0.05, "A", "t1: 50 < 100 ? yes"), (0.2, "B", "t2: 75 < 100 ? yes"),
                     (0.45, "A", "t1 writes 50"), (0.7, "B", "t2 writes 75")]
            val = 100 if k < 0.45 else (50 if k < 0.7 else 75)
        else:
            steps = [(0.05, "A", "t1 locks, 50 < 100 ? yes"), (0.25, "A", "t1 writes 50, unlocks"),
                     (0.5, "B", "t2 locks, 75 < 50 ? no"), (0.75, "B", "t2 unlocks")]
            val = 100 if k < 0.25 else 50
        box(d, (cx - 190, y0 + 60, cx + 190, y0 + 200), None, fill=S.CARD_2, outline=S.LINE)
        ctext(d, cx, y0 + 74, "best_cost", S.font("medium", 30), S.MUTED)
        ctext(d, cx, y0 + 112, str(val), S.font("bold", 56), S.TEXT)
        if lock and 0.05 < k < 0.9:
            ctext(d, cx + 330, y0 + 110, "MUTEX: " + ("t1" if k < 0.45 else "t2"), S.font("bold", 34), S.GOOD)
        for (x, y), name, col in [(T1, "Thread t1", S.ACCENT), (T2, "Thread t2", S.ACCENT_2)]:
            box(d, (x - 170, y - 50, x + 170, y + 50), name, sub="my_cost = " + ("50" if x == T1[0] else "75"),
                fill=S.CARD_2, outline=col, size=32)
            d.line((x, y - 50, cx + (-140 if x == T1[0] else 140), y0 + 200), fill=S.LINE, width=3)
        row = {"A": 0, "B": 0}
        for i, (at, who, txt) in enumerate(steps):
            if k >= at:
                x = x0 + 60 if who == "A" else x1 - 520
                d.text((x, y0 + 420 + row[who] * 50), f"{i + 1}. {txt}", font=S.font("medium", 32),
                       fill=S.ACCENT if who == "A" else S.ACCENT_2)
                row[who] += 1
        if k >= 0.9:
            msg, col = (("With a mutex the critical segment runs one thread at a time → 50, correct", S.GOOD)
                        if lock else ("No lock: best_cost ends as 75, but the right answer is 50 (incoherent)", S.BAD))
            d.text((x0 + 10, y1 - 50), msg, font=S.font("bold", 34), fill=col)
        return
    P, C = (x0 + 240, y0 + 260), (x1 - 240, y0 + 260)
    box(d, (P[0] - 160, P[1] - 60, P[0] + 160, P[1] + 60), "Producer", fill=S.CARD_2, outline=S.ACCENT, size=34)
    waiting = k < 0.6
    box(d, (C[0] - 160, C[1] - 60, C[0] + 160, C[1] + 60), "Consumer", sub="waiting..." if waiting else "working",
        fill=S.CARD_2, outline=S.MUTED if waiting else S.GOOD, size=34)
    bx = cx
    d.rounded_rectangle((bx - 150, P[1] - 60, bx + 150, P[1] + 60), 14, outline=(245, 158, 11), width=4)
    ctext(d, bx, P[1] - 100, "shared buffer", S.font("bold", 28), (245, 158, 11))
    put = seg(t, 0.15, 0.4)
    take = seg(t, 0.65, 0.9)
    if 0 < put and take < 1:
        x = P[0] + 160 + (bx - P[0] - 160) * put if put < 1 else bx + (C[0] - 160 - bx) * take
        d.rounded_rectangle((x - 40, P[1] - 24, x + 40, P[1] + 24), 8, fill=S.ACCENT)
        ctext(d, x, P[1] - 16, "task", S.font("bold", 24), S.BG_BOTTOM)
    if 0.42 < k < 0.62:
        ph = seg(t, 0.42, 0.6)
        envelope(d, P[0] + (C[0] - P[0]) * ph, P[1] + 140, S.GOOD)
        ctext(d, P[0] + (C[0] - P[0]) * ph, P[1] + 172, "signal", S.font("bold", 26), S.GOOD)
    msg = ("Consumer blocks with pthread_cond_wait until the buffer has a task" if k < 0.42 else
           ("Producer adds a task and calls pthread_cond_signal" if k < 0.62 else
            "Consumer wakes up and takes the task, one at a time"))
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


# ---------- Week 12 (CS621): task graphs, granularity, recursive decomposition ----------
def task_graph(d, area, s, stage, t):
    """Handout's database query  MODEL = CIVIC AND YEAR = 2001 AND (COLOR = GREEN OR COLOR = WHITE) as a task
    dependency graph. 0 tasks (with the ID#s each one finds) appear level by level, 1 critical path highlighted."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    lv = [y0 + 40, y0 + 250, y0 + 460]
    nodes = {
        "civic": (x0 + W * 0.13, lv[0], "Model = Civic", "4523 6734 4395 7352"),
        "y2001": (x0 + W * 0.37, lv[0], "Year = 2001", "7623 9834 6734 5342 3845 4395"),
        "white": (x0 + W * 0.63, lv[0], "Color = White", "3476 6734"),
        "green": (x0 + W * 0.87, lv[0], "Color = Green", "7623 9834 5342 8354"),
        "and1": (x0 + W * 0.25, lv[1], "Civic AND 2001", "6734 4395"),
        "or1": (x0 + W * 0.75, lv[1], "White OR Green", "3476 6734 7623 9834 5342 8354"),
        "final": (x0 + W * 0.5, lv[2], "Civic AND 2001 AND (White OR Green)", "6734"),
    }
    edges = [("civic", "and1"), ("y2001", "and1"), ("white", "or1"), ("green", "or1"), ("and1", "final"),
             ("or1", "final")]
    crit = {("civic", "and1"), ("and1", "final")}
    level_of = {"civic": 0, "y2001": 0, "white": 0, "green": 0, "and1": 1, "or1": 1, "final": 2}
    vis = {n: (1.0 if stage else seg(t, level_of[n] * 0.28, level_of[n] * 0.28 + 0.25)) for n in nodes}
    path_k = seg(t, 0.05, 0.8) * 2 if stage >= 1 else 0     # 0..2: how many critical edges are lit so far
    for a, b in edges:
        if vis[b] > 0:
            xa, ya = nodes[a][0], nodes[a][1] + 96
            xb, yb = nodes[b][0], nodes[b][1]
            arrow(d, xa, ya, xa + (xb - xa) * vis[b], ya + (yb - ya) * vis[b], S.LINE, width=4, head=18)
            if (a, b) in crit and path_k > 0:
                f = max(0.0, min(1.0, path_k - (1 if b == "final" else 0)))
                if f > 0:
                    arrow(d, xa, ya, xa + (xb - xa) * f, ya + (yb - ya) * f, S.GOOD, width=9, head=20)
    for n, (x, y, title, ids) in nodes.items():
        a = vis[n]
        if a <= 0:
            continue
        w = 385 if n != "final" else 620
        hot = stage >= 1 and ((n == "civic" and path_k > 0) or (n == "and1" and path_k >= 1) or
                              (n == "final" and path_k >= 2))
        k = pop(a)
        d.rounded_rectangle((x - w / 2 * k, y, x + w / 2 * k, y + 96), 14, fill=S.CARD_2,
                            outline=S.GOOD if hot else S.ACCENT_2, width=4)
        if a > 0.6:
            ctext(d, x, y + 10, title, S.font("bold", 28), S.TEXT)
            ctext(d, x, y + 56, "ID# " + ids, S.font("medium", 20), S.MUTED)
    msg = ["Nodes = tasks • an edge = the result of one task is needed by the next",
           "Longest path = critical path: 3 tasks one after the other → shortest possible parallel time"][min(stage, 1)]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def granularity(d, area, s, stage, t):
    """Dense matrix-vector product y = A·b: 0 fine-grained (one task per row → n tasks),
    1 coarse-grained (4 tasks of n/4 rows each)."""
    x0, y0, x1, y1 = area
    n = 12
    cell = min(40, (y1 - y0 - 160) / n)
    ax0, ay0 = x0 + 120, y0 + 30
    cols = [S.ACCENT, S.ACCENT_2, S.GOOD, (245, 158, 11)]
    k = seg(t, 0.05, 0.8)
    for r in range(n):
        shown = k * n > r
        task = r if stage == 0 else r // (n // 4)
        col = cols[task % 4] if shown else S.CARD_2
        for c in range(n):
            d.rectangle((ax0 + c * cell + 2, ay0 + r * cell + 2, ax0 + (c + 1) * cell - 2, ay0 + (r + 1) * cell - 2),
                        fill=mix(S.CARD_2, col, 0.55 if shown else 0.0))
        if shown and (stage == 0 or r % (n // 4) == 0):
            lab = f"Task {task + 1}"
            d.text((ax0 + n * cell + 360, ay0 + r * cell + (0 if stage == 0 else cell * 1.2)), lab,
                   font=S.font("bold", 24 if stage == 0 else 34), fill=col)
    bx = ax0 + n * cell + 40
    for r in range(n):
        d.rectangle((bx, ay0 + r * cell + 2, bx + cell - 4, ay0 + (r + 1) * cell - 2), fill=mix(S.CARD_2, S.TEXT, 0.25))
    ctext(d, ax0 + n * cell / 2, ay0 + n * cell + 12, "matrix A", S.font("bold", 28), S.TEXT)
    ctext(d, bx + cell / 2, ay0 + n * cell + 12, "b", S.font("bold", 28), S.TEXT)
    ctext(d, bx + 140, ay0 + n * cell / 2 - 30, "=", S.font("bold", 60), S.TEXT)
    yx = bx + 220
    for r in range(n):
        shown = k * n > r
        task = r if stage == 0 else r // (n // 4)
        d.rectangle((yx, ay0 + r * cell + 2, yx + cell - 4, ay0 + (r + 1) * cell - 2),
                    fill=cols[task % 4] if shown else S.CARD_2)
    ctext(d, yx + cell / 2, ay0 + n * cell + 12, "y", S.font("bold", 28), S.TEXT)
    msg = ["FINE-grained: one task per row of A → a large number of small tasks",
           "COARSE-grained: 4 tasks, each computes n/4 rows → a small number of large tasks"][min(stage, 1)]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def recursive_min(d, area, s, stage, t):
    """RECURSIVE_MIN on the handout's set {4,9,1,7,8,11,2,12}: 0 split in halves down to single elements,
    1 combine upwards: each task keeps the smaller of lmin and rmin → 1."""
    x0, y0, x1, y1 = area
    A = [4, 9, 1, 7, 8, 11, 2, 12]
    levels = [[A], [A[:4], A[4:]], [A[0:2], A[2:4], A[4:6], A[6:8]], [[v] for v in A]]
    H = (y1 - y0 - 140) / 4
    W = x1 - x0
    k = seg(t, 0.05, 0.9)
    for li, groups in enumerate(levels):
        if stage == 0:
            a = seg(t, li * 0.22, li * 0.22 + 0.25)
        else:
            a = 1.0
        if a <= 0:
            continue
        y = y0 + 20 + li * H
        for gi, g in enumerate(groups):
            cx = x0 + W * (gi + 0.5) / len(groups)
            if stage >= 1:
                # combining: level 3 first, then 2, 1, 0
                up = seg(t, (3 - li) * 0.22, (3 - li) * 0.22 + 0.2)
                label = str(min(g)) if up >= 1 else "  ".join(map(str, g))
                col = S.GOOD if up >= 1 else S.TEXT
            else:
                label, col = "  ".join(map(str, g)), S.TEXT
            f = S.font("bold", 30)
            w = max(70, f.getlength(label) + 40)
            d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + 60), 12, fill=S.CARD_2,
                                outline=S.GOOD if col == S.GOOD else S.ACCENT_2, width=3)
            ctext(d, cx, y + 12, label, f, col)
            if li > 0:
                pcx = x0 + W * (gi // 2 + 0.5) / len(levels[li - 1])
                d.line((cx, y, pcx, y - H + 60), fill=S.LINE, width=3)
    msg = ["Divide: RECURSIVE_MIN(A, n/2) and RECURSIVE_MIN(&A[n/2], n − n/2) until n = 1",
           "Conquer: each task returns the smaller of lmin and rmin → minimum = 1"][min(stage, 1)]
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


# ---------- CS621 Week 13: parallel I/O ----------
_AMB = (245, 158, 11)
_PC8 = None


def _pcols():
    return [S.ACCENT, S.ACCENT_2, S.GOOD, _AMB, (168, 85, 247), (236, 72, 153), (6, 182, 212), (132, 204, 22)]


def _dot(d, xa, ya, xb, yb, f, col, sz=15):
    if f <= 0 or f >= 1:
        return
    x, y = xa + (xb - xa) * f, ya + (yb - ya) * f
    d.rounded_rectangle((x - sz, y - sz * 0.7, x + sz, y + sz * 0.7), 4, fill=col)


def _cap(d, area, msg):
    x0, y0, x1, y1 = area
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 34), fill=S.MUTED)


def io_patterns(d, area, s, stage, t):
    """0 serial I/O (all data → P0 → one file), 1 file per process, 2 one shared file,
    3 subset of aggregator processes (groups of 4) writing to shared files."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    cols = _pcols()
    P = 8
    py = y0 + 70
    xs = [x0 + W * (i + 0.5) / P for i in range(P)]
    fy0, fy1 = y1 - 260, y1 - 120
    agg = {0: [0], 1: list(range(8)), 2: list(range(8)), 3: [0, 4]}[min(stage, 3)]
    for i, x in enumerate(xs):
        hot = stage in (0, 3) and i in agg
        if hot:
            d.ellipse((x - 58, py - 58, x + 58, py + 58), outline=S.TEXT, width=3)
        _node(d, x, py, 46, f"P{i}", cols[i])
    a_send = seg(t, 0.05, 0.4)          # to the aggregator
    a_write = seg(t, 0.4 if stage in (0, 3) else 0.1, 0.85)
    if stage == 0:
        fx0, fx1 = x0 + W * 0.3, x0 + W * 0.7
        d.rounded_rectangle((fx0, fy0, fx1, fy1), 16, fill=S.CARD_2, outline=S.LINE, width=3)
        d.line((xs[0], py + 90, xs[-1], py + 90), fill=S.LINE, width=3)
        for i in range(1, P):
            d.line((xs[i], py + 48, xs[i], py + 90), fill=S.LINE, width=3)
            _dot(d, xs[i], py + 90, xs[0], py + 90, a_send, cols[i])
        arrow(d, xs[0], py + 50, (fx0 + fx1) / 2, fy0 - 6, S.LINE, width=4, head=18)
        cw = (fx1 - fx0 - 20) / P
        filled = a_write * P
        for i in range(P):
            f = max(0.0, min(1.0, filled - i))
            if f > 0:
                d.rectangle((fx0 + 10 + i * cw, fy0 + 10, fx0 + 10 + i * cw + cw * f, fy1 - 10), fill=cols[i])
        ctext(d, (fx0 + fx1) / 2, fy1 + 10, "one file  •  written only by P0", S.font("bold", 28), S.TEXT)
        msg = "SERIAL I/O: data is aggregated to P0 → one writer → simple, but time grows with data: does not scale"
    elif stage == 1:
        for i, x in enumerate(xs):
            fx0, fx1 = x - 70, x + 70
            d.rounded_rectangle((fx0, fy0, fx1, fy1), 12, fill=S.CARD_2, outline=S.LINE, width=3)
            arrow(d, x, py + 50, x, fy0 - 6, S.LINE, width=3, head=14)
            _dot(d, x, py + 60, x, fy0 - 10, a_write, cols[i])
            if a_write > 0:
                d.rectangle((fx0 + 10, fy1 - 10 - (fy1 - fy0 - 20) * a_write, fx1 - 10, fy1 - 10), fill=cols[i])
            ctext(d, x, fy1 + 10, f"file {i}", S.font("bold", 24), S.TEXT)
        if t > 0.75:
            ctext(d, x0 + W / 2, (py + fy0) / 2 - 20, "many files → metadata bottleneck + disk contention",
                  S.font("bold", 32), S.BAD)
        msg = "FILE PER PROCESS: every process writes its own file → limited by the file system at large counts"
    elif stage == 2:
        fx0, fx1 = xs[0] - 90, xs[-1] + 90
        d.rounded_rectangle((fx0, fy0, fx1, fy1), 16, fill=S.CARD_2, outline=S.LINE, width=3)
        for i, x in enumerate(xs):
            arrow(d, x, py + 50, x, fy0 - 6, S.LINE, width=3, head=14)
            _dot(d, x, py + 60, x, fy0 - 10, a_write, cols[i])
            sx0 = fx0 + 10 + (fx1 - fx0 - 20) * i / P
            sx1 = fx0 + 10 + (fx1 - fx0 - 20) * (i + 1) / P
            if a_write > 0:
                d.rectangle((sx0 + 2, fy1 - 10 - (fy1 - fy0 - 20) * a_write, sx1 - 2, fy1 - 10), fill=cols[i])
        ctext(d, (fx0 + fx1) / 2, fy1 + 10, "ONE shared file  •  data layout inside it matters", S.font("bold", 28),
              S.TEXT)
        if t > 0.75:
            ctext(d, x0 + W / 2, (py + fy0) / 2 - 20, "all processes hit one file → contention at large counts",
                  S.font("bold", 32), S.BAD)
        msg = "SHARED FILE: each process writes its part of a single shared file"
    else:
        for g in range(2):
            ax = xs[g * 4]
            d.line((ax, py + 90, xs[g * 4 + 3], py + 90), fill=S.LINE, width=3)
            for i in range(g * 4 + 1, g * 4 + 4):
                d.line((xs[i], py + 48, xs[i], py + 90), fill=S.LINE, width=3)
                _dot(d, xs[i], py + 90, ax, py + 90, a_send, cols[i])
            fx0, fx1 = xs[g * 4] - 90, xs[g * 4 + 3] + 90
            d.rounded_rectangle((fx0, fy0, fx1, fy1), 16, fill=S.CARD_2, outline=S.LINE, width=3)
            arrow(d, ax, py + 50, (fx0 + fx1) / 2, fy0 - 6, S.LINE, width=4, head=18)
            cw = (fx1 - fx0 - 20) / 4
            filled = a_write * 4
            for j in range(4):
                f = max(0.0, min(1.0, filled - j))
                if f > 0:
                    x = fx0 + 10 + j * cw
                    d.rectangle((x, fy0 + 10, x + cw * f, fy1 - 10), fill=cols[g * 4 + j])
            ctext(d, (fx0 + fx1) / 2, fy1 + 10, f"shared file {g + 1}  •  aggregator P{g * 4}", S.font("bold", 26),
                  S.TEXT)
        msg = "COMBINATION: groups aggregate to a subset of I/O processes → bigger writes, fewer files, less contention"
    _cap(d, area, msg)


def _ost(d, x0, y0, x1, y1, label, col=None, k=1.0):
    if k <= 0:
        return
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w, h = (x1 - x0) * k, (y1 - y0) * k
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 14, fill=S.CARD_2, outline=col or S.LINE,
                        width=3)
    if k > 0.6:
        ctext(d, cx, cy - h / 2 + 10, label, S.font("bold", 26), S.TEXT)


def lustre(d, area, s, stage, t):
    """Lustre: 0 parts + open/create through the MDS, 1 writes go P → OSS → OST bypassing the MDS,
    2 striping: one file split into chunks spread round-robin over 4 OSTs."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    cols = _pcols()
    H = y1 - y0 - 80
    px = x0 + 130
    pys = [y0 + 60 + H * (i + 0.5) / 4 for i in range(4)]
    mds = (x0 + W * 0.42, y0 + 20, x0 + W * 0.64, y0 + 130)
    mdt = (x0 + W * 0.72, y0 + 20, x0 + W * 0.94, y0 + 130)
    oss = [(x0 + W * 0.42, y0 + 210 + i * 230, x0 + W * 0.6, y0 + 330 + i * 230) for i in range(2)]
    osts = [(x0 + W * 0.72, y0 + 190 + i * 115, x0 + W * 0.94, y0 + 285 + i * 115) for i in range(4)]
    appear = (lambda i: seg(t, i * 0.06, i * 0.06 + 0.2)) if stage == 0 else (lambda i: 1.0)
    dim_mds = stage == 1 and t > 0.1
    mcol = mix(S.CARD_2, S.BG_BOTTOM, 0.5) if dim_mds else S.CARD_2
    if appear(0) > 0:
        box(d, mds, "MDS", sub="metadata server", fill=mcol, outline=S.LINE if dim_mds else S.ACCENT, size=34)
    if appear(1) > 0:
        box(d, mdt, "MDT", sub="metadata target", fill=mcol, outline=S.LINE, size=30)
        d.line((mds[2], (mds[1] + mds[3]) / 2, mdt[0], (mdt[1] + mdt[3]) / 2), fill=S.LINE, width=3)
    for i, b in enumerate(oss):
        if appear(2 + i) > 0:
            box(d, b, f"OSS {i}", sub="object storage server", fill=S.CARD_2, outline=S.ACCENT_2, size=32)
            for j in (2 * i, 2 * i + 1):
                o = osts[j]
                d.line((b[2], (b[1] + b[3]) / 2, o[0], (o[1] + o[3]) / 2), fill=S.LINE, width=3)
    for j, o in enumerate(osts):
        _ost(d, *o, f"OST {j}", col=S.GOOD, k=pop(appear(4 + j * 0.5)))
    if dim_mds:
        ctext(d, (mds[0] + mds[2]) / 2, mds[3] + 8, "bypassed for data", S.font("bold", 24), S.BAD)
    if stage < 2:
        for i, y in enumerate(pys):
            _node(d, px, y, 48, f"P{i}", cols[i], k=pop(appear(i * 0.5)))
    if stage == 0:
        a = seg(t, 0.45, 0.65)
        b = seg(t, 0.68, 0.88)
        mx, my = mds[0], (mds[1] + mds[3]) / 2
        if a > 0:
            arrow(d, px + 50, pys[0] - 10, px + 50 + (mx - px - 60) * a, pys[0] - 10 + (my - pys[0] + 10) * a, _AMB,
                  width=5, head=18)
            if a >= 1:
                d.text((px + 120, (pys[0] + my) / 2 - 50), "open / create", font=S.font("bold", 26), fill=_AMB)
        if b > 0:
            arrow(d, mx, my + 30, mx + (px + 50 - mx) * b, my + 30 + (pys[0] + 20 - my - 30) * b, S.GOOD, width=5,
                  head=18)
            if b >= 1:
                d.text((px + 200, (pys[0] + my) / 2 + 30), "file layout: which OSTs", font=S.font("bold", 26),
                       fill=S.GOOD)
        msg = "MDS serves metadata (kept in the MDT) • OSS handles requests • OSTs store the file data"
    elif stage == 1:
        for i, y in enumerate(pys):
            o = osts[i]
            ob = oss[i // 2]
            sx, sy = ob[0], (ob[1] + ob[3]) / 2
            d.line((px + 48, y, sx, sy), fill=S.LINE, width=2)
            for r in range(3):
                f = (t * 2.2 - r * 0.33 - i * 0.08)
                if 0 < f < 1:
                    if f < 0.6:
                        _dot(d, px + 48, y, sx, sy, f / 0.6, cols[i])
                    else:
                        _dot(d, ob[2], sy, o[0], (o[1] + o[3]) / 2, (f - 0.6) / 0.4, cols[i])
        msg = "After create, writes go directly P → OSS → OST, bypassing the MDS • reads flow OST → memory"
    else:
        n = 8
        fx, fy0 = x0 + 60, y0 + 40
        ch = (H - 40) / n
        d.text((fx, fy0 - 40), "one file", font=S.font("bold", 28), fill=S.TEXT)
        for c in range(n):
            j = c % 4
            o = osts[j]
            f = seg(t, 0.08 + c * 0.08, 0.3 + c * 0.08)
            sx, sy = fx, fy0 + c * ch
            tx = o[0] + 20 + (c // 4) * 150
            ty = o[1] + 44
            x = sx + (tx - sx) * f
            y = sy + (ty - sy) * f
            col = cols[j]
            d.rounded_rectangle((x, y, x + 130, y + min(ch - 8, 44)), 8, fill=mix(S.CARD_2, col, 0.6), outline=col,
                                width=2)
            ctext(d, x + 65, y + 6, f"chunk {c + 1}", S.font("bold", 24), S.TEXT)
        msg = "STRIPING: one file stored across many OSTs → more bandwidth & space, but network + contention overhead"
    _cap(d, area, msg)


def stripe_layout(d, area, s, stage, t):
    """Shared file of 4 processes on 4 OSTs. 0 layout #1 (contiguous) + 1 MB stripes → every OST hit by every
    process (31 MB/s), 1 layout #1 + 32 MB stripes → one process per OST (1789 MB/s), 2 layout #2 (strided) + 1 MB
    stripes → one process per OST but small ops (443 MB/s)."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    cols = _pcols()[:4]
    n = 16
    owner = [i // 4 for i in range(n)] if stage < 2 else [i % 4 for i in range(n)]
    ost_of = [i % 4 for i in range(n)] if stage != 1 else [i // 4 for i in range(n)]
    fx0, fx1 = x0 + 40, x1 - 40
    fy0, fy1 = y0 + 70, y0 + 150
    cw = (fx1 - fx0) / n
    title = ["Layout #1 (contiguous)  •  1 MB stripes", "Layout #1 (contiguous)  •  32 MB stripes",
             "Layout #2 (strided)  •  1 MB stripes"][min(stage, 2)]
    d.text((fx0, y0 + 14), "Shared file:  " + title, font=S.font("bold", 32), fill=S.TEXT)
    for i in range(n):
        d.rectangle((fx0 + i * cw + 2, fy0, fx0 + (i + 1) * cw - 2, fy1), fill=mix(S.CARD_2, cols[owner[i]], 0.75))
        ctext(d, fx0 + (i + 0.5) * cw, fy0 + 22, f"P{owner[i]}", S.font("bold", 26), S.TEXT)
    stripe = 1 if stage != 1 else 4
    for i in range(0, n + 1, stripe):
        d.line((fx0 + i * cw, fy0 - 12, fx0 + i * cw, fy1 + 12), fill=S.TEXT, width=4)
    oy0, oy1 = y1 - 330, y1 - 110
    ow = (W - 80 - 3 * 40) / 4
    got = [set() for _ in range(4)]
    slot = [0, 0, 0, 0]
    for i in range(n):
        j = ost_of[i]
        k = slot[j]
        slot[j] += 1
        ox = x0 + 40 + j * (ow + 40)
        tx = ox + 20 + k * (ow - 40) / 4
        ty = oy0 + 60
        f = seg(t, 0.05 + i * 0.035, 0.3 + i * 0.035)
        if f <= 0:
            continue
        sx, sy = fx0 + i * cw, fy0
        x, y = sx + (tx - sx) * f, sy + (ty - sy) * f
        w = cw - 4 + ((ow - 40) / 4 - 6 - cw + 4) * f
        d.rectangle((x, y, x + w, y + 80), fill=mix(S.CARD_2, cols[owner[i]], 0.75))
        if f >= 1:
            got[j].add(owner[i])
            ctext(d, x + w / 2, y + 22, f"P{owner[i]}", S.font("bold", 24), S.TEXT)
    done = t > 0.85
    for j in range(4):
        ox = x0 + 40 + j * (ow + 40)
        bad = done and len(got[j]) > 1
        col = (S.BAD if bad else S.GOOD) if done else S.LINE
        d.rounded_rectangle((ox, oy0, ox + ow, oy1), 16, outline=col, width=4)
        ctext(d, ox + ow / 2, oy0 + 12, f"OST {j}", S.font("bold", 28), S.TEXT)
        if done:
            txt = f"{len(got[j])} processes → contention" if bad else "1 process only"
            ctext(d, ox + ow / 2, oy1 - 50, txt, S.font("bold", 26), col)
    if done:
        res = ["31 MB/s  (lowest)", "1789 MB/s  (highest)", "443 MB/s  (smaller I/O ops → more latency)"][min(stage, 2)]
        rc = [S.BAD, S.GOOD, _AMB][min(stage, 2)]
        ctext(d, x0 + W / 2, (fy1 + oy0) / 2 - 24, res, S.font("display", 44), rc)
    msg = ["Small stripes + contiguous data: each OST is accessed by every process",
           "Stripe size matches each process block: each OST is accessed by only one process",
           "Strided data + small stripes: one process per OST, but many small writes"][min(stage, 2)]
    _cap(d, area, msg)


def mpiio_modes(d, area, s, stage, t):
    """0 independent MPI-IO: every task calls MPI_File_write() on its own (many small writes),
    1 collective MPI-IO: all call MPI_File_write_all(), data is aggregated to one writer per node."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    cols = _pcols()
    nodes = [(x0 + 40, y0 + 20, x0 + W / 2 - 20, y0 + 240), (x0 + W / 2 + 20, y0 + 20, x1 - 40, y0 + 240)]
    xs = []
    for g, b in enumerate(nodes):
        d.rounded_rectangle(b, 20, fill=S.CARD, outline=S.LINE, width=3)
        d.text((b[0] + 20, b[1] + 12), f"Node {g + 1}", font=S.font("bold", 28), fill=S.MUTED)
        for i in range(4):
            xs.append(b[0] + (b[2] - b[0]) * (i + 0.5) / 4)
    py = y0 + 150
    fy0, fy1 = y1 - 340, y1 - 210
    fx0, fx1 = x0 + 40, x1 - 40
    d.rounded_rectangle((fx0, fy0, fx1, fy1), 16, fill=S.CARD_2, outline=S.LINE, width=3)
    _sf = S.font("bold", 26)
    d.text((fx1 - 10 - _sf.getlength("shared file"), fy0 - 40), "shared file", font=_sf, fill=S.MUTED)
    ly = fy1 + 40
    sw = (fx1 - fx0 - 20) / 8
    if stage == 0:
        for i, x in enumerate(xs):
            _node(d, x, py, 44, f"P{i}", cols[i])
            for r in range(4):
                f = t * 1.8 - r * 0.22 - i * 0.03
                _dot(d, x, py + 50, x, fy0 + 20, f, cols[i], sz=11)
            fill = max(0.0, min(1.0, (t * 1.8 - 0.3) / 1.2))
            sx = fx0 + 10 + i * sw
            if fill > 0:
                d.rectangle((sx + 2, fy0 + 10, sx + 2 + (sw - 4) * fill, fy1 - 10), fill=cols[i])
        ctext(d, x0 + W / 2, ly, "each task:  MPI_File_write()  •  on its own, many small writes",
              S.font("bold", 32), _AMB)
        msg = "INDEPENDENT: non-collective calls, like POSIX but with derived datatypes (non-contiguous data) + hints"
    else:
        a = seg(t, 0.05, 0.4)
        b = seg(t, 0.4, 0.85)
        for i, x in enumerate(xs):
            aggi = (i // 4) * 4
            if i == aggi:
                d.ellipse((x - 56, py - 56, x + 56, py + 56), outline=S.TEXT, width=3)
            _node(d, x, py, 44, f"P{i}", cols[i])
            if i != aggi:
                _dot(d, x, py + 62, xs[aggi], py + 62, a, cols[i], sz=11)
        for g in range(2):
            ax = xs[g * 4]
            tx = ax
            arrow(d, ax, py + 50, tx, fy0 - 6, S.LINE, width=4, head=18)
            if 0 < b < 1:
                x = ax + (tx - ax) * b
                y = py + 60 + (fy0 - 20 - py - 60) * b
                d.rounded_rectangle((x - 60, y - 18, x + 60, y + 18), 6, fill=S.GOOD)
            if b >= 1:
                for j in range(4):
                    sx = fx0 + 10 + (g * 4 + j) * sw
                    d.rectangle((sx + 2, fy0 + 10, sx + sw - 2, fy1 - 10), fill=cols[g * 4 + j])
        ctext(d, x0 + W / 2, ly, "all tasks:  MPI_File_write_all()  •  one writer per node, big chunks",
              S.font("bold", 32), S.GOOD)
        msg = "COLLECTIVE: everyone calls the same routine → the MPI library aggregates data and optimizes the I/O"
    _cap(d, area, msg)


def buffered_io(d, area, s, stage, t):
    """Case study (1 GB file, one writer): 0 many small writes straight to disk = 1080 s,
    1 writes intercepted by 4 × 64 MB buffers, flushed as big writes = 4.5 s (99.6% less)."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    H = y1 - y0
    top = y0 + H * 0.12
    app = (x0 + 40, top, x0 + 360, top + 280)
    disk = (x1 - 360, top, x1 - 40, top + 280)
    box(d, app, "Application", sub="1 writer", fill=S.CARD_2, outline=S.ACCENT, size=34)
    box(d, disk, "Disk", sub="1 GB file", fill=S.CARD_2, outline=S.GOOD, size=34)
    cy = (app[1] + app[3]) / 2
    clock_f = S.font("display", 84)
    if stage == 0:
        for r in range(14):
            f = t * 3.0 - r * 0.15
            _dot(d, app[2] + 10, cy, disk[0] - 10, cy, f, _AMB, sz=9)
        sec = int(1080 * seg(t, 0.0, 0.9))
        ctext(d, x0 + W / 2, top + 340, f"{sec} s", clock_f, S.BAD)
        ctext(d, x0 + W / 2, top + 440, "many tiny write operations  →  ~18 minutes", S.font("bold", 32), S.TEXT)
        msg = "Without buffering: every small write is its own I/O operation → huge latency"
    else:
        bx0, bx1 = x0 + W * 0.36, x0 + W * 0.64
        bh = 56
        for k in range(4):
            by = top + 4 + k * (bh + 18)
            d.rounded_rectangle((bx0, by, bx1, by + bh), 10, outline=_AMB, width=3)
            fill = max(0.0, min(1.0, t * 4.5 - k * 0.9))
            if fill > 0:
                d.rectangle((bx0 + 6, by + 6, bx0 + 6 + (bx1 - bx0 - 12) * min(fill, 1.0), by + bh - 6),
                            fill=mix(S.CARD_2, _AMB, 0.7))
            ctext(d, (bx0 + bx1) / 2, by + 10, f"buffer {k + 1}  •  64 MB", S.font("bold", 24), S.TEXT)
            fl = t * 4.5 - k * 0.9 - 1.0
            if 0 < fl < 0.8:
                _dot(d, bx1 + 10, by + bh / 2, disk[0] - 10, cy, fl / 0.8, S.GOOD, sz=26)
        for r in range(10):
            f = t * 5 - r * 0.25
            _dot(d, app[2] + 10, cy, bx0 - 10, cy, f, _AMB, sz=9)
        sec = 4.5 * seg(t, 0.0, 0.9)
        ctext(d, x0 + W / 2, top + 340, f"{sec:.1f} s", clock_f, S.GOOD)
        ctext(d, x0 + W / 2, top + 440, "small writes collected → few large writes  →  99.6% less time",
              S.font("bold", 32), S.TEXT)
        msg = "Buffered I/O: aggregates small operations into large ones • costs extra memory • avoid frequent flushes"
    _cap(d, area, msg)



# ---------- CS621 Week 14: performance & scalability ----------
def overhead_profile(d, area, s, stage, t):
    """Execution profile of 8 PEs: 0 bars build over time (essential / excess computation, communication, idle),
    1 overhead highlighted: To = p·TP − TS (everything that is not essential work)."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    GREY = mix(S.CARD_2, S.TEXT, 0.25)
    kinds = {"E": (S.GOOD, "Essential computation"), "X": (_AMB, "Excess computation"),
             "C": (S.ACCENT_2, "Communication"), "I": (GREY, "Idling")}
    rows = ["EEECEEXCII", "EEECEEXCEI", "EEICEECEEI", "EEECEXCEEI", "EECIEECEII", "EEECEECXEI",
            "EEECEIICEE", "EXECEECEEI"]
    lx = x0 + 10
    for j, (k, (c, lab)) in enumerate(kinds.items()):
        xx = lx + j * 420
        d.rectangle((xx, y0 + 8, xx + 34, y0 + 38), fill=c)
        d.text((xx + 46, y0 + 4), lab, font=S.font("bold", 28), fill=S.TEXT)
    bx0, bx1 = x0 + 120, x1 - 40
    by0 = y0 + 70
    rh = (y1 - y0 - 220) / 8
    uw = (bx1 - bx0) / 10
    upto = 10 * (seg(t, 0.03, 0.85) if stage == 0 else 1.0)
    hi = stage >= 1 and t > 0.15
    for i, r in enumerate(rows):
        yy = by0 + i * rh
        d.text((x0 + 10, yy + rh / 2 - 18), f"P{i}", font=S.font("bold", 28), fill=S.MUTED)
        for u, ch in enumerate(r):
            f = max(0.0, min(1.0, upto - u))
            if uw * f < 4:
                continue
            c = kinds[ch][0]
            if hi and ch != "E":
                c = mix(c, S.BG_BOTTOM, 0.45)
            xa = bx0 + u * uw
            d.rectangle((xa + 1, yy + 4, xa + uw * f - 1, yy + rh - 4), fill=c)
            if hi and ch != "E" and f >= 1:
                d.rectangle((xa + 1, yy + 4, xa + uw - 1, yy + rh - 4), outline=S.BAD, width=3)
    if stage >= 1:
        d.line((bx1, by0 - 6, bx1, by0 + 8 * rh + 6), fill=S.TEXT, width=3)
        ctext(d, bx1 - 30, by0 + 8 * rh + 8, "TP", S.font("bold", 28), S.TEXT)
        msg = "Overhead To = p·TP − TS  •  everything except essential work (red boxes) is overhead"
    else:
        msg = "Execution profile of 8 PEs: computation (essential + excess), communication and idling"
    _cap(d, area, msg)


def tree_sum(d, area, s, stage, t):
    """Adding 16 numbers. 0: 16 PEs, partial sums go up a binary tree in log n = 4 steps,
    1: cost-optimal on 4 PEs: each adds its 4 numbers locally, then 2 tree steps."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    f30 = S.font("bold", 28)
    if stage == 0:
        n = 16
        cw = (W - 190) / n
        lh = (y1 - y0 - 140) / 5
        for lv in range(5):
            a = 1.0 if lv == 0 else seg(t, 0.05 + (lv - 1) * 0.2, 0.22 + (lv - 1) * 0.2)
            if a <= 0:
                continue
            step = 2 ** lv
            y = y1 - 120 - lv * lh - 56
            for g in range(0, n, step):
                cx = x0 + (g + 0.5) * cw
                lab = str(g) if lv == 0 else f"Σ{g}–{g + step - 1}"
                w = max(cw - 12, f30.getlength(lab) + 18) if lv else cw - 12
                k = pop(a)
                d.rounded_rectangle((cx - w / 2 * k, y, cx + w / 2 * k, y + 56), 10, fill=S.CARD_2,
                                    outline=S.GOOD if lv == 4 else S.ACCENT_2, width=3)
                if a > 0.6:
                    ctext(d, cx, y + 12, lab, f30, S.GOOD if lv == 4 else S.TEXT)
                if lv:
                    py = y + 56 + (lh - 56)
                    rx = x0 + (g + step / 2 + 0.5) * cw
                    d.line((cx, y + 56, cx, py), fill=S.LINE, width=3)
                    d.line((rx, py, cx + 4, y + 60), fill=S.LINE, width=3)
            if lv:
                d.text((x1 - 140, y + 12), f"step {lv}", font=S.font("bold", 28), fill=S.MUTED)
        msg = "n = 16 numbers on 16 PEs: log n = 4 steps  →  TP = Θ(log n),  S = Θ(n / log n)"
    else:
        cw = W / 4
        yb = y1 - 230
        a0 = seg(t, 0.05, 0.3)
        a1 = seg(t, 0.35, 0.6)
        a2 = seg(t, 0.65, 0.9)
        for p in range(4):
            cx = x0 + (p + 0.5) * cw
            d.rounded_rectangle((cx - cw / 2 + 20, yb, cx + cw / 2 - 20, yb + 90), 14, fill=S.CARD_2,
                                outline=S.ACCENT, width=3)
            ctext(d, cx, yb + 8, f"PE {p}", S.font("bold", 26), S.MUTED)
            nums = "  ".join(str(v) for v in range(4 * p, 4 * p + 4))
            ctext(d, cx, yb + 44, nums, f30, S.TEXT)
            if a0 > 0:
                y = yb - 110
                k = pop(a0)
                d.rounded_rectangle((cx - 110 * k, y, cx + 110 * k, y + 56), 10, fill=S.CARD_2,
                                    outline=S.ACCENT_2, width=3)
                d.line((cx, y + 56, cx, yb), fill=S.LINE, width=3)
                if a0 > 0.6:
                    ctext(d, cx, y + 12, f"Σ{4 * p}–{4 * p + 3}", f30, S.TEXT)
        for g, (a, step, y, lab) in enumerate([(a1, 2, yb - 230, None), (a2, 4, yb - 350, None)]):
            if a <= 0:
                continue
            for p in range(0, 4, step):
                cx = x0 + (p + 0.5) * cw
                rx = x0 + (p + step / 2 + 0.5) * cw
                k = pop(a)
                txt = f"Σ{4 * p}–{4 * (p + step) - 1}"
                col = S.GOOD if step == 4 else S.ACCENT_2
                d.rounded_rectangle((cx - 120 * k, y, cx + 120 * k, y + 56), 10, fill=S.CARD_2, outline=col, width=3)
                d.line((cx, y + 56, cx, y + 120), fill=S.LINE, width=3)
                d.line((rx, y + 120, cx + 4, y + 60), fill=S.LINE, width=3)
                if a > 0.6:
                    ctext(d, cx, y + 12, txt, f30, col if step == 4 else S.TEXT)
        d.text((x0 + 10, yb - 110 + 10), "local", font=S.font("bold", 26), fill=S.MUTED)
        msg = "Cost-optimal on p = 4: n/p local additions + log p steps → TP = Θ(n/p + log p), cost p·TP = Θ(n)"
    _cap(d, area, msg)


def speedup_curve(d, area, s, stage, t):
    """Adding n numbers on p PEs, TP = n/p + 2 log p. 0 speedup vs p for 4 sizes (saturates),
    1 efficiency vs p for fixed n (drops), 2 efficiency vs n for fixed p (rises → scalable)."""
    import math
    x0, y0, x1, y1 = area
    gx0, gx1 = x0 + 140, x1 - 340
    gy0, gy1 = y0 + 20, y1 - 140
    d.line((gx0, gy1, gx1, gy1), fill=S.TEXT, width=3)
    d.line((gx0, gy0, gx0, gy1), fill=S.TEXT, width=3)
    k = seg(t, 0.05, 0.85)
    cols = [S.ACCENT, S.ACCENT_2, S.GOOD, _AMB]
    f = S.font("bold", 28)

    def curve(fn, xs, xmax, ymax, col, label=None):
        pts = []
        for xv in xs:
            if (xv - xs[0]) / (xs[-1] - xs[0]) > k:
                break
            pts.append((gx0 + (gx1 - gx0) * xv / xmax, gy1 - (gy1 - gy0) * fn(xv) / ymax))
        if len(pts) > 1:
            d.line(pts, fill=col, width=6, joint="curve")
        if label and k >= 1 and pts:
            d.text((pts[-1][0] + 14, pts[-1][1] - 18), label, font=f, fill=col)

    if stage == 0:
        ps = [1 + i * 0.25 for i in range(125)]
        d.line((gx0, gy1, gx1, gy1 - (gy1 - gy0) * 32 / 35), fill=S.LINE, width=3)
        d.text((gx1 + 14, gy1 - (gy1 - gy0) * 32 / 35 - 18), "linear (ideal)", font=f, fill=S.MUTED)
        for i, n in enumerate([64, 192, 320, 512]):
            curve(lambda p: n / (n / p + 2 * math.log2(p)), ps, 32, 35, cols[i], f"n = {n}")
        ctext(d, (gx0 + gx1) / 2, gy1 + 14, "number of processing elements p  (1 … 32)", f, S.TEXT)
        d.text((gx0 - 120, gy0), "S", font=S.font("bold", 40), fill=S.TEXT)
        msg = "Speedup saturates as p grows (Amdahl's law)  •  bigger n → better speedup"
    elif stage == 1:
        ps = [1 + i * 0.25 for i in range(125)]
        curve(lambda p: 1 / (1 + 2 * p * math.log2(p) / 192), ps, 32, 1.05, S.BAD, "n fixed")
        ctext(d, (gx0 + gx1) / 2, gy1 + 14, "number of processing elements p", f, S.TEXT)
        d.text((gx0 - 120, gy0), "E", font=S.font("bold", 40), fill=S.TEXT)
        msg = "(a) Fixed problem size: efficiency DROPS as processing elements are added — true for all systems"
    else:
        ns = [16 + i * 8 for i in range(124)]
        curve(lambda n: 1 / (1 + 2 * 8 * 3 / n), ns, 1000, 1.05, S.GOOD, "p fixed")
        ctext(d, (gx0 + gx1) / 2, gy1 + 14, "problem size W", f, S.TEXT)
        d.text((gx0 - 120, gy0), "E", font=S.font("bold", 40), fill=S.TEXT)
        msg = "(b) Fixed p: efficiency RISES with problem size — only in scalable systems"
    _cap(d, area, msg)


def superlinear_cache(d, area, s, stage, t):
    """Resource-based superlinearity: 0 one processor 80% cache hits → 21.6 ns per access,
    1 two processors 90% hits, 8% local, 2% remote → 17.8 ns → speedup 2 × 21.6 / 17.8 ≈ 2.43."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    GREY = (148, 163, 184)
    panels = [("1 processor  •  64 KB cache", [(0.8, "cache 80% × 2 ns", S.GOOD), (0.2, "DRAM 20% × 100 ns", _AMB)],
               "0.8×2 + 0.2×100 = 21.6 ns"),
              ("2 processors  •  smaller part each", [(0.9, "cache 90% × 2 ns", S.GOOD),
                                                      (0.08, "local 8% × 100", _AMB), (0.02, "remote 2% × 400", S.BAD)],
               "1.8 + 8 + 8 = 17.8 ns")]
    for i, (title, parts, res) in enumerate(panels):
        if i > stage:
            break
        a = seg(t, 0.05, 0.6) if i == stage else 1.0
        px0 = x0 + 20 + i * W / 2
        px1 = px0 + W / 2 - 60
        d.text((px0, y0 + 10), title, font=S.font("bold", 32), fill=S.TEXT)
        by0, by1 = y0 + 80, y0 + 170
        acc = 0
        for frac, lab, col in parts:
            xa = px0 + (px1 - px0) * acc
            xb = px0 + (px1 - px0) * min(acc + frac, a)
            if xb > xa + 1:
                d.rectangle((xa, by0, xb, by1), fill=col)
            acc += frac
        for j, (frac, lab, col) in enumerate(parts):
            d.rectangle((px0, by1 + 30 + j * 50, px0 + 30, by1 + 58 + j * 50), fill=col)
            d.text((px0 + 44, by1 + 26 + j * 50), lab, font=S.font("medium", 30), fill=S.TEXT)
        if a >= 1:
            d.text((px0, by1 + 200), "avg access:  " + res, font=S.font("bold", 34), fill=S.ACCENT_2)
    if stage >= 1 and t > 0.65:
        ctext(d, x0 + W / 2, y1 - 160, "Speedup = 2 × 21.6 / 17.8 ≈ 2.43  >  p = 2  →  superlinear!",
              S.font("display", 44), S.GOOD)
    msg = ["DRAM 100 ns • cache 2 ns • remote memory 400 ns", "More processors → more total cache → higher hit ratio"][
        min(stage, 1)]
    _cap(d, area, msg)



# ---------- CS621 Week 15: MapReduce, Hadoop, GFS, HDFS ----------
def _chip(d, x, y, w, h, text, col, k=1.0, fs=26):
    if k <= 0:
        return
    cx, cy = x + w / 2, y + h / 2
    d.rounded_rectangle((cx - w / 2 * k, cy - h / 2 * k, cx + w / 2 * k, cy + h / 2 * k), 8,
                        fill=mix(S.CARD_2, col, 0.35), outline=col, width=2)
    if k > 0.6:
        ctext(d, cx, cy - fs * 0.62, text, S.font("bold", fs), S.TEXT)


def word_count(d, area, s, stage, t):
    """Word count on the handout corpus: 0 Map → (word, 1) pairs, 1 Sort/group by key, 2 Reduce → counts."""
    x0, y0, x1, y1 = area
    lines = ["Jane likes toast with jam", "Joe likes toast", "Joe burnt the toast"]
    lcol = [S.ACCENT, S.ACCENT_2, _AMB]
    pairs = [(w.lower(), i) for i, ln in enumerate(lines) for w in ln.split()]
    keys = sorted({w for w, _ in pairs})
    cols_x = [x0, x0 + 470, x0 + 850, x0 + 1300]
    heads = ["Input", "Map → (word, 1)", "Sort / group", "Reduce → count"]
    hf = S.font("bold", 30)
    for c, h in enumerate(heads):
        if c <= stage + 1:
            d.text((cols_x[c], y0 + 4), h, font=hf, fill=S.MUTED)
    top = y0 + 56
    for i, ln in enumerate(lines):
        y = top + i * 150 + 40
        d.rounded_rectangle((cols_x[0], y, cols_x[0] + 430, y + 84), 12, fill=S.CARD_2, outline=lcol[i], width=3)
        ctext(d, cols_x[0] + 215, y + 24, ln, S.font("bold", 28), S.TEXT)
    ph = 40
    for j, (w, li) in enumerate(pairs):
        a = seg(t, 0.03 + j * 0.06, 0.15 + j * 0.06) if stage == 0 else 1.0
        _chip(d, cols_x[1], top + j * (ph + 4), 320, ph, f"({w}, 1)", lcol[li], k=pop(a), fs=24)
    if stage >= 1:
        rh = (len(pairs) * (ph + 4)) / len(keys)
        for k_i, key in enumerate(keys):
            a = seg(t, 0.03 + k_i * 0.09, 0.2 + k_i * 0.09) if stage == 1 else 1.0
            n = sum(1 for w, _ in pairs if w == key)
            _chip(d, cols_x[2], top + k_i * rh, 400, rh - 10, f"{key}: " + ", ".join(["1"] * n), S.ACCENT_2,
                  k=pop(a), fs=26)
    if stage >= 2:
        rh = (len(pairs) * (ph + 4)) / len(keys)
        for k_i, key in enumerate(keys):
            a = seg(t, 0.03 + k_i * 0.09, 0.2 + k_i * 0.09)
            n = sum(1 for w, _ in pairs if w == key)
            _chip(d, cols_x[3], top + k_i * rh, 300, rh - 10, f"{key}  {n}", S.GOOD, k=pop(a), fs=28)
    msg = ["MAP: every line is split into words and each word emits the pair (word, 1)",
           "SORT: the framework groups all pairs with the same key together",
           "REDUCE: the values of each key are added → final word counts"][min(stage, 2)]
    _cap(d, area, msg)


def hadoop_cluster(d, area, s, stage, t):
    """0 HDFS splits a big file into blocks scattered over the nodes, 1 MapReduce runs on each node over its own
    blocks (work goes to the data), output written to HDFS, 2 the cluster grows by simply adding a node."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    cols = _pcols()
    nb = 8
    fx0, fx1, fy = x0 + 40, x1 - 40, y0 + 20
    bw = (fx1 - fx0) / nb
    d.text((fx0, fy), "big file", font=S.font("bold", 28), fill=S.MUTED)
    nodes = 5 if stage >= 2 else 4
    nw = (W - 80 - 4 * 30) / 5
    ny0, ny1 = y1 - 400, y1 - 110
    for b in range(nb):
        d.rectangle((fx0 + b * bw + 2, fy + 44, fx0 + (b + 1) * bw - 2, fy + 104), outline=S.LINE, width=2)
    for nidx in range(nodes):
        k = pop(seg(t, 0.05, 0.4)) if (stage == 2 and nidx == 4) else 1.0
        if k <= 0:
            continue
        nx = x0 + 40 + nidx * (nw + 30)
        cx = nx + nw / 2
        w = nw * k
        d.rounded_rectangle((cx - w / 2, ny0, cx + w / 2, ny1), 16, fill=S.CARD, outline=S.GOOD if nidx == 4 else
                            S.LINE, width=3)
        if k > 0.6:
            ctext(d, cx, ny0 + 12, f"Node {nidx + 1}" + ("  (new)" if nidx == 4 else ""), S.font("bold", 28),
                  S.TEXT)
    for b in range(nb):
        nidx = b % 4
        slot = b // 4
        nx = x0 + 40 + nidx * (nw + 30)
        tx, ty = nx + 20 + slot * (nw / 2 - 10), ny0 + 70
        a = seg(t, 0.05 + b * 0.08, 0.3 + b * 0.08) if stage == 0 else 1.0
        sx, sy = fx0 + b * bw, fy + 44
        x, y = sx + (tx - sx) * a, sy + (ty - sy) * a
        w = bw - 4 + ((nw / 2 - 30) - bw + 4) * a
        d.rounded_rectangle((x, y, x + w, y + 60), 8, fill=mix(S.CARD_2, cols[b], 0.6), outline=cols[b], width=2)
        ctext(d, x + w / 2, y + 14, f"B{b + 1}", S.font("bold", 26), S.TEXT)
        if stage >= 1:
            pr = seg(t, 0.1, 0.7) if stage == 1 else 1.0
            py = ty + 80
            d.rounded_rectangle((tx, py, tx + nw / 2 - 30, py + 40), 8, outline=S.ACCENT_2, width=2)
            if pr * (nw / 2 - 34) > 4:
                d.rounded_rectangle((tx + 2, py + 2, tx + 2 + (nw / 2 - 34) * pr, py + 38), 6,
                                    fill=mix(S.CARD_2, S.ACCENT_2, 0.7))
            ctext(d, tx + (nw / 2 - 30) / 2, py + 6, "map", S.font("bold", 24), S.TEXT)
    if stage >= 1 and (stage > 1 or t > 0.72):
        ctext(d, x0 + W / 2, (fy + 104 + ny0) / 2 - 18, "reduce → output written on HDFS", S.font("bold", 32), S.GOOD)
    msg = ["HDFS: files are split into blocks that are scattered over the cluster",
           "MapReduce: each node runs map & reduce on the blocks it stores — work goes to the data",
           "Scalability: the cluster grows simply by adding new (cheap, commodity) nodes"][min(stage, 2)]
    _cap(d, area, msg)


def gfs_arch(d, area, s, stage, t):
    """GFS: 0 client asks the master (file name, chunk index) → gets (chunk handle, locations),
    1 client reads data directly from a chunkserver, 2 leases: primary orders mutations, secondaries follow."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    cli = (x0 + 20, y0 + 230, x0 + 320, y0 + 380)
    mas = (x0 + W * 0.36, y0 + 10, x0 + W * 0.74, y0 + 200)
    cs = [(x0 + W * 0.36 + i * (W * 0.215), y1 - 360, x0 + W * 0.36 + i * (W * 0.215) + W * 0.195, y1 - 120)
          for i in range(3)]
    box(d, cli, "Client", sub="application", fill=S.CARD_2, outline=S.ACCENT, size=36)
    box(d, mas, "Master", sub="all metadata • chunk locations", fill=S.CARD_2,
        outline=_AMB, size=36)
    chunks = [["c1", "c2"], ["c1", "c3"], ["c2", "c3", "c1"]]
    for i, b in enumerate(cs):
        prim = stage >= 2 and i == 0
        sec = stage >= 2 and i > 0
        d.rounded_rectangle(b, 16, fill=S.CARD, outline=S.GOOD if prim else S.LINE, width=4 if prim else 3)
        lab = f"Chunkserver {i + 1}" + ("  PRIMARY" if prim else ("  secondary" if sec else ""))
        ctext(d, (b[0] + b[2]) / 2, b[1] + 10, lab, S.font("bold", 24), S.GOOD if prim else S.TEXT)
        for j, c in enumerate(chunks[i]):
            cx0 = b[0] + 14 + j * ((b[2] - b[0] - 28) / 3)
            d.rounded_rectangle((cx0, b[1] + 60, cx0 + (b[2] - b[0] - 28) / 3 - 8, b[1] + 120), 8,
                                fill=mix(S.CARD_2, S.ACCENT_2, 0.4), outline=S.ACCENT_2, width=2)
            ctext(d, cx0 + ((b[2] - b[0] - 28) / 3 - 8) / 2, b[1] + 74, c, S.font("bold", 24), S.TEXT)
        if stage < 2:
            ctext(d, (b[0] + b[2]) / 2, b[1] + 140, "64 MB chunks • 3 replicas", S.font("medium", 22), S.MUTED)
    f = S.font("bold", 26)
    if stage == 0:
        a = seg(t, 0.1, 0.4)
        b = seg(t, 0.5, 0.8)
        sx, sy = cli[2], cli[1] + 30
        tx, ty = mas[0], mas[3] - 40
        if a > 0:
            arrow(d, sx, sy, sx + (tx - sx) * a, sy + (ty - sy) * a, _AMB, width=5, head=18)
            if a >= 1:
                d.text((sx + 20, sy - 110), "(file name, chunk index)", font=f, fill=_AMB)
        if b > 0:
            arrow(d, tx, ty + 30, tx + (sx - tx) * b, ty + 30 + (sy + 60 - ty - 30) * b, S.GOOD, width=5, head=18)
            if b >= 1:
                d.text((sx + 40, sy + 40), "(chunk handle, locations)", font=f, fill=S.GOOD)
        msg = "Step 1: contact the single master → it returns the chunk handle and replica locations"
    elif stage == 1:
        b0 = cs[0]
        tx, ty = b0[0], b0[1] + 40
        sx, sy = cli[2], cli[3] - 30
        a = seg(t, 0.1, 0.4)
        if a > 0:
            arrow(d, sx, sy, sx + (tx - sx) * a, sy + (ty - sy) * a, S.ACCENT_2, width=5, head=18)
        for r in range(4):
            fr = (t - 0.45 - r * 0.1) / 0.3
            _dot(d, tx - 10, ty + 40, sx + 10, sy + 30, fr, S.GOOD, sz=18)
        if t > 0.4:
            d.text((cli[0], cli[3] + 30), "data flows directly —", font=f, fill=S.GOOD)
            d.text((cli[0], cli[3] + 64), "never through the master", font=f, fill=S.GOOD)
        msg = "Step 2: contact one of the chunkservers → obtain the data"
    else:
        p = cs[0]
        for r, m in enumerate(["m1", "m2", "m3"]):
            a = seg(t, 0.05 + r * 0.1, 0.25 + r * 0.1)
            _dot(d, cli[2], cli[3] - 20, p[0], p[1] + 160, a, _AMB, sz=20)
        for i in (1, 2):
            b = cs[i]
            a = seg(t, 0.5, 0.8)
            if a > 0:
                pa = cs[i - 1]
                arrow(d, pa[2], b[1] + 200, pa[2] + (b[0] - pa[2]) * a, b[1] + 200, S.GOOD, width=5, head=16)
        if t > 0.45:
            ctext(d, (p[0] + p[2]) / 2, p[1] + 150, "order: m1 → m2 → m3", S.font("bold", 24), S.GOOD)
        if t > 0.8:
            for i in (1, 2):
                b = cs[i]
                ctext(d, (b[0] + b[2]) / 2, b[1] + 150, "same order ✓", S.font("bold", 24), S.GOOD)
        msg = "Leases: the master grants a lease to a PRIMARY replica; it fixes the mutation order, secondaries follow"
    _cap(d, area, msg)


def hdfs_nodes(d, area, s, stage, t):
    """HDFS: 0 file divided into 64 MB blocks stored on datanodes, which send block reports to the namenode,
    1 namenode failure → filesystem unusable; prevention: namenode file backup + secondary namenode."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    cols = _pcols()
    nn = (x0 + W * 0.3, y0 + 10, x0 + W * 0.7, y0 + 190)
    failed = stage >= 1 and t > 0.1
    box(d, nn, "Namenode (master)", sub="namespace image + edit log", fill=S.CARD_2,
        outline=S.BAD if failed else _AMB, size=34)
    nd = 4
    dw = (W - 80 - 3 * 30) / nd
    dy0, dy1 = y1 - 330, y1 - 120
    for i in range(nd):
        bx = x0 + 40 + i * (dw + 30)
        d.rounded_rectangle((bx, dy0, bx + dw, dy1), 16, fill=S.CARD, outline=S.LINE, width=3)
        ctext(d, bx + dw / 2, dy0 + 10, f"Datanode {i + 1}", S.font("bold", 26), S.TEXT)
    blocks = [(0, 0), (1, 1), (2, 2), (3, 3), (4, 0), (5, 2)]
    slot = {}
    for b, (bi, ni) in enumerate(blocks):
        k = slot.get(ni, 0)
        slot[ni] = k + 1
        bx = x0 + 40 + ni * (dw + 30) + 20 + k * (dw / 2 - 10)
        by = dy0 + 70
        a = seg(t, 0.05 + b * 0.07, 0.25 + b * 0.07) if stage == 0 else 1.0
        if a <= 0:
            continue
        sx, sy = (nn[0] + nn[2]) / 2 - 60, nn[3] + 40
        x, y = sx + (bx - sx) * a, sy + (by - sy) * a
        d.rounded_rectangle((x, y, x + dw / 2 - 30, y + 60), 8, fill=mix(S.CARD_2, cols[bi], 0.6),
                            outline=cols[bi], width=2)
        ctext(d, x + (dw / 2 - 30) / 2, y + 6, f"block {bi + 1}", S.font("bold", 22), S.TEXT)
        ctext(d, x + (dw / 2 - 30) / 2, y + 32, "64 MB", S.font("medium", 18), S.TEXT)
    if stage == 0:
        rp = seg(t, 0.62, 0.9)
        for i in range(nd):
            bx = x0 + 40 + i * (dw + 30) + dw / 2
            if rp > 0:
                ty = nn[3] + 6
                tx = (nn[0] + nn[2]) / 2 + (i - 1.5) * 90
                arrow(d, bx, dy0 - 4, bx + (tx - bx) * rp, dy0 - 4 + (ty - dy0 + 4) * rp, S.GOOD, width=3, head=14)
        if rp >= 1:
            ctext(d, x0 + W / 2, (nn[3] + dy0) / 2 - 10, "block reports", S.font("bold", 28), S.GOOD)
        msg = "Files are divided into 64 MB blocks on datanodes (workers); the namenode keeps the metadata"
    else:
        if failed:
            d.line((nn[0], nn[1], nn[2], nn[3]), fill=S.BAD, width=8)
            d.line((nn[0], nn[3], nn[2], nn[1]), fill=S.BAD, width=8)
        a = seg(t, 0.45, 0.65)
        b = seg(t, 0.65, 0.85)
        if a > 0:
            k = pop(a)
            bb = (x0 + 20, y0 + 40, x0 + 20 + 380 * k, y0 + 160)
            if k > 0.3:
                box(d, bb, "Namenode file backup", fill=S.CARD_2, outline=S.GOOD, size=28)
        if b > 0:
            k = pop(b)
            bb = (x1 - 20 - 380 * k, y0 + 40, x1 - 20, y0 + 160)
            if k > 0.3:
                box(d, bb, "Secondary namenode", fill=S.CARD_2, outline=S.GOOD, size=28)
        if t > 0.15:
            ctext(d, x0 + W / 2, (nn[3] + dy0) / 2 - 10, "no namenode → filesystem unusable, files lost",
                  S.font("bold", 30), S.BAD)
        msg = "Namenode failure prevention: file backup and a secondary namenode (Hadoop 2.x: Federation, HA)"
    _cap(d, area, msg)


FUNCS = dict(serial_vs_parallel=serial_vs_parallel, split_problem=split_problem, cores=cores, timeline=timeline,
             load_balance=load_balance, distributed_system=distributed_system,
             parallel_vs_distributed=parallel_vs_distributed, wora=wora, layers=layers, cycle=cycle,
             categories=categories, commit_2pc=commit_2pc,
             reliable_multicast=reliable_multicast, recovery=recovery,
             class_objects=class_objects, static_counter=static_counter, ability_job_fit=ability_job_fit,
             array_distribution=array_distribution, master_slave=master_slave,
             concurrency=concurrency, memory_pyramid=memory_pyramid, fire_hose=fire_hose,
             cache_effect=cache_effect, topology=topology, switching=switching, interconnect=interconnect,
             ops_timeline=ops_timeline, replication=replication,
             cpu_vs_gpu=cpu_vs_gpu, gpu_hierarchy=gpu_hierarchy, code_migration=code_migration,
             vm_migration=vm_migration, msg_modes=msg_modes,
             thread_models=thread_models, thread_sync=thread_sync,
             task_graph=task_graph, granularity=granularity, recursive_min=recursive_min,
             io_patterns=io_patterns, lustre=lustre, stripe_layout=stripe_layout, mpiio_modes=mpiio_modes,
             buffered_io=buffered_io, overhead_profile=overhead_profile, tree_sum=tree_sum,
             speedup_curve=speedup_curve, superlinear_cache=superlinear_cache, word_count=word_count,
             hadoop_cluster=hadoop_cluster, gfs_arch=gfs_arch, hdfs_nodes=hdfs_nodes)



# ---------- CS501 Lecture 6: register transfers with digital logic ----------
def _reg(d, x, y, w, h, name, val=None, hot=False, col=None):
    box(d, (x - w / 2, y - h / 2, x + w / 2, y + h / 2), name, sub=val, fill=S.CARD_2,
        outline=(S.GOOD if hot else (col or S.LINE)), size=28, width=5 if hot else 3)


def _tri(d, x, y, on, size=18):
    """Tri-state buffer triangle pointing down (enabled = green, else grey + 'Z')."""
    col = S.GOOD if on else S.LINE
    d.polygon([(x - size, y - size * 0.8), (x + size, y - size * 0.8), (x, y + size * 0.8)],
              fill=col if on else None, outline=col, width=3)


def _bits(d, x, y, bits, col, f=None):
    f = f or S.font("bold", 30)
    ctext(d, x, y, bits, f, col)


def register_bus(d, area, s, stage, t):
    """0 point-to-point: n registers need n(n-1) connections (5 → 20), 1 shared bus: tri-state buffers, only ONE
    register writes on the bus (R1out), any can read (LR5), 2 R4 ← R3 + R2 in 3 steps with registers A and C and
    a 4-bit adder, 3 barrel shifter: any number of shifts in ONE clock (S1 S0 = 10 → 2 places)."""
    import math
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    hh = y1 - y0
    small = S.font("medium", 30)
    if stage == 0:
        n = 5
        r = min(hh * 0.36, 300)
        cy = y0 + hh * 0.45
        pts = [(cx + r * math.cos(-math.pi / 2 + 2 * math.pi * i / n), cy + r * math.sin(-math.pi / 2 + 2 * math.pi * i / n))
               for i in range(n)]
        k = seg(t, 0.05, 0.85)
        pairs = [(i, j) for i in range(n) for j in range(n) if i < j]
        shown = int(round(k * len(pairs)))
        for (i, j) in pairs[:shown]:
            (ax, ay), (bx, by) = pts[i], pts[j]
            d.line((ax + 6, ay, bx + 6, by), fill=S.ACCENT, width=3)
            d.line((ax - 6, ay, bx - 6, by), fill=S.ACCENT_2, width=3)
        for i, (x, y) in enumerate(pts):
            _reg(d, x, y, 130, 74, f"R{i}")
        cnt = shown * 2
        box(d, (x1 - 430, y0 + 20, x1 - 20, y0 + 130), f"{cnt} connections", sub="n(n-1) = 5 × 4 = 20",
            fill=S.CARD, outline=S.BAD if cnt >= 20 else S.LINE, size=34)
        msg = "Point-to-point: every register wired to every other one → n(n-1) links, does not scale"
    elif stage == 1:
        n = 8
        by = y0 + hh * 0.62
        xs = [x0 + 110 + i * (x1 - x0 - 220) / (n - 1) for i in range(n)]
        d.rounded_rectangle((x0 + 30, by - 12, x1 - 30, by + 12), 8, fill=S.LINE)
        ctext(d, cx, by + 22, "4-bit BUS", S.font("bold", 30), S.MUTED)
        src, dst = 1, 5
        k = seg(t, 0.15, 0.55)
        k2 = seg(t, 0.55, 0.9)
        for i, x in enumerate(xs):
            ry = y0 + hh * 0.22
            hot_out = i == src and k > 0
            hot_in = i == dst and k2 > 0
            _reg(d, x, ry, 120, 80, f"R{i}", "1011" if (i == src or (i == dst and k2 > 0.95)) else None,
                 hot=hot_out or hot_in)
            _tri(d, x, ry + 95, hot_out)
            d.line((x, ry + 40, x, ry + 80), fill=S.LINE, width=3)
            d.line((x, ry + 110, x, by - 12), fill=S.GOOD if hot_out else S.LINE, width=5 if hot_out else 3)
            if not hot_out:
                ctext(d, x + 34, ry + 80, "Z", S.font("bold", 24), S.DIM)
        if k > 0:
            _bits(d, xs[src] + (xs[dst] - xs[src]) * k2, by - 58, "1011", S.GOOD)
        if k2 > 0:
            arrow(d, xs[dst] + 40, by - 14, xs[dst] + 40, y0 + hh * 0.22 + 44, S.ACCENT_2, width=5)
        ctext(d, xs[src], y0 + 18, "R1out = 1", small, S.GOOD)
        ctext(d, xs[dst], y0 + 18, "LR5 = 1" if k2 > 0 else "", small, S.ACCENT_2)
        msg = "Shared bus + tri-state buffers: only ONE register writes on the bus at a time, any register can read"
    elif stage == 2:
        by = y0 + hh * 0.52
        d.rounded_rectangle((x0 + 30, by - 12, x1 - 30, by + 12), 8, fill=S.LINE)
        ctext(d, x0 + 120, by + 22, "BUS", S.font("bold", 28), S.MUTED)
        regs = {"R2": "0011", "R3": "0101", "R4": None}
        rx = {"R2": x0 + 160, "R3": x0 + 360, "R4": x0 + 560}
        ax, addx, ccx = x1 - 640, x1 - 420, x1 - 170
        st1, st2, st3 = seg(t, 0.0, 0.3), seg(t, 0.33, 0.63), seg(t, 0.66, 0.95)
        ry = y0 + hh * 0.2
        for nme, x in rx.items():
            hot = (nme == "R3" and 0 < st1 < 1) or (nme == "R2" and 0 < st2 < 1) or (nme == "R4" and st3 > 0)
            val = regs[nme] if nme != "R4" else ("1000" if st3 > 0.95 else None)
            _reg(d, x, ry, 150, 90, nme, val, hot=hot)
            d.line((x, ry + 45, x, by - 12), fill=S.GOOD if hot else S.LINE, width=4 if hot else 2)
        ay = y0 + hh * 0.2
        _reg(d, ax, ay, 150, 90, "A", "0101" if st1 > 0.95 else None, hot=0 < st1 < 1)
        d.line((ax, ay + 45, ax, by - 12), fill=S.LINE, width=2)
        ady = y0 + hh * 0.8
        box(d, (addx - 110, ady - 55, addx + 110, ady + 55), "4-bit ADDER", fill=S.CARD, outline=S.ACCENT, size=28)
        d.line((ax, ay + 45, ax, ady - 30), fill=S.ACCENT, width=3)
        d.line((ax, ady - 30, addx - 60, ady - 55), fill=S.ACCENT, width=3)
        d.line((addx, by + 12, addx, ady - 55), fill=S.ACCENT, width=3)
        _reg(d, ccx, ady, 150, 90, "C", "1000" if st2 > 0.95 else None, hot=(0 < st2 < 1) or (0 < st3 < 1))
        arrow(d, addx + 110, ady, ccx - 75, ady, S.GOOD if st2 > 0.5 else S.LINE, width=4)
        d.line((ccx, ady - 45, ccx, by + 12), fill=S.GOOD if 0 < st3 else S.LINE, width=3)
        steps = ["1  R3out, LA :  A ← R3", "2  R2out, LC :  C ← A + bus", "3  Cout, LR4 :  R4 ← C"]
        cur = 0 if st1 < 1 else (1 if st2 < 1 else 2)
        for i, tx in enumerate(steps):
            col = S.GOOD if i == cur else (S.TEXT if i < cur else S.DIM)
            d.text((x0 + 40, y0 + hh * 0.66 + i * 46), tx, font=S.font("bold", 32), fill=col)
        msg = "(opc = 1) : R4 ← R3 + R2  — done in 3 steps over the one shared bus"
    else:
        bits_in = "1011"
        f = S.font("bold", 56)
        iy, oy = y0 + hh * 0.12, y0 + hh * 0.66
        xs = [cx - 240 + i * 160 for i in range(4)]
        for i, b in enumerate(bits_in):
            box(d, (xs[i] - 55, iy, xs[i] + 55, iy + 90), b, fill=S.CARD_2, outline=S.ACCENT, size=48)
            ctext(d, xs[i], iy - 40, f"in{3 - i}", small, S.MUTED)
        box(d, (cx - 340, iy + 140, cx + 340, iy + 260), "Barrel shifter  (4 multiplexers)", fill=S.CARD,
            outline=S.ACCENT_2, size=36)
        box(d, (cx + 380, iy + 150, cx + 620, iy + 250), "S1 S0 = 1 0", sub="2 places", fill=S.CARD_2,
            outline=S.GOOD, size=30)
        k = seg(t, 0.25, 0.75)
        out = "1110" if s.get("rotate", True) else "0010"
        for i in range(4):
            j = (i + 2) % 4
            sx, ex = xs[i], xs[j]
            if k > 0:
                d.line((sx, iy + 260, sx + (ex - sx) * k, iy + 260 + (oy - iy - 260) * k), fill=S.GOOD, width=4)
        for i, b in enumerate(out):
            show = k > 0.95
            box(d, (xs[i] - 55, oy, xs[i] + 55, oy + 90), b if show else "", fill=S.CARD_2,
                outline=S.GOOD if show else S.LINE, size=48)
            ctext(d, xs[i], oy + 100, f"out{3 - i}", small, S.MUTED)
        msg = "Rotate right 2 times in ONE clock period — a shift register would need one clock per shift"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 32), fill=S.MUTED)


FUNCS["register_bus"] = register_bus


# ---------- CS501 Lecture 7: FALCON-A ----------
def falcon_a(d, area, s, stage, t):
    """0 programmer's view: CPU with R0-R7 (16-bit), PC, IR; memory 2^16 x 8 bits; I/O space 256 ports,
    1 why 5 + 3 bits: 32 instructions → 5-bit op-code, 8 registers → 3-bit field, a 16-bit instruction
    (op-code | ra | rb | rc | unused), 2 big-endian: the 16-bit word 1234h at address 100 → 12 at 100, 34 at 101."""
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    hh = y1 - y0
    small = S.font("medium", 28)
    if stage == 0:
        a1, a2, a3 = seg(t, 0.0, 0.4), seg(t, 0.35, 0.65), seg(t, 0.6, 0.9)
        cpu = (x0 + 30, y0 + 10, x0 + 940, y1 - 80)
        d.rounded_rectangle(cpu, 22, outline=S.ACCENT, width=4, fill=S.CARD)
        d.text((cpu[0] + 24, cpu[1] + 14), "CPU", font=S.font("bold", 36), fill=S.ACCENT)
        for i in range(8):
            k = seg(a1, i / 10, i / 10 + 0.3)
            if k <= 0:
                continue
            col, row = i % 2, i // 2
            x = cpu[0] + 70 + col * 230
            y = cpu[1] + 90 + row * 100
            box(d, (x, y, x + 200, y + 80), f"R{i}", sub="16 bits", fill=S.CARD_2,
                outline=mix(S.LINE, S.ACCENT_2, k), size=30)
        ctext(d, cpu[0] + 285, cpu[1] + 500, "Register file: 8 GPRs", small, S.MUTED)
        if a1 > 0.8:
            for j, (nm, sb) in enumerate((("PC", "Program Counter"), ("IR", "Instruction Register"))):
                y = cpu[1] + 120 + j * 170
                box(d, (cpu[0] + 540, y, cpu[2] - 30, y + 120), nm, sub=sb, fill=S.CARD_2, outline=S.GOOD, size=40)
            ctext(d, (cpu[0] + 540 + cpu[2] - 30) / 2, cpu[1] + 450, "special-purpose", small, S.MUTED)
        if a2 > 0:
            mx = x0 + 1000
            mw = 420
            d.rounded_rectangle((mx, y0 + 10, mx + mw, y1 - 80), 22, outline=S.ACCENT_2, width=4, fill=S.CARD)
            d.text((mx + 24, y0 + 24), "Main memory", font=S.font("bold", 34), fill=S.ACCENT_2)
            rows = int(7 * a2)
            for r in range(rows):
                y = y0 + 80 + r * 56
                lab = ["0", "1", "2", "3", "...", "65534", "65535"][r]
                d.rounded_rectangle((mx + 140, y, mx + mw - 30, y + 50), 8, fill=S.CARD_2, outline=S.LINE, width=2)
                d.text((mx + 24, y + 8), lab, font=small, fill=S.MUTED)
                if lab != "...":
                    ctext(d, (mx + 140 + mx + mw - 30) / 2, y + 8, "8 bits", small, S.TEXT)
            ctext(d, mx + mw / 2, y1 - 180, "2¹⁶ cells × 1 byte", S.font("bold", 30), S.TEXT)
            ctext(d, mx + mw / 2, y1 - 140, "word = 2 bytes", small, S.MUTED)
        if a3 > 0:
            k = pop(a3)
            box(d, scaled(x1 - 175, y0 + hh * 0.38, 300, 230, k), "I/O space", sub="256 bytes, 8-bit ports",
                fill=S.CARD, outline=S.GOOD, size=38)
        msg = "Programmer's view of FALCON-A: 8 × 16-bit registers + PC + IR, 64 KB memory, 256 I/O ports"
    elif stage == 1:
        f = S.font("bold", 40)
        k1, k2, k3 = seg(t, 0.0, 0.3), seg(t, 0.3, 0.6), seg(t, 0.6, 0.95)
        box(d, (x0 + 60, y0 + 10, x0 + 840, y0 + 130), "32 instructions → 5-bit op-code", sub="2⁵ = 32",
            fill=S.CARD_2, outline=S.ACCENT if k1 > 0 else S.LINE, size=38)
        if k2 > 0:
            box(d, (x1 - 840, y0 + 10, x1 - 60, y0 + 130), "8 registers → 3-bit field", sub="2³ = 8",
                fill=S.CARD_2, outline=S.ACCENT_2, size=38)
        fields = [("op-code", 5, S.ACCENT), ("ra", 3, S.ACCENT_2), ("rb", 3, S.GOOD), ("rc", 3, S.GOOD),
                  ("unused", 2, S.LINE)]
        cw = (x1 - x0 - 200) / 16
        bx, by = x0 + 100, y0 + hh * 0.42
        bit = 0
        for nm, n, col in fields:
            show = k3 > 0 or nm == "op-code" and k1 > 0.5 or nm == "ra" and k2 > 0.5
            for b in range(n):
                xx = bx + (bit + b) * cw
                d.rectangle((xx, by, xx + cw - 4, by + 90), fill=S.CARD_2, outline=col if show else S.LINE, width=3)
                ctext(d, xx + cw / 2 - 2, by - 40, str(15 - bit - b), S.font("medium", 24), S.DIM)
            if show:
                ctext(d, bx + (bit + n / 2) * cw, by + 110, f"{nm} ({n})", f if n > 2 else S.font("bold", 30), col if col != S.LINE else S.MUTED)
            bit += n
        if k3 > 0:
            ctext(d, cx, by + 200, "e.g.  add ra, rb, rc  →  every instruction is 16 bits (fixed length)",
                  S.font("bold", 36), mix(S.MUTED, S.TEXT, k3))
        msg = "Op-code bits = log₂(number of instructions) • register field bits = log₂(number of registers)"
    else:
        k1, k2, k3 = seg(t, 0.0, 0.3), seg(t, 0.3, 0.65), seg(t, 0.65, 0.95)
        wy = y0 + hh * 0.08
        box(d, (cx - 380, wy, cx - 10, wy + 120), "12", sub="high byte (MSB)", fill=S.CARD_2, outline=S.ACCENT, size=52)
        box(d, (cx + 10, wy, cx + 380, wy + 120), "34", sub="low byte (LSB)", fill=S.CARD_2, outline=S.ACCENT_2, size=52)
        ctext(d, cx, wy - 46, "16-bit word = 1234h", S.font("bold", 34), S.TEXT)
        my = y0 + hh * 0.48
        for i, (adr, val, col, k) in enumerate((("100", "12", S.ACCENT, k2), ("101", "34", S.ACCENT_2, k3))):
            y = my + i * 120
            d.text((cx - 420, y + 28), f"address {adr}", font=S.font("bold", 34), fill=S.MUTED)
            d.rounded_rectangle((cx - 120, y, cx + 200, y + 100), 12, fill=S.CARD_2, outline=col if k > 0.95 else S.LINE, width=4)
            if k > 0:
                sx = (cx - 195) if i == 0 else (cx + 195)
                ex, ey = cx + 40, y + 50
                px, py = sx + (ex - sx) * k, (wy + 60) + (ey - wy - 60) * k
                ctext(d, px, py - 30, val, S.font("bold", 52), col)
        if k1 > 0:
            ctext(d, cx + 560, my + 80, "lower address", S.font("bold", 32), mix(S.DIM, S.GOOD, k1))
            ctext(d, cx + 560, my + 125, "gets the BIG end", S.font("bold", 32), mix(S.DIM, S.GOOD, k1))
        msg = "Big-endian: the most significant byte is stored at the lower address"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 32), fill=S.MUTED)


FUNCS["falcon_a"] = falcon_a


# ---------- CS501 Lecture 8: FALCON-A instruction formats ----------
_FMT = {
    0: ("Type I", "nop, reset, halt, int, iret", [("op-code", 5, "A"), ("unused", 11, "L")]),
    1: ("Type II", "movi, in, out, ret, jz, jnz, jpl, jmi, jump", [("op-code", 5, "A"), ("ra", 3, "B"), ("c2 (constant)", 8, "G")]),
    2: ("Type III", "addi, subi, andi, ori, shiftl, shiftr, asr, load, store", [("op-code", 5, "A"), ("ra", 3, "B"), ("rb", 3, "G"), ("c1", 5, "Y")]),
    3: ("Type IV", "add, sub, mul, div, and, or", [("op-code", 5, "A"), ("ra", 3, "B"), ("rb", 3, "G"), ("rc", 3, "Y"), ("unused", 2, "L")]),
}


def _fmt_bar(d, x0, x1, y, fields, k=1.0, bits=None, h=80):
    cols = {"A": S.ACCENT, "B": S.ACCENT_2, "G": S.GOOD, "Y": mix(S.ACCENT, S.GOOD, 0.5), "L": S.LINE}
    cw = (x1 - x0) / 16
    b = 0
    for nm, n, c in fields:
        col = cols[c]
        fx0, fx1 = x0 + b * cw, x0 + (b + n) * cw - 6
        d.rounded_rectangle((fx0, y, fx1, y + h), 10, fill=S.CARD_2, outline=mix(S.LINE, col, k), width=4)
        lab = f"{nm}  ({n})" if n >= 4 else nm
        ctext(d, (fx0 + fx1) / 2, y + (12 if bits else h / 2 - 20), lab,
              S.font("bold", 30 if n >= 3 else 24), col if c != "L" else S.MUTED)
        if bits:
            ctext(d, (fx0 + fx1) / 2, y + h - 48, bits[b:b + n], S.font("bold", 36), S.TEXT)
        b += n
    sf = S.font("medium", 22)
    ctext(d, x0 + cw / 2, y - 34, "15", sf, S.DIM)
    ctext(d, x1 - cw / 2, y - 34, "0", sf, S.DIM)


def falcon_formats(d, area, s, stage, t):
    """0-3: Type I / II / III / IV instruction formats (built-up list, current one highlighted),
    4: binary encoding of addi r4, r3, 4 → 0C64h, 5: near (PC-relative) vs far (register-relative) jump."""
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    if stage <= 3:
        rowh = (y1 - y0 - 80) / 4
        for i in range(stage + 1):
            nm, ins, fields = _FMT[i]
            k = seg(t, 0.0, 0.5) if i == stage else 1.0
            y = y0 + 30 + i * rowh
            cur = i == stage
            d.text((x0 + 10, y + 14), nm, font=S.font("bold", 38), fill=S.ACCENT if cur else S.MUTED)
            _fmt_bar(d, x0 + 230, x1 - 20, y, fields, k if cur else 0.35, h=70)
            if cur:
                ctext(d, (x0 + 230 + x1 - 20) / 2, y + 84, ins, S.font("medium", 28), mix(S.DIM, S.TEXT, seg(t, 0.4, 0.8)))
        msg = "Every FALCON-A instruction is 16 bits; the op-code is always bits 15-11"
    elif stage == 4:
        k1, k2, k3 = seg(t, 0.0, 0.3), seg(t, 0.3, 0.6), seg(t, 0.6, 0.9)
        ctext(d, cx, y0 + 10, "addi  r4, r3, 4", S.font("bold", 60), S.ACCENT)
        ctext(d, cx, y0 + 90, "Type III:   op-code = 1,   ra = r4,   rb = r3,   c1 = 4", S.font("medium", 32), S.MUTED)
        bits = "0000110001100100"
        shown = "".join(c if j < int(16 * k2 + 0.5) else " " for j, c in enumerate(bits)) if k2 < 1 else bits
        _fmt_bar(d, x0 + 80, x1 - 80, y0 + 220, _FMT[2][2], max(k1, 0.3), bits=shown, h=140)
        if k3 > 0:
            ctext(d, cx, y0 + 430, "0000 1100 0110 0100", S.font("bold", 46), mix(S.DIM, S.TEXT, k3))
            ctext(d, cx, y0 + 500, "=  0C64h", S.font("bold", 64), mix(S.DIM, S.GOOD, k3))
        msg = "Encode: op-code → 5 bits, each register → 3 bits, the constant → binary in its field"
    else:
        k1, k2 = seg(t, 0.0, 0.45), seg(t, 0.5, 0.95)
        w = (x1 - x0 - 120) / 2
        for j, (title, cond, rtl, k, col) in enumerate((
                ("Near jump (PC-relative)", "ra = 0", "PC ← PC + C2", k1, S.ACCENT),
                ("Far jump (register-relative)", "ra ≠ 0", "PC ← R[ra] + C2", k2, S.ACCENT_2))):
            bx = x0 + 40 + j * (w + 40)
            if k <= 0:
                continue
            d.rounded_rectangle((bx, y0 + 20, bx + w, y1 - 120), 22, fill=S.CARD, outline=col, width=4)
            ctext(d, bx + w / 2, y0 + 50, title, S.font("bold", 40), col)
            ctext(d, bx + w / 2, y0 + 140, "jump [ra + C2]", S.font("bold", 46), S.TEXT)
            ctext(d, bx + w / 2, y0 + 230, f"when {cond}", S.font("medium", 36), S.MUTED)
            box(d, (bx + 60, y0 + 310, bx + w - 60, y0 + 420), rtl, fill=S.CARD_2, outline=col, size=44)
            ctext(d, bx + w / 2, y0 + 460, "C2: 8 bits, sign-extended: -128 .. +127", S.font("medium", 28), S.MUTED)
        msg = "Same jump instruction: ra = 0 → near (PC-relative), ra ≠ 0 → far (register-relative)"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 32), fill=S.MUTED)


FUNCS["falcon_formats"] = falcon_formats


# ---------- CS501 Lecture 9: RTL fetch-execute, EAGLE formats ----------
def rtl_fetch(d, area, s, stage, t):
    """0 instruction fetch: Strt sets Run, then IR ← M[PC], PC ← PC + 2 in the same clock (old PC used),
    1 ',' = same clock pulse vs ';' = successive clock pulses, 2 execute: op-code picks ONE of the disjoint
    conditional statements, then iF again (the fetch-execute cycle)."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    f30, f36 = S.font("bold", 30), S.font("bold", 36)
    if stage == 0:
        mem = [(8, "addi r1, r2, 3"), (10, "sub  r3, r4, r5"), (12, "load r6, 4[r2]"), (14, "halt")]
        mx0, mx1 = x0 + W * 0.56, x1 - 20
        d.text((mx0, y0 + 4), "Memory  M", font=f30, fill=S.MUTED)
        rh = 86
        a = seg(t, 0.35, 0.65)
        for i, (adr, ins) in enumerate(mem):
            y = y0 + 50 + i * (rh + 12)
            hot = adr == 10 and a > 0
            d.rounded_rectangle((mx0, y, mx1, y + rh), 12, fill=S.CARD_2, outline=S.ACCENT if hot else S.LINE,
                                width=4 if hot else 2)
            d.text((mx0 + 18, y + 24), str(adr), font=f30, fill=S.MUTED)
            d.text((mx0 + 110, y + 22), ins, font=f36, fill=S.TEXT)
        # run / start
        k0 = seg(t, 0.05, 0.25)
        run_on = k0 >= 1
        d.rounded_rectangle((x0 + 20, y0 + 50, x0 + 240, y0 + 130), 40, fill=S.ACCENT_2 if k0 > 0.3 else S.CARD_2,
                            outline=S.ACCENT_2, width=3)
        ctext(d, x0 + 130, y0 + 72, "Strt", f36, S.BG_BOTTOM if k0 > 0.3 else S.TEXT)
        d.ellipse((x0 + 290, y0 + 60, x0 + 350, y0 + 120), fill=S.GOOD if run_on else S.CARD_2, outline=S.GOOD, width=3)
        d.text((x0 + 370, y0 + 70), "Run = " + ("1" if run_on else "0"), font=f36, fill=S.GOOD if run_on else S.MUTED)
        # PC and IR
        pc = (x0 + 20, y0 + 200, x0 + 420, y0 + 300)
        ir = (x0 + 20, y0 + 360, x0 + 620, y0 + 460)
        b = seg(t, 0.65, 0.85)
        pcv = "12" if b >= 0.5 else "10"
        box(d, pc, f"PC = {pcv}", fill=S.CARD_2, outline=S.ACCENT if b > 0 else S.LINE, size=44)
        box(d, ir, "IR = " + ("sub r3, r4, r5" if a >= 1 else "…"), fill=S.CARD_2,
            outline=S.ACCENT_2 if a > 0 else S.LINE, size=40)
        if a > 0:
            ty = y0 + 50 + 1 * (rh + 12) + rh / 2
            arrow(d, mx0 - 6, ty, mx0 - 6 + (ir[2] + 10 - mx0 + 6) * a, ty + (ir[1] + 50 - ty) * a, S.ACCENT_2,
                  width=5, head=18)
        if b > 0:
            ctext(d, pc[2] + 120, pc[1] + 30, "+2", S.font("bold", 44), S.ACCENT)
        if t > 0.86:
            ctext(d, x0 + W * 0.28, y0 + 500, "old PC (10) is used for M[PC]; PC becomes 12 afterwards",
                  S.font("bold", 28), S.GOOD)
        msg = "iF := ( !Run&Strt : Run ← 1,  Run : (IR ← M[PC], PC ← PC + 2; iE) )"
    elif stage == 1:
        cw = (W - 300) / 3
        lx = x0 + 260
        for c in range(3):
            xx = lx + c * cw
            d.rounded_rectangle((xx + 6, y0 + 10, xx + cw - 6, y0 + 70), 12, fill=S.CARD_2, outline=S.LINE, width=2)
            ctext(d, xx + cw / 2, y0 + 22, f"clock {c + 1}", f30, S.MUTED)
        rows = [("A , B", [(0, "A"), (0, "B")], S.ACCENT_2, "same clock pulse • order does not matter"),
                ("A ; B", [(0, "A"), (1, "B")], _AMB, "successive clock pulses • A finishes before B")]
        for r, (lab, items, col, note) in enumerate(rows):
            y = y0 + 130 + r * 230
            k = seg(t, 0.1 + r * 0.4, 0.4 + r * 0.4)
            d.text((x0 + 10, y + 40), lab, font=S.font("bold", 52), fill=col)
            for j, (c, nm) in enumerate(items):
                if k <= 0:
                    continue
                xx = lx + c * cw
                yy = y + (j * 70 if c == items[0][0] and j and items[0][0] == items[1][0] else 0)
                kk = pop(k)
                d.rounded_rectangle((xx + 20, yy, xx + 20 + (cw - 40) * kk, yy + 60), 12,
                                    fill=mix(S.CARD_2, col, 0.5), outline=col, width=3)
                if kk > 0.6:
                    ctext(d, xx + cw / 2, yy + 10, nm, f36, S.TEXT)
            if k >= 1:
                d.text((lx, y + 150), note, font=S.font("medium", 30), fill=S.TEXT)
        msg = "Rule: all right-hand sides are evaluated first, then the left-hand sides are updated"
    else:
        rows = [("op = 0", "add:   R[ra] ← R[rb] + R[rc]"), ("op = 1", "addi:  R[ra] ← R[rb] + c1"),
                ("op = 2", "sub:   R[ra] ← R[rb] − R[rc]"), ("op = 29", "load:  R[ra] ← M[R[rb] + c1]"),
                ("op = 31", "halt:  Run ← 0")]
        lx0, lx1 = x0 + W * 0.3, x1 - 20
        d.text((x0 + 10, y0 + 10), "IR → op = 2", font=S.font("bold", 44), fill=S.ACCENT_2)
        d.text((lx0, y0 + 10), "iE := (", font=S.font("bold", 34), fill=S.MUTED)
        hot = seg(t, 0.3, 0.55)
        for i, (c, txt) in enumerate(rows):
            y = y0 + 60 + i * 80
            sel = i == 2 and hot > 0
            d.rounded_rectangle((lx0, y, lx1, y + 66), 12, fill=mix(S.CARD_2, S.GOOD, 0.35 * hot) if sel else S.CARD_2,
                                outline=S.GOOD if sel else S.LINE, width=4 if sel else 2)
            d.text((lx0 + 20, y + 14), c + " :", font=f30, fill=S.GOOD if sel else S.MUTED)
            d.text((lx0 + 200, y + 14), txt, font=f30, fill=S.TEXT if (sel or hot <= 0) else S.DIM)
        yb = y0 + 60 + 5 * 80
        d.text((lx0, yb), ");   iF  ← back to fetch", font=S.font("bold", 34), fill=S.ACCENT)
        back = seg(t, 0.65, 0.95)
        if back > 0:
            cx, cy = x0 + W * 0.13, y0 + 300
            d.arc((cx - 130, cy - 130, cx + 130, cy + 130), -90, -90 + 360 * back, fill=S.ACCENT, width=8)
            if back >= 1:
                ctext(d, cx, cy - 46, "fetch", f36, S.ACCENT_2)
                arrow(d, cx - 16, cy - 2, cx - 16, cy + 34, S.MUTED, width=4, head=12)
                arrow(d, cx + 16, cy + 34, cx + 16, cy - 2, S.MUTED, width=4, head=12)
                ctext(d, cx, cy + 44, "execute", f36, S.GOOD)
        msg = "The conditions are disjoint: only ONE op-code matches, so only one statement runs"
    _cap(d, area, msg)


_EAGLE_ORIG = [("Z", "halt, nop, init, reset", [("op-code", 8, "A")], 8),
               ("Y", "add, sub, mul, div, and, or, not", [("op-code", 5, "A"), ("ra", 3, "B")], 8),
               ("X", "mov  (only two-operand instruction)", [("op", 2, "A"), ("ra", 3, "B"), ("rb", 3, "G")], 8),
               ("W", "br", [("op-code", 8, "A"), ("constant", 8, "Y")], 16),
               ("V", "addi, subi, load, store, in, out, br.., shifts", [("op-code", 5, "A"), ("ra", 3, "B"), ("constant", 8, "Y")], 16)]
_EAGLE_MOD = [("Z", "cla, halt, nop, reset", [("op-code", 5, "A"), ("unused", 3, "L")], 8),
              ("Y", "add, sub, mul, div, and, or, not, a2r, r2a", [("op-code", 5, "A"), ("ra", 3, "B")], 8),
              ("X", "addi, subi, ldacc, stacc, in, out, shifts", [("op-code", 5, "A"), ("ra", 3, "B"), ("C1", 8, "Y")], 16),
              ("W", "movia, br, brn, brnz, brp, brz", [("op-code", 5, "A"), ("unused", 3, "L"), ("C1", 8, "Y")], 16)]


def _bits_bar(d, x0, x1, y, fields, k=1.0, h=70):
    cols = {"A": S.ACCENT, "B": S.ACCENT_2, "G": S.GOOD, "Y": mix(S.ACCENT, S.GOOD, 0.5), "L": S.LINE}
    cw = (x1 - x0) / 16
    b = 0
    for nm, n, c in fields:
        col = cols[c]
        fx0, fx1 = x0 + b * cw, x0 + (b + n) * cw - 6
        d.rounded_rectangle((fx0, y, fx1, y + h), 10, fill=S.CARD_2, outline=mix(S.LINE, col, k), width=4)
        lab = f"{nm} ({n})" if n >= 3 else nm
        ctext(d, (fx0 + fx1) / 2, y + h / 2 - 18, lab, S.font("bold", 28 if n >= 3 else 24), col if c != "L" else S.MUTED)
        b += n


def eagle_formats(d, area, s, stage, t):
    """0: original EAGLE half-word formats Z, Y, X (8 bits), 1: + one-word formats W, V (16 bits),
    2: the modified EAGLE's 4 formats (every op-code 5 bits)."""
    x0, y0, x1, y1 = area
    rows = _EAGLE_ORIG if stage < 2 else _EAGLE_MOD
    n = len(rows)
    rowh = (y1 - y0 - 90) / n
    bx0, bx1 = x0 + 170, x0 + 170 + (x1 - x0 - 190) * 0.7
    for i, (nm, ins, fields, bits) in enumerate(rows):
        if stage == 0 and i >= 3:
            continue
        cur = (stage == 0 and i < 3) or (stage == 1 and i >= 3) or stage == 2
        k = seg(t, 0.05 + (i % 3 if stage < 2 else i) * 0.15, 0.3 + (i % 3 if stage < 2 else i) * 0.15) if cur else 1.0
        y = y0 + 20 + i * rowh
        d.text((x0 + 10, y + 12), f"Type {nm}", font=S.font("bold", 34), fill=S.ACCENT if cur else S.MUTED)
        _bits_bar(d, bx0, bx1, y, fields, k=k if cur else 0.35, h=min(70, rowh - 40))
        lab = "8 bits (half word)" if bits == 8 else "16 bits (1 word)"
        d.text((bx0 + (bx1 - bx0) * bits / 16 + 14, y + 4), lab, font=S.font("bold", 26),
               fill=S.ACCENT_2 if cur else S.DIM)
        d.text((bx0 + (bx1 - bx0) * bits / 16 + 14, y + 36), ins, font=S.font("medium", 26),
               fill=S.TEXT if cur else S.DIM)
    msg = ["Original EAGLE • half-word formats: Z (op-code only), Y (one register), X (mov: two registers)",
           "One-word formats: W (op-code + constant) and V (register + 8-bit constant) • 5 formats in total",
           "Modified EAGLE: 4 formats, every op-code is 5 bits • X and W carry an 8-bit constant C1"][min(stage, 2)]
    _cap(d, area, msg)


FUNCS["rtl_fetch"] = rtl_fetch
FUNCS["eagle_formats"] = eagle_formats


# ---------- CS501 Lecture 10: FALCON-E ----------
_FMT_E = {
    1: ("Type A", "nop, ret, iret, near jmp", [("op-code", 5, "A"), ("displacement / not used", 27, "L")]),
    2: ("Type B", "push, pop, ld, st", [("op-code", 5, "A"), ("ra", 3, "B"), ("immediate / displacement", 24, "G")]),
    3: ("Type C", "lds, sts, in, out, addi, andi, ori ...", [("op-code", 5, "A"), ("ra", 3, "B"), ("rb", 3, "G"),
                                                          ("immediate (17)", 17, "Y"), ("func", 4, "B")]),
    4: ("Type D", "add, sub, and, or, mul, div ...", [("op-code", 5, "A"), ("ra", 3, "B"), ("rb", 3, "G"), ("rc", 3, "Y"),
                                                    ("unused", 14, "L"), ("func", 4, "B")]),
}


def _bar32(d, x0, x1, y, fields, k=1.0, h=70):
    cols = {"A": S.ACCENT, "B": S.ACCENT_2, "G": S.GOOD, "Y": mix(S.ACCENT, S.GOOD, 0.5), "L": S.LINE}
    cw = (x1 - x0) / 32
    b = 0
    for nm, n, c in fields:
        col = cols[c]
        fx0, fx1 = x0 + b * cw, x0 + (b + n) * cw - 5
        d.rounded_rectangle((fx0, y, fx1, y + h), 9, fill=S.CARD_2, outline=mix(S.LINE, col, k), width=4)
        f = S.font("bold", 26 if n >= 8 else 22 if n >= 4 else 20)
        lab = nm if n >= 4 or len(nm) <= 3 else nm[:3]
        ctext(d, (fx0 + fx1) / 2, y + h / 2 - 16, lab, f, col if c != "L" else S.MUTED)
        b += n
    sf = S.font("medium", 22)
    ctext(d, x0 + cw / 2, y - 32, "31", sf, S.DIM)
    ctext(d, x1 - cw / 2, y - 32, "0", sf, S.DIM)


def falcon_e(d, area, s, stage, t):
    """0 programmer's view (R0-R7 32-bit, BP, SP, PC, IR; memory 2^32 x 8, 4-byte word, little-endian),
    1-4 the four 32-bit instruction formats Type A..D (list builds up), 5 little-endian word at address 8."""
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    hh = y1 - y0
    small = S.font("medium", 28)
    if stage == 0:
        a1, a2, a3 = seg(t, 0.0, 0.4), seg(t, 0.35, 0.65), seg(t, 0.6, 0.9)
        cpu = (x0 + 30, y0 + 10, x0 + 960, y1 - 80)
        d.rounded_rectangle(cpu, 22, outline=S.ACCENT, width=4, fill=S.CARD)
        d.text((cpu[0] + 24, cpu[1] + 14), "CPU", font=S.font("bold", 36), fill=S.ACCENT)
        for i in range(8):
            k = seg(a1, i / 10, i / 10 + 0.3)
            if k <= 0:
                continue
            col, row = i % 2, i // 2
            x = cpu[0] + 60 + col * 230
            y = cpu[1] + 90 + row * 100
            box(d, (x, y, x + 200, y + 80), f"R{i}", sub="32 bits", fill=S.CARD_2,
                outline=mix(S.LINE, S.ACCENT_2, k), size=30)
        if a1 > 0.8:
            for j, nm in enumerate(("BP", "SP", "PC", "IR")):
                y = cpu[1] + 90 + j * 100
                box(d, (cpu[0] + 560, y, cpu[2] - 40, y + 80), nm, sub="32 bits",
                    fill=S.CARD_2, outline=S.GOOD, size=34)
            ctext(d, (cpu[0] + 560 + cpu[2] - 40) / 2, cpu[1] + 500, "special registers", small, S.MUTED)
        ctext(d, cpu[0] + 280, cpu[1] + 500, "8 GPRs", small, S.MUTED)
        if a2 > 0:
            mx, mw = x0 + 1020, x1 - x0 - 1050
            d.rounded_rectangle((mx, y0 + 10, mx + mw, y1 - 80), 22, outline=S.ACCENT_2, width=4, fill=S.CARD)
            d.text((mx + 24, y0 + 24), "Main memory", font=S.font("bold", 34), fill=S.ACCENT_2)
            rows = int(6 * a2)
            for r in range(rows):
                y = y0 + 90 + r * 58
                lab = ["0", "1", "2", "3", "...", "2³² − 1"][r]
                d.rounded_rectangle((mx + 200, y, mx + mw - 40, y + 48), 8, fill=S.CARD_2, outline=S.LINE, width=2)
                d.text((mx + 24, y + 8), lab, font=small, fill=S.MUTED)
                if lab != "...":
                    ctext(d, (mx + 200 + mx + mw - 40) / 2, y + 6, "8 bits", small, S.TEXT)
            if a3 > 0:
                ctext(d, mx + mw / 2, y1 - 200, "2³² cells × 1 byte", S.font("bold", 32), mix(S.DIM, S.TEXT, a3))
                ctext(d, mx + mw / 2, y1 - 156, "word = 4 bytes • little-endian", small, mix(S.DIM, S.GOOD, a3))
        msg = "FALCON-E: 8 × 32-bit GPRs + BP, SP, PC, IR • 4 GB byte memory • 32-bit words, little-endian"
    elif stage <= 4:
        rowh = (y1 - y0 - 80) / 4
        for i in range(1, stage + 1):
            nm, ins, fields = _FMT_E[i]
            cur = i == stage
            k = seg(t, 0.0, 0.5) if cur else 1.0
            y = y0 + 30 + (i - 1) * rowh
            d.text((x0 + 10, y + 12), nm, font=S.font("bold", 36), fill=S.ACCENT if cur else S.MUTED)
            _bar32(d, x0 + 220, x1 - 20, y, fields, k if cur else 0.35)
            if cur:
                ctext(d, (x0 + 220 + x1 - 20) / 2, y + 82, ins, S.font("medium", 28), mix(S.DIM, S.TEXT, seg(t, 0.4, 0.8)))
        msg = "Every FALCON-E instruction is 32 bits (one word); the op-code is the first 5 bits"
    else:
        k1, k2 = seg(t, 0.0, 0.3), seg(t, 0.3, 0.95)
        wy = y0 + hh * 0.06
        ctext(d, cx, wy - 6, "32-bit word = 12 34 56 78 h", S.font("bold", 40), S.TEXT)
        vals = ["12", "34", "56", "78"]
        for j, v in enumerate(vals):
            bx = cx - 380 + j * 190
            box(d, (bx, wy + 60, bx + 170, wy + 170), v, sub="MSB" if j == 0 else "LSB" if j == 3 else None,
                fill=S.CARD_2, outline=S.ACCENT if j == 3 else S.LINE, size=48)
        my = y0 + hh * 0.42
        for i in range(4):
            adr, v = 8 + i, vals[3 - i]
            x = cx - 520 + i * 270
            kk = seg(k2, i * 0.22, i * 0.22 + 0.3)
            d.rounded_rectangle((x, my + 60, x + 230, my + 160), 12, fill=S.CARD_2,
                                outline=S.ACCENT_2 if kk > 0.95 else S.LINE, width=4)
            ctext(d, x + 115, my + 10, f"address {adr}", S.font("bold", 30), S.MUTED)
            if kk > 0:
                ctext(d, x + 115, my + 80, v, S.font("bold", 54), mix(S.DIM, S.ACCENT_2, kk))
        if k1 > 0:
            ctext(d, cx, my + 210, "M[8]<31..0> := M[11] © M[10] © M[9] © M[8]", S.font("bold", 34), mix(S.DIM, S.GOOD, k1))
        msg = "Little-endian: the least significant byte goes to the LOWEST address (FALCON-A was big-endian)"
    d.text((x0 + 10, y1 - 50), msg, font=S.font("medium", 30), fill=S.MUTED)


FUNCS["falcon_e"] = falcon_e


# ---------- CS501 Lecture 12: 1-bus SRC data path ----------
_SRC_STEPS = {
    1: [("T0", "MAR ← PC,  C ← PC + 4", [("PC", "MAR"), ("PC", "ALSU>C")], ["PC", "MAR", "ALSU", "C"]),
        ("T1", "MBR ← M[MAR],  PC ← C", [("MEM", "MBR"), ("C", "PC")], ["MBR", "MEM", "C", "PC"]),
        ("T2", "IR ← MBR", [("MBR", "IR")], ["MBR", "IR"])],
    2: [("T3", "A ← R[rb]", [("REG", "A")], ["REG", "A"]),
        ("T4", "C ← A − R[rc]", [("A", "ALSU>C"), ("REG", "ALSU>C")], ["A", "REG", "ALSU", "C"]),
        ("T5", "R[ra] ← C", [("C", "REG")], ["C", "REG"])],
    3: [("T3", "A ← R[rb]", [("REG", "A")], ["REG", "A"]),
        ("T4", "C ← A + c2 (sign-extended)", [("A", "ALSU>C"), ("IR", "ALSU>C")], ["A", "IR", "ALSU", "C"]),
        ("T5", "MAR ← C", [("C", "MAR")], ["C", "MAR"]),
        ("T6", "MBR ← M[MAR]", [("MEM", "MBR")], ["MEM", "MBR"]),
        ("T7", "R[ra] ← MBR", [("MBR", "REG")], ["MBR", "REG"])],
    4: [("T0", "MAR ← PC,  C ← PC + 4", [("PC", "MAR"), ("PC", "ALSU>C")], ["PC", "MAR", "ALSU", "C"], "PCout, LMAR, INC4, LC"),
        ("T1", "MBR ← M[MAR],  PC ← C", [("MEM", "MBR"), ("C", "PC")], ["MBR", "MEM", "C", "PC"], "LMBR, MRead, MARout, Cout, LPC"),
        ("T2", "IR ← MBR", [("MBR", "IR")], ["MBR", "IR"], "MBRout, LIR")],
    5: [("T3", "A ← R[rb]", [("REG", "A")], ["REG", "A"], "RBE, R2BUS, LA"),
        ("T4", "C ← A + R[rc]", [("A", "ALSU>C"), ("REG", "ALSU>C")], ["A", "REG", "ALSU", "C"], "RCE, R2BUS, ADD, LC"),
        ("T5", "R[ra] ← C", [("C", "REG")], ["C", "REG"], "Cout, RAE, BUS2R")],
    6: [("T3", "A ← R[rb]", [("REG", "A")], ["REG", "A"], "RBE, R2BUS, LA"),
        ("T4", "C ← A + c2 (sign-extended)", [("A", "ALSU>C"), ("IR", "ALSU>C")], ["A", "IR", "ALSU", "C"], "c2out, ADD, LC"),
        ("T5", "MAR ← C", [("C", "MAR")], ["C", "MAR"], "Cout, LMAR"),
        ("T6", "MBR ← M[MAR]", [("MEM", "MBR")], ["MEM", "MBR"], "MARout, MRead, LMBR"),
        ("T7", "R[ra] ← MBR", [("MBR", "REG")], ["MBR", "REG"], "MBRout, RAE, BUS2R")],
    7: [("T3", "A ← (rb = 0: 0, rb ≠ 0: R[rb])", [("REG", "A")], ["REG", "A"], "RBE, R2BUS, LA"),
        ("T4", "C ← A + c2 (sign-extended)", [("A", "ALSU>C"), ("IR", "ALSU>C")], ["A", "IR", "ALSU", "C"], "c2out, ADD, LC"),
        ("T5", "MAR ← C", [("C", "MAR")], ["C", "MAR"], "Cout, LMAR"),
        ("T6", "MBR ← R[ra]", [("REG", "MBR")], ["REG", "MBR"], "RAE, R2BUS, INT2MBR, LMBR"),
        ("T7", "M[MAR] ← MBR", [("MBR", "MEM")], ["MBR", "MEM", "MAR"], "MARout, MWrite")],
    8: [("T3", "CON ← cond(R[rc])", [("REG", "CON")], ["REG", "CON"], "LCON, RCE, R2BUS"),
        ("T4", "CON: PC ← R[rb]", [("REG", "PC")], ["REG", "PC", "CON"], "RBE, R2BUS, LPC (only if CON = 1)")],
    9: [("T3", "CON ← cond(R[rc])", [("REG", "CON")], ["REG", "CON"], "LCON, RCE, R2BUS"),
        ("T4", "R[ra] ← PC  (the link)", [("PC", "REG")], ["PC", "REG"], "PCout, RAE, BUS2R"),
        ("T5", "CON: PC ← R[rb]", [("REG", "PC")], ["REG", "PC", "CON"], "RBE, R2BUS, LPC (only if CON = 1)")],
}


def unibus_src(d, area, s, stage, t):
    """1-bus SRC data path: 0 the parts (register file, PC, IR, MAR, MBR, memory, A, ALSU, C, one bus),
    1 instruction fetch T0-T2, 2 sub ra, rb, rc in T3-T5, 3 ld ra, c2(rb) in T3-T7 (timing steps lit)."""
    x0, y0, x1, y1 = area
    W = x1 - x0
    by = y0 + 250
    B = {"REG": (x0 + 10, y0 + 40, x0 + 300, y0 + 170, "Register file", "R0 … R31 (32-bit)"),
         "PC": (x0 + 330, y0 + 40, x0 + 500, y0 + 170, "PC", ""),
         "IR": (x0 + 530, y0 + 40, x0 + 700, y0 + 170, "IR", ""),
         "MAR": (x0 + 730, y0 + 40, x0 + 900, y0 + 170, "MAR", ""),
         "MBR": (x0 + 930, y0 + 40, x0 + 1100, y0 + 170, "MBR", ""),
         "MEM": (x0 + 1180, y0 + 30, x0 + 1420, y0 + 180, "Memory", ""),
         "A": (x0 + 380, y0 + 320, x0 + 540, y0 + 390, "A", ""),
         "ALSU": (x0 + 360, y0 + 430, x0 + 760, y0 + 510, "ALSU (32-bit)", ""),
         "C": (x0 + 480, y0 + 560, x0 + 640, y0 + 630, "C", "")}
    if stage >= 8:
        B["CON"] = (x0 + 720, y0 + 320, x0 + 860, y0 + 390, "CON", "")
    cur_steps = _SRC_STEPS.get(stage, [])
    n = max(1, len(cur_steps))
    idx = min(int(t * n), n - 1) if cur_steps else -1
    tau = t * n - idx if cur_steps else 0
    hot = set(cur_steps[idx][3]) if cur_steps else set()
    appear = (lambda i: seg(t, i * 0.07, i * 0.07 + 0.25)) if stage == 0 else (lambda i: 1.0)
    # bus
    bk = appear(0)
    if bk > 0:
        d.line((x0 + 10, by, x0 + 10 + (1110 - 10) * bk, by), fill=_AMB, width=12)
        d.text((x0 + 10, by + 14), "single 32-bit internal bus", font=S.font("bold", 24), fill=_AMB)
    # connections
    for nm in ("REG", "PC", "IR", "MAR", "MBR"):
        b = B[nm]
        d.line(((b[0] + b[2]) / 2, b[3], (b[0] + b[2]) / 2, by), fill=S.LINE, width=4)
    d.line(((B["A"][0] + B["A"][2]) / 2, by, (B["A"][0] + B["A"][2]) / 2, B["A"][1]), fill=S.LINE, width=4)
    d.line(((B["A"][0] + B["A"][2]) / 2, B["A"][3], (B["A"][0] + B["A"][2]) / 2, B["ALSU"][1]), fill=S.LINE, width=4)
    d.line((x0 + 680, by, x0 + 680, B["ALSU"][1]), fill=S.LINE, width=4)
    d.line(((B["C"][0] + B["C"][2]) / 2, B["ALSU"][3], (B["C"][0] + B["C"][2]) / 2, B["C"][1]), fill=S.LINE, width=4)
    d.line((B["C"][2], (B["C"][1] + B["C"][3]) / 2, x0 + 915, (B["C"][1] + B["C"][3]) / 2), fill=S.LINE, width=4)
    d.line((x0 + 915, (B["C"][1] + B["C"][3]) / 2, x0 + 915, by), fill=S.LINE, width=4)
    d.line((B["MBR"][2], y0 + 130, B["MEM"][0], y0 + 130), fill=S.LINE, width=4)
    if "CON" in B:
        d.line((x0 + 790, by, x0 + 790, B["CON"][1]), fill=S.LINE, width=4)
    d.line((B["MAR"][2] - 40, B["MAR"][1], B["MAR"][2] - 40, y0 + 12), fill=S.LINE, width=4)
    d.line((B["MAR"][2] - 40, y0 + 12, B["MEM"][0] + 40, y0 + 12), fill=S.LINE, width=4)
    d.line((B["MEM"][0] + 40, y0 + 12, B["MEM"][0] + 40, B["MEM"][1]), fill=S.LINE, width=4)
    for i, (nm, b) in enumerate(B.items()):
        k = appear(1 + i * 0.6)
        if k <= 0:
            continue
        h = nm in hot
        box(d, (b[0], b[1], b[2], b[3]), b[4], sub=b[5] or None, fill=mix(S.CARD_2, S.GOOD, 0.25) if h else S.CARD_2,
            outline=S.GOOD if h else (S.ACCENT if nm in ("A", "C") else S.LINE), size=30 if len(b[4]) > 4 else 34)
    # moving dots
    port = {nm: ((b[0] + b[2]) / 2, b[3] if nm in ("REG", "PC", "IR", "MAR", "MBR") else b[1]) for nm, b in B.items()}

    def path(src, dst):
        if src == "MEM" and dst == "MBR":
            return [(B["MEM"][0], y0 + 130), (B["MBR"][2], y0 + 130)]
        if src == "MBR" and dst == "MEM":
            return [(B["MBR"][2], y0 + 130), (B["MEM"][0], y0 + 130)]
        if dst == "CON":
            p0 = port[src]
            return [p0, (p0[0], by), (x0 + 790, by), (x0 + 790, B["CON"][1])]
        if src == "A":
            return [port["A"], (port["A"][0], B["A"][3]), (port["A"][0], B["ALSU"][1]), (port["C"][0], B["C"][1])]
        if src == "C":
            cy = (B["C"][1] + B["C"][3]) / 2
            return [(B["C"][2], cy), (x0 + 915, cy), (x0 + 915, by), (port[dst][0], by), port[dst]]
        p0 = port[src]
        if dst == "ALSU>C":
            return [p0, (p0[0], by), (x0 + 680, by), (x0 + 680, B["ALSU"][1]), (port["C"][0], B["C"][1])]
        return [p0, (p0[0], by), (port[dst][0], by), port[dst]]

    def along(pts, f):
        segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        L = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in segs]
        tot = sum(L) or 1
        dist = f * tot
        for (a, b), l in zip(segs, L):
            if dist <= l:
                g = dist / (l or 1)
                return a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g
            dist -= l
        return pts[-1]

    if cur_steps:
        f = seg(tau, 0.1, 0.8)
        if 0 < f < 1:
            for src, dst in cur_steps[idx][2]:
                x, y = along(path(src, dst), f)
                d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=S.ACCENT_2, outline=S.TEXT, width=2)
        # timing steps + RTL list
        tx0 = x0 + 1000
        gap = (51 if len(cur_steps) > 4 else 58) if len(cur_steps[0]) > 4 else 46
        dy = min(0, (y1 - 66 - len(cur_steps) * gap) - (y0 + 400))
        d.text((tx0, y0 + 300 + dy), "timing step generator", font=S.font("bold", 26), fill=S.MUTED)
        cw = (x1 - tx0) / 8
        for i in range(8):
            lit = cur_steps[idx][0] == f"T{i}"
            d.rounded_rectangle((tx0 + i * cw + 3, y0 + 340 + dy, tx0 + (i + 1) * cw - 3, y0 + 390 + dy), 8,
                                fill=S.GOOD if lit else S.CARD_2, outline=S.LINE, width=2)
            ctext(d, tx0 + (i + 0.5) * cw, y0 + 350 + dy, f"T{i}", S.font("bold", 24), S.BG_BOTTOM if lit else S.MUTED)
        for j, st in enumerate(cur_steps):
            tn, rtl = st[0], st[1]
            yy = y0 + 400 + dy + j * gap
            on = j == idx
            d.text((tx0, yy), f"{tn}:  {rtl}", font=S.font("bold" if on else "medium", 26 if len(st) > 4 else 28),
                   fill=S.GOOD if on else (S.TEXT if j < idx else S.DIM))
            if len(st) > 4:
                d.text((tx0 + 60, yy + 27), st[4], font=S.font("bold", 20 if len(cur_steps) > 4 else 22),
                       fill=_AMB if on else (S.MUTED if j < idx else S.DIM))
    title = {0: "Unibus SRC data path: registers, internal bus, ALSU and shifter",
             1: "Instruction fetch: 3 timing steps (T0, T1, T2) — common to every instruction",
             2: "sub ra, rb, rc: execution in T3, T4, T5 → 6 time steps in total",
             3: "ld ra, c2(rb): address in T3-T5, memory read T6, result to ra in T7",
             4: "Fetch control signals: ...out = write onto the bus • L... = load from the bus • INC4 = ALSU +4",
             5: "add ra, rb, rc: RBE/RCE/RAE pick the register field • R2BUS = register → bus • BUS2R = bus → register",
             6: "ld ra, c2(rb) with its control signals: c2out puts the sign-extended constant on the bus",
             7: "st ra, c2(rb): same as ld up to T5 • T6 R[ra] goes to MBR • T7 memory write",
             8: "brzr rb, rc: LCON lets the CON circuit test R[rc] • LPC fires only if CON = 1",
             9: "brlzr ra, rb, rc: one extra step T4 saves the return address (PC) in ra"}[min(stage, 9)]
    _cap(d, area, title)


FUNCS["unibus_src"] = unibus_src


# ---------- CS501 Lecture 13: FALCON-A unibus with AH / CH ----------
_FAL_STEPS = {
    1: [("T3", "A ← R[rb]", ["REG>A"], ["REG", "A"]),
        ("T4", "CH©C ← A × R[rc]", ["A>ALU", "REG>ALU"], ["A", "REG", "ALSU", "C", "CH"]),
        ("T5", "R[0] ← CH   (upper 16 bits)", ["CH>REG"], ["CH", "REG"]),
        ("T6", "R[ra] ← C   (lower 16 bits)", ["C>REG"], ["C", "REG"])],
    2: [("T3", "A ← R[rb]", ["REG>A"], ["REG", "A"]),
        ("T4", "AH ← R[0]", ["REG>AH"], ["REG", "AH"]),
        ("T5", "C ← AH©A / R[rc],  CH ← AH©A % R[rc]", ["A>ALU", "AH>ALU", "REG>ALU"], ["A", "AH", "REG", "ALSU", "C", "CH"]),
        ("T6", "R[ra] ← C   (quotient)", ["C>REG"], ["C", "REG"]),
        ("T7", "R[0] ← CH   (remainder)", ["CH>REG"], ["CH", "REG"])],
    3: [("T3", "C ← PC", ["PC>ALU"], ["PC", "ALSU", "C"]),
        ("T4", "R[ra] ← C   (return address)", ["C>REG"], ["C", "REG"]),
        ("T5", "C ← R[rb]", ["REG>ALU"], ["REG", "ALSU", "C"]),
        ("T6", "PC ← C   (go to the procedure)", ["C>PC"], ["C", "PC"])],
    4: [("T0", "MAR ← PC,  C ← PC + 2", ["PC>MAR", "PC>ALU"], ["PC", "MAR", "ALSU", "C"], "PCout, LMAR, INC2, LC"),
        ("T1", "MBR ← M[MAR],  PC ← C", ["MEM>MBR", "C>PC"], ["MAR", "MEM", "MBR", "C", "PC"], "MARout, MRead, LMBR, Cout, LPC"),
        ("T2", "IR ← MBR", ["MBR>IR"], ["MBR", "IR"], "MBRout, LIR")],
}


def falcon_unibus(d, area, s, stage, t):
    """FALCON-A 1-bus data path (16-bit, R0-R7, A+AH in, C+CH out): 0 the parts, 1 mul ra, rb, rc (T3-T6),
    2 div ra, rb, rc (T3-T7), 3 call ra, rb (T3-T6), 4 fetch T0-T2 with its control signals (PCout, LMAR, INC2 ...);
    dots move along the bus, the timing step is lit."""
    x0, y0, x1, y1 = area
    by = y0 + 250
    B = {"REG": (x0 + 10, y0 + 40, x0 + 300, y0 + 170, "Register file", "R0 … R7 (16-bit)"),
         "PC": (x0 + 330, y0 + 40, x0 + 500, y0 + 170, "PC", "16-bit"),
         "IR": (x0 + 530, y0 + 40, x0 + 700, y0 + 170, "IR", "16-bit"),
         "MAR": (x0 + 730, y0 + 40, x0 + 900, y0 + 170, "MAR", "16-bit"),
         "MBR": (x0 + 930, y0 + 40, x0 + 1100, y0 + 170, "MBR", "16-bit"),
         "MEM": (x0 + 1180, y0 + 30, x0 + 1420, y0 + 180, "Memory", ""),
         "AH": (x0 + 300, y0 + 320, x0 + 440, y0 + 390, "AH", ""),
         "A": (x0 + 470, y0 + 320, x0 + 610, y0 + 390, "A", ""),
         "ALSU": (x0 + 290, y0 + 430, x0 + 760, y0 + 510, "ALSU", ""),
         "CH": (x0 + 330, y0 + 560, x0 + 470, y0 + 630, "CH", ""),
         "C": (x0 + 500, y0 + 560, x0 + 640, y0 + 630, "C", "")}
    cx = {k: (v[0] + v[2]) / 2 for k, v in B.items()}
    steps = _FAL_STEPS.get(stage, [])
    n = max(1, len(steps))
    idx = min(int(t * n), n - 1) if steps else -1
    tau = t * n - idx if steps else 0
    hot = set(steps[idx][3]) if steps else set()
    appear = (lambda i: seg(t, i * 0.07, i * 0.07 + 0.25)) if stage == 0 else (lambda i: 1.0)
    bk = appear(0)
    if bk > 0:
        d.line((x0 + 10, by, x0 + 10 + 1090 * bk, by), fill=_AMB, width=12)
        d.text((x0 + 10, by + 14), "single 16-bit bus", font=S.font("bold", 24), fill=_AMB)
    L = S.LINE
    for nm in ("REG", "PC", "IR", "MAR", "MBR"):
        d.line((cx[nm], B[nm][3], cx[nm], by), fill=L, width=4)
    for nm in ("AH", "A"):
        d.line((cx[nm], by, cx[nm], B[nm][1]), fill=L, width=4)
        d.line((cx[nm], B[nm][3], cx[nm], B["ALSU"][1]), fill=L, width=4)
    d.line((x0 + 700, by, x0 + 700, B["ALSU"][1]), fill=L, width=4)
    for nm in ("CH", "C"):
        d.line((cx[nm], B["ALSU"][3], cx[nm], B[nm][1]), fill=L, width=4)
    cy = (B["C"][1] + B["C"][3]) / 2
    d.line((B["C"][2], cy, x0 + 915, cy), fill=L, width=4)
    d.line((x0 + 915, cy, x0 + 915, by), fill=L, width=4)
    d.line((B["CH"][0], cy, x0 + 250, cy), fill=L, width=4)
    d.line((x0 + 250, cy, x0 + 250, by), fill=L, width=4)
    d.line((B["MBR"][2], y0 + 130, B["MEM"][0], y0 + 130), fill=L, width=4)
    d.line((B["MAR"][2] - 40, B["MAR"][1], B["MAR"][2] - 40, y0 + 12), fill=L, width=4)
    d.line((B["MAR"][2] - 40, y0 + 12, B["MEM"][0] + 40, y0 + 12), fill=L, width=4)
    d.line((B["MEM"][0] + 40, y0 + 12, B["MEM"][0] + 40, B["MEM"][1]), fill=L, width=4)
    for i, (nm, b) in enumerate(B.items()):
        k = appear(1 + i * 0.6)
        if k <= 0:
            continue
        h = nm in hot
        new = nm in ("AH", "CH")
        box(d, b[:4], b[4], sub=b[5] or None, fill=mix(S.CARD_2, S.GOOD, 0.25) if h else S.CARD_2,
            outline=S.GOOD if h else (S.ACCENT_2 if new else (S.ACCENT if nm in ("A", "C") else S.LINE)),
            size=30 if len(b[4]) > 4 else 34)
    if stage == 0 and t > 0.8:
        d.text((x0 + 960, y0 + 340), "AH, CH: extra 16-bit registers", font=S.font("bold", 30), fill=S.ACCENT_2)
        d.text((x0 + 960, y0 + 384), "for 32-bit mul result / div dividend", font=S.font("medium", 28), fill=S.TEXT)
    P = {"REG>A": [(cx["REG"], B["REG"][3]), (cx["REG"], by), (cx["A"], by), (cx["A"], B["A"][1])],
         "REG>AH": [(cx["REG"], B["REG"][3]), (cx["REG"], by), (cx["AH"], by), (cx["AH"], B["AH"][1])],
         "A>ALU": [(cx["A"], B["A"][3]), (cx["A"], B["ALSU"][1]), (cx["C"], B["C"][1])],
         "AH>ALU": [(cx["AH"], B["AH"][3]), (cx["AH"], B["ALSU"][1]), (cx["CH"], B["CH"][1])],
         "REG>ALU": [(cx["REG"], B["REG"][3]), (cx["REG"], by), (x0 + 700, by), (x0 + 700, B["ALSU"][1]), (cx["CH"], B["CH"][1])],
         "C>REG": [(B["C"][2], cy), (x0 + 915, cy), (x0 + 915, by), (cx["REG"], by), (cx["REG"], B["REG"][3])],
         "CH>REG": [(B["CH"][0], cy), (x0 + 250, cy), (x0 + 250, by), (cx["REG"], by), (cx["REG"], B["REG"][3])],
         "PC>ALU": [(cx["PC"], B["PC"][3]), (cx["PC"], by), (x0 + 700, by), (x0 + 700, B["ALSU"][1]), (cx["C"], B["C"][1])],
         "PC>MAR": [(cx["PC"], B["PC"][3]), (cx["PC"], by), (cx["MAR"], by), (cx["MAR"], B["MAR"][3])],
         "C>PC": [(B["C"][2], cy), (x0 + 915, cy), (x0 + 915, by), (cx["PC"], by), (cx["PC"], B["PC"][3])],
         "MEM>MBR": [(B["MEM"][0], y0 + 130), (B["MBR"][2], y0 + 130)],
         "MBR>IR": [(cx["MBR"], B["MBR"][3]), (cx["MBR"], by), (cx["IR"], by), (cx["IR"], B["IR"][3])]}

    def along(pts, f):
        segs = list(zip(pts, pts[1:]))
        Ls = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in segs]
        dist = f * (sum(Ls) or 1)
        for (a, b), l in zip(segs, Ls):
            if dist <= l:
                g = dist / (l or 1)
                return a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g
            dist -= l
        return pts[-1]

    if steps:
        f = seg(tau, 0.1, 0.8)
        if 0 < f < 1:
            for key in steps[idx][2]:
                x, y = along(P[key], f)
                d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=S.ACCENT_2, outline=S.TEXT, width=2)
        tx0 = x0 + 1000
        d.text((tx0, y0 + 300), "timing steps (T0-T2 = fetch)", font=S.font("bold", 26), fill=S.MUTED)
        cw = (x1 - tx0) / 8
        for i in range(8):
            lit = steps[idx][0] == f"T{i}"
            d.rounded_rectangle((tx0 + i * cw + 3, y0 + 340, tx0 + (i + 1) * cw - 3, y0 + 390), 8,
                                fill=S.GOOD if lit else S.CARD_2, outline=S.LINE, width=2)
            ctext(d, tx0 + (i + 0.5) * cw, y0 + 350, f"T{i}", S.font("bold", 24), S.BG_BOTTOM if lit else S.MUTED)
        gap = 78 if len(steps[0]) > 4 else 44
        for j, st in enumerate(steps):
            tn, rtl = st[0], st[1]
            on = j == idx
            d.text((tx0, y0 + 410 + j * gap), f"{tn}:  {rtl}", font=S.font("bold" if on else "medium", 26),
                   fill=S.GOOD if on else (S.TEXT if j < idx else S.DIM))
            if len(st) > 4:
                d.text((tx0 + 60, y0 + 442 + j * gap), st[4], font=S.font("bold", 24),
                       fill=_AMB if on else (S.MUTED if j < idx else S.DIM))
    msg = {0: "FALCON-A unibus: 16-bit bus and registers, 8 GPRs • AH and CH added for mul and div",
           1: "mul ra, rb, rc: 32-bit product in CH©C → R0 gets the upper half, ra the lower • 7 steps in all",
           2: "div ra, rb, rc: dividend = R0©rb • quotient → ra, remainder → R0 • 8 steps in all",
           3: "call ra, rb: save the return address (PC) in ra, then jump to the address in rb",
           4: "Fetch with control signals: ...out = put on the bus • L... = load from the bus • INC2 = ALSU +2"}[min(stage, 4)]
    _cap(d, area, msg)


FUNCS["falcon_unibus"] = falcon_unibus


# ---------- CS501 Lecture 15: register selection logic ----------
def reg_select(d, area, s, stage, t):
    """SRC register connections: IR fields ra/rb/rc gated by RAE/RBE/RCE → 5-to-32 decoder → one register;
    0 read: RBE + R2BUS puts R[rb] (rb = 5) on the bus, 1 write: RAE + BUS2R loads the bus into R[ra] (ra = 9)."""
    x0, y0, x1, y1 = area
    f = S.font("bold", 30)
    sel = {0: ("rb", 5, "RBE", "R2BUS"), 1: ("ra", 9, "RAE", "BUS2R")}[min(stage, 1)]
    ir = (x0 + 10, y0 + 10, x0 + 560, y0 + 90)
    d.rounded_rectangle(ir, 12, fill=S.CARD_2, outline=S.LINE, width=3)
    d.text((ir[0] + 14, ir[1] + 22), "IR", font=f, fill=S.MUTED)
    fx = {"ra": x0 + 150, "rb": x0 + 290, "rc": x0 + 430}
    vals = {"ra": 9, "rb": 5, "rc": 2}
    k1, k2, k3 = seg(t, 0.05, 0.3), seg(t, 0.3, 0.55), seg(t, 0.55, 0.85)
    gy = y0 + 190
    for nm, x in fx.items():
        on = nm == sel[0]
        box(d, (x - 60, ir[1] + 10, x + 60, ir[3] - 10), f"{nm} = {vals[nm]}", fill=mix(S.CARD_2, S.GOOD, 0.3) if on and k1 > 0 else S.CARD,
            outline=S.GOOD if on and k1 > 0 else S.LINE, size=26)
        d.line((x, ir[3], x, gy), fill=S.GOOD if on and k1 > 0 else S.LINE, width=5 if on else 3)
        en = {"ra": "RAE", "rb": "RBE", "rc": "RCE"}[nm]
        d.rounded_rectangle((x - 55, gy, x + 55, gy + 60), 10, fill=S.CARD_2, outline=S.GOOD if on and k1 > 0 else S.LINE, width=3)
        ctext(d, x, gy + 4, "AND", S.font("medium", 20), S.MUTED)
        ctext(d, x, gy + 28, en, S.font("bold", 24), _AMB if on and k1 > 0 else S.DIM)
        d.line((x, gy + 60, x, gy + 110), fill=S.GOOD if on and k1 > 0 else S.LINE, width=3)
    d.line((fx["ra"], gy + 110, fx["rc"], gy + 110), fill=S.LINE, width=3)
    dec = (x0 + 190, gy + 140, x0 + 530, gy + 230)
    d.line(((dec[0] + dec[2]) / 2, gy + 110, (dec[0] + dec[2]) / 2, dec[1]), fill=S.GOOD if k1 >= 1 else S.LINE, width=4)
    box(d, dec, "5-to-32 decoder", sub=f"input {sel[1]} → output {sel[1]}" if k2 > 0 else None,
        fill=S.CARD_2, outline=S.GOOD if k2 > 0 else S.LINE, size=30)
    # registers
    rx0, rx1 = x0 + 700, x0 + 1100
    rows = [0, 1, 2, 5, 9, 31]
    rh = 64
    ry0 = y0 + 20
    for i, r in enumerate(rows):
        y = ry0 + i * (rh + 14)
        hit = r == sel[1] and k2 >= 1
        lab = f"R{r}" if r != 2 else "…"
        box(d, (rx0, y, rx1, y + rh), lab, fill=mix(S.CARD_2, S.GOOD, 0.35) if hit else S.CARD_2,
            outline=S.GOOD if hit else S.LINE, size=28)
        if hit:
            d.line((dec[2], (dec[1] + dec[3]) / 2, rx0 - 10, y + rh / 2), fill=S.GOOD, width=5)
    bx = x0 + 1260
    d.line((bx, y0 + 10, bx, y1 - 90), fill=_AMB, width=12)
    d.text((bx + 20, y0 + 10), "internal bus", font=S.font("bold", 26), fill=_AMB)
    hi = rows.index(sel[1])
    yy = ry0 + hi * (rh + 14) + rh / 2
    if k3 > 0:
        if stage == 0:
            arrow(d, rx1 + 5, yy, rx1 + 5 + (bx - rx1 - 15) * k3, yy, S.ACCENT_2, width=6, head=18)
        else:
            arrow(d, bx - 10, yy, bx - 10 - (bx - rx1 - 15) * k3, yy, S.ACCENT_2, width=6, head=18)
        d.text((rx1 + 20, yy - 48), sel[3], font=S.font("bold", 30), fill=_AMB)
    msg = ["Read: RBE sends the rb field to the decoder, R2BUS lets the chosen register write onto the bus",
           "Write: RAE selects the ra field, BUS2R lets the chosen register load the value on the bus"][min(stage, 1)]
    _cap(d, area, msg)


FUNCS["reg_select"] = reg_select


def con_logic(d, area, s, stage, t):
    """SRC CON circuit: R[rc] → 32-input NOR (= 0) and bit 31 (< 0); IR<2..0> (c3) → decoder → condition lines;
    AND gates → OR → CON flip-flop (loaded by LCON). Stage 0: brzr with R[rc] = 0 → CON = 1, stage 1: R[rc] = 7 → CON = 0."""
    x0, y0, x1, y1 = area
    zero = stage == 0
    k1, k2, k3, k4 = seg(t, 0.05, 0.3), seg(t, 0.3, 0.5), seg(t, 0.5, 0.7), seg(t, 0.7, 0.9)
    fb, fm = S.font("bold", 26), S.font("medium", 24)
    # R[rc]
    rc = (x0 + 10, y0 + 30, x0 + 330, y0 + 130)
    box(d, rc, "R[rc] from the bus", sub=("value = 0" if zero else "value = 7") if k1 > 0 else None,
        fill=S.CARD_2, outline=S.GOOD if k1 > 0 else S.LINE, size=28)
    nor = (x0 + 430, y0 + 20, x0 + 680, y0 + 90)
    sg = (x0 + 430, y0 + 110, x0 + 680, y0 + 180)
    d.line((rc[2], y0 + 55, nor[0], y0 + 55), fill=S.LINE, width=4)
    d.line((rc[2], y0 + 145, sg[0], y0 + 145), fill=S.LINE, width=4)
    d.text((rc[2] + 8, y0 + 22), "32 bits", font=S.font("medium", 20), fill=S.MUTED)
    d.text((rc[2] + 8, y0 + 150), "bit 31", font=S.font("medium", 20), fill=S.MUTED)
    eq0, neg = (1 if zero else 0), 0
    box(d, nor, "32-input NOR", fill=S.CARD_2, outline=S.ACCENT if k2 > 0 else S.LINE, size=24)
    box(d, sg, "sign bit", fill=S.CARD_2, outline=S.ACCENT if k2 > 0 else S.LINE, size=24)
    if k2 > 0:
        d.text((nor[2] + 12, nor[1] + 16), f"= 0 → {eq0}", font=fb, fill=S.GOOD if eq0 else _AMB)
        d.text((sg[2] + 12, sg[1] + 16), f"< 0 → {neg}", font=fb, fill=_AMB)
    # IR c3 + decoder
    ir = (x0 + 10, y0 + 260, x0 + 330, y0 + 350)
    box(d, ir, "IR<2..0> (c3)", sub="c3 = 2 (brzr)" if k1 > 0 else None, fill=S.CARD_2, outline=S.GOOD if k1 > 0 else S.LINE, size=26)
    dec = (x0 + 380, y0 + 220, x0 + 540, y0 + 560)
    box(d, dec, "3-to-8 decoder", fill=S.CARD_2, outline=S.ACCENT if k2 > 0 else S.LINE, size=24)
    d.line((ir[2], y0 + 305, dec[0], y0 + 305), fill=S.LINE, width=4)
    conds = [("0  never", "0"), ("1  always", "1"), ("2  if zero", "Z"), ("3  if nonzero", "NZ"), ("4  if ≥ 0", "P"), ("5  if < 0", "N")]
    gx = x0 + 900
    val = {"0": 0, "1": 1, "Z": eq0, "NZ": 1 - eq0, "P": 1 - neg, "N": neg}
    outs = []
    for i, (lab, key) in enumerate(conds):
        yy = y0 + 232 + i * 54
        on = i == 2 and k2 > 0
        d.line((dec[2], yy + 22, gx, yy + 22), fill=S.GOOD if on else S.LINE, width=5 if on else 3)
        d.text((dec[2] + 14, yy - 8), lab, font=fm, fill=S.GOOD if on else S.MUTED)
        g = (gx, yy, gx + 110, yy + 48)
        res = val[key] if i == 2 else 0
        hot = i == 2 and k3 > 0
        d.rounded_rectangle(g, 10, fill=S.CARD_2, outline=(S.GOOD if res else _AMB) if hot else S.LINE, width=3)
        ctext(d, gx + 55, yy + 10, "AND", S.font("bold", 22), S.TEXT if hot else S.DIM)
        outs.append((g[2], yy + 24, hot, res))
    org = (x0 + 1150, y0 + 330, x0 + 1290, y0 + 430)
    for (xa, ya, hot, res) in outs:
        d.line((xa, ya, org[0], (org[1] + org[3]) / 2), fill=(S.GOOD if res else _AMB) if hot else S.LINE, width=4 if hot else 2)
    box(d, org, "OR", fill=S.CARD_2, outline=S.ACCENT if k3 > 0 else S.LINE, size=30)
    ff = (x0 + 1400, y0 + 310, x0 + 1640, y0 + 450)
    d.line((org[2], y0 + 380, ff[0], y0 + 380), fill=S.LINE, width=4)
    con = 1 if zero else 0
    box(d, ff, "CON flip-flop", sub=f"CON = {con}" if k4 > 0 else "D  ◂ LCON", fill=mix(S.CARD_2, S.GOOD, 0.3) if (k4 > 0 and con) else S.CARD_2,
        outline=(S.GOOD if con else _AMB) if k4 > 0 else S.LINE, size=28)
    d.text((ff[0], ff[3] + 14), "loaded when LCON = 1 (T3)", font=S.font("medium", 22), fill=_AMB)
    if k4 > 0:
        msg = "CON = 1 → in T4 LPC fires, PC ← R[rb] (branch taken)" if con else "CON = 0 → LPC does not fire, the next instruction runs"
        d.text((x0 + 900, y0 + 30), msg, font=S.font("bold", 28), fill=S.GOOD if con else _AMB)
    _cap(d, area, "brzr: c3 = 2 means \"branch if zero\" • the CON circuit checks R[rc] in T3"
         if zero else "Same brzr, but R[rc] = 7 is not zero → the condition fails")


def cu_blackbox(d, area, s, stage, t):
    """Control unit as a black box: 0 four inputs (timing steps, decoded op-code, data path signals like CON,
    external signals like interrupt) → control signals out; 1 op-code decoding: IR<15..11> (FALCON-A) or
    IR<31..27> (SRC) → 5-to-32 decoder → op0 … op31, only one active."""
    x0, y0, x1, y1 = area
    if stage == 0:
        cu = (x0 + 700, y0 + 100, x0 + 1040, y0 + 490)
        box(d, cu, "Control Unit", sub="1 state per clock", fill=mix(S.CARD_2, S.ACCENT, 0.12),
            outline=S.ACCENT, size=40)
        ins = [("Timing step generator", "T0 … T7 (8 disjoint steps)"), ("Op-code decoder", "op0 … op31"),
               ("Data path signals", "e.g. CON"), ("External events", "e.g. Interrupt")]
        for i, (a, b) in enumerate(ins):
            k = seg(t, 0.05 + i * 0.14, 0.2 + i * 0.14)
            if k <= 0:
                continue
            yy = y0 + 10 + i * 128
            bx = (x0 + 10, yy, x0 + 520, yy + 104)
            box(d, bx, f"{i + 1}. {a}", sub=b, fill=S.CARD_2, outline=S.GOOD, size=30)
            arrow(d, bx[2], yy + 52, cu[0], cu[1] + 60 + i * 90, S.GOOD, width=5)
        k = seg(t, 0.65, 0.85)
        if k > 0:
            outs = ["PCout, LMAR, LPC …", "RAE, RBE, R2BUS …", "ADD, SUB, INC4 …", "MRead, MWrite"]
            for i, o in enumerate(outs):
                yy = y0 + 50 + i * 115
                arrow(d, cu[2], cu[1] + 60 + i * 90, x0 + 1180, yy + 40, _AMB, width=5)
                box(d, (x0 + 1180, yy, x0 + 1700, yy + 80), o, fill=S.CARD_2, outline=_AMB, size=28)
            d.text((x0 + 1180, y0 + 10), "control signals out", font=S.font("bold", 26), fill=_AMB)
        if seg(t, 0.85, 0.97) > 0:
            d.text((x0 + 10, y0 + 530), "Complexity grows with: number of states • inputs • outputs",
                   font=S.font("bold", 30), fill=S.TEXT)
        _cap(d, area, "The CU makes control + timing signals and keeps internal and external events in step")
    else:
        k1, k2, k3 = seg(t, 0.05, 0.3), seg(t, 0.3, 0.6), seg(t, 0.6, 0.9)
        f = S.font("bold", 28)
        ir = (x0 + 10, y0 + 40, x0 + 760, y0 + 130)
        d.rounded_rectangle(ir, 12, fill=S.CARD_2, outline=S.LINE, width=3)
        op = (ir[0] + 70, ir[1] + 12, ir[0] + 290, ir[3] - 12)
        d.text((ir[0] + 14, ir[1] + 28), "IR", font=f, fill=S.MUTED)
        box(d, op, "op-code = 10110", fill=mix(S.CARD_2, S.GOOD, 0.3) if k1 > 0 else S.CARD, outline=S.GOOD if k1 > 0 else S.LINE, size=26)
        ctext(d, (op[2] + ir[2]) / 2, ir[1] + 28, "other fields", S.font("medium", 26), S.DIM)
        d.text((ir[0] + 240, ir[3] + 12), "FALCON-A: IR<15..11>  •  SRC: IR<31..27>  — both 5 bits", font=S.font("bold", 24), fill=_AMB)
        dec = (x0 + 60, y0 + 260, x0 + 420, y0 + 380)
        cx = (op[0] + op[2]) / 2
        d.line((cx, ir[3], cx, dec[1]), fill=S.GOOD if k1 > 0 else S.LINE, width=5)
        _dot(d, cx, ir[3], cx, dec[1], seg(t, 0.12, 0.3), S.ACCENT_2)
        box(d, dec, "5-to-32 decoder", sub="input 22 → output op22" if k2 > 0 else None, fill=S.CARD_2,
            outline=S.GOOD if k2 > 0 else S.LINE, size=32)
        names = ["op0", "op1", "…", "op16", "op20", "op22", "…", "op31"]
        for i, nm in enumerate(names):
            yy = y0 + 170 + i * 52
            on = nm == "op22" and k2 > 0
            d.line((dec[2], (dec[1] + dec[3]) / 2, x0 + 620, yy + 24), fill=S.GOOD if on else S.LINE, width=4 if on else 2)
            box(d, (x0 + 620, yy, x0 + 800, yy + 44), nm, fill=mix(S.CARD_2, S.GOOD, 0.35) if on else S.CARD_2,
                outline=S.GOOD if on else S.LINE, size=24)
            if nm != "…":
                ctext(d, x0 + 860, yy + 6, "1" if on else "0", S.font("bold", 26), S.GOOD if on else S.DIM)
        if k3 > 0:
            box(d, (x0 + 980, y0 + 300, x0 + 1720, y0 + 520), "Only ONE op line is 1 at a time",
                sub="it tells the CU which instruction is running",
                fill=S.CARD_2, outline=S.ACCENT, size=34)
        _cap(d, area, "Step 1 of a hardwired CU: decode the op-code • step 2: write a Boolean equation for each signal")


def _cu_eq(d, area, t, out, terms, ex):
    """Draw a control-signal equation as gates: each term = AND(T step, [CON], OR(op lines)); all terms → OR → out."""
    x0, y0, x1, y1 = area
    fb = S.font("bold", 26)
    eq = out + " = " + " + ".join(tt[0] + ("·CON" if tt[2] else "") + (("·(" + "+".join(tt[1]) + ")") if len(tt[1]) > 1
                                       else ("·" + tt[1][0] if tt[1] else "")) for tt in terms)
    k0 = seg(t, 0.0, 0.15)
    d.text((x0 + 10, y0 + 10), eq, font=S.font("bold", 34), fill=mix(S.BG_BOTTOM, S.TEXT, k0))
    fy = x0 + 1350
    orb = (fy, y0 + 300, fy + 140, y0 + 420)
    for i, (ts, ops, con) in enumerate(terms):
        k = seg(t, 0.15 + i * 0.18, 0.33 + i * 0.18)
        yy = y0 + 110 + i * 190
        hot = ex is not None and ex[0] == i and t > 0.75
        col = S.GOOD if hot else S.LINE
        andx = x0 + 950
        if ops and len(ops) > 1:
            og = (x0 + 560, yy + 70, x0 + 700, yy + 150)
            for j, o in enumerate(ops):
                oy = yy + 70 + j * 24 + (12 if len(ops) == 2 else 0)
                lit = hot and o == ex[1]
                d.text((x0 + 350, oy - 14), o, font=S.font("bold" if lit else "medium", 22), fill=S.GOOD if lit else S.MUTED)
                d.line((x0 + 440, oy, og[0], oy), fill=S.GOOD if lit else S.LINE, width=3)
            if k > 0:
                box(d, og, "OR", fill=S.CARD_2, outline=col, size=26)
            d.line((og[2], (og[1] + og[3]) / 2, andx, yy + 95), fill=col, width=4)
        elif ops:
            lit = hot
            d.text((x0 + 350, yy + 80), ops[0], font=S.font("bold", 24), fill=S.GOOD if lit else S.MUTED)
            d.line((x0 + 440, yy + 95, andx, yy + 95), fill=col, width=4)
        d.text((x0 + 10, yy + 20), ts, font=S.font("bold", 30), fill=S.GOOD if hot else S.TEXT)
        d.line((x0 + 80, yy + 40, andx, yy + 40), fill=col, width=4)
        if con:
            d.text((x0 + 700, yy - 6), "CON", font=S.font("bold", 24), fill=S.GOOD if hot else _AMB)
            d.line((x0 + 770, yy + 8, andx, yy + 60), fill=col, width=3)
        if ops or con:
            g = (andx, yy + 10, andx + 150, yy + 120)
            if k > 0:
                box(d, g, "AND", fill=mix(S.CARD_2, S.GOOD, 0.3) if hot else S.CARD_2, outline=col, size=28)
            d.line((g[2], yy + 65, orb[0], (orb[1] + orb[3]) / 2), fill=col, width=4)
        else:
            d.line((andx, yy + 40, orb[0], (orb[1] + orb[3]) / 2), fill=col, width=4)
    k = seg(t, 0.6, 0.75)
    if k > 0:
        box(d, orb, "OR", fill=S.CARD_2, outline=S.ACCENT, size=32)
        on = ex is not None and t > 0.75
        arrow(d, orb[2], (orb[1] + orb[3]) / 2, x1 - 140, (orb[1] + orb[3]) / 2, S.GOOD if on else S.LINE, width=6)
        d.text((x1 - 130, (orb[1] + orb[3]) / 2 - 20), out + (" = 1" if on else ""), font=S.font("bold", 30),
               fill=S.GOOD if on else S.TEXT)


def cu_gates(d, area, s, stage, t):
    """Hardwired CU gates (FALCON-A): 0 PCout = T0 + T3·(op20+op22) + T4·(op16+op17+op18+op19),
    example op22 (call) in T3; 1 LPC = T1 + T5·op20 + T6·CON·(op16+…+op19), example op17 in T6 with CON = 1."""
    if stage == 0:
        _cu_eq(d, area, t, "PCout", [("T0", [], False), ("T3", ["op20", "op22"], False),
                                     ("T4", ["op16", "op17", "op18", "op19"], False)], (1, "op22"))
        _cap(d, area, "T0: every instruction • T3: jump (20) or call (22) • T4: the conditional jumps (16-19)")
    else:
        _cu_eq(d, area, t, "LPC", [("T1", [], False), ("T5", ["op20"], False),
                                   ("T6", ["op16", "op17", "op18", "op19"], True)], (2, "op17"))
        _cap(d, area, "LPC: T1 of every fetch • T5 for jump • T6 for a conditional jump only if CON = 1")


_TWO_STEPS = {
    1: [("T0", "MAR ← PC", [("PC", "MAR")], ["PC", "MAR", "ALSU"], "PCout, C=B, LMAR"),
        ("T1", "MBR ← M[MAR],  PC ← PC + 4", [("PC", "PC"), ("MEM", "MBR")], ["PC", "ALSU", "MEM", "MBR", "MAR"],
         "PCout, INC4, LPC, MRead, MARout, LMBR"),
        ("T2", "IR ← MBR", [("MBR", "IR")], ["MBR", "IR", "ALSU"], "MBRout, C=B, LIR")],
    2: [("T3", "A ← R[rb]", [("REG", "A")], ["REG", "A"], "RBE, R2BUS, LA"),
        ("T4", "R[ra] ← A − R[rc]", [("A", "ALSU"), ("REG", "REG")], ["A", "REG", "ALSU"], "RCE, R2BUS, SUB, RAE, BUS2R, End")],
}


def twobus_src(d, area, s, stage, t):
    """2-bus SRC data path: 'out' bus (parts write onto it, feeds A and ALSU input B) and 'in' bus (ALSU result C,
    parts load from it). 0 the parts, 1 fetch T0-T2 (C=B copies out → in), 2 sub ra, rb, rc in T3-T4 (no C register)."""
    x0, y0, x1, y1 = area
    OY, IY = y0 + 40, y0 + 330
    ct, cb = y0 + 130, y0 + 240
    B = {"REG": (x0 + 10, "Register file"), "PC": (x0 + 330, "PC"), "IR": (x0 + 510, "IR"),
         "MAR": (x0 + 690, "MAR"), "MBR": (x0 + 870, "MBR")}
    W = {"REG": 290}
    rect = {n: (bx, ct, bx + W.get(n, 150), cb) for n, (bx, _) in B.items()}
    mem = (x0 + 1070, ct, x0 + 1230, cb)
    A = (x0 + 1300, y0 + 140, x0 + 1440, y0 + 220)
    AL = (x0 + 1290, y0 + 400, x0 + 1620, y0 + 470)
    BX, CX = x0 + 1560, x0 + 1680
    steps = _TWO_STEPS.get(stage, [])
    n = max(1, len(steps))
    idx = min(int(t * n), n - 1) if steps else -1
    tau = t * n - idx if steps else 0
    hot = set(steps[idx][3]) if steps else set()
    ap = (lambda i: seg(t, i * 0.1, i * 0.1 + 0.3)) if stage == 0 else (lambda i: 1.0)
    ko, ki = ap(0), ap(1)
    if ko > 0:
        d.line((x0 + 10, OY, x0 + 10 + (BX + 10 - x0 - 10) * ko, OY), fill=_AMB, width=12)
        d.text((x0 + 10, OY - 36), "'out' bus — parts write onto it", font=S.font("bold", 24), fill=_AMB)
    if ki > 0:
        d.line((x0 + 10, IY, x0 + 10 + (CX - x0 - 10) * ki, IY), fill=S.ACCENT_2, width=12)
        d.text((x0 + 10, IY + 12), "'in' bus — parts load from it", font=S.font("bold", 24), fill=S.ACCENT_2)
    port = {}
    for nm, r in rect.items():
        cx = (r[0] + r[2]) / 2
        port[nm] = (cx - 30, cx + 30)
        d.line((cx - 30, r[1], cx - 30, OY), fill=S.LINE, width=4)
        d.line((cx + 30, r[3], cx + 30, IY), fill=S.LINE, width=4)
    d.line((mem[0], y0 + 185, rect["MBR"][2], y0 + 185), fill=S.LINE, width=4)
    d.line((rect["MAR"][2] - 20, cb, rect["MAR"][2] - 20, y0 + 280), fill=S.LINE, width=3)
    d.line((rect["MAR"][2] - 20, y0 + 280, mem[0] + 40, y0 + 280), fill=S.LINE, width=3)
    d.line((mem[0] + 40, y0 + 280, mem[0] + 40, cb), fill=S.LINE, width=3)
    ax = (A[0] + A[2]) / 2
    d.line((ax, OY, ax, A[1]), fill=S.LINE, width=4)
    d.line((ax, A[3], ax, AL[1]), fill=S.LINE, width=4)
    d.line((BX, OY, BX, AL[1]), fill=S.LINE, width=4)
    d.line((AL[2], (AL[1] + AL[3]) / 2, CX, (AL[1] + AL[3]) / 2), fill=S.LINE, width=4)
    d.line((CX, (AL[1] + AL[3]) / 2, CX, IY), fill=S.LINE, width=4)
    d.text((BX + 8, AL[1] - 36), "B", font=S.font("bold", 24), fill=S.MUTED)
    d.text((CX + 8, IY + 30), "C", font=S.font("bold", 24), fill=S.MUTED)
    items = list(rect.items()) + [("MEM", mem), ("A", A), ("ALSU", AL)]
    for i, (nm, r) in enumerate(items):
        k = ap(1.5 + i * 0.4)
        if k <= 0:
            continue
        h = nm in hot
        lab = {"MEM": "Memory", "ALSU": "ALSU", "REG": "Register file"}.get(nm, nm)
        box(d, r, lab, sub="R0 … R31" if nm == "REG" else None, fill=mix(S.CARD_2, S.GOOD, 0.25) if h else S.CARD_2,
            outline=S.GOOD if h else (S.ACCENT if nm in ("A", "ALSU") else S.LINE), size=30 if len(lab) > 4 else 32)
    if stage == 0 and seg(t, 0.75, 0.9) > 0:
        d.text((x0 + 10, y0 + 420), "No C register: the ALSU result goes straight onto the 'in' bus",
               font=S.font("bold", 28), fill=S.TEXT)
        d.text((x0 + 10, y0 + 470), "C=B copies the 'out' bus to the 'in' bus through the ALSU",
               font=S.font("bold", 28), fill=_AMB)
    my = (AL[1] + AL[3]) / 2

    def path(src, dst):
        if src == "MEM":
            return [(mem[0], y0 + 185), (rect["MBR"][2], y0 + 185)]
        if src == "A":
            return [(ax, A[3]), (ax, AL[1])]
        if dst == "A":
            px = port[src][0]
            return [(px, ct), (px, OY), (ax, OY), (ax, A[1])]
        px = port[src][0]
        qx = port[dst][1]
        return [(px, ct), (px, OY), (BX, OY), (BX, AL[1]), (BX, my), (CX, my), (CX, IY), (qx, IY), (qx, cb)]

    def along(pts, f):
        segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        L = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in segs]
        dist = f * (sum(L) or 1)
        for (a, b), l in zip(segs, L):
            if dist <= l:
                g = dist / (l or 1)
                return a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g
            dist -= l
        return pts[-1]

    if steps:
        f = seg(tau, 0.1, 0.8)
        if 0 < f < 1:
            for src, dst in steps[idx][2]:
                x, y = along(path(src, dst), f)
                d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=S.ACCENT_2, outline=S.TEXT, width=2)
        ly = y0 + 470
        if stage == 2:
            d.text((x0 + 10, ly), "T0–T2:  fetch, as before", font=S.font("medium", 26), fill=S.DIM)
            ly += 50
        for j, st in enumerate(steps):
            on = j == idx
            yy = ly + j * 56
            d.text((x0 + 10, yy), f"{st[0]}:  {st[1]}", font=S.font("bold" if on else "medium", 28),
                   fill=S.GOOD if on else (S.TEXT if j < idx else S.DIM))
            d.text((x0 + 620, yy + 2), st[4], font=S.font("bold", 24), fill=_AMB if on else (S.MUTED if j < idx else S.DIM))
    _cap(d, area, {0: "2-bus SRC: an 'out' bus for reading parts, an 'in' bus for writing them",
                   1: "Fetch on 2 buses: T0 PCout + C=B + LMAR • T1 INC4 + LPC + memory read • T2 MBRout + C=B + LIR",
                   2: "sub in only 2 steps: R[ra] ← A − R[rc] in T4, no C register → 5 steps in total"}[min(stage, 2)])

FUNCS["con_logic"] = con_logic
FUNCS["cu_blackbox"] = cu_blackbox
FUNCS["cu_gates"] = cu_gates
FUNCS["twobus_src"] = twobus_src


_THREE_STEPS = {
    1: [("T0", "MAR ← PC,  MBR ← M[MAR],  PC ← PC + 4", [("PC", "MAR", "A"), ("PC", "PC", "A"), ("MEM", "MBR", "")],
         ["PC", "MAR", "MEM", "MBR", "ALSU"], "PCout, INC4, LPC, LMAR, MRead"),
        ("T1", "IR ← MBR", [("MBR", "IR", "B")], ["MBR", "IR", "ALSU"], "MBRout, C=B, LIR")],
    2: [("T2", "R[ra] ← R[rb] − R[rc]", [("REG", "REG", "A"), ("REG", "REG", "B")], ["REG", "ALSU"],
         "R[rb] on bus A • R[rc] on bus B • SUB • write ra • End")],
}


def threebus_src(d, area, s, stage, t):
    """3-bus SRC: buses A and B for reading, bus C for writing; every register has 2 read ports + 1 write port.
    0 the parts, 1 fetch in T0-T1, 2 sub executes in T2 alone (3 steps in total)."""
    x0, y0, x1, y1 = area
    AY, BY, CY = y0 + 40, y0 + 85, y0 + 330
    ct, cb = y0 + 150, y0 + 250
    names = [("REG", 10, 300, "Register file"), ("PC", 330, 480, "PC"), ("IR", 510, 660, "IR"),
             ("MAR", 690, 840, "MAR"), ("MBR", 870, 1020, "MBR")]
    rect = {n: (x0 + a, ct, x0 + b, cb) for n, a, b, _ in names}
    lab = {n: l for n, _, _, l in names}
    mem = (x0 + 1070, ct, x0 + 1230, cb)
    AL = (x0 + 1300, y0 + 170, x0 + 1640, y0 + 250)
    ALA, ALB, ALO = x0 + 1380, x0 + 1560, x0 + 1470
    steps = _THREE_STEPS.get(stage, [])
    n = max(1, len(steps))
    idx = min(int(t * n), n - 1) if steps else -1
    tau = t * n - idx if steps else 0
    hot = set(steps[idx][3]) if steps else set()
    ap = (lambda i: seg(t, i * 0.1, i * 0.1 + 0.3)) if stage == 0 else (lambda i: 1.0)
    fb = S.font("bold", 24)
    for i, (yy, xe, col, txt) in enumerate([(AY, ALA, _AMB, "bus A (read)"), (BY, ALB, S.ACCENT_2, "bus B (read)"),
                                             (CY, ALO, S.GOOD, "bus C (write)")]):
        k = ap(i * 0.6)
        if k <= 0:
            continue
        d.line((x0 + 10, yy, x0 + 10 + (xe - x0 - 10) * k, yy), fill=col, width=10)
        d.text((x0 + 10 + (xe - x0 - 10) * k + 14 if i < 2 else x0 + 10, yy - 16 if i < 2 else yy + 12), txt, font=fb, fill=col)
    px = {}
    for nm, r in rect.items():
        cx = (r[0] + r[2]) / 2
        px[nm] = (cx - 35, cx, cx + 35)
        d.line((cx - 35, r[1], cx - 35, AY), fill=S.LINE, width=3)
        d.line((cx, r[1], cx, BY), fill=S.LINE, width=3)
        d.line((cx + 35, r[3], cx + 35, CY), fill=S.LINE, width=3)
    d.line((mem[0], y0 + 200, rect["MBR"][2], y0 + 200), fill=S.LINE, width=4)
    d.line((ALA, AY, ALA, AL[1]), fill=S.LINE, width=4)
    d.line((ALB, BY, ALB, AL[1]), fill=S.LINE, width=4)
    d.line((ALO, AL[3], ALO, CY), fill=S.LINE, width=4)
    items = list(rect.items()) + [("MEM", mem), ("ALSU", AL)]
    for i, (nm, r) in enumerate(items):
        k = ap(1.8 + i * 0.4)
        if k <= 0:
            continue
        h = nm in hot
        box(d, r, {"MEM": "Memory", "ALSU": "ALSU"}.get(nm, lab.get(nm, nm)), sub="2 read + 1 write port" if nm == "REG" else None,
            fill=mix(S.CARD_2, S.GOOD, 0.25) if h else S.CARD_2, outline=S.GOOD if h else (S.ACCENT if nm == "ALSU" else S.LINE),
            size=30 if nm != "REG" else 28)
    if stage == 0 and seg(t, 0.8, 0.95) > 0:
        d.text((x0 + 10, y0 + 400), "No A and no C register: both operands arrive together, the result goes straight to bus C",
               font=S.font("bold", 28), fill=S.TEXT)
        d.text((x0 + 10, y0 + 450), "Steps for sub:  1 bus → 6   •   2 buses → 5   •   3 buses → 3", font=S.font("bold", 30), fill=_AMB)

    def path(src, dst, via):
        if src == "MEM":
            return [(mem[0], y0 + 200), (rect["MBR"][2], y0 + 200)]
        a, b, c = px[src]
        sx, by_, ix = (a, AY, ALA) if via == "A" else (b, BY, ALB)
        dx = px[dst][2]
        return [(sx, ct), (sx, by_), (ix, by_), (ix, AL[1]), (ALO, AL[3]), (ALO, CY), (dx, CY), (dx, cb)]

    def along(pts, f):
        segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        L = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in segs]
        dist = f * (sum(L) or 1)
        for (a, b), l in zip(segs, L):
            if dist <= l:
                g = dist / (l or 1)
                return a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g
            dist -= l
        return pts[-1]

    if steps:
        f = seg(tau, 0.1, 0.8)
        if 0 < f < 1:
            for src, dst, via in steps[idx][2]:
                x, y = along(path(src, dst, via), f)
                d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=S.ACCENT_2 if via != "A" else _AMB, outline=S.TEXT, width=2)
        ly = y0 + 400
        if stage == 2:
            d.text((x0 + 10, ly), "T0–T1:  fetch (only 2 steps now)", font=S.font("medium", 26), fill=S.DIM)
            ly += 50
        for j, st in enumerate(steps):
            on = j == idx
            yy = ly + j * 70
            d.text((x0 + 10, yy), f"{st[0]}:  {st[1]}", font=S.font("bold" if on else "medium", 28),
                   fill=S.GOOD if on else (S.TEXT if j < idx else S.DIM))
            d.text((x0 + 70, yy + 34), st[4], font=S.font("bold", 24), fill=_AMB if on else (S.MUTED if j < idx else S.DIM))
    _cap(d, area, {0: "3-bus SRC: buses A and B carry the two operands, bus C carries the result back",
                   1: "Fetch in 2 steps: T0 address + memory read + PC + 4 together • T1 IR ← MBR",
                   2: "sub in ONE step: R[ra] ← R[rb] − R[rc] • fetch 2 + execute 1 = 3 steps"}[min(stage, 2)])


_RST_ROWS = [("T0", "MAR ← PC,  C ← PC + 4", "PCout, LMAR, INC4, LC, MRead"),
             ("T1", "MBR ← M[MAR],  PC ← C", "Cout, LPC, Wait"),
             ("T2", "IR ← MBR", "MBRout, LIR"),
             ("T3", "A ← R[rb]", "RBE, R2BUS, LA"),
             ("T4", "C ← A − R[rc]", "RCE, R2BUS, SUB, LC"),
             ("T5", "R[ra] ← C", "Cout, RAE, BUS2R, End")]


def reset_sub(d, area, s, stage, t):
    """SRC sub with reset processing: every step is !Rst: (normal work) / Rst: (Rst ← 0, PC ← 0, T ← 0 : ClrPC, Goto0).
    0 normal run T0-T5 (Rst stays 0), 1 Rst arrives during T3 → ClrPC, Goto0 → next step is T0 with PC = 0."""
    x0, y0, x1, y1 = area
    fb, fm = S.font("bold", 28), S.font("medium", 26)
    d.text((x0 + 10, y0 + 5), "step", font=S.font("bold", 24), fill=S.MUTED)
    d.text((x0 + 110, y0 + 5), "!Rst:  normal work", font=S.font("bold", 24), fill=S.MUTED)
    d.text((x0 + 600, y0 + 5), "control signals", font=S.font("bold", 24), fill=S.MUTED)
    rst_at = 3 if stage == 1 else None
    if stage == 0:
        cur = min(int(t * 6), 5)
        fire, after = False, False
    else:
        # T0..T3 run (0..0.5), Rst fires (0.5..0.75), back to T0 (0.75..1)
        cur = min(int(t / 0.5 * 4), 3) if t < 0.5 else (3 if t < 0.75 else 0)
        fire, after = 0.5 <= t < 0.75, t >= 0.75
    for i, (tn, rtl, sig) in enumerate(_RST_ROWS):
        yy = y0 + 50 + i * 66
        on = i == cur
        bad = fire and i == rst_at
        fill = mix(S.CARD_2, S.BAD if hasattr(S, "BAD") else _AMB, 0.35) if bad else (mix(S.CARD_2, S.GOOD, 0.25) if on else S.CARD_2)
        d.rounded_rectangle((x0 + 5, yy, x0 + 1120, yy + 56), 10, fill=fill,
                            outline=(_AMB if bad else (S.GOOD if on else S.LINE)), width=3 if (on or bad) else 2)
        d.text((x0 + 20, yy + 12), tn, font=fb, fill=S.GOOD if on else S.TEXT)
        if bad:
            d.text((x0 + 110, yy + 14), "Rst:  Rst ← 0,  PC ← 0,  T ← 0", font=fb, fill=_AMB)
            d.text((x0 + 700, yy + 16), "ClrPC, Goto0", font=fb, fill=_AMB)
        else:
            d.text((x0 + 110, yy + 14), rtl, font=fm, fill=S.TEXT if on else S.MUTED)
            d.text((x0 + 600, yy + 16), sig, font=S.font("bold", 22), fill=_AMB if on else S.DIM)
    # state panel
    px = x0 + 1200
    rst = 1 if fire else 0
    pc = "0" if (after and stage == 1) else ("204" if cur >= 1 else "200")
    tv = f"T{cur}"
    for j, (k, v, col) in enumerate([("Rst", str(rst), _AMB if rst else S.MUTED), ("PC", pc, S.GOOD if (after and stage == 1) else S.TEXT),
                                     ("Step counter T", tv, S.GOOD)]):
        yy = y0 + 60 + j * 130
        box(d, (px, yy, x1 - 10, yy + 110), f"{k} = {v}", fill=mix(S.CARD_2, _AMB, 0.3) if (k == "Rst" and rst) else S.CARD_2,
            outline=col, size=34)
    if stage == 1 and after:
        d.text((px, y0 + 460), "fetch starts again from address 0", font=S.font("bold", 26), fill=S.GOOD)
    _cap(d, area, "Rst is tested in EVERY step, so the CPU can stop even in the middle of an instruction"
         if stage == 1 else "Normal run: Rst = 0 in every step, so only the !Rst part is done")


def exc_flow(d, area, s, stage, t):
    """Exception processing as a flow: program runs → event (interrupt / divide by zero) → 1 resolve priority →
    2 identify the source (vector or information register) → 3 save state → 4 disable exceptions during the switch →
    handler runs → restore and return."""
    x0, y0, x1, y1 = area
    steps = [("Program running", "instruction i", S.LINE), ("Exception!", "mouse click / divide by 0", _AMB),
             ("1. Resolve priority", "timer before keyboard", S.ACCENT), ("2. Identify the source", "vector or info register", S.ACCENT),
             ("3. Save the state", "PC, registers, flags", S.ACCENT), ("4. Disable exceptions", "during the switch", S.ACCENT),
             ("Handler runs", "the exception routine", S.GOOD), ("Restore and return", "instruction i + 1", S.GOOD)]
    W, H = 380, 130
    pos = []
    for i in range(8):
        r, c = divmod(i, 4)
        c = c if r == 0 else 3 - c
        pos.append((x0 + 20 + c * 440, y0 + 40 + r * 260))
    for i, ((a, b, col), (bx, by)) in enumerate(zip(steps, pos)):
        k = seg(t, i * 0.11, i * 0.11 + 0.12)
        if k <= 0:
            continue
        now = i == min(int(t / 0.11), 7)
        box(d, (bx, by, bx + W, by + H), a, sub=b, fill=mix(S.CARD_2, col, 0.25) if now else S.CARD_2, outline=col, size=30)
        if i > 0:
            (px_, py_) = pos[i - 1]
            if i == 4:
                arrow(d, px_ + W / 2, py_ + H, bx + W / 2, by, S.MUTED, width=5)
            elif i < 4:
                arrow(d, px_ + W, py_ + H / 2, bx, by + H / 2, S.MUTED, width=5)
            else:
                arrow(d, px_, py_ + H / 2, bx + W, by + H / 2, S.MUTED, width=5)
    _cap(d, area, "A general exception handler needs: priority logic • source identification • state saving • disabling")


FUNCS["threebus_src"] = threebus_src
FUNCS["reset_sub"] = reset_sub
FUNCS["exc_flow"] = exc_flow


def src_interrupt(d, area, s, stage, t):
    """SRC exception entry in T0: if !(ireq & IE) normal fetch; if (ireq & IE): IPC ← PC, II ← Isrc_info,
    IE ← 0, PC ← Ivect, iack ← 1; iack ← 0. Stage 0 shows the interrupt path with the registers changing."""
    x0, y0, x1, y1 = area
    k = [seg(t, a, a + 0.12) for a in (0.0, 0.14, 0.28, 0.42, 0.56, 0.7, 0.84)]
    dev = (x0 + 10, y0 + 30, x0 + 380, y0 + 190)
    box(d, dev, "Keyboard (device)", sub="raises ireq", fill=S.CARD_2, outline=_AMB if k[0] > 0 else S.LINE, size=30)
    cpu = (x0 + 560, y0 + 10, x1 - 10, y0 + 560)
    d.rounded_rectangle(cpu, 18, fill=S.CARD, outline=S.LINE, width=3)
    d.text((cpu[0] + 20, cpu[1] + 12), "CPU at T0", font=S.font("bold", 28), fill=S.MUTED)
    if k[0] > 0:
        arrow(d, dev[2], y0 + 80, cpu[0], y0 + 80, _AMB, width=6)
        d.text((dev[2] + 30, y0 + 40), "ireq = 1", font=S.font("bold", 26), fill=_AMB)
        d.text((x0 + 10, dev[3] + 12), "sends Isrc_info and Isrc_vect", font=S.font("medium", 24), fill=S.MUTED)
    test = (cpu[0] + 30, y0 + 70, cpu[0] + 520, y0 + 150)
    box(d, test, "ireq & IE = 1 ?", fill=S.CARD_2, outline=S.GOOD if k[1] > 0 else S.LINE, size=32)
    if k[1] > 0:
        d.text((test[2] + 20, y0 + 90), "yes → no normal fetch, enter the exception", font=S.font("bold", 26), fill=S.GOOD)
    regs = [("IPC ← PC", "PC = 1000  →  IPC = 1000", 2), ("II ← Isrc_info", "who interrupted, and why", 3),
            ("IE ← 0", "exceptions disabled during the switch", 4), ("PC ← Ivect", "PC = address of the handler", 5),
            ("iack ← 1;  iack ← 0", "acknowledge pulse back to the device", 6)]
    for i, (a, b, ki) in enumerate(regs):
        if k[ki] <= 0:
            continue
        yy = y0 + 180 + i * 72
        on = ki == min(int(t / 0.14), 6)
        box(d, (cpu[0] + 30, yy, cpu[0] + 420, yy + 60), a, fill=mix(S.CARD_2, S.GOOD, 0.3) if on else S.CARD_2,
            outline=S.GOOD if on else S.LINE, size=28)
        d.text((cpu[0] + 450, yy + 16), b, font=S.font("medium", 26), fill=S.TEXT if on else S.MUTED)
    if k[6] > 0:
        arrow(d, cpu[0], y0 + 500, dev[2], y0 + 160, S.ACCENT_2, width=5)
        d.text((x0 + 330, y0 + 360), "iack", font=S.font("bold", 28), fill=S.ACCENT_2)
    _cap(d, area, "Normal case !(ireq & IE): MA ← PC, C ← PC + 4 • the exception is checked at the start of every fetch")


_STAGE_COL = {"IF": (96, 165, 250), "ID": (167, 139, 250), "ALU": (251, 191, 36), "MEM": (52, 211, 153), "WB": (244, 114, 182)}


def _gantt(d, area, t, rows, ncyc, arrows=(), note=None):
    x0, y0, x1, y1 = area
    lw = 400
    cw = min(140, (x1 - x0 - lw - 20) / ncyc)
    rh = 74 if len(rows) > 2 else 150
    ch = 66
    gx, gy = x0 + lw, y0 + 60
    for c in range(ncyc):
        ctext(d, gx + (c + 0.5) * cw, y0 + 14, str(c + 1), S.font("bold", 26), S.MUTED)
    d.text((x0 + 10, y0 + 14), "clock cycle →", font=S.font("bold", 24), fill=S.MUTED)
    shown = t * (ncyc + 0.5)
    for r, (lab, cells) in enumerate(rows):
        yy = gy + r * rh
        d.text((x0 + 10, yy + 20), lab, font=S.font("bold", 26), fill=S.TEXT)
        for c in range(ncyc):
            d.rectangle((gx + c * cw, yy, gx + (c + 1) * cw, yy + ch), outline=mix(S.BG_BOTTOM, S.LINE, 0.5), width=1)
        for (c, st) in cells:
            if c - 1 > shown:
                continue
            k = min(1.0, shown - (c - 1)) if c - 1 <= shown else 0
            rx = (gx + (c - 1) * cw + 4, yy + 4, gx + c * cw - 4, yy + ch - 4)
            if st in ("stall", "wait", "nop"):
                d.rounded_rectangle(rx, 10, fill=S.CARD_2, outline=_AMB if st == "wait" else S.DIM, width=2)
                ctext(d, (rx[0] + rx[2]) / 2, yy + 18, {"stall": "stall", "wait": "ID wait", "nop": "bubble"}[st],
                      S.font("bold", 22), _AMB if st == "wait" else S.DIM)
            else:
                col = _STAGE_COL[st]
                d.rounded_rectangle(rx, 10, fill=mix(S.CARD_2, col, 0.45 * k + 0.1), outline=col, width=3)
                ctext(d, (rx[0] + rx[2]) / 2, yy + 16, st, S.font("bold", 26), S.TEXT)
    for (r1, c1, r2, c2, col, lab) in arrows:
        if shown < c2 - 0.5:
            continue
        xa, ya = gx + (c1 - 0.5) * cw, gy + r1 * rh + ch - 4
        xb, yb = gx + (c2 - 0.5) * cw, gy + r2 * rh + 4
        arrow(d, xa, ya, xb, yb, col, width=5)
        d.text((max(xa, xb) + 18, (ya + yb) / 2 - 14), lab, font=S.font("bold", 24), fill=col)
    if note and t > 0.85:
        d.text((x0 + 10, gy + (len(rows) - 1) * rh + ch + 24), note, font=S.font("bold", 28), fill=_AMB)


def pipe_gantt(d, area, s, stage, t):
    """Pipeline timing charts (IF, ID, ALU, MEM, WB) — also 6 propagation 200..400, 7 RAW wait, 8 distance 4: 0 non-pipelined, 1 pipelined (5 at once), 2 data dependence
    add r3 → sub reads r3, 3 three stalls, 4 data forwarding, 5 load delay (1 stall even with forwarding)."""
    S5 = ["IF", "ID", "ALU", "MEM", "WB"]
    run = lambda start: [(start + i, st) for i, st in enumerate(S5)]
    if stage == 0:
        rows = [(f"instruction {i + 1}", run(1 + 5 * i)) for i in range(2)]
        _gantt(d, area, t, rows, 10, note="One at a time: 2 instructions in 10 cycles (5 cycles each)")
        _cap(d, area, "Without pipelining: the next instruction waits until the previous one is finished")
    elif stage == 1:
        rows = [(f"instruction {i + 1}", run(1 + i)) for i in range(5)]
        _gantt(d, area, t, rows, 9, note="Cycle 5: all 5 stages busy • after that, 1 instruction finishes every cycle")
        _cap(d, area, "With pipelining: a new instruction enters every cycle • latency stays 5, throughput goes up")
    elif stage == 2:
        rows = [("S1: add r3, r2, r1", run(1)), ("S2: sub r4, r5, r3", run(2))]
        _gantt(d, area, t, rows, 7, arrows=[(0, 5, 1, 3, _AMB, "written in 5, needed in 3!")],
               note="Data dependence: S2 would read the OLD value of r3")
        _cap(d, area, "S1 writes r3, S2 reads r3 → S2 must not run ahead of S1")
    elif stage == 3:
        rows = [("S1: add r3, r2, r1", run(1)), ("stall", [(2, "stall")]), ("stall", [(3, "stall")]), ("stall", [(4, "stall")]),
                ("S2: sub r4, r5, r3", run(5))]
        _gantt(d, area, t, rows, 9, arrows=[(0, 5, 4, 6, S.GOOD, "r3 ready")], note="Fix 1: three stalls (nop) — correct, but 3 cycles lost")
        _cap(d, area, "Pipeline stalls block new instructions until the earlier result is written")
    elif stage == 4:
        rows = [("S1: add r3, r2, r1", run(1)), ("S2: sub r4, r5, r3", run(2))]
        _gantt(d, area, t, rows, 7, arrows=[(0, 3, 1, 4, S.GOOD, "forward r3")],
               note="Fix 2: forwarding — a comparator sees S1's destination = S2's source")
        _cap(d, area, "Data forwarding: S1's ALU result goes straight to S2, no waiting for WB")
    elif stage == 6:
        rows = [("200: add r1, r2, r3", run(1)), ("204: ld r5, 4(r7)", run(2)), ("208: br r6", run(3)),
                ("212: str r4, 56", run(4)), ("400: …", run(5))]
        _gantt(d, area, t, rows, 9, note="PC: 200 → 204 → 208 → 212 → 216, then br sets PC = 400 → 404")
        _cap(d, area, "br decides in stage 2 (cycle 4) • str at 212 is already inside: the branch delay slot")
    elif stage == 7:
        rows = [("200: add r2, r3, r4", run(1)),
                ("204: sub r7, r2, r6", [(2, "IF"), (3, "wait"), (4, "wait"), (5, "wait"), (6, "ALU"), (7, "MEM"), (8, "WB")])]
        _gantt(d, area, t, rows, 8, arrows=[(0, 5, 1, 6, S.GOOD, "r2 written")],
               note="RAW hazard: without forwarding, sub cannot pass stage 2 until add has written r2")
        _cap(d, area, "Read After Write: sub reads r2, which add writes only in cycle 5")
    elif stage == 9:
        rows = [(f"instruction {i + 1}", run(1 + i // 2)) for i in range(6)]
        _gantt(d, area, t, rows, 7, note="2 pipelines: 2 instructions issued every cycle → up to 2 finish per cycle")
        _cap(d, area, "Instruction-level parallelism: multiple data paths, instructions issued in parallel")
    elif stage == 8:
        rows = [("add r1, r2, r3", run(1)), ("other 1", run(2)), ("other 2", run(3)), ("other 3", run(4)),
                ("sub r4, r1, r5", run(5))]
        _gantt(d, area, t, rows, 9, note="Without forwarding: dependent instructions need a distance of 4")
        _cap(d, area, "With forwarding: ALU results need no gap • a load needs distance 2 • branch delay stays")
    else:
        rows = [("S1: load r2, 34(r1)", run(1)), ("S2: add r5, r2, r3", [(2, "IF"), (3, "ID"), (4, "stall"), (5, "ALU"), (6, "MEM"), (7, "WB")])]
        _gantt(d, area, t, rows, 8, arrows=[(0, 4, 1, 5, S.GOOD, "r2 after MEM")],
               note="Load delay: r2 comes from memory in cycle 4 → one stall even with forwarding")
        _cap(d, area, "A loaded value is ready only after the memory access stage")


FUNCS["src_interrupt"] = src_interrupt
FUNCS["pipe_gantt"] = pipe_gantt


_PSRC_FLOW = {
    1: ("add r1, r2, r3", ["IF", "PC2", "IR2", "RF", "X3", "Y3", "IR3", "ALU", "Z4", "IR4", "Z5", "IR5", "WB"],
        ["fetch, PC + 4", "X3 ← R[r2], Y3 ← R[r3] or c2", "Z4 ← X3 + Y3", "no activity", "R[r1] ← Z5"]),
    2: ("ld r1, 8(r2)", ["IF", "PC2", "IR2", "RF", "X3", "Y3", "IR3", "ALU", "Z4", "IR4", "DM", "Z5", "IR5", "WB"],
        ["fetch, PC + 4", "X3 ← R[r2] (ldr: PC2) • Y3 ← c2 (ldr: c1)", "Z4 ← address", "Z5 ← M[Z4] (st: write MD4)", "R[r1] ← Z5"]),
    3: ("brzr r4, r5", ["IF", "PC2", "IR2", "RF", "COND", "IR3"],
        ["fetch, PC + 4", "cond(R[rc], c2<2..0>) → PC ← R[rb]", "—", "—", "brl: R[ra] ← PC2"]),
}


def pipe_src(d, area, s, stage, t):
    """Pipelined SRC data path: 5 stages with pipeline registers between them (number = stage where used):
    PC2, IR2 | X3, Y3, MD3, IR3 | Z4, MD4, IR4 | Z5, IR5. 0 overview, 1 ALU instruction, 2 load/store, 3 branch."""
    x0, y0, x1, y1 = area
    stg = [("1 Instruction fetch", 10, 220), ("2 Decode / operands", 380, 640), ("3 ALU", 800, 980),
           ("4 Memory access", 1140, 1360), ("5 Register write", 1520, 1730)]
    regx = [(240, 360, ["PC2", "IR2"]), (660, 780, ["X3", "Y3", "MD3", "IR3"]), (1000, 1120, ["Z4", "MD4", "IR4"]),
            (1380, 1500, ["Z5", "IR5"])]
    flow = _PSRC_FLOW.get(stage)
    hot = set(flow[1]) if flow else set()
    n_on = 5 if stage == 0 else min(5, int(t * 5.5) + 1)
    on_names = set()
    if flow:
        order = [["IF", "PC2", "IR2"], ["RF", "X3", "Y3", "MD3", "IR3", "COND"], ["ALU", "Z4", "MD4", "IR4"],
                 ["DM", "Z5", "IR5"], ["WB", "WB0"]]
        for i in range(n_on):
            on_names |= set(order[i]) & hot
    top, bot = y0 + 70, y0 + 440
    units = {"IF": ("PC\ninstr. memory", 0), "RF": ("Register\nfile\n(3 ports)", 1), "ALU": ("ALU", 2),
             "DM": ("Data\nmemory", 3), "WB": ("Write to\nregister file", 4)}
    for i, (lab, a, b) in enumerate(stg):
        k = seg(t, i * 0.08, i * 0.08 + 0.2) if stage == 0 else 1
        if k <= 0:
            continue
        ctext(d, x0 + (a + b) / 2, y0 + 10, lab, S.font("bold", 24), S.MUTED)
        nm = [u for u, (_, j) in units.items() if j == i][0]
        h = nm in on_names or (nm == "WB" and "WB0" in on_names)
        box(d, (x0 + a, top + 60, x0 + b, bot - 60), units[nm][0].replace("\n", " ") if False else units[nm][0].split("\n")[0],
            sub=" ".join(units[nm][0].split("\n")[1:]) or None,
            fill=mix(S.CARD_2, S.GOOD, 0.3) if h else S.CARD_2, outline=S.GOOD if h else S.LINE, size=28)
    for j, (a, b, names) in enumerate(regx):
        k = seg(t, 0.4 + j * 0.1, 0.55 + j * 0.1) if stage == 0 else 1
        if k <= 0:
            continue
        d.rounded_rectangle((x0 + a, top, x0 + b, bot), 12, fill=S.CARD, outline=S.ACCENT, width=3)
        hgt = (bot - top - 20) / len(names)
        for q, nm in enumerate(names):
            yy = top + 10 + q * hgt
            h = nm in on_names
            box(d, (x0 + a + 10, yy + 4, x0 + b - 10, yy + hgt - 4), nm,
                fill=mix(S.CARD_2, S.GOOD, 0.35) if h else S.CARD_2, outline=S.GOOD if h else S.LINE, size=26)
    for i in range(4):
        a = stg[i][2]
        b = regx[i][0]
        d.line((x0 + a, (top + bot) / 2, x0 + b, (top + bot) / 2), fill=S.LINE, width=4)
        d.line((x0 + regx[i][1], (top + bot) / 2, x0 + stg[i + 1][1], (top + bot) / 2), fill=S.LINE, width=4)
    if "COND" in on_names:
        d.text((x0 + 380, bot - 50), "cond ✓ → PC ← R[rb]", font=S.font("bold", 24), fill=S.GOOD)
        arrow(d, x0 + 500, top - 14, x0 + 120, top - 14, S.GOOD, width=5)
    if flow:
        d.text((x0 + 10, bot + 20), "Instruction:  " + flow[0], font=S.font("bold", 30), fill=_AMB)
        for i, txt in enumerate(flow[2]):
            if i >= n_on:
                break
            a, b = stg[i][1], stg[i][2]
            cx = x0 + (a + b) / 2
            lines = []
            for part in txt.split(" • "):
                lines.append(part)
            for q, ln in enumerate(lines):
                ctext(d, cx, bot + 74 + q * 32, ln, S.font("bold", 22), S.TEXT if txt != "—" else S.DIM)
        frac = t * 5.5
        if frac < 5:
            i = int(frac)
            g = frac - i
            cx = x0 + stg[i][1] + (stg[min(i + 1, 4)][1] - stg[i][1]) * g
            d.ellipse((cx - 16, top + 24, cx + 16, top + 56), fill=S.ACCENT_2, outline=S.TEXT, width=2)
    elif seg(t, 0.85, 0.95) > 0:
        d.text((x0 + 10, bot + 30), "The number in a register's name = the stage where its value is USED",
               font=S.font("bold", 30), fill=_AMB)
        d.text((x0 + 10, bot + 80), "IR3, IR4, IR5 carry the op-code and ra forward • two separate memories",
               font=S.font("medium", 28), fill=S.TEXT)
    _cap(d, area, {0: "Pipelined SRC: 5 stages, pipeline registers in between",
                   1: "ALU instructions: nothing happens in the memory access stage",
                   2: "Load/store: the ALU makes the address • ld writes back, st ends after the memory write",
                   3: "Branch: condition from R[rc] and c2<2..0> • taken → PC ← R[rb], else PC + 4"}[min(stage, 3)])


FUNCS["pipe_src"] = pipe_src


def fwd_paths(d, area, s, stage, t):
    """Data forwarding in the SRC pipeline: 0 data is needed at stage 2/3 inputs (X3, Y3) but is ready at the output
    of stage 3 (Z4) or stage 4 (Z5) → forward instead of waiting; 1 SRC rules: alu5 & alu3 & ra5 = rb3 → X3 ← Z5,
    ra5 = rc3 & !imm3 → Y3 ← Z5 (same for Z4)."""
    x0, y0, x1, y1 = area
    names = [("stage 1", "IF"), ("stage 2", "ID"), ("stage 3", "ALU"), ("stage 4", "MEM"), ("stage 5", "WB")]
    regs = ["PC2 IR2", "X3 Y3", "Z4", "Z5"]
    bw, gap = 230, 120
    by0, by1 = y0 + 40, y0 + 190
    xs = [x0 + 10 + i * (bw + gap) for i in range(5)]
    for i, (lab, key) in enumerate(names):
        hot = (stage == 0 and key in ("ALU", "MEM", "ID")) or (stage == 1 and key in ("ALU", "WB", "MEM"))
        box(d, (xs[i], by0, xs[i] + bw, by1), key, sub=lab, fill=mix(S.CARD_2, S.GOOD, 0.2) if hot else S.CARD_2,
            outline=_STAGE_COL[key], size=34)
        if i < 4:
            rx = xs[i] + bw + 15
            d.rounded_rectangle((rx, by0 + 20, rx + gap - 30, by1 - 20), 10, fill=S.CARD, outline=S.ACCENT, width=3)
            for q, r in enumerate(regs[i].split()):
                ctext(d, rx + (gap - 30) / 2, by0 + 40 + q * 44, r, S.font("bold", 26), S.TEXT)
    k1, k2 = seg(t, 0.15, 0.45), seg(t, 0.5, 0.8)
    z4x = xs[2] + bw + 15 + (gap - 30) / 2
    z5x = xs[3] + bw + 15 + (gap - 30) / 2
    tx = xs[2] - 60
    if k1 > 0:
        yb = by1 + 60
        d.line((z4x, by1 - 20, z4x, yb), fill=_AMB, width=6)
        d.line((z4x, yb, tx, yb), fill=_AMB, width=6)
        arrow(d, tx, yb, tx, by1 - 20, _AMB, width=6)
        d.text((tx + 30, yb + 10), "Z4 → X3 / Y3  (stage 3 output)", font=S.font("bold", 26), fill=_AMB)
    if k2 > 0:
        yb = by1 + 150
        d.line((z5x, by1 - 20, z5x, yb), fill=S.GOOD, width=6)
        d.line((z5x, yb, tx - 30, yb), fill=S.GOOD, width=6)
        arrow(d, tx - 30, yb, tx - 30, by1 - 20, S.GOOD, width=6)
        d.text((tx, yb + 10), "Z5 → X3 / Y3  (stage 4 output)", font=S.font("bold", 26), fill=S.GOOD)
    if seg(t, 0.82, 0.95) > 0:
        if stage == 0:
            d.text((x0 + 10, by1 + 260), "Needed: at stage 2 (operands)   •   Ready earliest: after stage 3 (ALU) or stage 4 (memory)",
                   font=S.font("bold", 28), fill=S.TEXT)
        else:
            d.text((x0 + 10, by1 + 240), "alu5 & alu3 & (ra5 = rb3):  X3 ← Z5", font=S.font("bold", 30), fill=S.TEXT)
            d.text((x0 + 10, by1 + 290), "alu5 & alu3 & (ra5 = rc3) & !imm3:  Y3 ← Z5", font=S.font("bold", 30), fill=S.TEXT)
    _cap(d, area, "Forwarding needs extra hardware + comparators, but removes the stalls for ALU instructions"
         if stage == 0 else "SRC checks stages 3–4 and 3–5 • wider IRs keep ra for the comparison")


def hazard_detect(d, area, s, stage, t):
    """SRC hazard detection with stalls: snapshot of the pipeline for 200 shl, 204 str, 208 sub r2, r4, r5, 212 add r1, r2, r3,
    216 ld r7, 48. Stage 0: sub in stage 3, add in stage 2 → alu3 & alu2 & ra3 = rb2 → pause2, pause1, op3 ← 0.
    Stage 1: next cycle: bubble (nop) in stage 3, add and ld held in place."""
    x0, y0, x1, y1 = area
    snap = (["216: ld r7, 48", "212: add r1, r2, r3", "208: sub r2, r4, r5", "204: str r3, 32", "200: shl r6, r3, 2"] if stage == 0 else
            ["216: ld r7, 48", "212: add r1, r2, r3", "nop (bubble)", "208: sub r2, r4, r5", "204: str r3, 32"])
    keys = ["IF", "ID", "ALU", "MEM", "WB"]
    bw = 320
    xs = [x0 + 10 + i * 345 for i in range(5)]
    by0, by1 = y0 + 60, y0 + 200
    for i in range(5):
        ctext(d, xs[i] + bw / 2, y0 + 10, f"stage {i + 1}: {keys[i]}", S.font("bold", 24), S.MUTED)
        hot = (stage == 0 and i in (1, 2)) or (stage == 1 and i in (0, 1, 2))
        col = _AMB if (stage == 1 and i == 2) else (S.GOOD if hot else S.LINE)
        box(d, (xs[i], by0, xs[i] + bw, by1), snap[i], fill=mix(S.CARD_2, col, 0.2) if hot else S.CARD_2, outline=col, size=26)
    k1, k2 = seg(t, 0.2, 0.45), seg(t, 0.5, 0.8)
    if stage == 0:
        if k1 > 0:
            cmp_ = (x0 + 360, y0 + 280, x0 + 1020, y0 + 380)
            arrow(d, xs[1] + bw / 2, by1, x0 + 520, cmp_[1], S.GOOD, width=5)
            arrow(d, xs[2] + bw / 2, by1, x0 + 860, cmp_[1], S.GOOD, width=5)
            box(d, cmp_, "ra3 = r2  =  rb2 = r2  ✓", sub="alu3 & alu2 & ((ra3 = rb2) + (ra3 = rc2) & !imm2)",
                fill=S.CARD_2, outline=_AMB, size=30)
        if k2 > 0:
            d.text((x0 + 1080, y0 + 290), "hazard!  issue:", font=S.font("bold", 30), fill=_AMB)
            d.text((x0 + 1080, y0 + 340), "pause2, pause1, op3 ← 0", font=S.font("bold", 30), fill=S.TEXT)
    else:
        if k1 > 0:
            d.text((x0 + 10, y0 + 260), "pause1, pause2: stages 1 and 2 keep their instructions (ld and add wait)",
                   font=S.font("bold", 28), fill=S.TEXT)
            d.text((x0 + 10, y0 + 310), "op3 ← 0: a nop (bubble) goes into stage 3", font=S.font("bold", 28), fill=_AMB)
        if k2 > 0:
            d.text((x0 + 10, y0 + 380), "Now sub is in stage 4 and add still in stage 2 → the stage 2–4 rule fires,",
                   font=S.font("medium", 28), fill=S.TEXT)
            d.text((x0 + 10, y0 + 425), "then the stage 2–5 rule — bubbles until sub has written r2",
                   font=S.font("medium", 28), fill=S.TEXT)
    _cap(d, area, "The hazard detection unit compares ra of a later stage with rb / rc of stage 2"
         if stage == 0 else "A bubble is a nop: the pipeline keeps moving, but the dependent instruction waits")


FUNCS["fwd_paths"] = fwd_paths
FUNCS["hazard_detect"] = hazard_detect


def superscalar(d, area, s, stage, t):
    """Superscalar processor: 0 fetch several instructions → decode class → dispatch to IU / FPU / BPU;
    1 speculation: BPU guesses the branch, results go to the reorder buffer and are committed to the register file only
    when the guess is confirmed (wrong guess → discarded)."""
    x0, y0, x1, y1 = area
    fb = S.font("bold", 26)
    q = (x0 + 10, y0 + 40, x0 + 330, y0 + 420)
    d.rounded_rectangle(q, 14, fill=S.CARD, outline=S.LINE, width=3)
    ctext(d, (q[0] + q[2]) / 2, q[1] + 12, "Fetched queue", fb, S.MUTED)
    ins = [("add r1, r2, r3", "IU", (96, 165, 250)), ("fmul f1, f2, f3", "FPU", (52, 211, 153)),
           ("brzr r4, r5", "BPU", (251, 191, 36)), ("sub r6, r7, r8", "IU", (96, 165, 250))]
    units = {"IU": (x0 + 760, y0 + 30), "FPU": (x0 + 760, y0 + 180), "BPU": (x0 + 760, y0 + 330)}
    uname = {"IU": "Integer unit (IU)", "FPU": "Floating point unit (FPU)", "BPU": "Branch prediction unit (BPU)"}
    for u, (ux, uy) in units.items():
        hot = stage == 0 and seg(t, 0.45, 0.6) > 0
        box(d, (ux, uy, ux + 470, uy + 110), uname[u], fill=S.CARD_2, outline=S.ACCENT if hot else S.LINE, size=28)
    for i, (txt, u, col) in enumerate(ins):
        yy = q[1] + 60 + i * 84
        k = seg(t, 0.05 + i * 0.05, 0.2 + i * 0.05)
        if k <= 0:
            continue
        r = (q[0] + 16, yy, q[2] - 16, yy + 66)
        box(d, r, txt, sub=u if seg(t, 0.25, 0.4) > 0 else None, fill=S.CARD_2, outline=col, size=24)
        if stage == 0 and seg(t, 0.45, 0.6) > 0:
            ux, uy = units[u]
            arrow(d, r[2], yy + 33, ux, uy + 55 + (20 if i == 3 else -10), col, width=4)
    if stage == 0:
        d.text((x0 + 400, y0 + 440), "1 fetch many  →  2 decode the class  →  3 dispatch", font=S.font("bold", 28), fill=_AMB)
    if stage == 1:
        rob = (x0 + 1320, y0 + 60, x1 - 10, y0 + 300)
        rf = (x0 + 1320, y0 + 340, x1 - 10, y0 + 440)
        k1, k2 = seg(t, 0.15, 0.4), seg(t, 0.55, 0.8)
        box(d, rob, "Reorder buffer", sub="results wait here", fill=S.CARD_2, outline=S.ACCENT, size=30)
        box(d, rf, "Register file", fill=mix(S.CARD_2, S.GOOD, 0.3) if k2 > 0 else S.CARD_2, outline=S.GOOD if k2 > 0 else S.LINE, size=30)
        if k1 > 0:
            for u in ("IU", "FPU"):
                ux, uy = units[u]
                arrow(d, ux + 470, uy + 55, rob[0], rob[1] + 80, S.ACCENT_2, width=4)
            ux, uy = units["BPU"]
            d.text((ux + 20, uy + 116), "guess: branch taken → run ahead", font=S.font("bold", 24), fill=_AMB)
        if k2 > 0:
            arrow(d, (rob[0] + rob[2]) / 2, rob[3], (rf[0] + rf[2]) / 2, rf[1], S.GOOD, width=6)
            d.text((rob[0] - 40, rob[3] + 2), "commit ✓", font=S.font("bold", 24), fill=S.GOOD)
        if seg(t, 0.82, 0.95) > 0:
            d.text((x0 + 10, y0 + 500), "Guess right → commit to registers  •  guess wrong → discard the buffer, nothing harmed",
                   font=S.font("bold", 28), fill=S.TEXT)
    _cap(d, area, "Superscalar: one CPU issues several instructions at once to different functional units"
         if stage == 0 else "Speculation: run the guessed path early, write registers only after the branch is confirmed")


def vliw_word(d, area, s, stage, t):
    """VLIW: one very long instruction word (e.g. 128 bits) = several operation slots packed by the compiler,
    each slot routed to its own execution unit; decisions made at compile time."""
    x0, y0, x1, y1 = area
    slots = [("add r1, r2, r3", "Integer unit 1", (96, 165, 250)), ("sub r4, r5, r6", "Integer unit 2", (96, 165, 250)),
             ("fmul f1, f2, f3", "FP unit", (52, 211, 153)), ("ld r7, 8(r8)", "Load/store unit", (244, 114, 182)),
             ("nop", "Branch unit", (251, 191, 36))]
    w = (x1 - x0 - 20) / len(slots)
    wy = y0 + 70
    d.text((x0 + 10, y0 + 10), "One instruction word  (64 or 128 bits, packed by the COMPILER)", font=S.font("bold", 28), fill=_AMB)
    for i, (op, unit, col) in enumerate(slots):
        k = seg(t, 0.05 + i * 0.08, 0.2 + i * 0.08)
        r = (x0 + 10 + i * w, wy, x0 + 10 + (i + 1) * w, wy + 90)
        d.rectangle(r, fill=mix(S.CARD_2, col, 0.35 * k + 0.05), outline=col if k > 0 else S.LINE, width=3)
        if k > 0:
            ctext(d, (r[0] + r[2]) / 2, wy + 28, op, S.font("bold", 26), S.TEXT if op != "nop" else S.DIM)
        k2 = seg(t, 0.5 + i * 0.05, 0.65 + i * 0.05)
        if k2 > 0:
            ux = (r[0] + r[2]) / 2
            arrow(d, ux, wy + 90, ux, wy + 220, col, width=5)
            box(d, (r[0] + 14, wy + 220, r[2] - 14, wy + 320), unit, fill=S.CARD_2, outline=col, size=26)
    if seg(t, 0.85, 0.95) > 0:
        d.text((x0 + 10, wy + 360), "All slots run in the same cycle • no dependencies inside a word • empty slot = nop",
               font=S.font("bold", 28), fill=S.TEXT)
    _cap(d, area, "VLIW: execution order fixed at compile time (loop unrolling, code reordering) • branches are its weak point")


FUNCS["superscalar"] = superscalar
FUNCS["vliw_word"] = vliw_word


def micro_cu(d, area, s, stage, t):
    """General microcoded control unit: 4-to-1 mux (µPC + 1, lookup table from IR op-code, external address, branch
    address = M bits) → µPC → microprogram memory (control store) → µIR = C bits | B bits | M bits; C → control signals,
    B → microprogram controller → mux select, M → mux branch input. Stage 0 builds it up."""
    x0, y0, x1, y1 = area
    ks = [seg(t, a, a + 0.12) for a in (0.0, 0.12, 0.24, 0.36, 0.5, 0.64, 0.78)]
    mux = (x0 + 430, y0 + 60, x0 + 570, y0 + 420)
    ins = [("µPC + 1", "00"), ("Lookup ← op-code", "01"), ("External (reset)", "10"), ("Branch ← M bits", "11")]
    if ks[0] > 0:
        d.polygon([(mux[0], mux[1]), (mux[2], mux[1] + 40), (mux[2], mux[3] - 40), (mux[0], mux[3])],
                  fill=S.CARD_2, outline=S.ACCENT)
        ctext(d, (mux[0] + mux[2]) / 2, (mux[1] + mux[3]) / 2 - 16, "4-to-1", S.font("bold", 26), S.TEXT)
        ctext(d, (mux[0] + mux[2]) / 2, (mux[1] + mux[3]) / 2 + 14, "MUX", S.font("bold", 26), S.TEXT)
        for i, (lab, code) in enumerate(ins):
            yy = mux[1] + 50 + i * 85
            d.line((x0 + (400 if i == 3 else 270), yy, mux[0], yy), fill=S.LINE, width=4)
            d.text((x0 + 10, yy - 16), lab, font=S.font("bold", 24), fill=S.MUTED)
            d.text((mux[0] + 10, yy - 14), code, font=S.font("bold", 20), fill=_AMB)
    upc = (x0 + 640, y0 + 190, x0 + 800, y0 + 290)
    mem = (x0 + 870, y0 + 110, x0 + 1190, y0 + 370)
    uir = (x0 + 1270, y0 + 190, x1 - 10, y0 + 290)
    if ks[1] > 0:
        arrow(d, mux[2], y0 + 240, upc[0], y0 + 240, S.LINE, width=5)
        box(d, upc, "µPC", fill=S.CARD_2, outline=S.GOOD, size=34)
    if ks[2] > 0:
        arrow(d, upc[2], y0 + 240, mem[0], y0 + 240, S.LINE, width=5)
        box(d, mem, "Microprogram memory", sub="control store", fill=S.CARD_2, outline=S.ACCENT, size=28)
    if ks[3] > 0:
        arrow(d, mem[2], y0 + 240, uir[0], y0 + 240, S.LINE, width=5)
        w = (uir[2] - uir[0]) / 4
        d.text((uir[0], uir[1] - 36), "µIR (microinstruction)", font=S.font("bold", 24), fill=S.MUTED)
        for i, (lab, col) in enumerate([("C bits", S.GOOD), ("", S.GOOD), ("B bits", _AMB), ("M bits", S.ACCENT_2)]):
            if i == 1:
                continue
            a = uir[0] + (i if i > 0 else 0) * w
            b = uir[0] + (i + 1) * w if i > 0 else uir[0] + 2 * w
            box(d, (a, uir[1], b, uir[3]), lab, fill=S.CARD_2, outline=col, size=26)
    if ks[4] > 0:
        cx = uir[0] + (uir[2] - uir[0]) / 4
        arrow(d, cx, uir[3], cx, y0 + 420, S.GOOD, width=5)
        d.text((cx - 400, y0 + 380), "control signals: PCout, LMAR …", font=S.font("bold", 24), fill=S.GOOD)
    if ks[5] > 0:
        bx = uir[0] + (uir[2] - uir[0]) * 0.625
        ctl = (x0 + 870, y0 + 440, x0 + 1190, y0 + 530)
        d.line((bx, uir[3], bx, y0 + 485), fill=_AMB, width=4)
        arrow(d, bx, y0 + 485, ctl[2], y0 + 485, _AMB, width=4)
        box(d, ctl, "Microprogram controller", sub="+ flags (Z, N / CON)", fill=S.CARD_2, outline=_AMB, size=24)
        d.line((ctl[0], y0 + 485, (mux[0] + mux[2]) / 2, y0 + 485), fill=_AMB, width=4)
        arrow(d, (mux[0] + mux[2]) / 2, y0 + 485, (mux[0] + mux[2]) / 2, mux[3] - 20, _AMB, width=4)
        d.text(((mux[0] + mux[2]) / 2 + 12, y0 + 440), "select", font=S.font("bold", 22), fill=_AMB)
    if ks[6] > 0:
        mx = uir[0] + (uir[2] - uir[0]) * 0.875
        d.line((mx, uir[1], mx, y0 + 30), fill=S.ACCENT_2, width=4)
        d.line((mx, y0 + 30, x0 + 400, y0 + 30), fill=S.ACCENT_2, width=4)
        d.line((x0 + 400, y0 + 30, x0 + 400, mux[1] + 305), fill=S.ACCENT_2, width=4)
        d.text((x0 + 870, y0 + 36), "branch address", font=S.font("bold", 22), fill=S.ACCENT_2)
    _cap(d, area, "A microcoded control unit is a small stored-program computer: µPC, control store, µIR")


_MICRO_ROWS = [("300", "00", "0", "1 1 1 1 0 …", "xxx", "MAR ← PC: C ← PC + 4"),
               ("301", "00", "0", "0 0 0 0 1 …", "xxx", "MBR ← M[MAR]: PC ← C"),
               ("302", "01", "1", "0 0 0 0 0 …", "xxx", "IR ← MBR; µPC ← op-code routine"),
               ("400", "00", "0", "0 0 0 0 0 …", "xxx", "A ← R[rb]"),
               ("401", "00", "0", "0 0 0 0 0 …", "xxx", "C ← A + R[rc]"),
               ("402", "11", "1", "0 0 0 0 0 …", "300", "R[ra] ← C; µPC ← 300  (End)")]


def micro_run(d, area, s, stage, t):
    """SRC microcode in the control store: fetch at 300-302, add routine at 400-402. µPC walks 300 → 301 → 302 →
    (op-code lookup) 400 → 401 → 402 → (branch) back to 300. Columns: address, mux control, branch, control bits
    (PCout LMAR LC INC4 LMBR …), branch address, RTL."""
    x0, y0, x1, y1 = area
    cols = [("Addr", 10), ("Mux", 130), ("Br", 230), ("PCout LMAR LC INC4 LMBR", 310), ("Br addr", 760), ("RTL", 920)]
    for lab, cx in cols:
        d.text((x0 + cx, y0 + 10), lab, font=S.font("bold", 24), fill=S.MUTED)
    n = len(_MICRO_ROWS)
    cur = min(int(t * n), n - 1)
    for i, row in enumerate(_MICRO_ROWS):
        yy = y0 + 56 + i * 66 + (24 if i >= 3 else 0)
        on = i == cur
        d.rounded_rectangle((x0 + 2, yy, x1 - 10, yy + 56), 10, fill=mix(S.CARD_2, S.GOOD, 0.25) if on else S.CARD_2,
                            outline=S.GOOD if on else S.LINE, width=3 if on else 1)
        for (lab, cx), val in zip(cols, row):
            col = S.TEXT if on else S.MUTED
            if lab == "Mux" and on:
                col = _AMB
            d.text((x0 + cx + 6, yy + 14), val, font=S.font("bold" if on else "medium", 24), fill=col)
    d.text((x1 - 330, y0 + 56 + 3 * 66 - 6), "← add routine", font=S.font("bold", 22), fill=S.ACCENT_2)
    d.text((x1 - 330, y0 + 20), "", font=S.font("bold", 22))
    nxt = {0: "next: µPC + 1 (mux 00)", 1: "next: µPC + 1", 2: "next: op-code lookup (mux 01) → 400",
           3: "next: µPC + 1", 4: "next: µPC + 1", 5: "next: branch (mux 11) → 300, fetch again"}[cur]
    d.text((x0 + 10, y0 + 500), f"µPC = {_MICRO_ROWS[cur][0]}   •   {nxt}", font=S.font("bold", 30), fill=_AMB)
    _cap(d, area, "Each RTL step = one microinstruction • each bit = one control signal (1 = on)")


def horiz_vert(d, area, s, stage, t):
    """Horizontal vs vertical microcode: 0 horizontal — every control-word bit wired straight to one signal (width = number
    of signals); 1 vertical — a 3-bit field goes through a 3-to-8 decoder to 8 signals (narrower word, one signal at a time)."""
    x0, y0, x1, y1 = area
    sigs = ["PCout", "LMAR", "LC", "INC4", "LMBR", "MRead", "Cout", "LPC"]
    bits = [1, 1, 1, 1, 0, 0, 0, 0] if stage == 0 else None
    sx = x0 + 1100
    for i, sg in enumerate(sigs):
        yy = y0 + 30 + i * 58
        on = (stage == 0 and bits[i] == 1 and t > 0.4) or (stage == 1 and i == 6 and t > 0.55)
        box(d, (sx, yy, sx + 260, yy + 48), sg, fill=mix(S.CARD_2, S.GOOD, 0.35) if on else S.CARD_2,
            outline=S.GOOD if on else S.LINE, size=24)
    if stage == 0:
        d.text((x0 + 10, y0 + 10), "control word: 8 bits for 8 signals", font=S.font("bold", 26), fill=_AMB)
        for i in range(8):
            yy = y0 + 30 + i * 58
            k = seg(t, 0.05 + i * 0.03, 0.2 + i * 0.03)
            if k <= 0:
                continue
            b = (x0 + 200, yy + 50 - 48, x0 + 270, yy + 48)
            box(d, (x0 + 200, yy, x0 + 270, yy + 48), str(bits[i]), fill=mix(S.CARD_2, S.GOOD, 0.3) if bits[i] else S.CARD_2,
                outline=S.GOOD if bits[i] else S.LINE, size=26)
            d.line((x0 + 270, yy + 24, sx, yy + 24), fill=S.GOOD if (bits[i] and t > 0.4) else S.LINE, width=3)
        d.text((x0 + 10, y0 + 510), "No decoder • fast • several signals at once • but a WIDE word", font=S.font("bold", 28), fill=S.TEXT)
        _cap(d, area, "Horizontal: control word width = total number of control signals")
    else:
        d.text((x0 + 10, y0 + 10), "control word field: only 3 bits", font=S.font("bold", 26), fill=_AMB)
        k = seg(t, 0.05, 0.25)
        if k > 0:
            for i, b in enumerate("110"):
                box(d, (x0 + 60 + i * 80, y0 + 220, x0 + 130 + i * 80, y0 + 280), b, fill=S.CARD_2, outline=S.ACCENT, size=28)
        dec = (x0 + 470, y0 + 60, x0 + 720, y0 + 470)
        if seg(t, 0.25, 0.4) > 0:
            arrow(d, x0 + 290, y0 + 250, dec[0], y0 + 250, S.ACCENT, width=5)
            box(d, dec, "3-to-8", sub="decoder", fill=S.CARD_2, outline=S.ACCENT, size=32)
            for i in range(8):
                yy = y0 + 30 + i * 58 + 24
                on = i == 6 and t > 0.55
                d.line((dec[2], (dec[1] + dec[3]) / 2, sx, yy), fill=S.GOOD if on else S.LINE, width=4 if on else 2)
        d.text((x0 + 10, y0 + 510), "n bits → 2^n signals • narrow word • but one signal at a time + decoder delay",
               font=S.font("bold", 28), fill=S.TEXT)
        _cap(d, area, "Vertical: an extra level of decoding • fully vertical is not feasible (fan-out too high)")


FUNCS["micro_cu"] = micro_cu
FUNCS["micro_run"] = micro_run
FUNCS["horiz_vert"] = horiz_vert


def pole_sliders(d, area, s, stage, t):
    """Generic two-pole sliders (e.g. Hofstede's culture dimensions): `items: [{title, left, right}]`;
    stage i = slider i appears and its marker swings between the two poles; earlier sliders stay."""
    x0, y0, x1, y1 = area
    items = s.get("items", [])
    n = max(1, len(items))
    gap = min(130, (y1 - y0 - 80) / n)
    for i, it in enumerate(items):
        if i > stage:
            break
        cur = i == stage
        yy = y0 + 20 + i * gap
        ctext(d, (x0 + x1) / 2, yy, it.get("title", ""), S.font("bold", 30), S.TEXT if cur else S.MUTED)
        ly = yy + 64
        lx0, lx1 = x0 + 430, x1 - 430
        d.text((x0 + 10, ly - 18), it.get("left", ""), font=S.font("bold", 26), fill=S.ACCENT if cur else S.DIM)
        rw = d.textlength(it.get("right", ""), font=S.font("bold", 26))
        d.text((x1 - 10 - rw, ly - 18), it.get("right", ""), font=S.font("bold", 26), fill=S.ACCENT_2 if cur else S.DIM)
        d.rounded_rectangle((lx0, ly - 6, lx1, ly + 6), 6, fill=mix(S.ACCENT, S.ACCENT_2, 0.5) if cur else S.LINE)
        import math
        f = 0.5 + 0.42 * math.sin(t * math.pi * 2.2) if cur else 0.5
        mx = lx0 + (lx1 - lx0) * f
        d.ellipse((mx - 18, ly - 18, mx + 18, ly + 18), fill=S.TEXT if cur else S.MUTED, outline=S.BG_BOTTOM, width=3)
    _cap(d, area, s.get("note", "Every culture sits somewhere between the two ends"))


FUNCS["pole_sliders"] = pole_sliders


def evln_matrix(d, area, s, stage, t):
    """MGT502 L07: how employees express dissatisfaction, on two axes (active/passive, constructive/destructive).
    0 Exit, 1 Voice, 2 Loyalty, 3 Neglect, 4 all four: constructive vs destructive side lit."""
    x0, y0, x1, y1 = area
    lw, th = 190, 64
    gx0, gy0, gx1, gy1 = x0 + lw, y0 + th, x1 - 10, y1 - 14
    mx, my = (gx0 + gx1) / 2, (gy0 + gy1) / 2
    f = S.font("bold", 34)
    ctext(d, (gx0 + mx) / 2, y0 + 8, "DESTRUCTIVE", f, S.BAD)
    ctext(d, (mx + gx1) / 2, y0 + 8, "CONSTRUCTIVE", f, S.GOOD)
    d.text((x0 + 10, (gy0 + my) / 2 - 20), "ACTIVE", font=f, fill=S.TEXT)
    d.text((x0 + 10, (my + gy1) / 2 - 20), "PASSIVE", font=f, fill=S.TEXT)
    cells = [("EXIT", ["Leave the organization:", "look for a new job, resign"], 0, 0, S.BAD),
             ("VOICE", ["Try to improve conditions:", "suggest, discuss with the boss"], 1, 0, S.GOOD),
             ("LOYALTY", ["Wait with hope and trust,", "defend it against criticism"], 1, 1, S.GOOD),
             ("NEGLECT", ["Let things get worse:", "late, absent, more errors"], 0, 1, S.BAD)]
    cw, ch = (gx1 - gx0) / 2 - 14, (gy1 - gy0) / 2 - 14
    for i, (name, lines, cx, cy, col) in enumerate(cells):
        xa = gx0 + cx * (cw + 28)
        ya = gy0 + cy * (ch + 28)
        d.rounded_rectangle((xa, ya, xa + cw, ya + ch), 22, outline=S.LINE, width=2)
        if i > stage:
            continue
        cur = i == stage
        k = pop(seg(t, 0.0, 0.35)) if cur else 1.0
        if stage == 4:
            on = seg(t, 0.05, 0.3) if cx == 1 else seg(t, 0.4, 0.65)
            fill, oc, wd = mix(S.CARD, col, 0.10 + 0.25 * on), mix(S.LINE, col, on), 5
        else:
            fill, oc, wd = mix(S.CARD, col, 0.30 if cur else 0.10), col if cur else S.LINE, 5 if cur else 2
        d.rounded_rectangle(scaled(xa + cw / 2, ya + ch / 2, cw, ch, k), 22, fill=fill, outline=oc, width=wd)
        if k < 0.9:
            continue
        ctext(d, xa + cw / 2, ya + 26, name, S.font("bold", 52), col if (cur or stage == 4) else S.TEXT)
        for j, ln in enumerate(lines):
            a = seg(t, 0.35 + 0.2 * j, 0.55 + 0.2 * j) if cur else 1.0
            ctext(d, xa + cw / 2, ya + 112 + j * 48, ln, S.font("medium", 34), mix(fill, S.TEXT, a))


def dissonance(d, area, s, stage, t):
    """MGT502 L07: cognitive dissonance. Attitude and behaviour cards pulled apart + a PRESSURE bar.
    0 they clash, pressure climbs; 1 externally imposed / beyond control -> pressure drops; 2 big reward -> drops."""
    import math
    x0, y0, x1, y1 = area
    cx = (x0 + x1) / 2
    press = [0.15 + 0.75 * seg(t, 0.25, 0.9), 0.9 - 0.52 * seg(t, 0.4, 0.95), 0.9 - 0.6 * seg(t, 0.4, 0.95)][stage]
    shake = (math.sin(t * 60) * 7 * press) if t < 0.97 else 0
    w, h, cy = 560, 190, y0 + 125
    k = pop(seg(t, 0.0, 0.2)) if stage == 0 else 1.0
    lx, rx = x0 + 30 + w / 2 + shake, x1 - 30 - w / 2 - shake
    for px, lab, sub, col in ((lx, "ATTITUDE", s.get("attitude", ""), S.ACCENT), (rx, "BEHAVIOR", s.get("behavior", ""), S.ACCENT_2)):
        bx = scaled(px, cy, w, h, k)
        if k > 0.85:
            box(d, bx, lab, sub=sub, fill=mix(S.CARD, col, 0.25), outline=col, size=48, radius=24, width=4)
        else:
            d.rounded_rectangle(bx, 24, fill=mix(S.CARD, col, 0.25))
    pts = []
    a, b = lx + w / 2 + 14, rx - w / 2 - 14
    n = 14
    for i in range(n + 1):
        pts.append((a + (b - a) * i / n, cy + (0 if i in (0, n) else (1 if i % 2 else -1) * (10 + 34 * press))))
    sc = mix(S.GOOD, S.BAD, press)
    if k > 0.85:
        d.line(pts, fill=sc, width=8, joint="curve")
    # pressure bar
    by = y0 + 330
    bx0, bx1 = x0 + 30, x1 - 30
    d.text((bx0, by - 58), "PRESSURE TO REDUCE THE DISSONANCE", font=S.font("bold", 32), fill=S.MUTED)
    d.rounded_rectangle((bx0, by, bx1, by + 56), 28, fill=S.CARD, outline=S.LINE, width=3)
    d.rounded_rectangle((bx0 + 5, by + 5, bx0 + 5 + (bx1 - bx0 - 10) * press, by + 51), 23, fill=sc)
    # reason card
    kr = seg(t, 0.1, 0.35)
    ttl, sub = [("Something has to change", "the attitude, the behavior, or the reason we give ourselves"),
                ("Externally imposed", "beyond my control: the boss ordered it, I had no choice"),
                ("The reward is big enough", "it offsets the discomfort, so I can live with it")][stage]
    col = [S.BAD, S.GOOD, S.GOOD][stage]
    if kr > 0:
        bb = scaled(cx, by + 185, 1300, 170, pop(kr))
        if kr > 0.8:
            box(d, bb, ttl, sub=sub, fill=mix(S.CARD, col, 0.2), outline=col, size=46, radius=24, width=4)
        else:
            d.rounded_rectangle(bb, 24, fill=mix(S.CARD, col, 0.2))


def satisfaction_links(d, area, s, stage, t):
    """MGT502 L07: satisfaction rises -> 0 absenteeism falls a little (weaker link), 1 turnover falls more (stronger)."""
    x0, y0, x1, y1 = area
    g = seg(t, 0.15, 0.8)
    base, top = y1 - 110, y0 + 70
    hm = base - top
    up = 0.25 + 0.65 * g
    bars = [("JOB SATISFACTION", up, S.GOOD, True, "goes up"),
            ("ABSENTEEISM", 0.85 - 0.25 * g, S.ACCENT, True, "falls (weaker link)"),
            ("TURNOVER", 0.85 - 0.6 * g, S.ACCENT_2, stage >= 1, "falls (stronger link)")]
    cw = (x1 - x0) / 3
    d.line((x0 + 20, base, x1 - 20, base), fill=S.LINE, width=4)
    for i, (lab, v, col, on, cap) in enumerate(bars):
        cx = x0 + cw * (i + 0.5)
        if not on:
            continue
        hot = i == 0 or i == stage + 1
        d.rounded_rectangle((cx - 110, base - hm * v, cx + 110, base), 16, fill=col if hot else mix(S.CARD, col, 0.45))
        ctext(d, cx, base + 14, lab, S.font("bold", 36), S.TEXT if hot else S.MUTED)
        ctext(d, cx, base + 60, cap, S.font("medium", 30), S.MUTED)
        ax = cx + 160
        if g > 0.02:
            if i == 0:
                arrow(d, ax, base - 40, ax, base - 40 - 200 * g, S.GOOD, 10, 28)
            else:
                ln = (90 if i == 1 else 260) * g
                arrow(d, ax, top + 60, ax, top + 60 + max(10, ln), col, 10, 28)


FUNCS["evln_matrix"] = evln_matrix
FUNCS["dissonance"] = dissonance
FUNCS["satisfaction_links"] = satisfaction_links


# ---------- CS501 Lecture 23: I/O subsystems ----------
def io_share(d, area, s, stage, t):
    """CPU time improves 40%/year, I/O time stays 20 s: 0 year 0 only (180 + 20), 1 years 1-7, I/O share 10% -> 54%."""
    x0, y0, x1, y1 = area
    cpu = [180, 129, 92, 66, 47, 34, 24, 17]
    pct = ["10%", "13.4%", "17.9%", "23.3%", "29.9%", "37%", "45.5%", "54%"]
    base, hm = y1 - 95, (y1 - 95) - (y0 + 110)
    cw = (x1 - x0) / 8
    d.rounded_rectangle((x0 + 10, y0 + 6, x0 + 40, y0 + 36), 6, fill=S.ACCENT)
    d.text((x0 + 54, y0), "CPU time (sec)", font=S.font("bold", 32), fill=S.TEXT)
    d.rounded_rectangle((x0 + 350, y0 + 6, x0 + 380, y0 + 36), 6, fill=S.ACCENT_2)
    d.text((x0 + 394, y0), "I/O time = 20 sec, no change", font=S.font("bold", 32), fill=S.TEXT)
    d.line((x0, base, x1, base), fill=S.LINE, width=4)
    for i in range(8):
        if stage == 0 and i > 0:
            break
        k = seg(t, 0.1, 0.6) if stage == 0 else (1.0 if i == 0 else seg(t, 0.05 + (i - 1) * 0.12, 0.17 + (i - 1) * 0.12))
        if k <= 0.02:
            continue
        cx = x0 + cw * (i + 0.5)
        hio, hc = hm * 20 / 200 * k, hm * cpu[i] / 200 * k
        d.rectangle((cx - 62, base - hio, cx + 62, base), fill=S.ACCENT_2)
        d.rectangle((cx - 62, base - hio - hc, cx + 62, base - hio - 3), fill=S.ACCENT)
        ctext(d, cx, base + 8, f"Year {i}", S.font("bold", 30), S.TEXT)
        if k > 0.9:
            ctext(d, cx, base + 46, f"{cpu[i]} + 20 = {cpu[i] + 20}", S.font("medium", 26), S.MUTED)
            ctext(d, cx, base - hio - hc - 46, pct[i], S.font("bold", 34), S.BAD if i == 7 else S.ACCENT_2)
    if stage == 0:
        k = seg(t, 0.55, 0.8)
        if k > 0.7:
            box(d, (x0 + 420, y0 + 230, x1 - 60, y0 + 420), "I/O = 20 of 200 sec = 10%",
                sub="Now the CPU gets 40% faster every year. I/O stays the same.",
                fill=mix(S.CARD, S.ACCENT_2, 0.2), outline=S.ACCENT_2, size=46, radius=24)


def io_modules(d, area, s, stage, t):
    """0 CPU + memory + four I/O modules on the system bus, 1 inside one I/O module: decoder + data/status/control
    registers between the three buses and a printer."""
    x0, y0, x1, y1 = area
    if stage == 0:
        by = y0 + 235
        k = seg(t, 0.0, 0.25)
        d.rounded_rectangle((x0, by, x0 + (x1 - x0) * k, by + 46), 12, fill=S.ACCENT)
        if k > 0.9:
            ctext(d, (x0 + x1) / 2, by + 3, "SYSTEM BUS (address + data + control)", S.font("bold", 32), S.BG_BOTTOM)
        for i, (lab, cx) in enumerate((("CPU", x0 + 480), ("MEMORY", x1 - 480))):
            kk = pop(seg(t, 0.12 + i * 0.08, 0.3 + i * 0.08))
            if kk > 0.85:
                d.line((cx, y0 + 135, cx, by), fill=S.TEXT, width=8)
                box(d, scaled(cx, y0 + 75, 380, 125, kk), lab, outline=S.TEXT, size=46)
        devs = ["Keyboard + mouse", "Monitor", "Hard disk", "Modem"]
        cw = (x1 - x0) / 4
        for i, dv in enumerate(devs):
            cx = x0 + cw * (i + 0.5)
            kk = pop(seg(t, 0.35 + i * 0.1, 0.5 + i * 0.1))
            if kk > 0.85:
                d.line((cx, by + 46, cx, by + 100), fill=S.ACCENT, width=8)
                box(d, scaled(cx, by + 155, cw - 60, 110, kk), "I/O module", fill=mix(S.CARD, S.ACCENT_2, 0.3),
                    outline=S.ACCENT_2, size=38)
                d.line((cx, by + 211, cx, by + 265), fill=S.MUTED, width=5)
                box(d, scaled(cx, by + 315, cw - 90, 95, kk), dv, size=34, outline=S.LINE)
                f = (t * 3 + i * 0.25) % 1
                if t < 0.97:
                    _dot(d, cx, by + 262, cx, by + 48, f, S.GOOD, 11)
        return
    # stage 1
    names = ["Address bus", "Data bus", "Control bus"]
    for i, nm in enumerate(names):
        yy = y0 + 110 + i * 150
        k = seg(t, 0.0 + i * 0.06, 0.15 + i * 0.06)
        if k > 0.05:
            arrow(d, x0 + 10, yy + 48, x0 + 10 + 330 * k, yy + 48, S.ACCENT, 8, 22)
            if i == 1 and k > 0.9:
                arrow(d, x0 + 60, yy + 48, x0 + 10, yy + 48, S.ACCENT, 8, 22)
            d.text((x0 + 10, yy - 6), nm, font=S.font("bold", 34), fill=S.TEXT)
    mx0, mx1 = x0 + 370, x0 + 1210
    d.rounded_rectangle((mx0, y0 + 10, mx1, y1 - 20), 24, outline=S.ACCENT_2, width=4)
    ctext(d, (mx0 + mx1) / 2, y0 + 24, "I/O MODULE (I/O port)", S.font("bold", 36), S.ACCENT_2)
    kd = pop(seg(t, 0.15, 0.3))
    if kd > 0.85:
        box(d, scaled(mx0 + 165, y0 + 320, 270, 210, kd), "I/O address decoder", sub="is it for me?", size=36, outline=S.LINE)
    regs = [("DATA register", "holds the byte (buffer)", "page data", S.GOOD, 1), ("STATUS register", "device to CPU", "\"out of paper\"", S.BAD, 0),
            ("CONTROL register", "CPU to device", "\"new page\"", S.ACCENT, 1)]
    px0 = x1 - 270
    box(d, (px0, y0 + 90, x1 - 5, y1 - 40), "PRINTER", outline=S.TEXT, size=42)
    for i, (nm, sb, msg, col, out) in enumerate(regs):
        cy = y0 + 160 + i * 165
        st = 0.3 + i * 0.2
        k = pop(seg(t, st, st + 0.12))
        if k < 0.85:
            continue
        box(d, scaled(mx1 - 245, cy, 440, 130, k), nm, sub=sb, fill=mix(S.CARD, col, 0.22), outline=col, size=38)
        ka = seg(t, st + 0.08, st + 0.2)
        a, b = mx1 - 20, px0 - 10
        if ka > 0.05:
            if out:
                arrow(d, a, cy + 20, a + (b - a) * ka, cy + 20, col, 7, 20)
            else:
                arrow(d, b, cy + 20, b - (b - a) * ka, cy + 20, col, 7, 20)
            ctext(d, (a + b) / 2, cy - 30, msg, S.font("bold", 28), S.TEXT)


def io_space(d, area, s, stage, t):
    """0 isolated I/O (Pentium: separate 64 KB I/O space; in → IOR#, mov → MEMR#), 1 memory-mapped (SRC: one space)."""
    x0, y0, x1, y1 = area
    top, bot = y0 + 70, y1 - 20
    if stage == 0:
        kb = seg(t, 0.0, 0.2)
        d.rounded_rectangle((x0 + 60, bot - (bot - top) * kb, x0 + 430, bot), 18, fill=mix(S.CARD, S.ACCENT, 0.3), outline=S.ACCENT, width=4)
        ctext(d, x0 + 245, y0 + 14, "MEMORY SPACE", S.font("bold", 36), S.ACCENT)
        d.rounded_rectangle((x0 + 540, bot - 250 * kb, x0 + 910, bot), 18, fill=mix(S.CARD, S.ACCENT_2, 0.3), outline=S.ACCENT_2, width=4)
        ctext(d, x0 + 725, bot - 310, "I/O SPACE", S.font("bold", 36), S.ACCENT_2)
        if kb > 0.95:
            ctext(d, x0 + 725, bot - 170, "64 KB", S.font("bold", 46), S.TEXT)
            ctext(d, x0 + 725, bot - 105, "8 banks x 8 KB", S.font("medium", 32), S.TEXT)
            ctext(d, x0 + 245, (top + bot) / 2 - 30, "RAM, ROM", S.font("bold", 40), S.TEXT)
        rows = [("in", "IOR# active", "goes to the I/O space", S.ACCENT_2, 0.3), ("mov", "MEMR# active", "goes to the memory space", S.ACCENT, 0.6)]
        for i, (ins, sig, w, col, st) in enumerate(rows):
            k = pop(seg(t, st, st + 0.15))
            if k > 0.85:
                cy = y0 + 180 + i * 250
                box(d, scaled(x0 + 1340, cy, 760, 200, k), f"{ins}  →  {sig}", sub=w, fill=mix(S.CARD, col, 0.2), outline=col, size=50, radius=24)
        return
    d.rounded_rectangle((x0 + 60, top, x0 + 520, bot), 18, fill=mix(S.CARD, S.ACCENT, 0.3), outline=S.ACCENT, width=4)
    ctext(d, x0 + 290, y0 + 14, "ONE ADDRESS SPACE", S.font("bold", 36), S.ACCENT)
    ctext(d, x0 + 290, (top + bot) / 2 + 60, "Memory", S.font("bold", 44), S.TEXT)
    k = seg(t, 0.1, 0.35)
    if k > 0.05:
        sx = x0 + 60 + (1 - k) * 500
        d.rounded_rectangle((sx, top + 30, sx + 460, top + 170), 14, fill=mix(S.CARD, S.ACCENT_2, 0.55), outline=S.ACCENT_2, width=4)
        ctext(d, sx + 230, top + 72, "I/O devices", S.font("bold", 42), S.TEXT)
    for i, (h, sb, col) in enumerate((("+ No special I/O instructions", "ld and st work for devices too", S.GOOD),
                                      ("- Complex I/O interface", "more address bits to decode", S.BAD),
                                      ("- Partial decoding wastes addresses", "simpler, but eats up memory space", S.BAD))):
        kk = pop(seg(t, 0.35 + i * 0.2, 0.5 + i * 0.2))
        if kk > 0.85:
            box(d, scaled(x0 + 1170, top + 80 + i * 190, 1050, 160, kk), h, sub=sb, fill=mix(S.CARD, col, 0.18), outline=col, size=44, radius=22)


def bus_timing(d, area, s, stage, t):
    """Read timing, master M and slave S: 0 synchronous (Read, Data, Enable), 1 semi-synchronous (+ Complete, wait
    clocks), 2 asynchronous (Ready, Data, Acknowledge, Enable: handshaking, no clock)."""
    x0, y0, x1, y1 = area
    lx, rx = x0 + 370, x1 - 20
    clk = ("Clock", "", "clk", [], S.MUTED)
    sets = [[clk, ("Read", "M", "sig", [.125, .75], S.ACCENT), ("Data", "S", "bus", [.375, .875], S.GOOD),
             ("Enable", "M", "sig", [.5, .625], S.ACCENT_2)],
            [clk, ("Read", "M", "sig", [.125, .875], S.ACCENT), ("Data", "S", "bus", [.625, .95], S.GOOD),
             ("Complete", "S", "sig", [.66, .9], S.GOOD), ("Enable", "M", "sig", [.75, .85], S.ACCENT_2)],
            [("Ready", "M", "sig", [.10, .68], S.ACCENT), ("Data", "S", "bus", [.27, .84], S.GOOD),
             ("Acknowledge", "S", "sig", [.32, .86], S.GOOD), ("Enable", "M", "sig", [.46, .58], S.ACCENT_2)]][stage]
    f = min(1.0, t / 0.9)
    X = lambda u: lx + (rx - lx) * u
    n = len(sets)
    rh = min(125, (y1 - y0 - 100) / n)
    if stage == 1:
        k = seg(t, 0.3, 0.45)
        if k > 0.05:
            d.rectangle((X(.25), y0 + 4, X(.25) + (X(.625) - X(.25)) * k, y0 + 10 + n * rh), fill=mix(S.CARD, S.BAD, 0.22))
    for i, (nm, who, kind, tr, col) in enumerate(sets):
        yt, yb = y0 + 22 + i * rh, y0 + 22 + i * rh + rh * 0.58
        d.text((x0 + 10, (yt + yb) / 2 - 24), nm, font=S.font("bold", 38), fill=S.TEXT)
        if who:
            d.rounded_rectangle((lx - 72, (yt + yb) / 2 - 24, lx - 22, (yt + yb) / 2 + 24), 10, fill=mix(S.CARD, S.ACCENT if who == "M" else S.GOOD, 0.45))
            ctext(d, lx - 47, (yt + yb) / 2 - 20, who, S.font("bold", 32), S.TEXT)
        if f <= 0.005:
            continue
        if kind == "bus":
            a, b = tr
            d.line((X(0), (yt + yb) / 2, X(min(f, a)), (yt + yb) / 2), fill=S.LINE, width=5)
            if f > a:
                e = min(f, b)
                d.rounded_rectangle((X(a), yt, max(X(e), X(a) + 4), yb), 12, fill=mix(S.CARD, col, 0.4), outline=col, width=4)
                if e - a > 0.15:
                    ctext(d, (X(a) + X(e)) / 2, (yt + yb) / 2 - 20, "valid data", S.font("bold", 32), S.TEXT)
            if f > b:
                d.line((X(b), (yt + yb) / 2, X(f), (yt + yb) / 2), fill=S.LINE, width=5)
            continue
        edges = [j / 16 for j in range(1, 16)] if kind == "clk" else tr
        pts, lev = [(X(0), yb)], 0
        for e in edges:
            if e > f:
                break
            pts.append((X(e), yt if lev else yb))
            lev = 1 - lev
            pts.append((X(e), yt if lev else yb))
        pts.append((X(f), yt if lev else yb))
        d.line(pts, fill=col, width=7 if kind != "clk" else 4)
    if stage == 1 and t > 0.45:
        yy = y0 + 22 + 2 * rh + rh * 0.29
        box(d, (X(.26), yy - 34, X(.615), yy + 34), "extra clocks: slave not ready", fill=S.BG_BOTTOM, outline=S.BAD, text=S.BAD, size=30, radius=12)
    msg = ["Slave is always fast enough: no handshake. Example: register to register inside the CPU",
           "Slave says Complete when it is ready. Example: CPU and main memory",
           "No common clock: Ready and Acknowledge coordinate the transfer"][stage]
    ctext(d, (x0 + x1) / 2, y1 - 62, msg, S.fit_font(msg, "medium", 34, 24, x1 - x0 - 20, 1), S.MUTED)


def serial_parallel(d, area, s, stage, t):
    """One byte (0100 0001) between I/O port and device: 0 serial (one bit at a time on one pair), 1 parallel (8 lines)."""
    x0, y0, x1, y1 = area
    bits = [1, 0, 0, 0, 0, 0, 1, 0]
    ax, bx = x0 + 330, x1 - 330
    box(d, (x0 + 10, y0 + 20, ax, y1 - 80), "I/O PORT", outline=S.ACCENT, size=44)
    box(d, (bx, y0 + 20, x1 - 10, y1 - 80), "DEVICE", outline=S.ACCENT_2, size=44)
    f = S.font("bold", 34)
    def chip(x, y, b):
        col = S.ACCENT if b else S.MUTED
        d.rounded_rectangle((x - 27, y - 27, x + 27, y + 27), 12, fill=mix(S.CARD, col, 0.5), outline=col, width=3)
        ctext(d, x, y - 22, str(b), f, S.TEXT)
    if stage == 0:
        cy = (y0 + y1) / 2 - 50
        d.line((ax, cy - 38, bx, cy - 38), fill=S.TEXT, width=5)
        d.line((ax, cy + 38, bx, cy + 38), fill=S.TEXT, width=5)
        for i, b in enumerate(bits):
            u = (t * 1.0 - i * 0.075) / 0.42
            if 0 < u < 1:
                chip(ax + 32 + (bx - ax - 64) * u, cy, b)
            elif u >= 1:
                chip(bx - 40 - (i % 4) * 66 - 30, cy + 130 + (i // 4) * 66, b)
        ctext(d, (ax + bx) / 2, cy - 110, "one pair of wires, one bit at a time", S.font("bold", 36), S.ACCENT)
    else:
        h = (y1 - 100 - (y0 + 40)) / 8
        for i, b in enumerate(bits):
            yy = y0 + 40 + h * (i + 0.5)
            d.line((ax, yy, bx, yy), fill=S.LINE, width=4)
            u = seg(t, 0.12, 0.7)
            chip(ax + 34 + (bx - ax - 68) * u, yy, b)
    _cap(d, area, ["Serial: cheap, good for long distance, but slow", "Parallel: fast, but more wires, more cost, more noise with distance"][stage])


def serial_frames(d, area, s, stage, t):
    """0 asynchronous characters: start bit 0, data, parity, stop bit 1, dead time between them; 1 synchronous: SYNC,
    characters back to back, IDLE filler, one shared clock."""
    x0, y0, x1, y1 = area
    cy = y0 + 215
    def cells(items, st, dur):
        tot = sum(w for _, w, _ in items)
        x, u = x0 + 10, (x1 - x0 - 20) / tot
        for i, (lab, w, col) in enumerate(items):
            k = seg(t, st + dur * i / len(items), st + dur * (i + 1) / len(items))
            if k > 0.05:
                if lab == "gap":
                    d.line((x, cy - 65, x + w * u * k, cy - 65), fill=S.GOOD, width=5)
                    if k > 0.9:
                        ctext(d, x + w * u / 2, cy - 40, "dead time", S.font("bold", 28), S.MUTED)
                        ctext(d, x + w * u / 2, cy, "any length", S.font("medium", 26), S.MUTED)
                else:
                    box(d, (x + 3, cy - 65, x + max(8, w * u * k) - 3, cy + 65), lab if k > 0.9 else None,
                        fill=mix(S.CARD, col, 0.4), outline=col, size=34, radius=12)
            x += w * u
    if stage == 0:
        ch = [("Start 0", 1.3, S.BAD), ("Data bits", 3.4, S.ACCENT), ("Parity", 1.2, S.ACCENT_2), ("Stop 1", 1.3, S.GOOD)]
        cells(ch + [("gap", 2.2, S.MUTED)] + ch, 0.05, 0.65)
        notes = [("Each character carries its own start and stop bits", S.TEXT), ("Clocks may differ a little at the two ends", S.TEXT)]
    else:
        cells([("SYNC", 1.4, S.BAD), ("SYNC", 1.4, S.BAD), ("Char 1", 2, S.ACCENT), ("Char 2", 2, S.ACCENT), ("Char 3", 2, S.ACCENT),
               ("IDLE", 1.5, S.MUTED), ("Char 4", 2, S.ACCENT)], 0.05, 0.5)
        k = seg(t, 0.4, 0.7)
        n, pts, lev = 40, [(x0 + 10, cy + 150)], 0
        for i in range(1, int(n * k) + 1):
            xx = x0 + 10 + (x1 - x0 - 20) * i / n
            pts += [(xx, cy + 150 - 45 * lev)]
            lev = 1 - lev
            pts += [(xx, cy + 150 - 45 * lev)]
        if len(pts) > 2:
            d.line(pts, fill=S.ACCENT_2, width=4)
        notes = [("One clock for both ends, sent along with the data", S.TEXT), ("Same bit rate, more information: no extra bits per character", S.TEXT)]
    ctext(d, (x0 + x1) / 2, y0 + 50, ["ASYNCHRONOUS SERIAL", "SYNCHRONOUS SERIAL"][stage], S.font("bold", 42), S.ACCENT_2)
    for i, (n_, c) in enumerate(notes):
        k = seg(t, 0.7 + i * 0.12, 0.82 + i * 0.12)
        if k > 0:
            ctext(d, (x0 + x1) / 2, cy + 210 + i * 62, n_, S.font("medium", 38), mix(S.BG_BOTTOM, c, k))


def io_bus(d, area, s, stage, t):
    """0 one shared bus (memory and I/O share the bandwidth), 1 separate memory bus and I/O bus, 2 handout example:
    disk 40 + video 128 = 168 MB/s demand on a 120 MB/s bus."""
    x0, y0, x1, y1 = area
    if stage < 2:
        def bar(xa, xb, y, lab, col):
            d.rounded_rectangle((xa, y, xb, y + 50), 12, fill=col)
            ctext(d, (xa + xb) / 2, y + 5, lab, S.font("bold", 32), S.BG_BOTTOM)
        mid = (x0 + x1) / 2
        by = y0 + 300
        dev = [("Keyboard", .2), ("Disk", .4), ("Video", .6), ("Network", .8)]
        if stage == 0:
            bar(x0 + 40, x1 - 40, by, "ONE SYSTEM BUS", S.ACCENT)
            tops = [("CPU", mid - 330), ("MEMORY", mid + 330)]
            for lab, cx in tops:
                d.line((cx, y0 + 170, cx, by), fill=S.TEXT, width=8)
                box(d, (cx - 190, y0 + 40, cx + 190, y0 + 170), lab, outline=S.TEXT, size=44)
        else:
            k = seg(t, 0.05, 0.35)
            cl, mr = x0 + 330, x1 - 330
            box(d, (cl - 220, y0 + 40, cl + 220, y0 + 170), "CPU", outline=S.TEXT, size=44)
            box(d, (mr - 220, y0 + 40, mr + 220, y0 + 170), "MEMORY", outline=S.TEXT, size=44)
            if k > 0.05:
                d.rounded_rectangle((cl + 222, y0 + 80, cl + 222 + (mr - cl - 444) * k, y0 + 130), 12, fill=S.GOOD)
                if k > 0.95:
                    ctext(d, mid, y0 + 85, "MEMORY BUS", S.font("bold", 32), S.BG_BOTTOM)
            d.line((cl, y0 + 170, cl, by), fill=S.TEXT, width=8)
            bar(x0 + 40, x1 - 40, by, "I/O BUS (PCI, ISA)", S.ACCENT_2)
        for i, (lab, u) in enumerate(dev):
            cx = x0 + (x1 - x0) * u
            d.line((cx, by + 50, cx, by + 130), fill=S.MUTED, width=6)
            box(d, (cx - 150, by + 130, cx + 150, by + 230), lab, size=36, outline=S.LINE)
        if t < 0.97:
            for i in range(8):
                f = (t * 2.2 + i / 8) % 1
                if stage == 0:
                    _dot(d, x0 + 60, by - 14, x1 - 60, by - 14, f, S.ACCENT if i % 2 else S.ACCENT_2, 12)
                elif i % 2:
                    _dot(d, x0 + 560, y0 + 62, x1 - 560, y0 + 62, f, S.GOOD, 12)
                else:
                    _dot(d, x0 + 60, by - 14, x1 - 60, by - 14, f, S.ACCENT_2, 12)
        _cap(d, area, ["Memory and devices share the same bandwidth", "Memory traffic no longer competes with the devices"][stage])
        return
    sc = (x1 - x0 - 40) / 190
    ys = [y0 + 90, y0 + 330]
    d.text((x0 + 10, y0 + 25), "BUS CAN GIVE: 30 MHz x 4 bytes", font=S.font("bold", 38), fill=S.GOOD)
    k = seg(t, 0.05, 0.3)
    box(d, (x0 + 10, ys[0], x0 + 20 + 120 * sc * k, ys[0] + 110), "120 MB/s" if k > 0.9 else None, fill=mix(S.CARD, S.GOOD, 0.45), outline=S.GOOD, size=44)
    d.text((x0 + 10, ys[1] - 65), "DEVICES WANT: 40 + 128 = 168 MB/s", font=S.font("bold", 38), fill=S.BAD)
    k1, k2 = seg(t, 0.3, 0.45), seg(t, 0.45, 0.7)
    if k1 > 0.05:
        box(d, (x0 + 10, ys[1], x0 + 10 + 40 * sc * k1, ys[1] + 110), "Disk 40" if k1 > 0.9 else None, fill=mix(S.CARD, S.ACCENT, 0.45), outline=S.ACCENT, size=40)
    if k2 > 0.03:
        box(d, (x0 + 14 + 40 * sc, ys[1], x0 + 14 + 40 * sc + 128 * sc * k2, ys[1] + 110), "Video card 128" if k2 > 0.9 else None,
            fill=mix(S.CARD, S.ACCENT_2, 0.45), outline=S.ACCENT_2, size=40)
    lx = x0 + 20 + 120 * sc
    for yy in range(int(ys[0]) + 110, int(ys[1]) - 12, 24):
        d.line((lx, yy, lx, yy + 12), fill=S.GOOD, width=5)
    if t > 0.72:
        ctext(d, (x0 + x1) / 2, ys[1] + 175, "48 MB/s too much: one or both devices must run slower", S.font("bold", 42), S.BAD)


for _f in (io_share, io_modules, io_space, bus_timing, serial_parallel, serial_frames, io_bus):
    FUNCS[_f.__name__] = _f


def _safe_draw(d):
    """Pop-in animations shrink boxes to ~0 px; PIL then fails when the corner radius is bigger than the box.
    Clamp the radius and skip boxes smaller than 1 px (CS621 W08 render crashed on this)."""
    orig = d.rounded_rectangle

    def rr(xy, radius=0, *a, **kw):
        x1, y1, x2, y2 = [float(v) for v in xy]
        x1, x2 = min(x1, x2), max(x1, x2)
        y1, y2 = min(y1, y2), max(y1, y2)
        if x2 - x1 < 1 or y2 - y1 < 1:
            return None
        radius = max(0, int(min(radius, (x2 - x1) / 2, (y2 - y1) / 2)))
        return orig((x1, y1, x2, y2), radius, *a, **kw)
    d.rounded_rectangle = rr
    orig_r = d.rectangle

    def rect(xy, *a, **kw):
        x1, y1, x2, y2 = [float(v) for v in xy]
        if x2 < x1 or y2 < y1:      # a growing bar that is still smaller than its gap
            return None
        return orig_r((x1, y1, x2, y2), *a, **kw)
    d.rectangle = rect
    return d


def draw(img, s, stage, t, top):
    d = _safe_draw(ImageDraw.Draw(img))
    area = (90, top, S.W - 90, S.H - 120)
    FUNCS[s["preset"]](d, area, s, stage, t)
    return img
