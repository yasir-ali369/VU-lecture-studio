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
    """Three different lines for the starts of sections 2, 3 and 4 (subscribe, score, break) + one share line."""
    k = sum(map(ord, code))
    return [SUBSCRIBE[k % len(SUBSCRIBE)], SCORE[(k // 3) % len(SCORE)], BREAK[(k // 7) % len(BREAK)],
            SHARE[k % len(SHARE)]]
