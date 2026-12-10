"""CS302 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/CS302/prep/MID_generator.py  -> subjects/CS302/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/CS302/prep")
from MID_questions import Q

NUM = ("एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस "
       "तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकत्तीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस "
       "उनतालीस चालीस इकतालीस बयालीस तैंतालीस चवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास").split()
LET = ["ए", "बी", "सी", "डी"]
assert len(Q) == 50, len(Q)


def _swap(i, x, y):
    q = list(Q[i])
    o, so = list(q[3]), list(q[7])
    o[x], o[y] = o[y], o[x]
    so[x], so[y] = so[y], so[x]
    q[3], q[7] = o, so
    q[4] = y if q[4] == x else x if q[4] == y else q[4]
    Q[i] = tuple(q)


# balance answer letters, never touching ordered option lists
for _ in range(40):
    c = Counter(q[4] for q in Q)
    hi, lo = max(range(4), key=lambda k: c[k]), min(range(4), key=lambda k: c[k])
    if c[hi] - c[lo] <= 1:
        break
    cand = [i for i, q in enumerate(Q) if q[4] == hi and not q[11]]
    if not cand:
        break
    _swap(cand[len(cand) // 2], hi, lo)
print("answers:", dict(sorted(Counter(q[4] for q in Q).items())))

SECTIONS = [
    (1, 4, "LECTURES 1-4", "Number Systems & Codes", "digital basics, binary, 2's complement, floating point, hex, octal, BCD, Gray",
     "शुरुआत लेक्चर एक से चार से, डिजिटल सिस्टम की बुनियाद, नंबर सिस्टम्स और कोड्स। यहाँ हिसाब वाले सवाल भी आते हैं, तो काग़ज़ पेंसिल साथ रख लीजिए।"),
    (5, 7, "LECTURES 5-7", "Logic Gates & Characteristics", "gates, universal gates, IC codes, TTL vs CMOS, noise margin, delay, fan-out",
     "अब लेक्चर पाँच से सात, लॉजिक गेट्स और उनकी ऑपरेशनल कैरेक्टरिस्टिक्स। आई सी नंबर्स और फ़ॉर्मूले यहीं से आते हैं।"),
    (8, 12, "LECTURES 8-12", "Boolean Algebra & K-Maps", "rules, DeMorgan, SOP/POS, minterms, Karnaugh map, Quine-McCluskey",
     "लेक्चर आठ से बारह, बूलियन अलजेब्रा और कार्नो मैप। ये हिस्सा फ़ाइनल में भी बहुत काम आएगा।"),
    (13, 18, "LECTURES 13-18", "Combinational Circuits & MSI Devices", "parity, adders, BCD adder, ALU, decoders, encoders, multiplexers",
     "और आख़िरी हिस्सा, लेक्चर तेरह से अठारह, ऐडर्स, डिकोडर्स, एनकोडर्स और मल्टीप्लेक्सर्स।"),
]
INTRO = ["सवाल नंबर {n}।", "अगला सवाल।", "नंबर {n}।", "ये वाला ध्यान से सुनिए।", "सवाल नंबर {n}, और ये काफ़ी आता है।",
         "चलिए अगला।", "नंबर {n} देखिए।", "अब ये सवाल।", "सवाल {n}।", "ये बहुत लोग ग़लत करते हैं, सवाल नंबर {n}।"]
REVEAL = ["सही जवाब है {l}, {o}।", "जवाब {l}, यानी {o}।", "यहाँ {o} सही है, ऑप्शन {l}।", "{o}, ऑप्शन {l}।",
          "इसका जवाब है {o}।", "ऑप्शन {l}, {o}।"]

slides = [
 {"type": "title", "heading": "CS302 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "पेपर क़रीब है, तो सीधे काम की बात। डिजिटल लॉजिक डिज़ाइन के लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे अहम एम सी क्यूज़। नंबर सिस्टम्स से शुरू करके गेट्स, के मैप और मल्टीप्लेक्सर तक, और हर जवाब के साथ उसकी वजह भी।"},
]
for a, b, label, head, sub, spoken in SECTIONS:
    qs = [(i, q) for i, q in enumerate(Q) if a <= q[0] <= b]
    n1, n2 = qs[0][0] + 1, qs[-1][0] + 1
    slides.append({"type": "section", "label": label, "heading": head, "sub": f"MCQs {n1} to {n2} • {sub}",
                   "chapter": f"Lectures {a}-{b} MCQs ({n1}-{n2})", "say": spoken})
    for i, q in qs:
        (lec, tag, question, opts, ans, en, sq, sopts, expl, why, twist, _keep) = q
        n = i + 1
        intro = "पहला सवाल।" if n == 1 else INTRO[(n * 7) % len(INTRO)].format(n=NUM[n - 1])
        say = f"{intro} {en} {sq}"            # English question, then the Urdu question directly
        reveal = REVEAL[(n * 3) % len(REVEAL)].format(l=LET[ans], o=sopts[ans])
        item = {"type": "mcq", "n": n, "total": 50, "handout": f"Lecture {lec} › {tag}", "question": question,
                "options": opts, "answer": ans, "why": why, "say": say, "reveal_say": f"{reveal} {expl}"}
        if twist:
            item["twist"] = twist[0]
            item["reveal_say"] += " " + twist[1]
        slides.append(item)
slides += [
 {"type": "summary", "heading": "Last-Minute Revision", "chapter": "Last-Minute Revision", "points": [
   "Binary→decimal: sum-of-weights • fraction→binary: ×2 • hex 4 bits, octal 3",
   "n-bit 2's comp: -2^(n-1) to +2^(n-1)-1 • FP: 1 + 8 + 23, bias 127",
   "BCD > 9 → add 0110 • Gray: one bit changes • NAND/NOR universal",
   "VNH = VOH(min) - VIH(min) • lower SPP = better • TTL fan-out 10",
   "K-map groups 2,4,8,16 • order 00 01 11 10 • QM for > 4 variables",
   "HA: A⊕B, AB • FA: 3 in, 2 out • 138 decoder, 148 encoder, 157 MUX"],
  "say": ["पेपर से पहले बस ये एक बार दोहरा लीजिए। बाइनरी से डेसिमल सम ऑफ़ वेट्स, फ़्रैक्शन के लिए गुणा दो, हेक्स के चार बिट और ऑक्टल के तीन।",
          "टू'ज़ कॉम्प्लिमेंट की रेंज में नेगेटिव साइड एक ज़्यादा, और फ़्लोटिंग पॉइंट में एक, आठ, तेईस, बायस एक सौ सत्ताईस।",
          "बी सी डी नौ से ऊपर जाए तो छह जोड़ो, ग्रे कोड में एक बिट बदलता है, और नैंड और नॉर यूनिवर्सल।",
          "नॉइज़ मार्जिन का फ़ॉर्मूला, एस पी पी जितना कम उतना अच्छा, और टी टी एल का फ़ैन आउट दस।",
          "के मैप के ग्रुप्स टू की पावर में, कॉलम्स की ग्रे तरतीब, और चार से ज़्यादा वेरिएबल्स पर क्वाइन मैक्लस्की।",
          "हाफ़ ऐडर एक्स ओ आर और ऐंड, फ़ुल ऐडर तीन इनपुट दो आउटपुट, और चिप नंबर्स, वन थ्री एट डिकोडर, वन फ़ोर एट एनकोडर, वन फ़ाइव सेवन मल्टीप्लेक्सर।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Share with your CS302 class group",
  "say": "बस, यही थे पचास सवाल। जिन सवालों पर अटके, उनका लेक्चर हैंडआउट से एक बार ज़रूर पढ़ लीजिए, ख़ास तौर पर कन्वर्ज़न्स और चिप नंबर्स। कमेंट में अपना स्कोर लिखिए, और क्लास ग्रुप में शेयर कर दीजिए। पेपर के लिए ढेरों दुआएँ।"},
]
out = {"subject": "CS302", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["CS302 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "CS302 Mid Term MCQs Solved | Digital Logic Design | Virtual University",
                              "CS302 Midterm Preparation: Top 50 MCQs from Handouts Explained in Urdu | VU"],
                   "description": "CS302 Digital Logic Design midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer and the concept behind it. Covers digital systems, number conversions, 2's complement and overflow, floating point, hexadecimal, octal, BCD and Gray code, logic gates and universal gates, IC codes, TTL vs CMOS, noise margin, propagation delay, fan-out, Boolean algebra, DeMorgan, SOP/POS, Karnaugh maps, Quine-McCluskey, comparators, parity, adders, BCD adder, ALU, decoders, encoders and multiplexers.",
                   "tags": ["cs302 midterm preparation", "cs302 mid term mcqs", "cs302 midterm solved mcqs", "cs302 important mcqs", "digital logic design mcqs", "cs302 handouts", "vu midterm preparation 2026", "karnaugh map mcqs"],
                   "hashtags": ["#CS302Midterm", "#DigitalLogicDesign"]}}
json.dump(out, open("subjects/CS302/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
