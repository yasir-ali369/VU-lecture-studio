"""MGT502 Lecture 7: Attitudes at Work. Run from the repo root: python subjects/MGT502/scripts_src/L07_generator.py"""
import json
from pathlib import Path

H = "Lesson 7 › "


def P(text, say, detail=None):
    r = {"text": text, "say": say}
    if detail:
        r["detail"] = detail
    return r


def points(heading, chapter, hand, pts):
    return {"type": "points", "heading": heading, "chapter": chapter, "handout": H + hand, "points": pts}


def anim(preset, heading, chapter, hand, says, **kw):
    return {"type": "anim", "preset": preset, "heading": heading, "chapter": chapter, "handout": H + hand, **kw,
            "steps": [{"stage": i, "say": x} for i, x in enumerate(says)]}


def mcq(q, opts, ans, say, rev):
    return {"type": "mcq", "question": q, "options": opts, "answer": ans, "say": say, "reveal_say": rev}


S = [
    {"type": "title", "heading": "Attitudes at Work",
     "sub": "Attitude components • Dissonance • Job satisfaction • Exit, Voice, Loyalty, Neglect",
     "say": "सोचिए, मोहल्ले की एक ही बेकरी पर दो लड़के काम करते हैं। काम एक, तनख़्वाह एक। एक मुस्कुरा कर कस्टमर से बात करता है, दूसरा हर वक़्त घड़ी देखता रहता है। ये फ़र्क़ एटिट्यूड का है। आज यही समझेंगे कि एटिट्यूड बनता किन चीज़ों से है, और जॉब से ख़ुश या नाख़ुश होने का काम पर क्या असर पड़ता है।"},
    points("Your Handout: Lesson 7 Topics", "Lesson 7 Topics", "4 parts", [
        P("Values, rights and attitudes", "तो आज के लेसन में चार हिस्से हैं। शुरुआत वैल्यूज़ और राइट्स से, और फिर एटिट्यूड के तीन कॉम्पोनेंट्स।"),
        P("Three job attitudes: satisfaction, involvement, commitment", "फिर जॉब से जुड़े तीन एटिट्यूड्स, जिन पर सबसे ज़्यादा रिसर्च हुई है।"),
        P("Job satisfaction: measures, causes, outcomes", "उसके बाद सबसे बड़ा हिस्सा, जॉब सैटिस्फ़ैक्शन। इसे नापते कैसे हैं, और ये बढ़ती किस चीज़ से है।"),
        P("How employees express dissatisfaction", "और आख़िर में, जब कोई एम्प्लॉई ख़ुश न हो, तो वो क्या क्या कर सकता है।"),
    ]),
    points("Why Do Values Matter?", "Importance of Values", "Importance of Values", [
        P("Values are the foundation of attitudes and motivation", "पिछले लेक्चर में वैल्यूज़ पढ़ी थीं। मैनेजर को इनकी फ़िक्र क्यों हो? क्योंकि एटिट्यूड और मोटिवेशन इसी बुनियाद पर खड़े होते हैं।", "they influence our perceptions"),
        P("We enter organizations with ideas of right and wrong", "हम नौकरी के पहले दिन ख़ाली दिमाग़ ले कर नहीं आते। सही और ग़लत का अपना नक़्शा साथ लाते हैं, और कभी कभी इसी वजह से हमारा फ़ैसला पूरी तरह फ़ेयर नहीं रहता।", "this can cloud objectivity and rationality"),
        P("Values generally influence attitudes and behavior", "यानी वैल्यूज़ बिहेवियर को डायरेक्ट नहीं चलातीं, मगर एटिट्यूड के रास्ते असर ज़रूर डालती हैं।"),
        P("Managers watch attitudes: early warning of problems", "और एटिट्यूड मैनेजर के लिए गाड़ी की वॉर्निंग लाइट जैसा है। ख़ुश और कमिटेड लोग कम छुट्टी करते हैं, और कम छोड़ कर जाते हैं।", "satisfied, committed people: less turnover, less absence"),
    ]),
    {"type": "compare", "heading": "Rights: Legal vs Moral", "chapter": "Rights", "handout": H + "Rights",
     "left": {"title": "Legal rights", "items": ["Defined by a system of laws", "e.g. minimum wage"]},
     "right": {"title": "Moral rights", "items": ["Based on ethical standards", "Act freely, no interference"]},
     "say": ["अब एक छोटा सा टॉपिक, राइट्स। राइट का मतलब है किसी बंदे का जायज़ हक़ या दावा। जो हक़ क़ानून देता है, वो लीगल राइट है, जैसे कम से कम तनख़्वाह का क़ानून।",
             "और जो हक़ एथिक्स से आता है, वो मॉरल राइट है। इसका मक़सद ये है कि बंदा अपना काम आज़ादी से कर सके, और कोई बीच में दख़ल न दे।"]},
    {"type": "definition", "term": "Attitude", "chapter": "What Is an Attitude?", "handout": H + "Attitudes",
     "meaning": "A persistent tendency to feel and behave in a particular way toward some object.",
     "example": "Evaluative statements, favorable or unfavorable, about objects, people or events",
     "say": ["अच्छा, अब असल टॉपिक। एटिट्यूड का मतलब है किसी चीज़, बंदे या बात के बारे में एक टिका हुआ रुझान, कि हम कैसा महसूस करेंगे और कैसे पेश आएँगे।",
             "ये हमेशा किसी तरफ़ झुका होता है, फ़ेवरेबल या अनफ़ेवरेबल। मसलन, मुझे अपनी यूनिवर्सिटी पसंद है, ये एक फ़ेवरेबल एटिट्यूड है। और ध्यान दीजिए, एटिट्यूड एक्सपीरियंस से सीखा जाता है, पैदाइशी नहीं होता।"]},
    {"type": "flow", "heading": "Three Components of an Attitude", "chapter": "Three Components", "handout": H + "Attitudes",
     "steps": [
         {"label": "Cognition", "sub": "belief: \"Discrimination is wrong\"", "say": "देखिए, हैंडआउट एक ही एग्ज़ाम्पल से तीनों हिस्से समझाता है। पहला, कॉग्निशन, यानी यक़ीन या सोच। जैसे ये कहना कि डिस्क्रिमिनेशन ग़लत है।"},
         {"label": "Affect", "sub": "feeling: \"I don't like Jon\"", "say": "दूसरा, अफ़ेक्ट, यानी फ़ीलिंग। मुझे जॉन अच्छा नहीं लगता, क्योंकि वो सबको बराबर नहीं समझता। यहाँ सोच अब दिल तक पहुँच गई।"},
         {"label": "Behavior", "sub": "intention: \"I avoid Jon\"", "say": "और तीसरा, बिहेवियर, यानी एक ख़ास तरीक़े से पेश आने का इरादा। इसलिए मैं जॉन से दूर रहता हूँ।"}],
     "say_after": "पेपर के लिए एक बात पक्की कर लीजिए। जब हम आम बातचीत में एटिट्यूड कहते हैं, तो असल में हमारी मुराद अफ़ेक्ट वाला हिस्सा होता है, यानी फ़ीलिंग।"},
    {"type": "compare", "heading": "Values vs Attitudes", "chapter": "Values vs Attitudes", "handout": H + "Attitudes",
     "left": {"title": "Values", "items": ["More stable", "Broad ideas of right and wrong", "Lay the foundation"]},
     "right": {"title": "Attitudes", "items": ["Less stable, can be changed", "About a specific object or person", "Advertisements target these"]},
     "say": ["यहाँ स्टूडेंट्स अक्सर कन्फ़्यूज़ होते हैं। वैल्यूज़ और एटिट्यूड आपस में जुड़े हैं, लेकिन एक चीज़ नहीं हैं। वैल्यूज़ मज़बूत जड़ की तरह हैं, जल्दी नहीं हिलतीं।",
             "जबकि एटिट्यूड बदला जा सकता है। चाय का कोई नया ब्रांड आता है, आप कहते हैं हमें तो अपनी वाली पसंद है। फिर महीना भर उसका ऐड देखते हैं, और एक दिन वही पैकेट घर आ जाता है। कंपनी ने आपकी वैल्यू नहीं, आपका एटिट्यूड बदला।"]},
    anim("dissonance", "Cognitive Dissonance", "Cognitive Dissonance", "Overview", [
        "अब ज़रा ये सिचुएशन देखिए। एक सेल्समैन झूठ को बुरा समझता है, मगर दुकान पर उसे कमज़ोर चीज़ की तारीफ़ करनी पड़ती है। सोच एक तरफ़, काम दूसरी तरफ़। अंदर जो बेचैनी पैदा होती है, उसे कॉग्निटिव डिसोनेंस कहते हैं, और बंदा इसे कम करने की कोशिश करता है।",
        "लेकिन कभी ये प्रेशर ख़ुद कम हो जाता है। पहली सूरत, जब बंदे को लगे कि ये काम बाहर से थोपा गया है, और उसके बस में नहीं। वो कहता है, मालिक का ऑर्डर था, मैं क्या करता।",
        "दूसरी सूरत, जब रिवॉर्ड इतना बड़ा हो कि बेचैनी का हिसाब बराबर कर दे। जैसे तगड़ा कमीशन। इसी लिए हैंडआउट कहता है कि डिसोनेंस को मैनेज किया जा सकता है। आपके साथ ऐसा कब हुआ? सोचिए ज़रा।"],
        attitude="\"Lying is wrong\"", behavior="Praises a weak product"),
    anim("categories", "Three Job-Related Attitudes", "Types of Attitudes", "Types of attitudes", [
        "वैसे तो इंसान के हज़ारों एटिट्यूड्स हैं, मगर ओ बी की रिसर्च तीन पर टिकी है। पहला, जॉब सैटिस्फ़ैक्शन, यानी अपनी जॉब के बारे में आम एटिट्यूड। लोग जब एम्प्लॉई एटिट्यूड बोलते हैं, तो ज़्यादातर यही मुराद होता है।",
        "दूसरा, जॉब इन्वॉल्वमेंट। यहाँ बंदा अपनी जॉब को अपनी पहचान बना लेता है। जैसे वो दर्ज़ी, जो एक टाँका टेढ़ा हो जाए तो पूरी रात सो नहीं पाता। अच्छी परफ़ॉर्मेंस उसके लिए अपनी इज़्ज़त का मामला है। ऐसे लोग छुट्टी भी कम करते हैं, मगर याद रखिए, इन्वॉल्वमेंट से टर्नओवर का अंदाज़ा ज़्यादा पक्का होता है।",
        "और तीसरा, ऑर्गेनाइज़ेशनल कमिटमेंट। यहाँ रिश्ता जॉब से नहीं, पूरी कंपनी से है। बंदा उसके गोल्स को अपना समझता है, और उसका मेंबर बने रहना चाहता है।"],
        groups=[{"title": "Job satisfaction", "items": ["General attitude toward the job", "High = positive attitude", "Often called \"employee attitude\""]},
                {"title": "Job involvement", "items": ["Identifies with the job", "Performance = self-worth", "Predicts turnover better than absence"]},
                {"title": "Org. commitment", "items": ["Identifies with the organization", "Accepts its goals", "Wishes to remain a member"]}]),
    points("Organizational Commitment: Exam Points", "Commitment in Detail", "Organizational commitment", [
        P("Negative link with absenteeism and turnover", "अब कमिटमेंट के बारे में तीन बातें, जो एम सी क्यू में घुमा कर पूछी जाती हैं। पहली, रिश्ता नेगेटिव है। कमिटमेंट ऊपर, तो छुट्टियाँ और नौकरी छोड़ना नीचे।", "commitment up → both go down"),
        P("Better indicator of turnover than job satisfaction", "दूसरी, कौन छोड़ कर जाएगा, ये कमिटमेंट से बेहतर पता चलता है, सैटिस्फ़ैक्शन से नहीं। वजह ये है कि बंदा आज के काम से तंग हो सकता है, और फिर भी कंपनी से उसका दिल जुड़ा रहे।", "more global and more enduring response"),
        P("Today: occupational commitment matters more", "तीसरी, पुराने ज़माने में लोग एक ही कंपनी से रिटायर होते थे। अब लड़का हर दो साल बाद कंपनी बदलता है, मगर कहता है मैं डेवलपर हूँ। ये ऑक्यूपेशनल कमिटमेंट है, यानी पेशे से वफ़ादारी।", "the old unwritten loyalty contract is gone"),
    ]),
    {"type": "definition", "term": "Job Satisfaction", "chapter": "Job Satisfaction", "handout": H + "Job Satisfaction",
     "meaning": "The collection of feelings and beliefs people have about their current jobs.",
     "example": "Facets: work itself • pay • promotion • supervision • coworkers • conditions • security",
     "say": ["चलिए, अब जॉब सैटिस्फ़ैक्शन को खोल कर देखते हैं। ये अपनी मौजूदा जॉब के बारे में फ़ीलिंग्स और बिलीफ़्स का मजमूआ है। सादा सा हिसाब है, जितना सोचा था उतना या उससे ज़्यादा मिला, तो बंदा ख़ुश।",
             "ये भी मुमकिन है कि एक ही जॉब के कुछ हिस्से अच्छे लगें, और कुछ नहीं। दोस्त से पूछिए जॉब कैसी है? वो कहेगा, काम मज़ेदार है, साथी भी अच्छे हैं, बस सैलरी का मत पूछो।"]},
    points("Measuring Job Satisfaction", "Measuring Satisfaction", "Measuring Job Satisfaction", [
        P("Minnesota Satisfaction Questionnaire", "मगर किसी की ख़ुशी नापी कैसे जाए? इसके लिए तीन मशहूर स्केल्स हैं। एक, मिनेसोटा सैटिस्फ़ैक्शन क्वेश्चनेयर।"),
        P("Faces Scale", "दूसरा, फ़ेसेज़ स्केल। नाम से ही समझ आ गया होगा, मुस्कुराते और उदास चेहरे बने होते हैं, अपने मूड वाला चुन लीजिए। जैसे ऐप पर राइड के बाद स्माइली दबाते हैं।"),
        P("Job Descriptive Index (JDI)", "और तीसरा, जॉब डिस्क्रिप्टिव इंडेक्स। ये तीनों नाम याद कर लीजिए, शॉर्ट क्वेश्चन बनता है।"),
    ]),
    points("What Determines Job Satisfaction?", "Causes of Satisfaction", "What Determines Job Satisfaction?", [
        P("Mentally challenging work", "तो सैटिस्फ़ैक्शन आती किस चीज़ से है? छह वजहें हैं। सबसे पहले, ऐसा काम जिसमें दिमाग़ लगे। पूरा दिन सिर्फ़ फ़ोटोकॉपी करनी हो, तो कोई भी बोर हो जाएगा।"),
        P("Equitable rewards", "फिर इंसाफ़ वाला रिवॉर्ड। तकलीफ़ कम सैलरी से उतनी नहीं होती, जितनी ये जान कर कि साथ वाले को उसी काम के ज़्यादा मिल रहे हैं।"),
        P("Supportive working conditions", "माहौल भी साथ दे। जून की गर्मी में पंखा ही न चले, तो काम में दिल कहाँ से लगे?"),
        P("Supportive colleagues", "अच्छे साथी भी इसी लिस्ट में हैं, क्योंकि दिन का बड़ा हिस्सा उन्हीं के साथ गुज़रता है।"),
        P("Personality-job fit", "पर्सनैलिटी और जॉब का जोड़ भी देखिए। जिसे लोगों से बात करना पसंद हो, उसे अकेले कमरे में डेटा एंट्री पर बिठा दें, तो वो मुरझा जाएगा।"),
        P("Heredity / genes", "और हैरानी की बात, जीन्स भी। कुछ लोग नेचर से ही ख़ुश मिज़ाज होते हैं, जॉब कोई भी हो।"),
    ]),
    points("How Can a Manager Increase It?", "Increasing Satisfaction", "Measuring Job Satisfaction", [
        P("Place newcomers in satisfied groups", "अब फ़र्ज़ कीजिए आप मैनेजर हैं। नया लड़का आया है, उसे ऐसी टीम में बिठाइए जो अपनी जॉब से ख़ुश हो। शिकायतों वाली टेबल पर बिठाया, तो एक हफ़्ते में वो भी शिकायत करेगा।"),
        P("Improve the facets that matter to workers", "पता कीजिए कि लोगों के लिए क्या चीज़ इम्पॉर्टेंट है। किसी को टाइम की आसानी चाहिए, किसी को प्रमोशन। वही चीज़ बेहतर कीजिए।"),
        P("Assess satisfaction with scales, then act", "जो स्केल्स अभी पढ़े, उनसे लेवल चेक करते रहिए, और फिर कुछ कीजिए भी। सिर्फ़ फ़ॉर्म भरवा कर अलमारी में रख देना काफ़ी नहीं।"),
        P("It depends on THEIR perception, not yours", "और सबसे ज़रूरी बात, फ़ैसला वर्कर की नज़र से होगा, आपकी नज़र से नहीं। आपको ऑफ़िस शानदार लगता है, ठीक है, मगर उसे कैसा लगता है?"),
    ]),
    points("How Satisfied Are People?", "Are People Satisfied?", "How Satisfied Are People in Their Jobs?", [
        P("Developed countries: most people are satisfied", "ज़रा दुनिया का हाल भी देख लें। सर्वे बताते हैं कि डेवलप्ड मुल्कों में ज़्यादातर लोग अपनी जॉब से सैटिस्फ़ाइड हैं।"),
        P("But a decline since the early 1990s", "मगर नब्बे की दहाई से ये लेवल गिरने लगा। अमेरिका में तक़रीबन आठ परसेंट की कमी आई, और वो भी उस वक़्त जब इकोनॉमी ऊपर जा रही थी।", "US: nearly 8% drop in the 90s, despite growth"),
        P("Why? Heavier workloads, tighter deadlines", "ऐसा क्यों हुआ? एक वजह, काम का बोझ बढ़ गया और डेडलाइन्स टाइट हो गईं।"),
        P("Why? Less control over their work", "दूसरी वजह, लोगों को लगा कि अपने काम पर उनका कंट्रोल कम हो गया है। इसी लिए ज़्यादा सैटिस्फ़ाइड वो हैं जिनकी जॉब में स्किल, कंट्रोल और चैलेंज ज़्यादा है, और सैलरी भी।", "higher paid, higher skilled jobs: more satisfied"),
    ]),
    {"type": "compare", "heading": "Satisfaction and Productivity", "chapter": "Satisfaction and Productivity", "handout": H + "Effect on Performance",
     "left": {"title": "Individual level", "items": ["Happy is not always productive", "Productivity → satisfaction"]},
     "right": {"title": "Organization level", "items": ["More satisfied workforce", "→ more productive organization"]},
     "say": ["अब एक सवाल आपसे। क्या ख़ुश वर्कर हमेशा ज़्यादा काम करता है? दिल कहता है हाँ, मगर रिसर्च कहती है ज़रूरी नहीं। एक बंदे के लेवल पर बात उल्टी निकलती है, पहले अच्छा काम होता है, फिर उससे ख़ुशी मिलती है। जैसे टेस्ट में अच्छे नंबर आ जाएँ, तो वो सब्जेक्ट भी अच्छा लगने लगता है।",
             "लेकिन जब पूरे ऑर्गेनाइज़ेशन को देखें, तो तस्वीर बदल जाती है। जिस कंपनी के लोग कुल मिला कर ज़्यादा सैटिस्फ़ाइड हैं, वो कंपनी ज़्यादा प्रोडक्टिव भी है। पेपर में देखिए कि सवाल इंडिविजुअल का है या ऑर्गेनाइज़ेशन का।"]},
    anim("satisfaction_links", "Satisfaction, Absenteeism and Turnover", "Absenteeism and Turnover", "Effect on Performance", [
        "ये ग्राफ़ देखिए। सैटिस्फ़ैक्शन ऊपर जाती है, तो एब्सेंटीज़्म, यानी ग़ैर हाज़िरी, नीचे आती है। मगर थोड़ी सी। क्योंकि ख़ुश बंदा भी कभी कभी छुट्टी कर लेता है, ख़ास तौर पर जिस दिन पाकिस्तान और इंडिया का मैच हो।",
        "अब टर्नओवर, यानी नौकरी छोड़ना। ये भी नीचे आता है, और यहाँ रिश्ता ज़्यादा मज़बूत है। फिर भी नाख़ुश बंदा फ़ौरन नहीं छोड़ता। वो देखता है मार्केट में जॉब्स हैं या नहीं, और यहाँ कितने साल गुज़ार चुका है। उसकी अपनी परफ़ॉर्मेंस का लेवल भी इस रिश्ते पर असर डालता है।"]),
    points("Two More Outcomes", "Citizenship and Customers", "Job Satisfaction and Customer Satisfaction", [
        P("Citizenship behavior: doing extra, by choice", "सैटिस्फ़ैक्शन के दो फ़ायदे और हैं। एक, सिटिज़नशिप बिहेवियर। यानी वो काम जो ड्यूटी में लिखा नहीं, बंदा फिर भी करता है। जैसे छुट्टी के वक़्त रुक कर नए साथी को सिस्टम समझा देना।"),
        P("Satisfied employees → satisfied, loyal customers", "दूसरा, कस्टमर भी ख़ुश रहता है। बैंक के काउंटर पर बैठा बंदा नर्मी से बात करे, तो आप अगली बार भी उसी ब्रांच जाते हैं।", "friendly, upbeat, responsive front-line staff"),
        P("Rude customers → dissatisfied employees", "और ये असर उल्टा भी चलता है। रोज़ बदतमीज़ कस्टमर्स झेलने पड़ें, तो अच्छे से अच्छा एम्प्लॉई भी तंग आ जाता है। तो अगली बार हेल्पलाइन वाले से ज़रा प्यार से बात कीजिएगा।"),
    ]),
    anim("evln_matrix", "How Employees Express Dissatisfaction", "Exit, Voice, Loyalty, Neglect", "How Employees Can Express Dissatisfaction", [
        "अब लेसन का सबसे मशहूर हिस्सा। फ़र्ज़ कीजिए एक स्कूल में टीचर्स की सैलरी तीन महीने से लेट है, और चार टीचर्स चार अलग रास्ते चुनते हैं। पहली टीचर नई जॉब ढूँढती हैं और रिज़ाइन कर देती हैं। ये एग्ज़िट है, एक्टिव है, मगर डिस्ट्रक्टिव।",
        "दूसरे टीचर प्रिंसिपल के पास जाते हैं, बात करते हैं, और हल भी बताते हैं। ये वॉइस है, यानी आवाज़ उठाना। एक्टिव भी, और कंस्ट्रक्टिव भी।",
        "तीसरी टीचर कहती हैं, स्कूल अच्छा है, अल्लाह बेहतर करेगा, मैनेजमेंट सही फ़ैसला करेगी। कोई बाहर वाला बुराई करे तो स्कूल का साथ देती हैं। ये लॉयल्टी है। पैसिव है, मगर उम्मीद के साथ।",
        "और चौथे साहब कुछ नहीं कहते, बस लेट आने लगते हैं, छुट्टियाँ बढ़ जाती हैं, कॉपियाँ बिना देखे चेक होती हैं। ये नेगलेक्ट है। पैसिव भी और डिस्ट्रक्टिव भी।",
        "यूँ याद रखिए। वॉइस और लॉयल्टी हालात बेहतर कर सकते हैं। एग्ज़िट और नेगलेक्ट परफ़ॉर्मेंस को नुक़सान देते हैं, यानी प्रोडक्टिविटी, एब्सेंटीज़्म और टर्नओवर। इसी से समझ आता है कि यूनियन वाले वर्कर्स नाख़ुश हो कर भी जॉब क्यों नहीं छोड़ते, उनके पास वॉइस का रास्ता होता है।"]),
    mcq("\"I don't like Jon because he discriminates.\" Which component of attitude is this?",
        ["Cognitive", "Affective", "Behavioral", "Instrumental"], 1,
        "अब कॉपी पेंसिल उठाइए, पाँच सवाल हल करते हैं। मुझे जॉन पसंद नहीं, क्योंकि वो डिस्क्रिमिनेट करता है। ये एटिट्यूड का कौन सा कॉम्पोनेंट हुआ?",
        "यहाँ बी सही है, अफ़ेक्टिव। पसंद या नापसंद फ़ीलिंग है। अगर कहा होता कि मैं जॉन से दूर रहता हूँ, तो वो बिहेवियरल होता।"),
    mcq("Identifying with the job and seeing performance as important to self-worth is:",
        ["Job satisfaction", "Organizational commitment", "Job involvement", "Occupational commitment"], 2,
        "अगला देखिए। बंदा जॉब को अपनी पहचान समझे, और परफ़ॉर्मेंस को अपनी इज़्ज़त। इसे क्या नाम देंगे?",
        "ये ऑप्शन सी है, जॉब इन्वॉल्वमेंट। वो दर्ज़ी याद है न, जिसकी टेढ़े टाँके पर नींद उड़ जाती थी?"),
    mcq("Which is the better indicator of turnover?",
        ["Organizational commitment", "Job satisfaction", "Pay level", "Faces Scale score"], 0,
        "तीसरे पर आते हैं। कौन जॉब छोड़ेगा, इसका बेहतर अंदाज़ा किस चीज़ से होता है?",
        "इसमें ए ठीक है, ऑर्गेनाइज़ेशनल कमिटमेंट। बहुत से लोग जल्दी में सैटिस्फ़ैक्शन पर टिक लगा देते हैं, आप ये ग़लती मत कीजिएगा।"),
    mcq("Passively but optimistically waiting for conditions to improve is called:",
        ["Exit", "Voice", "Neglect", "Loyalty"], 3,
        "अब चौथे की बारी। चुपचाप, मगर अच्छी उम्मीद के साथ हालात ठीक होने का इंतज़ार करना क्या कहलाता है?",
        "सही है डी, लॉयल्टी। असल लफ़्ज़ है उम्मीद। उम्मीद निकाल दें और काम बिगड़ने दें, तो वही चीज़ नेगलेक्ट बन जाती है।"),
    mcq("At the individual level, the evidence suggests that:",
        ["Satisfaction always causes productivity", "Productivity is likely to lead to satisfaction",
         "The two are the same thing", "Satisfaction raises turnover"], 1,
        "और ये रहा आख़िरी, ज़रा सँभल कर। एक इंडिविजुअल के लेवल पर रिसर्च क्या बताती है?",
        "इसका जवाब बी बनता है। पहले अच्छा काम, फिर उससे सैटिस्फ़ैक्शन। पाँच में से कितने ठीक हुए? नीचे कमेंट में बता दीजिए।"),
    {"type": "summary", "heading": "Quick Revision", "chapter": "Quick Revision",
     "points": ["Attitude = cognition + affect + behavior • less stable than values",
                "Dissonance eases if imposed from outside or well rewarded",
                "Three attitudes: satisfaction, involvement, commitment",
                "Measures: Minnesota (MSQ), Faces Scale, JDI",
                "Satisfaction up → absence down, turnover down more",
                "Exit, Voice, Loyalty, Neglect"],
     "say": ["पेपर से एक रात पहले बस ये छह लाइनें देख लीजिएगा। एटिट्यूड में सोच, फ़ीलिंग और बिहेवियर, और ये वैल्यूज़ से जल्दी बदलता है।",
             "डिसोनेंस का प्रेशर घटता है, जब काम बाहर से थोपा गया हो, या रिवॉर्ड बड़ा हो।",
             "जॉब के तीन एटिट्यूड्स, सैटिस्फ़ैक्शन, इन्वॉल्वमेंट और कमिटमेंट।",
             "नापने के तीन स्केल्स, मिनेसोटा, फ़ेसेज़ और जॉब डिस्क्रिप्टिव इंडेक्स।",
             "सैटिस्फ़ैक्शन बढ़े तो छुट्टियाँ थोड़ी घटती हैं, और जॉब छोड़ना उससे ज़्यादा घटता है।",
             "और नाख़ुश वर्कर के चार रास्ते, एग्ज़िट, वॉइस, लॉयल्टी और नेगलेक्ट।"]},
    {"type": "outro", "heading": "Lecture 7 Complete!", "next": "Lecture 8: Personality",
     "say": "जाते जाते एक मज़े का काम। पिछली बार जब आप किसी बात से नाराज़ थे, घर में, हॉस्टल में या जॉब पर, तो आपने एग्ज़िट चुना था, वॉइस, लॉयल्टी या नेगलेक्ट? कमेंट में एक लफ़्ज़ लिख दीजिए। अगली मुलाक़ात पर्सनैलिटी पर होगी, यानी हम सब एक दूसरे से इतने अलग क्यों हैं।"},
]

