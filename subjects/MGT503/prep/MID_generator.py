"""MGT503 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/MGT503/prep/MID_generator.py  -> subjects/MGT503/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/MGT503/prep")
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
    (1, 5, "LECTURES 1-5", "Managers, Roles, Functions & Skills", "manager, POLCA, Mintzberg's roles, efficiency vs effectiveness, levels, skills",
     "शुरुआत लेक्चर एक से पाँच से, मैनेजर कौन है, उसके रोल्स, फ़ंक्शन्स, लेवल्स और स्किल्स।"),
    (6, 10, "LECTURES 6-10", "Evolution of Management Thought", "Adam Smith, Taylor, Gilbreths, Weber, Fayol, Hawthorne, contingency, TQM",
     "अब लेक्चर छह से दस, मैनेजमेंट की सोच का सफ़र। यहाँ नाम और उनके काम ख़ूब पूछे जाते हैं।"),
    (11, 14, "LECTURES 11-14", "Systems, Environment & Social Responsibility", "open systems, entropy, synergy, mega & task environment, social responsibility, SAARC",
     "लेक्चर ग्यारह से चौदह, सिस्टम्स व्यू, माहौल, समाजी ज़िम्मेदारी और ग्लोबल माहौल।"),
    (15, 18, "LECTURES 15-18", "Decision Making", "8-step process, rational model, programmed decisions, satisficing, bounded rationality",
     "और आख़िरी हिस्सा, लेक्चर पंद्रह से अठारह, फ़ैसले करने का प्रोसेस और उसके मॉडल्स।"),
]

INTRO = ["सवाल नंबर {n}।", "अगला सवाल।", "नंबर {n}।", "ये वाला ध्यान से सुनिए।", "सवाल नंबर {n}, और ये काफ़ी आता है।",
         "चलिए अगला।", "नंबर {n} देखिए।", "अब ये सवाल।", "सवाल {n}।", "ये बहुत लोग ग़लत करते हैं, सवाल नंबर {n}।"]
REVEAL = ["सही जवाब है {l}, {o}।", "जवाब {l}, यानी {o}।", "यहाँ {o} सही है, ऑप्शन {l}।", "{o}, ऑप्शन {l}।",
          "इसका जवाब है {o}।", "ऑप्शन {l}, {o}।"]

slides = [
 {"type": "title", "heading": "MGT503 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "प्रिंसिपल्स ऑफ़ मैनेजमेंट का पेपर आ रहा है, तो सीधा काम पर। लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे अहम एम सी क्यूज़। मिंट्ज़बर्ग के रोल्स और टेलर, फ़ेयॉल से ले कर सिस्टम्स व्यू और फ़ैसलों के मॉडल्स तक, हर जवाब के साथ उसकी वजह भी।"},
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
   "POLC + Assurance • efficiency = means, effectiveness = right things",
   "Mintzberg 10 roles: 3 interpersonal, 3 informational, 4 decisional",
   "Conceptual → top, technical → lower, human → all levels",
   "Taylor: one best way • Weber: bureaucracy • Fayol: 14 principles, unity of command",
   "Hawthorne effect = attention • negative entropy • synergy • SAARC 1985 (7)",
   "Programmed vs non-programmed • satisficing (Simon) • garbage-can = random"],
  "say": ["पेपर से पहले बस ये दोहरा लीजिए। पोल्क और एश्योरेंस, एफ़िशिएंसी मीन्स, और इफ़ेक्टिवनेस सही काम।",
          "मिंट्ज़बर्ग के दस रोल्स, तीन इंटरपर्सनल, तीन इन्फ़ॉर्मेशनल, चार डिसीज़नल।",
          "कॉन्सेप्चुअल स्किल्स टॉप पर, टेक्निकल नीचे, और ह्यूमन हर लेवल पर।",
          "टेलर का वन बेस्ट वे, वेबर की ब्यूरोक्रेसी, और फ़ेयॉल के चौदह प्रिंसिपल्स, ख़ास तौर पर यूनिटी ऑफ़ कमांड।",
          "हॉथोर्न इफ़ेक्ट यानी तवज्जो का असर, नेगेटिव एंट्रॉपी, सिनर्जी, और सार्क उन्नीस सौ पचासी, सात मुल्क।",
          "प्रोग्राम्ड और नॉन प्रोग्राम्ड फ़ैसले, हर्बर्ट साइमन की सैटिस्फ़ाइसिंग, और गार्बेज कैन यानी बेतरतीब।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Share with your MGT503 class group",
  "say": "ये थे पचास सवाल। जहाँ ग़लती हुई, वो लेक्चर हैंडआउट से एक बार ज़रूर पढ़िए, ख़ास तौर पर नाम, साल और रोल्स। कमेंट में अपना स्कोर लिखिए और क्लास ग्रुप में शेयर कर दीजिए। पेपर के लिए ढेरों दुआएँ।"},
]
out = {"subject": "MGT503", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["MGT503 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "MGT503 Mid Term MCQs Solved | Principles of Management | Virtual University",
                              "MGT503 Midterm Preparation: Top 50 MCQs from Handouts Explained in Urdu | VU"],
                   "description": "MGT503 Principles of Management midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer and the concept behind it. Covers the definition of management and managers, POLCA functions, Mintzberg's managerial roles, efficiency and effectiveness, managerial levels and skills, Adam Smith and the Industrial Revolution, Taylor's scientific management, the Gilbreths, Weber's bureaucracy, Fayol's 14 principles, behavioral theories and the Hawthorne studies, quantitative approach, contingency theory, TQM, systems view, organizational environment, social responsibility, SAARC, NAFTA and the WTO, and decision making (rational model, programmed decisions, satisficing, bounded rationality, incremental and garbage-can models).",
                   "tags": ["mgt503 midterm preparation", "mgt503 mid term mcqs", "mgt503 midterm solved mcqs", "mgt503 important mcqs", "principles of management mcqs", "mgt503 handouts", "vu midterm preparation 2026", "management mcqs urdu"],
                   "hashtags": ["#MGT503Midterm", "#PrinciplesOfManagement"]}}
json.dump(out, open("subjects/MGT503/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
