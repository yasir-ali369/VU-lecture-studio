"""MGT211 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/MGT211/prep/MID_generator.py  -> subjects/MGT211/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/MGT211/prep")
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
    (1, 2, "LECTURES 1-2", "Concept of Business & Economic Environment", "business, utility, business cycle, GDP/GNP, inflation, fiscal & monetary",
     "शुरुआत लेक्चर एक और दो से, बिज़नेस का तसव्वुर और इकनॉमिक एनवायरनमेंट।"),
    (3, 8, "LECTURES 3-8", "Forms of Business Organization", "sole proprietorship, partnership, joint stock company, meetings, cooperatives",
     "अब सबसे बड़ा हिस्सा, लेक्चर तीन से आठ, बिज़नेस ऑर्गेनाइज़ेशन की क़िस्में। यहाँ क़ानून, साल और नंबर्स बहुत पूछे जाते हैं।"),
    (9, 14, "LECTURES 9-14", "Entrepreneurship, Trade & Ethics", "marketing, franchising, joint venture, foreign trade, tariffs, stakeholders",
     "लेक्चर नौ से चौदह, एंटरप्रेन्योरशिप, फ़्रैंचाइज़िंग, फ़ॉरेन ट्रेड और एथिक्स।"),
    (15, 18, "LECTURES 15-18", "Goals, Management & HR", "strategy, goals, management process, job analysis, recruiting, compensation",
     "और आख़िरी हिस्सा, लेक्चर पंद्रह से अठारह, गोल्स, स्ट्रैटेजी और ह्यूमन रिसोर्स।"),
]

INTRO = ["सवाल नंबर {n}।", "अगला सवाल।", "नंबर {n}।", "ये वाला ध्यान से सुनिए।", "सवाल नंबर {n}, और ये काफ़ी आता है।",
         "चलिए अगला।", "नंबर {n} देखिए।", "अब ये सवाल।", "सवाल {n}।", "ये बहुत लोग ग़लत करते हैं, सवाल नंबर {n}।"]
REVEAL = ["सही जवाब है {l}, {o}।", "जवाब {l}, यानी {o}।", "यहाँ {o} सही है, ऑप्शन {l}।", "{o}, ऑप्शन {l}।",
          "इसका जवाब है {o}।", "ऑप्शन {l}, {o}।"]

slides = [
 {"type": "title", "heading": "MGT211 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "इंट्रोडक्शन टू बिज़नेस का पेपर आ रहा है, तो सीधा काम पर आते हैं। लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे अहम एम सी क्यूज़। बिज़नेस के तसव्वुर से ले कर पार्टनरशिप, कंपनी, ट्रेड और एच आर तक, हर जवाब के साथ उसकी वजह भी।"},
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
   "Personal use ≠ business • GNP: anywhere, GDP: domestic • fiscal = tax & spend",
   "Sole proprietor & partners: unlimited liability • Partnership Act 1932",
   "Partners 2 to 20 (banking 10) • sleeping = capital only, nominal = name only",
   "Companies Ordinance 1984 (1-1-1985) • statutory 3-6 months • AGM gap 15 months",
   "Franchiser grants, franchisee uses • tariff = tax, quota = limit on imports",
   "Goals: <1, 1-5, 5+ years • job specification = person, description = job"],
  "say": ["पेपर से पहले बस ये दोहरा लीजिए। ज़ाती इस्तेमाल बिज़नेस नहीं, जी एन पी दुनिया भर का, जी डी पी मुल्क के अंदर का, और फ़िस्कल यानी टैक्स और ख़र्च।",
          "सोल प्रोप्राइटर और पार्टनर्स की लायबिलिटी अनलिमिटेड, और पार्टनरशिप ऐक्ट उन्नीस सौ बत्तीस।",
          "पार्टनर्स दो से बीस, बैंकिंग में दस, स्लीपिंग पार्टनर सिर्फ़ पैसा, नॉमिनल सिर्फ़ नाम।",
          "कंपनीज़ ऑर्डिनेंस उन्नीस सौ चौरासी, लागू पहली जनवरी पचासी, स्टैट्यूटरी मीटिंग तीन से छह महीने, और ए जी एम्स का वक़्फ़ा पंद्रह महीने।",
          "फ़्रैंचाइज़र हक़ देता है, फ़्रैंचाइज़ी इस्तेमाल करता है, टैरिफ़ टैक्स है और कोटा हद।",
          "गोल्स, एक साल से कम, एक से पाँच, और पाँच से ज़्यादा, और जॉब स्पेसिफ़िकेशन बंदे के बारे में, डिस्क्रिप्शन काम के बारे में।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Share with your MGT211 class group",
  "say": "बस, यही थे पचास सवाल। जिन पर ग़लती हुई, उनके लेक्चर हैंडआउट से एक बार पढ़ लीजिए, ख़ास तौर पर साल, सेक्शन और नंबर्स। कमेंट में अपना स्कोर लिखिए और क्लास ग्रुप में शेयर कर दीजिए। पेपर के लिए ढेरों दुआएँ।"},
]
out = {"subject": "MGT211", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["MGT211 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "MGT211 Mid Term MCQs Solved | Introduction to Business | Virtual University",
                              "MGT211 Midterm Preparation: Top 50 MCQs from Handouts Explained in Urdu | VU"],
                   "description": "MGT211 Introduction to Business midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer and the concept behind it. Covers the concept and definitions of business, economic environment (business cycle, GDP, GNP, recession, inflation, fiscal and monetary policy, balance of trade), sole proprietorship, partnership and kinds of partners, joint stock company, company formation and meetings, cooperative society, relationship marketing, franchising, joint venture, foreign trade, GATT, tariffs and quotas, business ethics, stakeholders, strategy and goals, management process, job analysis, recruiting, interviews and compensation.",
                   "tags": ["mgt211 midterm preparation", "mgt211 mid term mcqs", "mgt211 midterm solved mcqs", "mgt211 important mcqs", "introduction to business mcqs", "mgt211 handouts", "vu midterm preparation 2026", "partnership mcqs"],
                   "hashtags": ["#MGT211Midterm", "#IntroductionToBusiness"]}}
json.dump(out, open("subjects/MGT211/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
