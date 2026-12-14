"""MGT301 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/MGT301/prep/MID_generator.py  -> subjects/MGT301/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/MGT301/prep")
sys.path.insert(0, ".")
from MID_questions import Q
from studio.humanize import engage_lines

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
    (1, 5, "LECTURES 1-5", "Marketing Basics, Core Concepts & Philosophies", "definition, needs-wants-demands, exchange, CRM, demarketing, 5 concepts, Porter",
     "शुरुआत लेक्चर एक से पाँच से। मार्केटिंग की डेफ़िनिशन, कोर कॉन्सेप्ट्स, सी आर एम, और मार्केटिंग की पाँच फ़िलॉसफ़ीज़।"),
    (6, 10, "LECTURES 6-10", "Strategic Planning & Marketing Environment", "mission, BCG matrix, growth grid, 4 Cs, audit, micro & macro environment",
     "अब लेक्चर छह से दस। स्ट्रैटेजिक प्लानिंग, बी सी जी मैट्रिक्स, ग्रोथ स्ट्रैटेजीज़, और मार्केटिंग एनवायरनमेंट। यहाँ से सीधे सीधे एम सी क्यूज़ बनते हैं।"),
    (11, 14, "LECTURES 11-14", "Marketing Research & Consumer Markets", "MIS, research objectives, data, contact methods, culture, social class, opinion leaders",
     "लेक्चर ग्यारह से चौदह। मार्केटिंग इन्फ़ॉर्मेशन सिस्टम, रिसर्च का प्रोसेस, और कंज़्यूमर पर असर डालने वाले फ़ैक्टर्स।"),
    (15, 18, "LECTURES 15-18", "Buying Behavior, Segmentation & Positioning", "Maslow, buying behaviors, adoption, business buying, niche, targeting, positioning",
     "लेक्चर पंद्रह से अठारह। बाइंग बिहेवियर, बिज़नेस बाइंग, सेगमेंटेशन, टार्गेटिंग और पोज़िशनिंग।"),
]

INTRO = ["सवाल नंबर {n}।", "चलिए, नंबर {n}।", "अगला।", "ये वाला आराम से पढ़िए, सवाल {n}।", "नंबर {n}, ये पिछले पेपर्स में भी आया है।",
         "अब ये देखिए।", "सवाल {n}।", "ये सवाल थोड़ा ट्रिकी है, नंबर {n}।", "आगे चलते हैं, नंबर {n}।", "अच्छा, ये बताइए।", "नंबर {n}।"]
REVEAL = ["जवाब है {l}, {o}।", "सही ऑप्शन {l}, {o}।", "{o}, यानी ऑप्शन {l}।", "यहाँ जवाब {o} है।",
          "तो ठीक जवाब, {l}, {o}।", "ऑप्शन {l}, {o}। अगर आपने यही चुना तो शाबाश।", "जवाब {o}, ऑप्शन {l}।"]
ENGAGE = engage_lines("MGT301")      # subscribe, score, break, share (owner rule 2026-12-14)

slides = [
 {"type": "title", "heading": "MGT301 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "प्रिंसिपल्स ऑफ़ मार्केटिंग का पेपर सिर पर है, तो चलिए सीधा काम की बात करते हैं। लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे इम्पॉर्टेंट एम सी क्यूज़। हर सवाल के साथ उसका कॉन्सेप्ट भी, और जहाँ स्टूडेंट्स अक्सर फँसते हैं, वो ट्रैप्स भी। पेन और पेपर साथ रख लीजिए, और अपने जवाब ख़ुद गिनते जाइए।"},
]
for a, b, label, head, sub, spoken in SECTIONS:
    qs = [(i, q) for i, q in enumerate(Q) if a <= q[0] <= b]
    n1, n2 = qs[0][0] + 1, qs[-1][0] + 1
    k = [x[0] for x in SECTIONS].index(a)
    talk = (ENGAGE[k - 1] + " ") if k else ""          # sections 2-4 open with a word to the students
    slides.append({"type": "section", "label": label, "heading": head, "sub": f"MCQs {n1} to {n2} • {sub}",
                   "chapter": f"Lectures {a}-{b} MCQs ({n1}-{n2})", "say": talk + spoken})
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
   "Need = felt deprivation → want → demand (want + buying power)",
   "Exchange = core concept • transaction = unit of measurement",
   "Production (oldest) • product • selling (inside-out) • marketing (outside-in) • societal (newest)",
   "BCG: cash cow = low growth, high share • question mark = low share, high growth",
   "Most info = commercial sources • most effective = personal sources",
   "Limited resources → concentrated marketing • preemptive = can't easily copy"],
  "say": ["आख़िर में पेपर से पहले बस ये रिवाइज़ कर लीजिए। नीड यानी कमी का एहसास, फिर वॉन्ट, और बाइंग पावर के साथ डिमांड।",
          "एक्सचेंज कोर कॉन्सेप्ट, और ट्रांज़ैक्शन यूनिट ऑफ़ मेज़रमेंट।",
          "पाँच फ़िलॉसफ़ीज़, प्रोडक्शन सबसे पुरानी, सेलिंग इनसाइड आउट, मार्केटिंग आउटसाइड इन, और सोसाइटल सबसे नई।",
          "बी सी जी में कैश काउ लो ग्रोथ हाई शेयर, और क्वेश्चन मार्क लो शेयर हाई ग्रोथ।",
          "सबसे ज़्यादा इन्फ़ॉर्मेशन कमर्शियल सोर्सेज़ से, लेकिन सबसे इफ़ेक्टिव पर्सनल सोर्सेज़।",
          "रिसोर्सेज़ कम हों तो कॉन्सन्ट्रेटेड मार्केटिंग, और प्रीएम्प्टिव मतलब कॉम्पिटिटर आसानी से कॉपी न कर सके।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Subscribe for more VU midterm videos",
  "say": "तो ये थे पचास सवाल। अब ईमानदारी से बताइए, पचास में से कितने सही हुए? कमेंट में लिखिए, चाहे कम हों या ज़्यादा। जो ग़लत हुए, उनका लेक्चर हैंडआउट से एक बार ज़रूर पढ़ लीजिए। " + ENGAGE[3] + " और अगर वीडियो अच्छी लगी तो सब्सक्राइब कर लीजिए, बाक़ी सब्जेक्ट्स की मिडटर्म वीडियोज़ भी चैनल पर हैं। पेपर के लिए ढेरों दुआएँ।"},
]
out = {"subject": "MGT301", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["MGT301 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "MGT301 Mid Term MCQs Solved | Principles of Marketing | Virtual University",
                              "MGT301 Midterm Preparation: Top 50 MCQs from Handouts Explained in Urdu | VU"],
                   "description": "MGT301 Principles of Marketing midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer, the concept behind it and the common exam traps. Covers the definition of marketing, needs, wants and demands, marketing myopia, exchange and transactions, marketing functions, demarketing, the production, product, selling, marketing and societal marketing concepts, the 4 Cs, Porter's five forces, strategic planning and mission, the BCG matrix (stars, cash cows, question marks, dogs), the product/market expansion grid, marketing mix, implementation, marketing audit, micro and macro environment, MIS and marketing intelligence, research objectives, primary and secondary data, survey research, focus groups, cultural and social factors, opinion leaders, Maslow's hierarchy, perception, types of buying behavior, information sources, the adoption process, business markets and derived demand, buying situations, the buying center, niche marketing, benefit segmentation, concentrated marketing, requirements for segmentation, differentiation criteria and positioning errors.",
                   "tags": ["mgt301 midterm preparation", "mgt301 mid term mcqs", "mgt301 midterm solved mcqs", "mgt301 important mcqs", "principles of marketing mcqs", "mgt301 handouts", "vu midterm preparation 2026", "marketing mcqs urdu"],
                   "hashtags": ["#MGT301Midterm", "#PrinciplesOfMarketing"]}}
json.dump(out, open("subjects/MGT301/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
