"""PHY101 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/PHY101/prep/MID_generator.py  -> subjects/PHY101/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/PHY101/prep")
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
    (1, 6, "LECTURES 1-6", "Basics, Kinematics & Newton's Laws", "dimensions, vectors, derivatives, Newton's laws, friction, equilibrium",
     "शुरुआत लेक्चर एक से छह से, डाइमेंशन्स, किनेमैटिक्स और न्यूटन के क़ानून। यहाँ से सबसे ज़्यादा सवाल आते हैं।"),
    (7, 10, "LECTURES 7-10", "Work, Energy, Momentum & Collisions", "work, power, kinetic & potential energy, momentum, impulse, collisions",
     "अब लेक्चर सात से दस, वर्क, एनर्जी, मोमेंटम और कोलिज़न्स। फ़ॉर्मूले ध्यान से देखिएगा।"),
    (11, 14, "LECTURES 11-14", "Rotation, Angular Momentum & Equilibrium", "radians, centripetal acceleration, centre of mass, inertia, torque",
     "लेक्चर ग्यारह से चौदह, घूमने वाली मोशन, सेंटर ऑफ़ मास, टॉर्क और एंगुलर मोमेंटम।"),
    (15, 18, "LECTURES 15-18", "Oscillations, Materials & Fluids", "SHM, pendulum, elasticity, strain, surface tension, Bernoulli",
     "और आख़िरी हिस्सा, लेक्चर पंद्रह से अठारह, ऑसिलेशन्स, मटीरियल्स और फ़्लूइड्स।"),
]

INTRO = ["सवाल नंबर {n}।", "अगला सवाल।", "नंबर {n}।", "ये वाला ध्यान से सुनिए।", "सवाल नंबर {n}, और ये काफ़ी आता है।",
         "चलिए अगला।", "नंबर {n} देखिए।", "अब ये सवाल।", "सवाल {n}।", "ये बहुत लोग ग़लत करते हैं, सवाल नंबर {n}।"]
REVEAL = ["सही जवाब है {l}, {o}।", "जवाब {l}, यानी {o}।", "यहाँ {o} सही है, ऑप्शन {l}।", "{o}, ऑप्शन {l}।",
          "इसका जवाब है {o}।", "ऑप्शन {l}, {o}।"]

slides = [
 {"type": "title", "heading": "PHY101 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "फ़िज़िक्स का पेपर सर पर है, तो वक़्त ज़ाया किए बग़ैर शुरू करते हैं। लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे अहम एम सी क्यूज़। डाइमेंशन्स और न्यूटन के क़ानून से ले कर बर्नूली तक, हर जवाब के साथ उसके पीछे की फ़िज़िक्स भी।"},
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
   "M, L, T • force MLT⁻² • unequal dimensions → equation wrong",
   "1st law: inertial frames • W = mg • F = μN • free-fall lift: N = 0",
   "W = Fd cosθ • KE = ½mv² • spring ½kx² • F = dp/dt • impulse = Δp",
   "1 rad = 57.3° • v²/r to centre • hoop MR², disc ½MR² • dL/dt = τ",
   "f = 1/T • ω = √(k/m) • pendulum √(g/L) • Poisson 0 to 0.5",
   "Fluid: bulk modulus only • bubble 4γ/r, drop 2γ/r • faster flow → lower p"],
  "say": ["पेपर से पहले ये एक बार दोहरा लीजिए। एम, एल, टी, फ़ोर्स के डाइमेंशन्स, और डाइमेंशन्स न मिलें तो इक्वेशन ग़लत।",
          "पहला क़ानून इनर्शियल फ़्रेम में, वेट एम जी, फ़्रिक्शन म्यू एन, और गिरती लिफ़्ट में नॉर्मल फ़ोर्स ज़ीरो।",
          "वर्क एफ़ डी कॉस थीटा, काइनेटिक एनर्जी हाफ़ एम वी स्क्वेयर, स्प्रिंग हाफ़ के एक्स स्क्वेयर, और इम्पल्स मोमेंटम की तब्दीली।",
          "एक रेडियन सत्तावन पॉइंट थ्री डिग्री, सेंट्रिपेटल सेंटर की तरफ़, हूप एम आर स्क्वेयर, डिस्क आधा, और टॉर्क एंगुलर मोमेंटम बदलता है।",
          "फ़्रीक्वेंसी वन बटा टी, स्प्रिंग की ओमेगा रूट के बटा एम, पेंडुलम रूट जी बटा एल, और पॉइसॉन्स रेशियो ज़ीरो से आधे तक।",
          "फ़्लूइड में सिर्फ़ बल्क मॉड्यूलस, बुलबुला फ़ोर गामा बटा आर, क़तरा टू गामा बटा आर, और तेज़ बहाव पर कम प्रेशर।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Share with your PHY101 class group",
  "say": "ये थे पचास सवाल। जहाँ ग़लती हुई, उस लेक्चर का समरी हैंडआउट से एक बार ज़रूर पढ़िए, ख़ास तौर पर फ़ॉर्मूले और उनके यूनिट्स। कमेंट में अपना स्कोर बताइए, और क्लास ग्रुप में भेज दीजिए। पेपर के लिए बहुत सी दुआएँ।"},
]
out = {"subject": "PHY101", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["PHY101 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "PHY101 Mid Term MCQs Solved | Physics | Virtual University",
                              "PHY101 Midterm Preparation: Top 50 Physics MCQs from Handouts Explained in Urdu | VU"],
                   "description": "PHY101 Physics midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer and the physics behind it. Covers dimensions, kinematics, vectors, derivatives, Newton's laws, friction, equilibrium, work, power, kinetic and potential energy, conservative forces, momentum, impulse, collisions, rotational kinematics, centripetal acceleration, centre of mass, moment of inertia, torque, angular momentum, equilibrium of rigid bodies, oscillations, pendulum, elasticity, stress and strain, Poisson's ratio, surface tension and Bernoulli's equation.",
                   "tags": ["phy101 midterm preparation", "phy101 mid term mcqs", "phy101 midterm solved mcqs", "phy101 important mcqs", "physics mcqs urdu", "phy101 handouts", "vu midterm preparation 2026", "newton laws mcqs"],
                   "hashtags": ["#PHY101Midterm", "#Physics"]}}
json.dump(out, open("subjects/PHY101/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
