"""CS501 FINAL TERM preparation: 100 most important MCQs from Lectures 19-44 (no midterm syllabus).
Run from the repo root:  python subjects/CS501/prep/FINAL_generator.py  -> subjects/CS501/lectures/FINAL.json
Owner rules 2026-12-22 (PERMANENT for every FINAL): 100 MCQs that also prepare the subjective part, no lectures 1-18,
Aman voice, own new theme (f_cs501) + own thumbnail, subscribe at ~25% and ~50%, like at ~75%, subscribe + like at
the end, fresh human talk with everyday local examples, never called a 'topic', solid QA before and after render."""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from final_q1 import Q1  # noqa: E402
from final_q2 import Q2  # noqa: E402
from final_q3 import Q3  # noqa: E402
from final_q4 import Q4  # noqa: E402

NUM = ("एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस "
       "इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकत्तीस बत्तीस तैंतीस चौंतीस पैंतीस "
       "छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस "
       "उनचास पचास इक्यावन बावन तिरेपन चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरेसठ चौंसठ "
       "पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर "
       "उन्यासी अस्सी इक्यासी बयासी तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे "
       "तिरानवे चौरानवे पचानवे छियानवे सत्तानवे अट्ठानवे निन्यानवे सौ").split()
assert len(NUM) == 100, len(NUM)
LET = ["ए", "बी", "सी", "डी"]
AMAN = ("Aman speaks with a warm, confident and friendly voice, at a moderately fast pace, with a clear, engaging and "
        "expressive tone. The recording is very high quality, with the speaker's voice sounding clear and very close "
        "up, and no background noise.")

Q = Q1 + Q2 + Q3 + Q4
assert len(Q) == 100, len(Q)
assert all(q[0] >= 19 for q in Q), "no midterm syllabus in FINAL"


def _swap(i, x, y):
    q = list(Q[i])
    o, so = list(q[3]), list(q[7])
    o[x], o[y] = o[y], o[x]
    so[x], so[y] = so[y], so[x]
    q[3], q[7] = o, so
    q[4] = y if q[4] == x else x if q[4] == y else q[4]
    Q[i] = tuple(q)


