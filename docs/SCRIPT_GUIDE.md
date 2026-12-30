# Lecture JSON format

File: `subjects/<CODE>/lectures/LNN.json` (e.g. `L05.json`; prep videos `MID.json`, `FINAL.json`).
Full working example: `subjects/CS506/lectures/L00-sample.json`.

```json
{
  "subject": "CS506",
  "lecture": 5,                       // number, or "MID" / "FINAL"
  "title": "JDBC: Connecting Java to a Database",
  "thumb_title": "JDBC Explained Easy",   // short (3-6 words) for the thumbnail
  "slides": [ ... ],
  "youtube": { "titles": [3 strings], "description": "1-2 lines", "tags": [5-10 topic tags], "hashtags": [1-3] }
}
```

Optional per lecture: `"speed": 1.25`, `"voice": "parler"|"asad"`, `"auto_intro": false`, `"theme": "<name>"`.

## subject.json (one per subject)
```json
{
  "code": "CS506",
  "name": "Web Design and Development",
  "spoken_code": "सी एस फ़ाइव ज़ीरो सिक्स",          // how the intro line says the code
  "spoken_name": "वेब डिज़ाइन एंड डेवलपमेंट",        // how the intro line says the name
  "theme": "ocean",                                  // auto-picked if missing (unused theme)
  "lectures": { "L01": "done 2026-12-09", ... },
  "prep": { "MID": "...", "FINAL": "..." }
}
```

`say` = narration for that moment, **Devanagari letters, Urdu/everyday words, English terms in Devanagari**
(see `docs/RULES.md`). Keep each piece 1–4 short sentences; the screen changes with each piece.
Don't write the "Hi students, aaj hum ... lecture number N" line: it is added automatically before the
title slide. Start the title `say` with what we learn today.
`chapter` (optional on any slide) = YouTube chapter name; defaults to the slide heading.

## Slide types

| type | fields | how it plays |
|---|---|---|
| `title` | `heading`, `sub`, `say` | opening, 1 piece |
| `points` | `heading`, `points: [{text, detail?, say}]`, `say_after?` | bullets appear one by one, active one highlighted |
| `flow` | `heading`, `steps: [{label, sub?, say}]`, `caption?`, `say_after?` | boxes with arrows appear one by one (processes, architecture) |
| `definition` | `term`, `meaning`, `example?`, `heading?`, `say` | one key term, big |
| `code` | `heading`, `lang` (java, python, html, sql, js, cpp...), `code`, `steps: [{lines: [3] or [[4,6]], note?, output?, say}]`, `compile?` (false only for intentional fragments) | highlights lines step by step, side note + output box; QA compiles it |
| `compare` | `heading`, `left: {title, items}`, `right: {title, items}`, `say` (string or list) | two cards (X vs Y) |
| `mcq` | `question`, `options` (4), `answer` (0-3), `say`, `reveal_say`, `think?` (sec, default 4) | question → pause → answer turns green |
| `summary` | `heading?`, `points`, `say` (list same length as points = one by one) | quick revision ticks |
| `outro` | `heading?`, `next`, `say` | subscribe screen |
| `anim` | `heading`, `preset`, `steps: [{stage, say}]`, preset options, `caption?` | **moving concept picture**: plays during the first ~9 s of each step's narration, then holds (see `studio/anims.py`) |

