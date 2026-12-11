"""CS504 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/CS504/prep/MID_generator.py  -> subjects/CS504/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/CS504/prep")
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
    (1, 4, "LECTURES 1-4", "Software Engineering & Requirements", "IEEE definition, software crisis, framework, requirement levels & characteristics",
     "शुरुआत लेक्चर एक से चार से, सॉफ़्टवेयर इंजीनियरिंग की बुनियाद और रिक्वायरमेंट्स।"),
    (5, 10, "LECTURES 5-10", "Vision, Use Cases & Analysis Models", "vision & scope, context diagram, use cases, source & sink, state diagrams, CRUD, GUIs",
     "अब लेक्चर पाँच से दस, विज़न, यूज़ केसेज़ और एनालिसिस मॉडल्स।"),
    (11, 13, "LECTURES 11-13", "Software Design & OO Design", "design strategies, coupling & cohesion, maintainable design, classification, inheritance",
     "लेक्चर ग्यारह से तेरह, सॉफ़्टवेयर डिज़ाइन, कपलिंग, कोहीज़न और ऑब्जेक्ट ओरिएंटेड डिज़ाइन।"),
    (14, 18, "LECTURES 14-18", "OO Analysis & the Coad Methodology", "static & dynamic models, Abbott's textual analysis, Coad steps, POS case study",
     "और आख़िरी हिस्सा, लेक्चर चौदह से अठारह, ओ ओ एनालिसिस, एबट का टेक्सचुअल एनालिसिस और कोड मेथोडोलॉजी।"),
]

INTRO = ["सवाल नंबर {n}।", "अगला सवाल।", "नंबर {n}।", "ये वाला ध्यान से सुनिए।", "सवाल नंबर {n}, और ये काफ़ी आता है।",
         "चलिए अगला।", "नंबर {n} देखिए।", "अब ये सवाल।", "सवाल {n}।", "ये बहुत लोग ग़लत करते हैं, सवाल नंबर {n}।"]
REVEAL = ["सही जवाब है {l}, {o}।", "जवाब {l}, यानी {o}।", "यहाँ {o} सही है, ऑप्शन {l}।", "{o}, ऑप्शन {l}।",
          "इसका जवाब है {o}।", "ऑप्शन {l}, {o}।"]

slides = [
 {"type": "title", "heading": "CS504 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "सॉफ़्टवेयर इंजीनियरिंग का पेपर आ रहा है, तो सीधा काम पर। लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे अहम एम सी क्यूज़। रिक्वायरमेंट्स और यूज़ केसेज़ से ले कर कपलिंग, कोहीज़न और कोड मेथोडोलॉजी तक, हर जवाब के साथ उसकी वजह भी।"},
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
   "IEEE: systematic, disciplined, quantifiable • software doesn't wear out",
   "Framework: quality focus → processes → methods → tools • 40–60% defects = requirements",
   "Business → user → functional + non-functional • requirement creep = overruns",
   "Uses = function call, extends = gen-spec • trouble report 6 states • CRUD",
   "Low coupling + high cohesion • OO decomposes around data • inheritance = 'kind of'",
   "Abbott: proper noun → instance, having → composition • Coad: who am I / what I know"],
  "say": ["पेपर से पहले बस ये दोहरा लीजिए। आई ट्रिपल ई की डेफ़िनिशन, सिस्टमैटिक, डिसिप्लिन्ड, क्वांटिफ़ाएबल, और सॉफ़्टवेयर घिसता नहीं।",
          "फ़्रेमवर्क, क्वालिटी फ़ोकस, प्रोसेसेज़, मेथड्स, टूल्स, और चालीस से साठ फ़ीसद डिफ़ेक्ट्स रिक्वायरमेंट्स से।",
          "बिज़नेस, यूज़र, फ़ंक्शनल और नॉन फ़ंक्शनल, और रिक्वायरमेंट क्रीप से बजट और वक़्त बढ़ता है।",
          "यूज़ेज़ यानी फ़ंक्शन कॉल, एक्सटेंड्स यानी जेन स्पेक, ट्रबल रिपोर्ट की छह स्टेट्स, और क्रड।",
          "लो कपलिंग और हाई कोहीज़न, ओ ओ में तोड़ना डेटा के गिर्द, और इनहेरिटेंस यानी काइंड ऑफ़।",
          "एबट, प्रॉपर नाउन इंस्टेंस, हैविंग वर्ब कम्पोज़िशन, और कोड के सवाल, हू ऐम आई, व्हाट आई नो, हू आई नो, व्हाट आई डू।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Share with your CS504 class group",
  "say": "ये थे पचास सवाल। जहाँ ग़लती हुई, वो लेक्चर हैंडआउट से एक बार देखिए, ख़ास तौर पर रिक्वायरमेंट्स और कपलिंग कोहीज़न। कमेंट में अपना स्कोर बताइए और क्लास ग्रुप में शेयर कर दीजिए। पेपर के लिए बहुत सी दुआएँ।"},
]
out = {"subject": "CS504", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["CS504 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "CS504 Mid Term MCQs Solved | Software Engineering - I | Virtual University",
                              "CS504 Midterm Preparation: Top 50 Software Engineering MCQs Explained in Urdu | VU"],
                   "description": "CS504 Software Engineering - I midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer and the concept behind it. Covers the IEEE definition of software engineering, software crisis, well-engineered software, the software engineering framework, requirements and their levels, requirement characteristics and risks, vision and scope, context diagrams, use cases (uses and extends), source and sink analysis, state transition diagrams, CRUD, data flow modeling, prototyping and GUIs, design strategies, coupling and cohesion, object-oriented design, classification and inheritance, object-oriented analysis, Abbott's textual analysis, the Coad methodology and the point-of-sale case study.",
                   "tags": ["cs504 midterm preparation", "cs504 mid term mcqs", "cs504 midterm solved mcqs", "cs504 important mcqs", "software engineering mcqs", "cs504 handouts", "vu midterm preparation 2026", "coupling and cohesion mcqs"],
                   "hashtags": ["#CS504Midterm", "#SoftwareEngineering"]}}
json.dump(out, open("subjects/CS504/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
