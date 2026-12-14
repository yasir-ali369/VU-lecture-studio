"""Owner rule (2026-12-14): sound like a real teacher talking to students.

1. Common words in ENGLISH, the way Pakistani students actually speak
   ("ye bohat important hai", not "ye bohat aham hai"). english_words() swaps them in every narration line
   (render.build_beats calls it), so old and new scripts both follow the rule.
2. Talk to the students in between: a subscribe request, ask their score, a small break, share with a friend.
   engage_lines() gives a different, natural set per subject (picked by the subject code), used by the
   MID generators between sections.
"""
import re

# Devanagari Urdu word -> how students say it in English (Devanagari). Whole words only.
EN = {
    "अहम": "इम्पॉर्टेंट", "बहुत अहम": "बहुत इम्पॉर्टेंट", "सबसे अहम": "सबसे इम्पॉर्टेंट",
    "मिसाल": "एग्ज़ाम्पल", "मिसालें": "एग्ज़ाम्पल्स", "मिसालों": "एग्ज़ाम्पल्स",
    "फ़र्क़": "डिफ़रेंस", "तफ़सील": "डिटेल", "तफ़सीली": "डिटेल्ड",
    "मुतबादिल": "ऑल्टरनेटिव", "तजज़िया": "एनालिसिस", "तस्दीक़": "वेरिफ़िकेशन",
    "ज़ाविये": "एंगल", "ज़ाविया": "एंगल", "ज़ावियों": "एंगल्स",
    "मक़ासिद": "ऑब्जेक्टिव्स", "तरतीब": "सीक्वेंस", "मुताला": "स्टडी",
    "मालूमात": "इन्फ़ॉर्मेशन", "इस्तलाहात": "टर्म्स", "बुनियादी": "बेसिक",
    "ख़ुलासा": "समरी", "दोहराइए": "रिवाइज़ कीजिए", "दोहरा लीजिए": "रिवाइज़ कर लीजिए",
    "सलाहियत": "एबिलिटी", "मेयार": "स्टैंडर्ड", "मसला": "प्रॉब्लम", "मसले": "प्रॉब्लम्स",
}
_KEYS = sorted(EN, key=len, reverse=True)
_PAT = re.compile(r"(?<![ऀ-ॿ])(" + "|".join(map(re.escape, _KEYS)) + r")(?![ऀ-ॿ])")


def english_words(text):
    if not text:
        return text
    return _PAT.sub(lambda m: EN[m.group(1)], text)


# Mid-video lines: each a short, human remark. {code} = spoken subject code.
SUBSCRIBE = [
    "एक मिनट रुकिए। अगर अब तक ये वीडियो आपके काम आ रही है, तो चैनल सब्सक्राइब कर लीजिए, ताकि बाक़ी सब्जेक्ट्स की वीडियोज़ भी मिस न हों।",
    "छोटी सी रिक्वेस्ट, अगर ये क्वेश्चन्स हेल्पफ़ुल लग रहे हैं, तो वीडियो लाइक करें और चैनल सब्सक्राइब कर लें। बस इतना ही, चलिए आगे।",
    "वैसे जो लोग अभी तक सब्सक्राइब नहीं कर पाए, अभी कर लीजिए, फ़ाइनल की तैयारी की वीडियोज़ भी यहीं आएँगी।",
    "अगर आपको लग रहा है कि ऐसी वीडियो से टाइम बचता है, तो सब्सक्राइब का बटन दबा दीजिए, यही हमारी फ़ीस है।",
]
SCORE = [
    "अब तक कितने सही हुए? ईमानदारी से गिनिए, और कमेंट में लिखिए, मैं सारे कमेंट्स पढ़ता हूँ।",
    "आधा रास्ता हो गया। अगर पंद्रह बीस सही हैं तो आप बहुत अच्छा जा रहे हैं, कम हैं तो घबराइए नहीं, इसी लिए तो ये वीडियो है।",
    "रुकिए, अपने आप से पूछिए, पिछले हिस्से में कौन सा क्वेश्चन सबसे मुश्किल लगा? उसका नंबर कमेंट में लिख दीजिए।",
    "जिनके ज़्यादातर जवाब सही आ रहे हैं, शाबाश। और जो अटक रहे हैं, वो एक नोट बना लें, पेपर से पहले बस वही देख लेना।",
]
BREAK = [
    "चलिए, एक सेकंड पानी पी लीजिए, अगला हिस्सा भी उतना ही इम्पॉर्टेंट है।",
    "थोड़ा सा सांस ले लीजिए, ये आख़िरी हिस्सा है, और यहाँ से भी पेपर में अच्छे ख़ासे क्वेश्चन्स आते हैं।",
    "बस थोड़ा और, आख़िरी हिस्सा शुरू करते हैं। फ़ोकस बनाए रखिए।",
    "अगर नींद आ रही है तो एक मिनट उठ कर चल लीजिए, फिर वापस आइए, आख़िरी हिस्सा रह गया है।",
]
SHARE = [
    "और अगर आपका कोई क्लास फ़ेलो अभी तक तैयारी शुरू नहीं कर पाया, तो ये वीडियो उसे भेज दीजिए, उसकी दुआ आपको लगेगी।",
    "जिस वाट्सऐप ग्रुप में पेपर की बातें हो रही हैं, वहाँ ये लिंक शेयर कर दीजिए, सबका फ़ायदा होगा।",
]


