"""MGT502 Lecture 5 script. Run from repo root -> subjects/MGT502/lectures/L05.json
Owner rules (permanent): easy-word openings, clear short sentences, talk with students, fresh wording,
Pakistani students' real-life examples, steady voice, solid pre-render QA (tools/preqa.py)."""
import json
H = lambda t: f"Lesson 5 › {t}"
S = []
S.append({"type": "title", "heading": "Individual Differences: Abilities and Performance",
 "sub": "Globalization • Diversity • Technology • Ethics • Ability • Learning • Shaping Behavior",
 "say": "आपने देखा होगा, गुजरांवाला की कोई फ़ैक्ट्री अपने पंखे दुबई और अफ़्रीका तक बेचती है। जब कोई कंपनी मुल्क से बाहर निकलती है, तो उसके लोगों का बिहेवियर भी नई चुनौतियों से गुज़रता है। आज इसी पर बात होगी, और फिर ये कि इंसान सीखता कैसे है, और मैनेजर किसी का बिहेवियर कैसे बदलता है।"})
S.append({"type": "points", "heading": "Your Handout: Lesson 5 Topics", "chapter": "Lesson 5 Topics", "handout": "Lesson 5 • 4 parts",
 "points": [
  {"text": "Global organizations and their challenges", "say": "हैंडआउट का लेसन फ़ाइव खोल लीजिए। पहले ग्लोबल ऑर्गेनाइज़ेशन्स और उनकी चुनौतियाँ।"},
  {"text": "Diversity, technology and ethics", "say": "फिर तीन बड़े चैलेंज, डाइवर्सिटी, टेक्नोलॉजी और एथिक्स।"},
  {"text": "Ability, emotional intelligence and performance", "say": "फिर एबिलिटी, इमोशनल इंटेलिजेंस, और परफ़ॉर्मेंस का फ़ॉर्मूला।"},
  {"text": "Learning and methods of shaping behavior", "say": "और आख़िर में लर्निंग, और बिहेवियर को शेप करने के चार तरीक़े। ये आख़िरी हिस्सा पेपर के लिए सबसे अहम है।"}]})
S.append({"type": "definition", "term": "Global Organization", "chapter": "Global Organizations", "handout": H("Overview"),
 "meaning": "An organization that produces or sells goods or services in more than one country.",
 "example": "Controlled through exporting, licensing, joint ventures or wholly owned foreign subsidiaries.",
 "say": "तो पहली डेफ़िनिशन। ग्लोबल ऑर्गेनाइज़ेशन वो है जो एक से ज़्यादा मुल्कों में चीज़ें बनाती या बेचती है। बाहर का काम संभालने के चार तरीक़े हैं, एक्सपोर्टिंग, लाइसेंसिंग, जॉइंट वेंचर, और पूरी तरह अपनी फ़ॉरेन सब्सिडियरी। और ग्लोबल लर्निंग का मतलब है, दुनिया भर के सप्लायर्स, डिस्ट्रीब्यूटर्स और कस्टमर्स को संभालना सीखना।"})
S.append({"type": "points", "heading": "Why Go Global, and What Changes?", "chapter": "Implications of Globalization", "handout": H("Implications of globalization"),
 "points": [
  {"text": "Why: cheaper inputs, expertise, customers", "detail": "Cheaper labor and raw material, foreign expertise, new customers",
   "say": "अब सवाल ये कि कंपनियाँ बाहर जाती क्यों हैं? सस्ती लेबर और सस्ता कच्चा माल, दूसरे मुल्कों की महारत, जैसे इटली का डिज़ाइन या जर्मनी की इंजीनियरिंग, और सबसे बढ़ कर, नए कस्टमर्स।"},
  {"text": "New organizational structures • different forms of communication",
   "say": "लेकिन इसके असरात भी हैं। नए ऑर्गेनाइज़ेशनल स्ट्रक्चर बनते हैं, और बात चीत के तरीक़े बदल जाते हैं।"},
  {"text": "More competition, change, mergers, downsizing, stress",
   "say": "मुक़ाबला बढ़ता है, मर्जर्स और डाउनसाइज़िंग होती है, और स्ट्रेस भी।"},
  {"text": "More sensitivity to cultural differences", "detail": "National culture = economic, political and social values of a nation",
   "say": "और कल्चर का फ़र्क़ समझना ज़रूरी हो जाता है। नेशनल कल्चर किसी मुल्क की इकोनॉमिक, पॉलिटिकल और सोशल वैल्यूज़ का सेट है। हैंडआउट की मिसाल, अमेरिकन इंडिविजुअलिस्टिक होते हैं, और जापानी कलेक्टिविस्ट, यानी ग्रुप को आगे रखते हैं।"}]})
