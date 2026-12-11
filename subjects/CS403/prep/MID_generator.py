"""CS403 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/CS403/prep/MID_generator.py  -> subjects/CS403/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/CS403/prep")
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
    (1, 6, "LECTURES 1-6", "Database Basics, Architecture & DFDs", "file systems, data vs information, users, three-level architecture, data independence, DFDs",
     "शुरुआत लेक्चर एक से छह से, डेटाबेस की बुनियाद, थ्री लेवल आर्किटेक्चर और डी एफ़ डीज़।"),
    (7, 9, "LECTURES 7-9", "E-R Model: Entities, Attributes & Keys", "weak entity, attribute types, super, candidate, alternate, secondary keys, relationships",
     "अब लेक्चर सात से नौ, ई आर मॉडल, एंटिटीज़, एट्रिब्यूट्स और कीज़। कीज़ वाले सवाल पेपर में ज़रूर आते हैं।"),
    (10, 15, "LECTURES 10-15", "Cardinality, Subtypes & the Relational Model", "minimum cardinality, dependency, completeness, disjointness, degree, integrity constraints",
     "लेक्चर दस से पंद्रह, कार्डिनैलिटी, सुपरटाइप सबटाइप, और रिलेशनल मॉडल की बुनियाद।"),
    (16, 18, "LECTURES 16-18", "Mapping, Relational Algebra & Joins", "1:M and M:M mapping, select, project, union, Cartesian product, joins, normalization",
     "और आख़िरी हिस्सा, लेक्चर सोलह से अठारह, मैपिंग, रिलेशनल अलजेब्रा और जॉइन्स।"),
]

INTRO = ["सवाल नंबर {n}।", "अगला सवाल।", "नंबर {n}।", "ये वाला ध्यान से सुनिए।", "सवाल नंबर {n}, और ये काफ़ी आता है।",
         "चलिए अगला।", "नंबर {n} देखिए।", "अब ये सवाल।", "सवाल {n}।", "ये बहुत लोग ग़लत करते हैं, सवाल नंबर {n}।"]
REVEAL = ["सही जवाब है {l}, {o}।", "जवाब {l}, यानी {o}।", "यहाँ {o} सही है, ऑप्शन {l}।", "{o}, ऑप्शन {l}।",
          "इसका जवाब है {o}।", "ऑप्शन {l}, {o}।"]

slides = [
 {"type": "title", "heading": "CS403 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "डेटाबेस मैनेजमेंट सिस्टम्स का पेपर आ रहा है, तो सीधा काम पर आते हैं। लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे अहम एम सी क्यूज़। थ्री लेवल आर्किटेक्चर से ले कर कीज़, ई आर मॉडल, रिलेशनल अलजेब्रा और जॉइन्स तक, हर जवाब के साथ उसकी वजह भी।"},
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
   "File system: redundancy, inconsistency, program–data dependence",
   "External • conceptual (community view) • internal • logical vs physical independence",
   "Super key → candidate (minimal) → primary; rest = alternate; secondary = not unique",
   "Unary/binary/ternary • min cardinality = optional/mandatory • weak entity = double box",
   "Relation: degree = columns, cardinality = rows • entity integrity: PK never null",
   "σ rows, ∏ columns • R × S: m+n columns, C×D rows • M:M → third table"],
  "say": ["पेपर से पहले ये एक बार दोहरा लीजिए। फ़ाइल सिस्टम के मसले, रिडंडेंसी, इनकंसिस्टेंसी, और प्रोग्राम और डेटा का एक दूसरे पर टिकना।",
          "तीन लेवल, एक्सटर्नल, कॉन्सेप्चुअल यानी कम्युनिटी व्यू, और इंटरनल, और लॉजिकल और फ़िज़िकल इंडिपेंडेंस का फ़र्क़।",
          "सुपर की से कैंडिडेट, यानी मिनिमल, फिर प्राइमरी, बाक़ी ऑल्टरनेट, और सेकेंडरी जो यूनीक न हो।",
          "यूनरी, बाइनरी, टर्नरी, मिनिमम कार्डिनैलिटी से ऑप्शनल या मैंडेटरी, और वीक एंटिटी दोहरा रेक्टैंगल।",
          "रिलेशन की डिग्री कॉलम्स, कार्डिनैलिटी रोज़, और प्राइमरी की कभी नल नहीं।",
          "सिलेक्ट रोज़, प्रोजेक्ट कॉलम्स, कार्टीज़ियन प्रोडक्ट में कॉलम्स जुड़ते और रोज़ गुणा होती हैं, और मेनी टू मेनी के लिए तीसरी टेबल।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Share with your CS403 class group",
  "say": "ये थे पचास सवाल। जहाँ ग़लती हुई, वो लेक्चर हैंडआउट से एक बार ज़रूर देखिए, ख़ास तौर पर कीज़ और रिलेशनल अलजेब्रा। कमेंट में अपना स्कोर बताइए और क्लास ग्रुप में शेयर कर दीजिए। पेपर के लिए बहुत सी दुआएँ।"},
]
out = {"subject": "CS403", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["CS403 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "CS403 Mid Term MCQs Solved | Database Management Systems | Virtual University",
                              "CS403 Midterm Preparation: Top 50 DBMS MCQs from Handouts Explained in Urdu | VU"],
                   "description": "CS403 Database Management Systems midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer and the concept behind it. Covers file processing problems, data vs information, metadata, database users and costs, three-level architecture, logical and physical data independence, DFDs, data models, the E-R model, weak entities, attribute types, super, candidate, primary, alternate and secondary keys, relationships and cardinality, dependencies, supertypes and subtypes, the relational data model, integrity constraints, mapping relationships, relational algebra (select, project, union, difference, Cartesian product), joins and normalization.",
                   "tags": ["cs403 midterm preparation", "cs403 mid term mcqs", "cs403 midterm solved mcqs", "cs403 important mcqs", "dbms mcqs urdu", "cs403 handouts", "vu midterm preparation 2026", "relational algebra mcqs"],
                   "hashtags": ["#CS403Midterm", "#DBMS"]}}
json.dump(out, open("subjects/CS403/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
