"""ENG201 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/ENG201/prep/MID_generator.py  -> subjects/ENG201/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/ENG201/prep")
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
    (1, 4, "LECTURES 1-4", "Oral Communication & Audience", "presentations, delivery methods, reader-centered writing, experts",
     "शुरुआत लेक्चर एक से चार से, ओरल कम्युनिकेशन, रीडर सेंटर्ड राइटिंग और ऑडियंस।"),
    (5, 7, "LECTURES 5-7", "Objectives & Qualities of Technical Writing", "document purpose, reader-centered patterns, accuracy, clarity, coherence",
     "अब लेक्चर पाँच से सात, डॉक्यूमेंट के मक़ासिद और अच्छी टेक्निकल राइटिंग की ख़ूबियाँ।"),
    (8, 11, "LECTURES 8-11", "The Seven C's", "completeness, conciseness, consideration, concreteness, clarity, courtesy, correctness",
     "लेक्चर आठ से ग्यारह, सात सीज़। ये हिस्सा पेपर का पक्का हिस्सा है।"),
    (12, 18, "LECTURES 12-18", "Business Messages, Memos & Letters", "planning, direct & indirect approach, sentences, memos, minutes, letters",
     "और आख़िरी हिस्सा, लेक्चर बारह से अठारह, बिज़नेस मैसेजेज़, मेमो, मीटिंग डॉक्यूमेंट्स और लेटर्स।"),
]

INTRO = ["सवाल नंबर {n}।", "अगला सवाल।", "नंबर {n}।", "ये वाला ध्यान से सुनिए।", "सवाल नंबर {n}, और ये काफ़ी आता है।",
         "चलिए अगला।", "नंबर {n} देखिए।", "अब ये सवाल।", "सवाल {n}।", "ये बहुत लोग ग़लत करते हैं, सवाल नंबर {n}।"]
REVEAL = ["सही जवाब है {l}, {o}।", "जवाब {l}, यानी {o}।", "यहाँ {o} सही है, ऑप्शन {l}।", "{o}, ऑप्शन {l}।",
          "इसका जवाब है {o}।", "ऑप्शन {l}, {o}।"]

slides = [
 {"type": "title", "heading": "ENG201 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "बिज़नेस एंड टेक्निकल इंग्लिश का पेपर क़रीब है, तो वक़्त ज़ाया किए बग़ैर शुरू करते हैं। लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे अहम एम सी क्यूज़। प्रेज़ेंटेशन के तरीक़ों से ले कर सात सीज़, मेमो और लेटर्स तक, हर जवाब के साथ उसकी वजह भी।"},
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
   "~20% of work time = writing • delivery: extempore, impromptu, memorization, reading",
   "Extempore = best (cue cards) • 2 minutes per slide • first activity: defining objectives",
   "General experts vs specific experts • explicit (4) vs implicit purposes",
   "7 C's: completeness, conciseness, consideration, concreteness, clarity, courtesy, correctness",
   "Direct = main idea first (good news) • indirect = evidence first (bad news)",
   "Memo = inside, letter = outside • minutes = what happened • full-block = left margin"],
  "say": ["पेपर से पहले ये एक बार दोहरा लीजिए। नौकरी का तक़रीबन बीस फ़ीसद वक़्त लिखना, और प्रेज़ेंटेशन के चार तरीक़े।",
          "एक्सटेम्पोर सबसे बेहतर, हर स्लाइड के दो मिनट, और लिखने का पहला क़दम ऑब्जेक्टिव्स तय करना।",
          "जनरल और स्पेसिफ़िक एक्सपर्ट्स का फ़र्क़, और चार एक्सप्लिसिट मक़ासिद।",
          "सात सीज़, कम्प्लीटनेस, कंसाइसनेस, कंसिडरेशन, कंक्रीटनेस, क्लैरिटी, कर्टसी, करेक्टनेस।",
          "अच्छी ख़बर हो तो डायरेक्ट, मेन आइडिया पहले, और बुरी ख़बर हो तो इनडायरेक्ट।",
          "मेमो अंदर के लिए, लेटर बाहर के लिए, मिनट्स जो हुआ उसका रिकॉर्ड, और फ़ुल ब्लॉक में हर लाइन बाएँ से।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Share with your ENG201 class group",
  "say": "ये थे पचास सवाल। जहाँ ग़लती हुई, उस लेक्चर को हैंडआउट से एक बार ज़रूर पढ़िए, ख़ास तौर पर सात सीज़ और उनकी मिसालें। कमेंट में अपना स्कोर बताइए और क्लास ग्रुप में शेयर कर दीजिए। पेपर के लिए बहुत सी दुआएँ।"},
]
out = {"subject": "ENG201", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["ENG201 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "ENG201 Mid Term MCQs Solved | Business and Technical English Writing | Virtual University",
                              "ENG201 Midterm Preparation: Top 50 MCQs from Handouts Explained in Urdu | VU"],
                   "description": "ENG201 Business and Technical English Writing midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer and the concept behind it. Covers business and technical communication, oral presentations and delivery methods (extempore, impromptu, memorization, reading), visual aids, reader-centered writing, audience analysis, document purposes, accuracy, clarity, conciseness and coherence, the seven C's of effective communication, planning, composing and revising business messages, direct and indirect approach, sentence types, memorandums, agendas and minutes, proposals, letters, references and direct requests.",
                   "tags": ["eng201 midterm preparation", "eng201 mid term mcqs", "eng201 midterm solved mcqs", "eng201 important mcqs", "seven cs of communication mcqs", "eng201 handouts", "vu midterm preparation 2026", "business english mcqs"],
                   "hashtags": ["#ENG201Midterm", "#BusinessEnglish"]}}
json.dump(out, open("subjects/ENG201/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