def engage_lines(code):
    """Lines for the starts of sections 2, 3 and 4 (score, SUBSCRIBE = the video's centre, break) + one share line."""
    k = sum(map(ord, code))
    return [SCORE[(k // 3) % len(SCORE)], SUBSCRIBE[k % len(SUBSCRIBE)], BREAK[(k // 7) % len(BREAK)],
            SHARE[k % len(SHARE)]]


# Owner rule 2026-12-14 (2): EVERY video (lecture or prep) asks for a subscribe in the MIDDLE and again at the END,
# in a natural, varying way. render.build_beats calls ensure_subscribe() so no video can miss it.
MID_SUB = [
    "चलिए, आधा रास्ता तय हो गया। अगर अब तक बात समझ आ रही है, तो एक काम कीजिए, चैनल सब्सक्राइब कर लीजिए, ताकि अगली वीडियो आपसे मिस न हो।",
    "यहाँ एक सेकंड रुकते हैं। जो लोग अब तक साथ हैं, शुक्रिया। अगर वीडियो फ़ायदेमंद लग रही है तो सब्सक्राइब का बटन दबा दीजिए, फिर आगे चलते हैं।",
    "बीच में एक छोटी सी बात, अगर आपने अभी तक सब्सक्राइब नहीं किया, तो अभी कर लीजिए, आपकी एक क्लिक से और स्टूडेंट्स तक ये वीडियोज़ पहुँचती हैं।",
    "अच्छा, आधी वीडियो हो गई। कमेंट में बताइए अब तक कैसी लगी, और अगर पसंद आ रही है तो सब्सक्राइब ज़रूर कर लीजिए।",
    "थोड़ी देर का ब्रेक लेते हैं। अगर ये तरीक़ा आपको समझने में मदद दे रहा है, तो वीडियो लाइक कीजिए और चैनल सब्सक्राइब कर लीजिए। चलिए, आगे बढ़ते हैं।",
]
END_SUB = [
    "और हाँ, अगर अभी तक सब्सक्राइब नहीं किया, तो अभी कर लीजिए, बेल आइकन के साथ, ताकि अगली वीडियो सबसे पहले आप तक पहुँचे।",
    "आख़िर में बस इतना, वीडियो अच्छी लगी हो तो सब्सक्राइब कर लीजिए और कमेंट में बताइए अगला टॉपिक कौन सा चाहिए।",
    "चैनल को सब्सक्राइब कर लीजिए, और कोई सवाल हो तो कमेंट में पूछिए, मैं जवाब देने की पूरी कोशिश करता हूँ।",
    "अगर इस वीडियो से कुछ भी नया सीखा, तो सब्सक्राइब कर के सपोर्ट कीजिए, और अपने दोस्तों के साथ शेयर कर दीजिए।",
]
_SUB_WORD = "सब्सक्राइब"


def ensure_subscribe(beats, key):
    """Add a subscribe line near the middle (a slide start, never on an MCQ answer) and at the end, unless the
    script already has one there. key (e.g. 'CS621-W06') picks the wording so videos don't sound copied."""
    if not beats:
        return beats
    h = sum(ord(c) * (i + 1) for i, c in enumerate(key))
    lens = [len(b.get("say") or "") for b in beats]
    total = sum(lens) or 1
    starts, acc = [], 0
    for n in lens:
        starts.append(acc / total)
        acc += n
    middle = [i for i, f in enumerate(starts) if 0.35 <= f <= 0.65]
    if not any(_SUB_WORD in (beats[i].get("say") or "") for i in middle):
        cands = [i for i in middle if (i == 0 or beats[i]["slide"] != beats[i - 1]["slide"])
                 and beats[i]["draw"][0] not in ("mcq", "mcqp", "title", "outro", "summary")
                 and beats[i].get("say")]
        if cands:
            i = min(cands, key=lambda j: abs(starts[j] - 0.5))
            beats[i]["say"] = MID_SUB[h % len(MID_SUB)] + " " + beats[i]["say"]
    tail = [b for b in beats[-3:]]
    if not any(_SUB_WORD in (b.get("say") or "") for b in tail):
        last = max(i for i, b in enumerate(beats) if b.get("say"))
        beats[last]["say"] = beats[last]["say"] + " " + END_SUB[(h // 7) % len(END_SUB)]
    return beats