S.append({"type": "anim", "preset": "categories", "heading": "Global Strategies and Structures", "chapter": "Global Strategies", "handout": H("Overview (strategies and structures)"),
 "groups": [{"title": "International strategy", "items": ["International divisional structure"]},
            {"title": "Transnational strategy", "items": ["Global matrix structure", "Needs the strongest global culture"]}],
 "steps": [{"stage": 0, "say": "ग्लोबल बनने के लिए हर स्ट्रैटेजी के साथ एक स्ट्रक्चर जुड़ा होता है। हैंडआउट दो मिसालें देता है। पहली, इंटरनेशनल स्ट्रैटेजी, जिसके साथ इंटरनेशनल डिविज़नल स्ट्रक्चर आता है।"},
           {"stage": 1, "say": "और दूसरी, ट्रांसनेशनल स्ट्रैटेजी, जिसके साथ ग्लोबल मैट्रिक्स स्ट्रक्चर। उसूल ये है, स्ट्रैटेजी जितनी पेचीदा, स्ट्रक्चर को उतना जोड़ना पड़ता है, और ग्लोबल कल्चर उतना मज़बूत चाहिए। और बाहर जाने वाले मैनेजर्स, जिन्हें एक्सपैट्रिएट कहते हैं, अपना स्टाइल वहाँ के कल्चर के मुताबिक़ बदलते हैं।"}]})
S.append({"type": "points", "heading": "Managing a Diverse Workforce", "chapter": "Workforce Diversity", "handout": H("Managing a Diverse Workforce"),
 "points": [
  {"text": "Diversity: many backgrounds", "detail": "Age, gender, race, ethnicity, religion, socioeconomic background",
   "say": "अब डाइवर्सिटी। आज के दफ़्तर में हर उम्र, हर इलाक़े, हर बैकग्राउंड के लोग साथ काम करते हैं। किसी कॉल सेंटर में देखिए, कोई कराची से, कोई गिलगित से, कोई मुल्तान से, सबकी सोच और तजुर्बा अलग।"},
  {"text": "Three challenges for managers", "detail": "Fairness and justice • decision making and performance • flexibility",
   "say": "हैंडआउट के मुताबिक़ इससे मैनेजर्स को तीन चैलेंज मिलते हैं। सबके साथ इंसाफ़, फ़ैसले और परफ़ॉर्मेंस, और लचक।"},
  {"text": "Why diversity is growing", "detail": "Demographics, competition, international business, more women at work",
   "say": "डाइवर्सिटी बढ़ने की वजहें, बदलती आबादी, मुक़ाबला, इंटरनेशनल बिज़नेस, और ज़्यादा ख़वातीन का काम पर आना।"},
  {"text": "How firms adjust", "detail": "Cultural awareness • family-friendly policies • empowerment",
   "say": "और कंपनियाँ इसके साथ तीन तरीक़ों से चलती हैं, कल्चरल अवेयरनेस, फ़ैमिली फ़्रेंडली पॉलिसीज़, और एम्पावरमेंट।"}]})
S.append({"type": "compare", "heading": "Technology vs Ethics", "chapter": "Technology and Ethics", "handout": H("Technology, Ethics"),
 "left": {"title": "Technology", "items": ["How inputs become outputs", "Quality management raises stress", "Reengineering removes jobs", "Mass customization needs new skills"]},
 "right": {"title": "Ethics", "items": ["Moral principles: right or wrong", "Rules, beliefs and values", "Social responsibility", "Code of conduct"]},
 "say": ["अब टेक्नोलॉजी। हैंडआउट कहता है, टेक्नोलॉजी वो तरीक़ा है जिससे इनपुट आउटपुट बनता है। मशीनें इंसानी लेबर की जगह ले रही हैं, कुछ जॉब्स ख़त्म होती हैं, और बाक़ी लोगों को नई स्किल्स सीखनी पड़ती हैं। बैंक में ए टी एम आने के बाद कैशियर्स का काम ही बदल गया।",
         "और एथिक्स, यानी अख़लाक़ी उसूल जो बताते हैं क्या सही है और क्या ग़लत। ऑर्गेनाइज़ेशन की एथिक्स उसके रूल्स, बिलीफ़्स और वैल्यूज़ हैं। इसी से सोशल रिस्पॉन्सिबिलिटी आती है, और हर ऑर्गेनाइज़ेशन को एक कोड ऑफ़ कंडक्ट चाहिए। एथिकल उलझनें छह रिश्तों में आती हैं, बॉस, मातहत, कस्टमर, कॉम्पिटीटर, सप्लायर और रेगुलेटर।"]})
