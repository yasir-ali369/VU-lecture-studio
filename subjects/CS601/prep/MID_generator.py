"""CS601 Midterm preparation (Lectures 1-18): 50 most important MCQs from the handout.
Run from the repo root:  python subjects/CS601/prep/MID_generator.py  -> subjects/CS601/lectures/MID.json
Owner rules: no 'how this video works', never say 'blank', Urdu straight after the English question
(nothing announced in between), natural human narration (varied intros and answer lines)."""
import json, sys
from collections import Counter
sys.path.insert(0, "subjects/CS601/prep")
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
    (1, 4, "LECTURES 1-4", "Basics, Protocols & Standards", "components, terminology, protocol elements, de facto / de jure, standard bodies",
     "शुरुआत लेक्चर एक से चार से, डेटा कम्युनिकेशन की बुनियाद, प्रोटोकॉल्स और स्टैंडर्ड्स।"),
    (5, 7, "LECTURES 5-7", "Topologies, Modes & Networks", "mesh, star, tree, bus, ring, simplex/duplex, LAN/MAN/WAN, OSI layers",
     "अब लेक्चर पाँच से सात, टोपोलॉजीज़, ट्रांसमिशन मोड्स और नेटवर्क्स। यहाँ फ़ॉर्मूला वाले सवाल भी आते हैं।"),
    (8, 12, "LECTURES 8-12", "OSI Layers, TCP/IP & Signals", "layer functions, session checkpoints, TCP/IP, analog/digital, frequency, phase",
     "लेक्चर आठ से बारह, ओ एस आई की लेयर्स, टी सी पी आई पी, और सिग्नल्स।"),
    (13, 18, "LECTURES 13-18", "Bandwidth, Encoding & Modulation", "bandwidth, unipolar, RZ, Manchester, B8ZS/HDB3, PCM, Nyquist, QAM, FSK",
     "और आख़िरी हिस्सा, लेक्चर तेरह से अठारह, बैंडविड्थ, एनकोडिंग और मॉड्यूलेशन।"),
]

INTRO = ["सवाल नंबर {n}।", "अगला सवाल।", "नंबर {n}।", "ये वाला ध्यान से सुनिए।", "सवाल नंबर {n}, और ये काफ़ी आता है।",
         "चलिए अगला।", "नंबर {n} देखिए।", "अब ये सवाल।", "सवाल {n}।", "ये बहुत लोग ग़लत करते हैं, सवाल नंबर {n}।"]
REVEAL = ["सही जवाब है {l}, {o}।", "जवाब {l}, यानी {o}।", "यहाँ {o} सही है, ऑप्शन {l}।", "{o}, ऑप्शन {l}।",
          "इसका जवाब है {o}।", "ऑप्शन {l}, {o}।"]

slides = [
 {"type": "title", "heading": "CS601 Midterm Preparation", "sub": "50 Most Important MCQs • Lectures 1 to 18 • Explained in Urdu",
  "say": "डेटा कम्युनिकेशन का पेपर आ रहा है, तो सीधा काम पर। लेक्चर एक से अठारह तक, हैंडआउट से पचास सबसे अहम एम सी क्यूज़। टोपोलॉजीज़ और ओ एस आई से ले कर सिग्नल्स, एनकोडिंग और मॉड्यूलेशन तक, और जहाँ हिसाब है वहाँ हल भी।"},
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
   "5 components • protocol: syntax, semantics, timing • K×L vs K+L",
   "Mesh links n(n−1)/2 • tree: active hub = repeater • ring break → dual ring",
   "Simplex keyboard • half-duplex walkie-talkie • full-duplex telephone",
   "DL: frames, node-to-node • transport: port, whole message • session: checkpoints",
   "f = 1/T • 1/6 cycle = 60° • bandwidth = highest − lowest • Nyquist ≥ 2 × fmax",
   "B8ZS 8 zeros, HDB3 4 zeros • QAM in modern modems • FSK BW = baud + shift"],
  "say": ["पेपर से पहले ये एक बार दोहरा लीजिए। पाँच कम्पोनेंट्स, प्रोटोकॉल के सिंटैक्स, सिमैंटिक्स और टाइमिंग, और के गुणा एल बनाम के प्लस एल।",
          "मेश के लिंक्स एन गुणा एन माइनस वन बटा दो, ट्री का एक्टिव हब यानी रिपीटर, और रिंग टूटे तो डुअल रिंग।",
          "सिम्प्लेक्स कीबोर्ड, हाफ़ डुप्लेक्स वॉकी टॉकी, फ़ुल डुप्लेक्स टेलीफ़ोन।",
          "डेटा लिंक फ़्रेम्स और नोड टू नोड, ट्रांसपोर्ट पोर्ट एड्रेस और पूरा मैसेज, सेशन के चेकपॉइंट्स।",
          "फ़्रीक्वेंसी वन बटा टी, छठा हिस्सा साठ डिग्री, बैंडविड्थ ऊँची माइनस नीची, और सैम्पलिंग ऊँची फ़्रीक्वेंसी का दुगना।",
          "बी एट ज़ेड एस आठ ज़ीरोज़, एच डी बी थ्री चार, मॉडर्न मोडेम्स में क्यू ए एम, और एफ़ एस के की बैंडविड्थ बॉड जमा शिफ़्ट।"]},
 {"type": "outro", "heading": "All the best for your Midterm!", "next": "Comment your score out of 50 • Share with your CS601 class group",
  "say": "ये थे पचास सवाल। जहाँ ग़लती हुई, वो लेक्चर हैंडआउट से एक बार देखिए, ख़ास तौर पर फ़ॉर्मूले और उनकी मिसालें। कमेंट में अपना स्कोर बताइए और क्लास ग्रुप में शेयर कर दीजिए। पेपर के लिए बहुत सी दुआएँ।"},
]
out = {"subject": "CS601", "lecture": "MID", "title": "Midterm Preparation: 50 Most Important MCQs",
       "prep_range": "LECTURES 1-18", "mcq_count": 50, "slides": slides,
       "youtube": {"titles": ["CS601 Midterm Preparation 2026 | 50 Most Important MCQs (Lectures 1-18) with Answers in Urdu | VU",
                              "CS601 Mid Term MCQs Solved | Data Communication | Virtual University",
                              "CS601 Midterm Preparation: Top 50 Data Communication MCQs Explained in Urdu | VU"],
                   "description": "CS601 Data Communication midterm preparation: 50 most important MCQs from the official handout (Lectures 1 to 18), each explained in Urdu with the correct answer and the concept behind it, including solved numerical MCQs. Covers components and effectiveness of data communication, terminology, protocol elements, standards and standard bodies, line configuration, mesh, star, tree, bus and ring topologies, transmission modes, LAN, MAN and WAN, the OSI model and its layers, TCP/IP, analog and digital signals, frequency, period and phase, bandwidth, unipolar, RZ, Manchester and bipolar encoding, B8ZS and HDB3, PCM and the Nyquist theorem, bit rate and baud rate, ASK, FSK, PSK and QAM.",
                   "tags": ["cs601 midterm preparation", "cs601 mid term mcqs", "cs601 midterm solved mcqs", "cs601 important mcqs", "data communication mcqs", "cs601 handouts", "vu midterm preparation 2026", "osi model mcqs"],
                   "hashtags": ["#CS601Midterm", "#DataCommunication"]}}
json.dump(out, open("subjects/CS601/lectures/MID.json", "w"), ensure_ascii=False, indent=2)
print("ok", len(slides), "slides")