### Animated concept slides (`anim`, owner rule: engaging animations when a concept is explained)
| preset | stages / options |
|---|---|
| `serial_vs_parallel` | 0 serial runs, 1 parallel runs, 2 race of both; `tasks` (8), `cores` (4) |
| `split_problem` | big problem → parts → processors work → combined result; `parts` (4), `labels: {problem, result}` |
| `cores` | 0 single core, 1 multiprocessor, 2 multi-core, 3 multi-core + shared cache (how a processor is built) |
| `timeline` | `items: [{label, sub}]`; stage i = item i appears (eras, history, steps) |
| `load_balance` | 0 unequal work (idle CPUs), 1 work moves until equal; `loads` ([9,2,6,3]) |
| `distributed_system` | 0 separate computers (own memory), 1 message passing, 2 "user sees ONE system", 3 one computer fails, rest keep working; `nodes` (names) |
| `wora` | 0 C++ compiled per OS (Linux needs recompile), 1 Java: .java → javac → bytecode → JVM for Windows/Linux/Mac |
| `layers` | stack that builds bottom-up; `items: [{label, sub}]` bottom first; stage i = item i drops in (e.g. Java platform) |
| `pole_sliders` | two-pole sliders (e.g. Hofstede dimensions); `items: [{title, left, right}]`, optional `note` (bottom line — never call it `caption`); stage i = slider i |
| `evln_matrix` | MGT502 responses to dissatisfaction on active/passive × constructive/destructive: 0 Exit, 1 Voice, 2 Loyalty, 3 Neglect, 4 constructive side vs destructive side |
| `dissonance` | MGT502 cognitive dissonance: 0 attitude vs behavior clash, pressure climbs, 1 externally imposed → pressure drops, 2 big reward → pressure drops (opts: `attitude`, `behavior` sub texts) |
| `satisfaction_links` | MGT502: satisfaction up → 0 absenteeism falls a little, 1 turnover falls more |
| `cycle` | items around an oval with a moving dotted arrow; `items: [{label, sub}]`, `center`; stage i = item i (management functions, 4-P cycle, any cycle) |
| `categories` | columns of cards; `groups: [{title, items: [label or {label, sub}]}]`; stage i = column i fills (roles, course parts, types) |
| `commit_2pc` | 0 VOTE_REQUEST to all, 1 VOTE_COMMIT back, 2 GLOBAL_COMMIT → COMMITTED, 3 coordinator crashes → participants BLOCKED |
| `reliable_multicast` | 0 #25 multicast (receiver 3 missed #24), 1 NACK back, 2 #24 retransmitted from the history buffer |
| `recovery` | states S1..ERROR with a checkpoint flag; 0 backward (arc back to checkpoint), 1 forward (new correct state) |
| `class_objects` | 0 class card (fields + methods, "blueprint"), 1 objects pop out of it with own values (opts: cls, fields, methods, objects [{name, values}]) |
| `static_counter` | shared static counter: 0 first object → 1, 1 second → 2, 2 s1 = null + System.gc() → finalize() → 1 (opts: cls, counter) |
| `ability_job_fit` | bars employee ability vs job requirement: 0 high fit, 1 ability too low (likely to fail), 2 ability far above (adequate, inefficiency, lower satisfaction) |
| `array_distribution` | 16 blocks (work grows →) on 4 processes: 0 block (P3 overloaded), 1 block-cyclic round-robin (balanced), 2 randomized (balanced) |
| `master_slave` | 0 idle slave takes a task from the master's pool, 1 chunk scheduling, 2 many slaves → master bottleneck, 3 distributed: processes exchange work |
| `concurrency` | 0 one CPU: A/B interleave (context switching), 1 two CPUs same instant, 2 shared balance, no control → 150 (corruption), 3 with a lock → 200 |
| `memory_pyramid` | 0 registers → cache → main memory → disk → archival, 1 arrows: capacity & access time grow down, cost per bit grows up |
| `fire_hose` | 0 latency (water front takes 2 s), 1 bandwidth (5 gallons/s) |
| `cache_effect` | 0 no cache: 100-cycle wait per word, 1 cache: first DRAM fetch then 1-cycle hits, 2 4-word blocks |
| `topology` | `shape`: star (0 build, 1 centre bottleneck) • mesh (0 linear, 1 ring, 2 2-D mesh, 3 2-D torus) • hypercube (0 1-D, 1 2-D, 2 3-D, 3 distance = differing bits) • tree (0 tree, 1 routing via smallest subtree root, 2 fat tree) |
| `switching` | 0 circuit switching (establish, transfer, disconnect), 1 packet switching (store and forward) |
| `interconnect` | 0 single bus (one processor at a time), 1 crossbar p×m (non-blocking), 2 omega network (3 stages, perfect shuffle, self-routing 010→110) |
| `ops_timeline` | data-driven consistency diagram: `stages: [{rows: [[name, [[pos 0..1, label, "good"/"bad"?]]]], path: [[row, op]...], verdict, good}]` — ops appear in time order (writes amber, reads blue), dashed line = same process, ✓/✗ verdict |
| `replication` | 0 copies sent to replicas, 1 users read the nearest replica, 2 an update must reach all replicas |
| `register_bus` | 0 point-to-point (5 regs → 20 links), 1 shared bus + tri-state (R1out → LR5), 2 R4 ← R3 + R2 in 3 steps (A, adder, C), 3 barrel shifter rotate right 2 in one clock (`rotate`: true/false) |
| `falcon_a` | 0 programmer's view (R0-R7 16-bit, PC, IR, memory 2^16 x 8, I/O 256), 1 instruction bits (5-bit op-code, 3-bit register fields, 16-bit instruction), 2 big-endian (1234h → 12 at 100, 34 at 101) |
| `falcon_formats` | 0-3 Type I/II/III/IV formats (list builds up), 4 encoding of addi r4, r3, 4 → 0C64h, 5 near vs far jump |
| `falcon_e` | 0 programmer's view (R0-R7 32-bit, BP, SP, PC, IR, 2^32 × 8 memory, little-endian), 1-4 Type A/B/C/D 32-bit formats, 5 little-endian word at address 8 |
| `cpu_vs_gpu` | 0 few big CPU cores vs hundreds of small GPU cores (throughput), 1 CPU offloads the kernel to the GPU |
| `gpu_hierarchy` | 0 grid of blocks, 1 threads (registers, local memory), 2 shared / global / constant / texture memory + host |
| `code_migration` | 0 code / resource / execution segments, 1 weak mobility (code only), 2 strong (all segments), 3 dynamically configuring a client |
| `vm_migration` | 0 push pages (+ resend modified), 1 stop-and-copy, 2 pull pages on demand |
| `msg_modes` | 0 message parts + matching receive, 1 synchronous (blocked till ack), 2 standard send, 3 buffered send (MPI buffer), 4 ready send (dropped silently) |
| `thread_models` | user → kernel threads: 0 many-to-one, 1 one-to-one, 2 many-to-many |
| `thread_sync` | 0 best_cost race (100; t1 = 50, t2 = 75 → 75, wrong), 1 with a mutex (→ 50), 2 condition variable: wait / signal (producer-consumer) |
| `task_graph` | handout DB query TDG with the ID#s each task finds: 0 build level by level, 1 critical path lights up edge by edge |
| `granularity` | matrix-vector y = A·b: 0 fine-grained (one task per row), 1 coarse-grained (4 tasks) |
| `recursive_min` | {4,9,1,7,8,11,2,12}: 0 divide down to single elements, 1 combine mins upwards → 1 |
| `io_patterns` | 8 processes writing: 0 serial (all → P0 → one file), 1 file per process, 2 one shared file, 3 aggregators (groups of 4) → shared files |
| `lustre` | Lustre: 0 MDS/MDT, OSS, OSTs + open/create via MDS, 1 writes P → OSS → OST bypassing MDS, 2 striping: file chunks round-robin over 4 OSTs |
| `stripe_layout` | 4 processes, shared file on 4 OSTs: 0 layout #1 + 1 MB stripes (31 MB/s), 1 layout #1 + 32 MB stripes (1789 MB/s), 2 layout #2 strided (443 MB/s) |
| `mpiio_modes` | 0 independent MPI_File_write() by every task, 1 collective MPI_File_write_all(): one aggregator per node, big chunks |
| `buffered_io` | 1 GB case study: 0 many small writes 1080 s, 1 four 64 MB buffers → 4.5 s (99.6% less) |
| `overhead_profile` | 8 PEs execution profile: 0 essential/excess computation, communication, idling bars build, 1 overhead highlighted (To = p·TP − TS) |
| `tree_sum` | adding 16 numbers: 0 on 16 PEs, binary tree in log n = 4 steps, 1 cost-optimal on 4 PEs (local sums + log p steps) |
| `speedup_curve` | TP = n/p + 2 log p: 0 speedup vs p for n = 64…512 (saturates), 1 E vs p (n fixed, drops), 2 E vs W (p fixed, rises) |
| `superlinear_cache` | cache example: 0 one CPU 80% hits → 21.6 ns, 1 two CPUs 90/8/2% → 17.8 ns → speedup 2.43 > 2 |
| `word_count` | handout corpus (Jane/Joe/toast): 0 Map → (word, 1), 1 Sort/group by key, 2 Reduce → counts |
| `hadoop_cluster` | 0 big file → blocks scattered on 4 nodes (HDFS), 1 each node maps its own blocks, output on HDFS, 2 a new node is added |
| `gfs_arch` | GFS: 0 client ↔ master (chunk handle, locations), 1 data directly from a chunkserver, 2 lease: primary orders mutations, secondaries follow |
| `hdfs_nodes` | HDFS: 0 64 MB blocks on datanodes + block reports to the namenode, 1 namenode failure → backup + secondary namenode |
| `rtl_fetch` | CS501 RTL: 0 fetch (Strt → Run, IR ← M[PC], PC ← PC + 2 in one clock, old PC used), 1 ',' same clock vs ';' successive clocks, 2 execute: op picks one disjoint statement, back to iF |
| `eagle_formats` | EAGLE formats: 0 original half-word Z, Y, X, 1 + one-word W, V, 2 modified EAGLE's 4 formats (5-bit op-codes) |
| `unibus_src` | CS501 1-bus SRC data path: 0 parts, 1 fetch T0-T2, 2 sub ra, rb, rc T3-T5, 3 ld ra, c2(rb) T3-T7, 4 fetch + control signals, 5 add + signals, 6 ld + signals, 7 st + signals, 8 brzr (CON box), 9 brlzr (data dots move on the bus, timing step lit) |
| `reg_select` | CS501 SRC register selection: IR ra/rb/rc → RAE/RBE/RCE → 5-to-32 decoder: 0 read (rb=5, R2BUS), 1 write (ra=9, BUS2R) |
| `falcon_unibus` | CS501 FALCON-A 1-bus data path (16-bit, A+AH in, C+CH out): 0 parts, 1 mul ra, rb, rc T3-T6, 2 div ra, rb, rc T3-T7, 3 call ra, rb T3-T6, 4 fetch T0-T2 with control signals |
| `con_logic` | CS501 SRC CON circuit: R[rc] → 32-input NOR / sign bit, IR<2..0> → decoder → AND gates → OR → CON flip-flop (LCON): 0 brzr with R[rc] = 0 → CON = 1, 1 R[rc] = 7 → CON = 0 |
| `cu_blackbox` | CS501 control unit as a black box: 0 four inputs (timing steps, op-code decoder, data path signals, external events) → control signals + complexity line, 1 op-code IR<15..11>/IR<31..27> → 5-to-32 decoder → op0..op31 (op22 lit) |
| `cu_gates` | CS501 hardwired CU gate circuits: 0 PCout = T0 + T3·(op20+op22) + T4·(op16..op19), 1 LPC = T1 + T5·op20 + T6·CON·(op16..op19) |
| `twobus_src` | CS501 2-bus SRC ('out' bus + 'in' bus, no C register): 0 parts, 1 fetch T0-T2 with signals (C=B), 2 sub in T3-T4 |
| `threebus_src` | CS501 3-bus SRC (buses A, B read, C write; 2 read + 1 write port): 0 parts + steps 6/5/3, 1 fetch T0-T1, 2 sub in T2 |
| `reset_sub` | CS501 sub with reset processing (table T0-T5 + Rst/PC/T panel): 0 normal run, 1 Rst in T3 → ClrPC, Goto0 → T0 with PC = 0 |
| `exc_flow` | CS501 exception processing flow: program → exception → priority → identify → save state → disable → handler → return |
| `src_interrupt` | CS501 SRC exception entry at T0: device ireq → test ireq & IE → IPC ← PC, II ← Isrc_info, IE ← 0, PC ← Ivect, iack pulse |
| `pipe_gantt` | CS501 5-stage pipeline chart (IF ID ALU MEM WB): 0 non-pipelined, 1 pipelined, 2 data dependence, 3 three stalls, 4 forwarding, 5 load delay, 6 propagation 200..400 (branch delay slot), 7 RAW wait in ID, 8 distance 4, 9 superscalar 2-wide issue |
| `pipe_src` | CS501 pipelined SRC data path (5 stages + pipeline registers PC2 IR2 / X3 Y3 MD3 IR3 / Z4 MD4 IR4 / Z5 IR5): 0 overview, 1 ALU instr, 2 load/store, 3 branch |
| `fwd_paths` | CS501 SRC data forwarding: 5 stages + Z4/Z5 → X3/Y3 paths: 0 why (needed at 2, ready after 3/4), 1 SRC rules (alu5 & alu3 & ra5 = rb3 …) |
| `hazard_detect` | CS501 SRC stall: pipeline snapshot 200 shl … 216 ld: 0 comparator ra3 = rb2 → pause2, pause1, op3 ← 0, 1 bubble in stage 3 |
| `superscalar` | CS501 superscalar: 0 fetched queue → decode class → dispatch to IU / FPU / BPU, 1 speculation + reorder buffer → commit to register file |
| `vliw_word` | CS501 VLIW: one long word (64/128 bits) of 5 slots packed by the compiler, each routed to its own unit |
| `micro_cu` | CS501 general microcoded control unit: 4-to-1 mux (00 µPC+1, 01 op-code lookup, 10 external, 11 branch) → µPC → control store → µIR (C, B, M bits) → signals / controller / branch address |
| `micro_run` | CS501 SRC microcode table: fetch 300-302 + add 400-402, µPC walks through with the next-address source |
| `horiz_vert` | CS501 microcode schemes: 0 horizontal (1 bit per signal), 1 vertical (3 bits → 3-to-8 decoder → 8 signals) |
| `io_share` | CS501 L23: CPU 40% faster every year, I/O fixed at 20 s: 0 year 0, 1 years 1-7 (I/O share 10% → 54%) |
| `io_modules` | CS501: 0 CPU, memory, four I/O modules on the system bus, 1 inside a module: decoder + data/status/control registers ↔ printer |
| `io_space` | CS501: 0 isolated I/O (Pentium, 64 KB I/O space, IOR#/MEMR#), 1 memory-mapped I/O (one space, pros and cons) |
| `bus_timing` | CS501 read waveforms: 0 synchronous, 1 semi-synchronous (Complete + extra clocks), 2 asynchronous (Ready / Acknowledge) |
| `serial_parallel` | CS501: one byte 0 bit by bit on one pair, 1 on 8 lines together |
| `serial_frames` | CS501: 0 asynchronous characters (start, data, parity, stop, dead time), 1 synchronous (SYNC, back to back, IDLE, shared clock) |
| `io_bus` | CS501: 0 one shared bus, 1 separate memory and I/O buses, 2 example: 168 MB/s demand on a 120 MB/s bus |
| `parallel_vs_distributed` | 0 one computer: processors + bus + shared memory, 1 many computers + network messages, 2 both |
Add new presets in `studio/anims.py` (function + `PRESETS` + `FUNCS`) when a subject needs another picture.
`--frames-only` also saves `NNNN-anim15/40/70.png` in-between frames: check them.

### Handout tag (`handout`, any slide)
`"handout": "Week 1 › Serial Vs. Parallel Computing"` → a HANDOUT chip at the top of the slide, so students
always know which handout topic is on screen. Use it on every topic slide. The 2nd slide of every video is a
`points` slide "Your Handout: Week N / Lecture N Topics" listing the handout's topics for today.

### Week-wise subjects
`subject.json` `"unit": "week"` (e.g. CS621): JSON files `lectures/W01.json` with `"lecture": 1, "unit": "week"`,
video name `CS621-W01`, labels/thumbnail "WEEK 1", intro line "... का वीक नंबर एक पढ़ेंगे", handout text
`text/W01.txt` (split with `tools/split_handout_weeks.py`).

`say` can be a list on `title`, `definition`, `compare`, `outro` → same slide stays while each piece plays.

## Good script shape (10–20 min)
1. `title` — what we'll learn today + "quiz at the end, watch till the end"
2. per topic: `points` / `definition` / `flow` / `compare` (+ real-life example in the narration)
3. coding: `code` with 3–6 steps, last step shows `output`
4. exam tips inside narration ("یہ exam میں اکثر آتا ہے")
5. 3–5 `mcq`, then `summary`, then `outro`

## On-screen text sizes
- heading ≤ ~45 chars, point text ≤ ~60 chars, detail ≤ ~70 chars, code ≤ 22 lines and ≤ ~70 chars wide.


## Exam-prep MCQ videos (`"lecture": "MID"` / `"FINAL"`)
Extra top-level keys: `"prep_range": "WEEKS 1-6"` or `"LECTURES 1-18"` (thumbnail), `"mcq_count": 50`.
- `section`: `{label: "WEEK 3", heading, sub, chapter, say}` divider slide.
- prep `mcq`: `{n, total, handout, question, options[4], answer, why, twist?, say, reveal_say}`.
  `n` switches on the prep design: "MCQ n/total" + progress bar, options slide in during `say`, answer beat shows
  green option + WHY box (+ EXAM TWIST box). `say` = only the question (Urdu); `reveal_say` = answer + concept
  (+ why others are wrong) (+ twist). Optional `think` seconds adds a countdown beat (owner: OFF by default).
- Write prep JSONs with a small generator (e.g. `subjects/CS621/prep/MID_generator.py`) so answers can be
  rebalanced and text kept consistent.