S.append({"type": "anim", "preset": "categories", "heading": "Ability: Intellectual and Physical", "chapter": "Intellectual and Physical Ability", "handout": H("Ability"),
 "groups": [{"title": "Intellectual abilities", "items": ["Number aptitude", "Verbal comprehension", "Perceptual speed", "Inductive / deductive reasoning", "Spatial visualization", "Memory"]},
            {"title": "Physical ability", "items": ["Motor skills (11 types)", "Physical skills (9 types)", "Strength, stamina, flexibility"]}],
 "steps": [{"stage": 0, "say": "चलिए एबिलिटी पर आते हैं, यानी किसी काम को करने की ज़हनी और जिस्मानी सलाहियत। ज़हनी एबिलिटीज़ में नंबर्स की समझ, बात समझना, तेज़ी से देखना पहचानना, रीज़निंग, नक़्शा ज़हन में बनाना, और याददाश्त। जैसे पेपर में मैथ के सवाल नंबर एप्टीट्यूड हैं, और इंग्लिश का पैसेज वर्बल कॉम्प्रिहेंशन।"},
           {"stage": 1, "say": "और फ़िज़िकल एबिलिटी, यानी ताक़त और स्टैमिना वाले काम। फ़्लीशमैन के मुताबिक़ ग्यारह तरह की मोटर स्किल्स हैं, और नौ तरह की फ़िज़िकल स्किल्स। गोदाम में बोरियाँ उठाने वाले के लिए ये सबसे अहम है।"}]})
S.append({"type": "definition", "term": "Emotional Intelligence", "chapter": "Emotional Intelligence", "handout": H("Emotional intelligence"),
 "meaning": "The ability to understand and manage one's own feelings and emotions and the feelings and emotions of others.",
 "example": "Important for managers and leaders; low emotional intelligence may hurt performance.",
 "say": "अब इमोशनल इंटेलिजेंस। अपने और दूसरों के जज़्बात समझना और उन्हें संभालना। सोचिए, कोई कस्टमर गुस्से में दुकान पर आया, जो सेल्समैन ठंडे दिमाग़ से उसकी बात सुन ले, उसकी इमोशनल इंटेलिजेंस अच्छी है। ये मैनेजर्स और लीडर्स के लिए ख़ास ज़रूरी है।"})
S.append({"type": "flow", "heading": "Why Do We Care? The Performance Formula", "chapter": "Performance Formula", "handout": H("Why Do We Care?"),
 "steps": [{"label": "Ability", "sub": "can do it", "say": "अब एक बहुत आसान फ़ॉर्मूला, परफ़ॉर्मेंस तीन चीज़ों का फ़ंक्शन है। पहली, एबिलिटी, यानी बंदा कर सकता है।"},
           {"label": "Motivation", "sub": "wants to do it", "say": "दूसरी, मोटिवेशन, यानी करना चाहता है।"},
           {"label": "Opportunity", "sub": "gets the chance", "say": "और तीसरी, ऑपर्च्युनिटी, यानी उसे मौक़ा मिलता है। एक अच्छा बॉलर जिसे टीम में खिलाया ही न जाए, वो विकेट कैसे लेगा?"},
           {"label": "Performance", "sub": "f(A, M, O)", "say": "तो परफ़ॉर्मेंस बराबर है फ़ंक्शन ऑफ़ एबिलिटी, मोटिवेशन और ऑपर्च्युनिटी। और मैनेजर एबिलिटी को जॉब से तीन तरीक़ों से मिलाता है, सेलेक्शन, प्लेसमेंट और ट्रेनिंग।"}]})
S.append({"type": "definition", "term": "Learning", "chapter": "Learning", "handout": H("Learning"),
 "meaning": "A relatively permanent change in behavior occurring as a result of experience.",
 "example": "Three key elements: permanent • change • through practice. A temporary change is not learning.",
 "say": "अब लर्निंग की डेफ़िनिशन, जो पेपर में बार बार आती है। लर्निंग बिहेवियर में ऐसी तब्दीली है जो काफ़ी हद तक पक्की हो, और तजुर्बे से आए। तीन अल्फ़ाज़ याद रखिए, परमानेंट, चेंज, और प्रैक्टिस। साइकिल चलाना एक बार सीख लिया तो सालों बाद भी आती है, ये लर्निंग है। रात को रट कर सुबह भूल गए, वो लर्निंग नहीं। दो थ्योरीज़ इसे समझाती हैं, ऑपरेंट कंडीशनिंग और सोशल लर्निंग थ्योरी।"})