L = {"subject": "MGT502", "lecture": 7, "title": "Attitudes at Work", "thumb_title": "Attitudes & Job Satisfaction",
     "youtube": {
         "titles": ["MGT502 Lecture 7 in Urdu | Attitudes at Work, Job Satisfaction & Cognitive Dissonance | VU",
                    "MGT502 Lecture 7 | Exit, Voice, Loyalty, Neglect & Job Satisfaction | Virtual University",
                    "MGT502 Short Lecture 7: Attitudes at Work Explained in Easy Urdu | VU"],
         "description": "Easy Urdu explanation of MGT502 Lecture 7: Attitudes at Work. Importance of values, legal and moral rights, what an attitude is and its three components (cognition, affect, behavior), values vs attitudes, cognitive dissonance, job satisfaction, job involvement and organizational commitment, measuring job satisfaction (Minnesota Satisfaction Questionnaire, Faces Scale, Job Descriptive Index), what determines job satisfaction, its effect on productivity, absenteeism, turnover and customers, and the four responses to dissatisfaction: exit, voice, loyalty and neglect.",
         "tags": ["mgt502 lecture 7", "attitudes at work", "job satisfaction", "components of attitude", "cognitive dissonance",
                  "exit voice loyalty neglect", "job involvement", "organizational commitment", "job descriptive index"],
         "hashtags": ["#MGT502", "#OrganizationalBehaviour", "#JobSatisfaction"]},
     "slides": S}
Path("subjects/MGT502/lectures/L07.json").write_text(json.dumps(L, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