for _ in range(200):
    c = Counter(q[4] for q in Q)
    hi, lo = max(range(4), key=lambda k: c[k]), min(range(4), key=lambda k: c[k])
    if c[hi] - c[lo] <= 1:
        break
    cand = [i for i, q in enumerate(Q) if q[4] == hi and not q[11]]
    if not cand:
        break
    _swap(cand[(len(cand) * 2) // 3], hi, lo)
print("answers:", dict(sorted(Counter(q[4] for q in Q).items())))

# Fresh wording for THIS video (not copied from any MID or lecture).
SECTIONS = [
    (19, 23, "LECTURES 19-23", "Part 1: Pipelining, Hazards, ILP & Microprogramming",
     "pipelined SRC, hazards, VLIW, microcode, I/O",
     "पहला हिस्सा, लेक्चर उन्नीस से तेईस। पाइपलाइन, हैज़र्ड्स, माइक्रोकोड, और आई ओ की बुनियाद। एक काग़ज़ साथ रख लीजिए, जो सवाल ग़लत हो उसका नंबर लिखते जाइए, आख़िर में वही दोहराने हैं।"),
    (24, 30, "LECTURES 24-30", "Part 2: I/O Ports, Programmed I/O & Interrupts",
     "address decoder, partial decoding, interrupts, daisy chain",
     "पच्चीस सवाल हो गए, यानी एक चौथाई सफ़र। अगर अब तक की तैयारी फ़ायदेमंद लग रही है तो चैनल को सब्सक्राइब कर लीजिए, ताकि बाक़ी सब्जेक्ट्स की फ़ाइनल वीडियोज़ भी आप तक पहुँचें। अब दूसरा हिस्सा, लेक्चर चौबीस से तीस, पोर्ट्स और इंटरप्ट्स।"),
    (31, 36, "LECTURES 31-36", "Part 3: DMA, Disks, Error Control & Arithmetic",
     "DMA, disk timing, CRC, RAID, arithmetic",
     "आधी वीडियो मुकम्मल, शाबाश, यहाँ तक आना ही बड़ी बात है। जिसने अभी तक सब्सक्राइब नहीं किया, अभी कर लीजिए, और अपने क्लास फ़ेलो को भी बताइए। अब तीसरा हिस्सा, लेक्चर इकत्तीस से छत्तीस, यहाँ हिसाब वाले सवाल भी आएँगे, कैलकुलेटर पास रख लीजिए।"),
    (37, 44, "LECTURES 37-44", "Part 4: Memory, Cache, Virtual Memory & Networks",
     "SRAM, DRAM, ROM, cache, MMU, Little's law",
     "तीन हिस्से ख़त्म, बस आख़िरी पच्चीस बचे। अगर ये वीडियो आपके काम आ रही है तो एक लाइक ज़रूर कर दीजिए, इससे ये दूसरे स्टूडेंट्स तक भी पहुँचती है। अब आख़िरी हिस्सा, लेक्चर सैंतीस से चवालीस, मेमोरी, कैश और नेटवर्क्स।"),
]
INTRO = ["अब सवाल नंबर {n}।", "चलिए, {n} नंबर देखते हैं।", "सवाल {n}, पहले अपना जवाब सोच लीजिए।",
         "ये रहा सवाल {n}।", "अगला, नंबर {n}।", "अब {n}, ये वाला पेपर में अक्सर दिखता है।",
         "नंबर {n} पर चलते हैं।", "सवाल {n}, ज़रा ध्यान से।", "अब बारी है सवाल {n} की।",
         "तो सवाल {n} सुनिए।", "ये है नंबर {n}।", "अब {n}, देखते हैं आपका जवाब क्या है।",
         "आगे बढ़ते हैं, सवाल {n}।", "नंबर {n}, ये आसान लगेगा, लेकिन धोखा मत खाइए।"]
REVEAL = ["तो सही जवाब {l}, {o}।", "जवाब है {l}, यानी {o}।", "देखिए, {l}, {o}, यही सही है।",
          "अगर आपका जवाब {l} था तो बहुत ख़ूब, {o}।", "सही ऑप्शन {l} है, {o}।", "बिल्कुल ठीक, {l}, {o}।",
          "यहाँ जवाब बनता है {l}, {o}।", "अच्छा, तो {l}, यानी {o}।"]
# small check-ins between questions (every 7th MCQ) — human talk, never the same line twice
CHECKIN = {7: "चलिए एक मिनट, कितने सही हुए अब तक? सात में से पाँच भी हैं तो आप सही रास्ते पर हैं।",
           14: "थोड़ा पानी पी लीजिए, फिर आगे चलते हैं।",
           21: "ये जो डेफ़िनिशन्स अभी गुज़रीं, यही सबजेक्टिव में भी दो दो नंबर के सवाल बन कर आती हैं।",
           35: "अगर कोई सवाल समझ नहीं आया तो वीडियो थोड़ा पीछे कर के दोबारा सुन लीजिए, कोई जल्दी नहीं।",
           42: "बहुत अच्छे जा रहे हैं, इसी रफ़्तार से चलते रहिए।",
           56: "ये हिसाब वाले सवाल घर पर एक बार ख़ुद हल कीजिए, पेपर में यही नंबर बदल कर आते हैं।",
           63: "एक बात, पेपर में पहले आसान सवाल कीजिए, मुश्किल वाले आख़िर में, वक़्त बचता है।",
           70: "सत्तर हो गए, कमाल की हिम्मत है आपकी।",
           84: "कैश वाला हिस्सा पेपर का पसंदीदा है, इसे हल्का मत लीजिए।",
           91: "बस नौ और, फिर आप पूरी तरह तैयार हैं।"}

slides = [
 {"type": "title", "heading": "CS501 Final Term Preparation", "sub": "100 Most Important MCQs • Lectures 19 to 44 • Explained in Urdu",
  "say": "फ़ाइनल का पेपर क़रीब है, और सी एस फ़ाइव ज़ीरो वन का आधा सिलेबस अभी भी बहुत से स्टूडेंट्स को भारी लगता है। आज लेक्चर उन्नीस से चवालीस के सौ सबसे अहम सवाल हल करेंगे, पाइपलाइन से ले कर नेटवर्क्स तक। हर जवाब के साथ वजह भी बताऊँगा, ताकि यही बातें सबजेक्टिव में भी काम आएँ। तो चाय बनाइए, और शुरू करते हैं।"},
]
SEC_OF = {}
for _i, _q in enumerate(Q):
    _k = next(k for k, s in enumerate(SECTIONS) if _q[0] <= s[1])
    SEC_OF[_i] = SECTIONS[_k][:2]
for a, b, label, head, sub, spoken in SECTIONS:
    qs = [(i, q) for i, q in enumerate(Q) if SEC_OF[i] == (a, b)]
    n1, n2 = qs[0][0] + 1, qs[-1][0] + 1
    slides.append({"type": "section", "label": label, "heading": head, "sub": f"MCQs {n1} to {n2} • {sub}",
                   "chapter": f"Lectures {a}-{b} MCQs ({n1}-{n2})", "say": spoken})
    for i, q in qs:
        (lec, tag, question, opts, ans, en, sq, sopts, expl, why, twist, _keep) = q
        n = i + 1
        intro = "तो पहला सवाल।" if n == 1 else INTRO[(n * 5) % len(INTRO)].format(n=NUM[n - 1])
        say = f"{intro} {en} {sq}"
        reveal = REVEAL[(n * 3) % len(REVEAL)].format(l=LET[ans], o=sopts[ans])
        rs = f"{reveal} {expl}"
        if n in CHECKIN:
            rs += " " + CHECKIN[n]
        item = {"type": "mcq", "n": n, "total": 100, "handout": f"Lecture {lec} › {tag}", "question": question,
                "options": opts, "answer": ans, "why": why, "say": say, "reveal_say": rs}
        if twist:
            item["twist"] = twist[0]
            item["reveal_say"] += " " + twist[1]
        slides.append(item)
slides += [
 {"type": "summary", "heading": "Last-Night Revision", "chapter": "Last-Night Revision", "points": [
   "Pipeline: IR2 • X3, Y3 operands • Z4 ALU result • hazards: branch, structural, data (RAW)",
   "Forwarding from stage 3/4 to 2 • VLIW = compiler, superscalar = hardware + reorder buffer",
   "Microinstruction → microprogram → control store • horizontal vs vertical microcode",
   "Input: tri-state • output: latch • programmed I/O < interrupts < DMA • NMI • daisy chain",
   "T_rot = half a turn • CRC detects • RAID 5 • cache bits, write back, dirty bit, MMU"],
  "say": ["आख़िरी रात के लिए ये स्लाइड। पाइपलाइन में रजिस्टर का नंबर स्टेज बताता है, और हैज़र्ड्स तीन, ब्रांच, स्ट्रक्चरल और डेटा।",
          "फ़ॉरवर्डिंग स्टेज तीन या चार से, वी एल आई डब्ल्यू का फ़ैसला कम्पाइलर करता है, सुपरस्केलर का हार्डवेयर।",
          "माइक्रोइंस्ट्रक्शन, माइक्रोप्रोग्राम, कंट्रोल स्टोर, और हॉरिज़ॉन्टल चौड़ा, वर्टिकल पतला।",
          "इनपुट पोर्ट में ट्राई स्टेट बफ़र, आउटपुट में लैच। प्रोग्राम्ड आई ओ सबसे सुस्त, फिर इंटरप्ट, फिर डी एम ए। एन एम आई रुकता नहीं, और डेज़ी चेन में क़रीब वाला जीतता है।",
          "और आख़िर में, रोटेशनल लेटेंसी आधा चक्कर, सी आर सी सिर्फ़ पकड़ता है, और रेड फ़ाइव पैरिटी बाँटता है। फिर कैश के बिट्स का हिसाब, राइट बैक के साथ डर्टी बिट, और एम एम यू जो ऐड्रेस बदलता है।"]},
 {"type": "outro", "heading": "Best of luck for your CS501 Final Term!", "next": "Comment your score out of 100 • Share with your class group",
  "say": "तो सौ के सौ सवाल मुकम्मल, और आप पूरी वीडियो के साथ रहे, ये ख़ुद बताता है कि आप पेपर को सीरियस ले रहे हैं। जो नंबर आपने काग़ज़ पर लिखे थे, आज रात सिर्फ़ वही दोबारा देख लीजिए। कमेंट में बताइए सौ में से कितने सही हुए। वीडियो पसंद आई हो तो लाइक कीजिए, चैनल को सब्सक्राइब कीजिए, और अपने वी यू ग्रुप में शेयर कर दीजिए। अल्लाह आपको कामयाब करे।"},
]
out = {"subject": "CS501", "lecture": "FINAL", "title": "Final Term Preparation: 100 Most Important MCQs",
       "prep_range": "LECTURES 19-44", "mcq_count": 100, "theme": "f_cs501", "caption": AMAN, "speed": 1.25,
       "slides": slides,
       "youtube": {"titles": ["CS501 Final Term Preparation 2026 | 100 Most Important MCQs (Lectures 19-44) Solved in Urdu | VU",
                              "CS501 Final Term MCQs with Answers | Advanced Computer Architecture | Virtual University",
                              "CS501 Final Term Preparation: Top 100 MCQs from Handouts Explained in Urdu | VU"],
                   "description": "CS501 Advanced Computer Architecture final term preparation: 100 most important MCQs from the official handout (Lectures 19 to 44, no midterm syllabus), each explained in easy Urdu with the correct answer, the reason and an everyday example, so it also helps for the subjective part. Covers the pipelined SRC, pipeline hazards and data forwarding, instruction-level parallelism (superscalar, VLIW, reorder buffer), microprogramming (micro-PC, horizontal and vertical microcode), I/O subsystems, I/O port design and address decoders, partial decoding and wrap-around, the Centronics printer interface, programmed I/O, interrupt-driven I/O (ISR, traps, NMI, software interrupts, daisy chain), FALSIM, polling calculations, DMA and cycle stealing, magnetic disk timing, error control (parity, CRC, RAID), number systems, adders, Booth recoding, floating point and IEEE format, SRAM, DRAM and ROM types, cache organization and write policies, virtual memory and the MMU, DRAM and cache numericals, I/O performance and Little's law, and computer networks.",
                   "tags": ["cs501 final term preparation", "cs501 final term mcqs", "cs501 solved mcqs", "cs501 important mcqs",
                            "advanced computer architecture mcqs", "cs501 handouts", "cache memory mcqs", "pipelining hazards",
                            "dma interrupts", "vu final term preparation 2026"],
                   "hashtags": ["#CS501Final", "#ComputerArchitecture"]}}
json.dump(out, open("subjects/CS501/lectures/FINAL.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