S.append({"type": "compare", "heading": "Positive vs Negative Reinforcement", "chapter": "Reinforcement", "handout": H("Methods of Shaping Behavior"),
 "left": {"title": "Positive reinforcement", "items": ["Adds a positive consequence", "Pay, bonus, promotion, praise", "Behavior increases"]},
 "right": {"title": "Negative reinforcement", "items": ["Removes a negative consequence", "Nagging stops when work is done", "Behavior increases"]},
 "say": ["अब बिहेवियर को शेप करने के तरीक़े। रीइनफ़ोर्समेंट वो अमल है जो चाहे गए बिहेवियर के दोबारा होने का इमकान बढ़ाता है। पहले बिहेवियर ठीक से चुनना ज़रूरी है। पॉज़िटिव रीइनफ़ोर्समेंट में अच्छा काम करने पर कुछ अच्छा दिया जाता है, जैसे बोनस, प्रमोशन, या बस तारीफ़। अब्बू ने कहा था, अच्छे नंबर आए तो नया फ़ोन, बस यही है।",
         "और नेगेटिव रीइनफ़ोर्समेंट में कोई बुरी चीज़ हटा दी जाती है। अम्मी कमरा साफ़ करने को बार बार टोकती रहें, और कमरा साफ़ होते ही टोकना बंद, ये नेगेटिव रीइनफ़ोर्समेंट है। ध्यान दीजिए, दोनों बिहेवियर को बढ़ाते हैं।"]})
S.append({"type": "compare", "heading": "Extinction vs Punishment", "chapter": "Extinction and Punishment", "handout": H("Extinction, Punishment"),
 "left": {"title": "Extinction", "items": ["Remove the reinforcer", "Behavior slowly fades", "Takes time"]},
 "right": {"title": "Punishment", "items": ["Add a negative consequence", "Behavior decreases quickly", "Not the same as negative reinforcement"]},
 "say": ["अब बिहेवियर घटाने के दो तरीक़े। एक्सटिंक्शन में जो चीज़ ग़लत बिहेवियर को हवा दे रही थी, उसे हटा देते हैं। क्लास में कोई लड़का बार बार चुटकुले सुनाता है क्योंकि सब हँसते हैं, सब हँसना छोड़ दें तो वो ख़ुद रुक जाएगा। लेकिन इसमें वक़्त लगता है।",
         "और जब फ़ौरन रोकना हो तो पनिशमेंट, यानी ग़लत बिहेवियर पर कोई बुरा नतीजा देना, जैसे लेट आने पर फ़ाइन। सबसे अहम फ़र्क़, पनिशमेंट बिहेवियर घटाती है, जबकि नेगेटिव रीइनफ़ोर्समेंट बढ़ाती है। ये एम सी क्यू में ज़रूर आता है।"]})
MC = [
 ("A global organization is one that:", ["Has more than 1000 employees", "Produces or sells in more than one country", "Is listed on a stock exchange", "Has a foreign CEO"], 1,
  "चलिए, अब छोटा सा क्विज़। ग्लोबल ऑर्गेनाइज़ेशन किसे कहते हैं?",
  "अच्छा तो जवाब बी, जो एक से ज़्यादा मुल्कों में बनाए या बेचे।"),
 ("The transnational strategy is associated with which structure?", ["International divisional structure", "Functional structure", "Global matrix structure", "Simple structure"], 2,
  "अगला सवाल। ट्रांसनेशनल स्ट्रैटेजी के साथ कौन सा स्ट्रक्चर आता है?",
  "सही जवाब सी, ग्लोबल मैट्रिक्स स्ट्रक्चर।"),
 ("Performance is a function of:", ["Age, gender and tenure", "Ability, motivation and opportunity", "Pay, bonus and promotion", "Selection, placement and training"], 1,
  "अब बताइए, परफ़ॉर्मेंस किन तीन चीज़ों का फ़ंक्शन है?",
  "बिल्कुल, बी, एबिलिटी, मोटिवेशन और ऑपर्च्युनिटी।"),
 ("Which is NOT a key element of the definition of learning?", ["Permanent", "Change", "Practice", "Punishment"], 3,
  "थोड़ा ध्यान से। लर्निंग की डेफ़िनिशन में कौन सा अहम लफ़्ज़ नहीं है?",
  "जी हाँ, डी, पनिशमेंट। तीन अल्फ़ाज़ हैं, परमानेंट, चेंज और प्रैक्टिस।"),
 ("A manager stops nagging once the worker does the task correctly. This is:", ["Positive reinforcement", "Negative reinforcement", "Punishment", "Extinction"], 1,
  "ये वाला मज़ेदार है। मैनेजर टोकना तब बंद करता है जब वर्कर काम ठीक कर दे। ये क्या है?",
  "तो जवाब बी, नेगेटिव रीइनफ़ोर्समेंट, क्योंकि बुरी चीज़ हटी और बिहेवियर बढ़ा।"),
 ("Removing the reinforcer so that an undesired behavior slowly fades is called:", ["Punishment", "Positive reinforcement", "Extinction", "Shaping"], 2,
  "और आख़िरी सवाल। ग़लत बिहेवियर को हवा देने वाली चीज़ हटा दी जाए और वो आहिस्ता ख़त्म हो जाए, इसे क्या कहते हैं?",
  "देखिए, जवाब सी, एक्सटिंक्शन। कितने सही हुए? अपना स्कोर कमेंट में लिखिए।"),
]
for q, o, a, s, r in MC:
    S.append({"type": "mcq", "question": q, "options": o, "answer": a, "say": s, "reveal_say": r})
