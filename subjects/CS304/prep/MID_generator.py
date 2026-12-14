"""CS304 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/CS304/prep/MID_generator.py  -> subjects/CS304/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/CS304/prep")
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
    (1, 5, "LECTURES 1-5", "Objects, Information Hiding, Abstraction & Inheritance", "object, encapsulation, abstraction, generalization, overriding, diamond problem, associations",
     "शुरू करते हैं लेक्चर एक से पाँच से। ऑब्जेक्ट क्या है, इन्फ़ॉर्मेशन हाइडिंग, एब्सट्रैक्शन, इनहेरिटेंस और एसोसिएशन्स। यहीं से बेसिक कॉन्सेप्ट्स पक्के होते हैं।"),
    (6, 10, "LECTURES 6-10", "Polymorphism, Classes, Constructors & this", "polymorphism, access specifiers, inline, constructors, copy, destructor, this, const",
     "अब लेक्चर छह से दस। पॉलीमॉर्फ़िज़्म, फिर सी प्लस प्लस में क्लासेज़, कंस्ट्रक्टर्स, कॉपी कंस्ट्रक्टर, डिस्ट्रक्टर और दिस पॉइंटर। कोड वाले सवाल यहीं से शुरू होते हैं।"),
    (11, 14, "LECTURES 11-14", "Initializer List, const, static & Composition", "initializer list, const objects, static members, arrays, new, composition",
     "लेक्चर ग्यारह से चौदह। मेंबर इनिशियलाइज़र लिस्ट, कॉन्स्ट ऑब्जेक्ट्स, स्टैटिक मेंबर्स, और कंपोज़िशन। यहाँ ट्रिकी आउटपुट वाले सवाल आते हैं।"),
    (15, 18, "LECTURES 15-18", "Aggregation, Friends & Operator Overloading", "aggregation, friend functions, overloading rules, binary operators, self-assignment",
     "लेक्चर पंद्रह से अठारह। एग्रीगेशन, फ़्रेंड फ़ंक्शन्स, और ऑपरेटर ओवरलोडिंग के रूल्स।"),
]

INTRO = ["सवाल नंबर {n}।", "चलिए, नंबर {n}।", "अगला।", "ये वाला आराम से पढ़िए, सवाल {n}।", "नंबर {n}, ये पिछले पेपर्स में भी आया है।",
         "अब ये देखिए।", "सवाल {n}।", "ये सवाल थोड़ा ट्रिकी है, नंबर {n}।", "आगे चलते हैं, नंबर {n}।", "अच्छा, ये बताइए।", "नंबर {n}।"]
REVEAL = ["जवाब है {l}, {o}।", "सही ऑप्शन {l}, {o}।", "{o}, यानी ऑप्शन {l}।", "यहाँ जवाब {o} है।",
          "तो ठीक जवाब, {l}, {o}।", "ऑप्शन {l}, {o}। अगर आपने यही चुना तो शाबाश।", "जवाब {o}, ऑप्शन {l}।"]
ENGAGE = engage_lines("CS304")      # subscribe, score, break, share (owner rule 2026-12-14)

slides = [
 {"type": "title", "heading": "CS304 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "ऑब्जेक्ट ओरिएंटेड प्रोग्रामिंग का मिडटर्म आ रहा है, तो सीधा तैयारी करते हैं। लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे इम्पॉर्टेंट एम सी क्यूज़। कॉन्सेप्ट वाले भी, और कोड के आउटपुट वाले भी, जहाँ सबसे ज़्यादा नंबर कटते हैं। हर जवाब की वजह भी बताऊँगा, तो रटने की ज़रूरत नहीं पड़ेगी।"},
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
   "Object = state + behavior + identity • hiding via encapsulation",
   "IS-A (public) • 'implemented in terms of' (private) • HAS-A",
   "Abstract class: can't be instantiated • diamond problem = two copies of base",
   "class default = private • destructors can't be overloaded, run in reverse order",
   "Shallow copy + dynamic memory → dangling pointer → use deep copy",
   "Members initialized in declaration order • static functions get no this pointer",
   "?: can't be overloaded • precedence, associativity, arity never change"],
  "say": ["आख़िर में पेपर से पहले बस ये रिवाइज़ कर लीजिए। ऑब्जेक्ट यानी स्टेट, बिहेवियर और यूनीक आइडेंटिटी, और इन्फ़ॉर्मेशन हाइडिंग एनकैप्सुलेशन से।",
          "इनहेरिटेंस इज़ अ, प्राइवेट इनहेरिटेंस इम्प्लीमेंटेड इन टर्म्स ऑफ़, और कंपोज़िशन हैज़ अ।",
          "एब्सट्रैक्ट क्लास का ऑब्जेक्ट नहीं बनता, और डायमंड प्रॉब्लम में बेस क्लास की दो कॉपीज़।",
          "क्लास का डिफ़ॉल्ट एक्सेस प्राइवेट, डिस्ट्रक्टर ओवरलोड नहीं होता, और उल्टे ऑर्डर में चलता है।",
          "डायनामिक मेमरी के साथ शैलो कॉपी, यानी डैंगलिंग पॉइंटर, और हल डीप कॉपी।",
          "मेंबर्स डिक्लेरेशन के ऑर्डर में इनिशियलाइज़ होते हैं, और स्टैटिक फ़ंक्शन को दिस पॉइंटर नहीं मिलता।",
          "टर्नरी ऑपरेटर ओवरलोड नहीं होता, और ओवरलोडिंग से प्रेसिडेंस, एसोसिएटिविटी और एरिटी कभी नहीं बदलते।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Subscribe for more VU midterm videos",
  "say": "तो ये थे पचास सवाल। अब बताइए, कितने सही हुए? कमेंट में अपना स्कोर लिखिए, और जो कोड वाला सवाल सबसे ज़्यादा उलझा, उसका नंबर भी। ग़लत वाले सवालों का लेक्चर हैंडआउट से एक बार ज़रूर देख लीजिए, ख़ास तौर पर कोड की एग्ज़ाम्पल्स। " + ENGAGE[3] + " और अगर वीडियो फ़ायदेमंद लगी तो सब्सक्राइब कर लीजिए, बाक़ी सब्जेक्ट्स की मिडटर्म वीडियोज़ भी चैनल पर मौजूद हैं। पेपर के लिए बहुत सी दुआएँ।"},
]
out = {"subject": "CS304", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["CS304 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "CS304 Mid Term MCQs Solved | Object Oriented Programming | Virtual University",
                              "CS304 Midterm Preparation: Top 50 OOP MCQs from Handouts Explained in Urdu | VU"],
                   "description": "CS304 Object Oriented Programming midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer, the concept behind it and the common exam traps, including code and output questions. Covers objects (state, behavior, identity), tangible and intangible objects, information hiding, encapsulation, interfaces and messages, abstraction, inheritance (IS-A), generalization, sub-typing, specialization, overriding, abstract and concrete classes, multiple inheritance and the diamond problem, association, composition and aggregation, class compatibility, polymorphism, access specifiers, the dot and arrow operators, inline functions, constructors, default and copy constructors, shallow and deep copy, destructors and their order, the this pointer, const member functions, member initializer lists, const objects, static data members and static member functions, arrays of objects, the new operator, composition in C++, friend functions and friend classes, and operator overloading (rules, binary operators, return types, the self-assignment problem and +=).",
                   "tags": ["cs304 midterm preparation", "cs304 mid term mcqs", "cs304 midterm solved mcqs", "cs304 important mcqs", "object oriented programming mcqs", "cs304 handouts", "vu midterm preparation 2026", "oop mcqs urdu"],
                   "hashtags": ["#CS304Midterm", "#ObjectOrientedProgramming"]}}
json.dump(out, open("subjects/CS304/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