S.append({"type": "summary", "heading": "Quick Revision", "chapter": "Quick Revision", "points": [
  "Global organization: produces or sells in more than one country",
  "Globalization: new structures, competition, cultural sensitivity",
  "Diversity challenges: fairness, decision making, flexibility",
  "Ability = intellectual + physical • emotional intelligence",
  "Performance = f(Ability, Motivation, Opportunity)",
  "Learning: permanent change through experience",
  "+ / − reinforcement increase • extinction / punishment decrease"],
 "say": ["तो जल्दी से दोहरा लें। ग्लोबल ऑर्गेनाइज़ेशन, एक से ज़्यादा मुल्कों में काम।",
         "ग्लोबलाइज़ेशन से नए स्ट्रक्चर, ज़्यादा मुक़ाबला, और कल्चर की समझ ज़रूरी।",
         "डाइवर्सिटी के तीन चैलेंज, इंसाफ़, फ़ैसले, और लचक।",
         "एबिलिटी ज़हनी और जिस्मानी, साथ में इमोशनल इंटेलिजेंस।",
         "परफ़ॉर्मेंस, एबिलिटी, मोटिवेशन और ऑपर्च्युनिटी का फ़ंक्शन।",
         "लर्निंग, तजुर्बे से पक्की तब्दीली।",
         "और रीइनफ़ोर्समेंट बिहेवियर बढ़ाती है, जबकि एक्सटिंक्शन और पनिशमेंट घटाते हैं।"]})
S.append({"type": "outro", "heading": "Lecture 5 Complete!", "next": "Lecture 6 of your MGT502 handout",
 "say": "आज घर जा कर एक बात नोटिस कीजिए, घर में या दुकान पर कौन किसका बिहेवियर कैसे शेप कर रहा है, तारीफ़ से, टोकने से, या सज़ा से। ऐसे देखेंगे तो ये चारों तरीक़े कभी नहीं भूलेंगे। कोई सवाल हो तो कमेंट में पूछिए, और वीडियो अपने स्टडी ग्रुप में शेयर कर दीजिए।"})
out = {"subject": "MGT502", "lecture": 5, "title": "Individual Differences: Abilities and Performance", "thumb_title": "Abilities, Learning & Reinforcement", "slides": S,
 "youtube": {"titles": ["MGT502 Lecture 5 in Urdu | Abilities, Performance, Learning & Reinforcement | VU",
   "MGT502 Lecture 5 | Globalization, Diversity, Ethics & Ability | Virtual University",
   "MGT502 Lecture 5: Positive vs Negative Reinforcement, Extinction & Punishment in Easy Urdu | VU"],
  "description": "Easy Urdu explanation of MGT502 Lecture 5: Individual Differences, Abilities and Performance. Global organizations and ways to control foreign activities, implications of globalization, national culture, global strategies and structures, managing a diverse workforce, technology and ethics, intellectual and physical ability, emotional intelligence, the performance formula (ability, motivation, opportunity), the definition of learning, and the methods of shaping behavior: positive reinforcement, negative reinforcement, extinction and punishment.",
  "tags": ["mgt502 lecture 5", "organizational behavior", "abilities and performance", "emotional intelligence", "positive reinforcement", "negative reinforcement", "extinction and punishment", "learning definition", "workforce diversity", "mgt502 handouts"],
  "hashtags": ["#OrganizationalBehavior", "#MGT502"]}}
json.dump(out, open("subjects/MGT502/lectures/L05.json", "w"), ensure_ascii=False, indent=1)
print(len(S))
