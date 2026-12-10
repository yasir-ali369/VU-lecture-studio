"""MGT502 Lesson 3 script. Run from repo root -> subjects/MGT502/lectures/L03.json"""
import json
H = lambda t: f"Lesson 3 › {t}"
S = []
S.append({"type":"title","heading":"Organizations: The Important Component",
 "sub":"Structure & Culture • Components • Value Creation • Why Organizations Exist • Change • Globalization",
 "say":"हम सब किसी न किसी ऑर्गेनाइज़ेशन का हिस्सा हैं, यूनिवर्सिटी, दफ़्तर, या घर का कारोबार। आज देखेंगे कि ऑर्गेनाइज़ेशन असल में है क्या, ये बनती किन चीज़ों से है, वैल्यू कैसे पैदा करती है, और बदलती दुनिया में इसे किन चुनौतियों का सामना है। आख़िर में क्विज़ भी है।"})
S.append({"type":"points","heading":"Your Handout: Lesson 3 Topics","chapter":"Lesson 3 Topics","handout":H("Organizations: The Important Component"),
 "points":[
  {"text":"Overview: structure & culture","say":"हैंडआउट का लेसन थ्री एक ओवरव्यू से शुरू होता है, स्ट्रक्चर और कल्चर।"},
  {"text":"What is an organization? Its components","say":"फिर ऑर्गेनाइज़ेशन की डेफ़िनिशन और उसके कंपोनेंट्स।"},
  {"text":"Formal vs informal • value creation • why organizations exist","say":"फ़ॉर्मल और इनफ़ॉर्मल ऑर्गेनाइज़ेशन, वैल्यू कैसे बनती है, और ऑर्गेनाइज़ेशन्स होती क्यों हैं।"},
  {"text":"Environment, technology & change","say":"फिर एनवायरनमेंट, टेक्नोलॉजी और चेंज।"},
  {"text":"Globalization, culture & multiple stakeholders","say":"और आख़िर में ग्लोबलाइज़ेशन, नेशनल कल्चर, और स्टेकहोल्डर्स।"}]})
S.append({"type":"compare","heading":"Overview: Structure vs Culture","chapter":"Structure & Culture","handout":H("Overview"),
 "left":{"title":"Organizational Structure","items":["FORMAL system","Task & reporting relationships","Controls, coordinates, motivates","Building blocks: differentiation + integration"]},
 "right":{"title":"Organizational Culture","items":["INFORMAL values & norms","Control how people interact","Terminal + instrumental values","Shaped by founder & ethics"]},
 "say":["ऑर्गेनाइज़ेशन में लोग कैसे बर्ताव करते हैं, इसे दो चीज़ें तय करती हैं, स्ट्रक्चर और कल्चर। स्ट्रक्चर फ़ॉर्मल सिस्टम है, कौन किसको रिपोर्ट करेगा, किसका क्या काम है। ये एम्प्लॉईज़ को कंट्रोल भी करता है, आपस में जोड़ता भी है, और मोटिवेट भी करता है। इसके दो बुनियादी ब्लॉक्स हैं, डिफ़रेंशिएशन और इंटीग्रेशन।",
        "कल्चर इनफ़ॉर्मल है। वो अनलिखी वैल्यूज़ और नॉर्म्स जो तय करते हैं कि लोग आपस में और बाहर वालों से कैसे पेश आते हैं। इसमें दो तरह की वैल्यूज़ होती हैं, टर्मिनल और इंस्ट्रुमेंटल। फ़ाउंडर की सोच और कंपनी की एथिकल वैल्यूज़ इस पर गहरा असर डालती हैं। एक लाइन में, स्ट्रक्चर फ़ॉर्मल, कल्चर इनफ़ॉर्मल।"]})
S.append({"type":"points","heading":"Structures & Integration Tools","chapter":"Types of Structures & Integration","handout":H("Overview"),
 "points":[
  {"text":"Structures: functional, product, market, geographic","detail":"+ matrix, network, virtual","say":"काम बाँटने और लोगों को फ़ंक्शन्स या डिवीज़न्स में रखने के लिए सात स्ट्रक्चर्स गिनवाए गए हैं, फ़ंक्शनल, प्रोडक्ट, मार्केट, जियोग्राफ़िक, मैट्रिक्स, नेटवर्क, और वर्चुअल। हर एक का अपना मक़सद और अपने फ़ायदे नुक़सान।"},
  {"text":"Integration: hierarchy, mutual adjustment, standardization, IT","say":"ऑर्गेनाइज़ेशन बढ़ती है तो डिपार्टमेंट्स को आपस में जोड़ना मुश्किल होता जाता है। इसके लिए चार तरीक़े हैं, हायरार्की ऑफ़ अथॉरिटी, म्यूचुअल एडजस्टमेंट, स्टैंडर्डाइज़ेशन, और नई इन्फ़ॉर्मेशन टेक्नोलॉजी।"},
  {"text":"Hierarchy: how many levels? how much decentralization?","say":"हायरार्की में दो अहम फ़ैसले होते हैं। कितने लेवल्स हों, और कितनी अथॉरिटी नीचे मैनेजर्स को दी जाए और कितनी ऊपर रखी जाए।"},
  {"text":"Mutual adjustment = ongoing informal communication","detail":"Direct contact, liaison roles, task forces, cross-functional teams, matrix","say":"म्यूचुअल एडजस्टमेंट का मतलब है लोगों और डिपार्टमेंट्स के बीच लगातार इनफ़ॉर्मल बातचीत। इसके ज़रिए हैं डायरेक्ट कॉन्टैक्ट, लियाज़ॉन रोल्स, टीम्स और टास्क फ़ोर्सेज़, क्रॉस फ़ंक्शनल टीम्स, इंटीग्रेटिंग रोल्स, और मैट्रिक्स स्ट्रक्चर।"},
  {"text":"Standardization: input, throughput, output","say":"और स्टैंडर्डाइज़ेशन में परफ़ॉर्मेंस प्रोग्राम्स बनते हैं जो बताते हैं कि काम कैसे होगा। ये तीन चीज़ों का हो सकता है, इनपुट, थ्रूपुट और आउटपुट।"}]})
S.append({"type":"points","heading":"Strong Cultures","handout":H("Overview"),
 "points":[
  {"text":"Cohesive values and norms bind members together","say":"स्ट्रॉन्ग कल्चर वो है जिसमें वैल्यूज़ और नॉर्म्स एक दूसरे से जुड़े हों और सबको एक धागे में बाँध दें।"},
  {"text":"Foster commitment to organizational goals","say":"ऐसा कल्चर एम्प्लॉईज़ में गोल्स के लिए कमिटमेंट पैदा करता है।"},
  {"text":"Built by socialization","detail":"+ ceremonies, rites, stories and language over time","say":"और बनता कैसे है? सोशलाइज़ेशन से, यानी नए बंदे को रंग में ढालना, और वक़्त के साथ बनने वाली सेरेमनीज़, रस्मों, कहानियों और ख़ास ज़बान से। हर कंपनी के कुछ क़िस्से होते हैं जो पुराने लोग नए लोगों को सुनाते हैं, यही कल्चर है।"}]})
S.append({"type":"definition","heading":"What is an Organization?","chapter":"What is an Organization?","handout":H("What is organization?"),
 "term":"Organization",
 "meaning":"A consciously coordinated social unit of two or more people that functions on a relatively continuous basis to achieve a common goal or set of goals.",
 "example":"Organizations are: social entities • goal oriented • deliberately structured • linked to the external environment",
 "say":["ये डेफ़िनिशन लफ़्ज़ ब लफ़्ज़ याद करने वाली है। ऑर्गेनाइज़ेशन एक सोच समझ कर तालमेल में रखी गई सोशल यूनिट है, जिसमें दो या ज़्यादा लोग हों, जो कमोबेश लगातार काम करे, और किसी कॉमन गोल के लिए।",
        "तो दो दोस्त जो एक बार मिल कर चाय पी लें, ऑर्गेनाइज़ेशन नहीं। लेकिन वही दो दोस्त मिल कर मोबाइल रिपेयर की दुकान चलाएँ, रोज़, एक मक़सद के लिए, तो ये ऑर्गेनाइज़ेशन है।",
        "इसकी चार ख़ूबियाँ हैं। ये सोशल एंटिटी है, गोल ओरिएंटेड है, जान बूझ कर स्ट्रक्चर की गई है, और बाहर के माहौल से जुड़ी हुई है।"]})
S.append({"type":"anim","preset":"categories","heading":"Components of an Organization","chapter":"Components of an Organization","handout":H("Components of an Organization"),
 "groups":[{"title":"Task","items":["Mission, purpose","Goal for existing"]},{"title":"People","items":["Human resources"]},
           {"title":"Structure","items":["Micro: how work is designed","Macro: departments, divisions"]},{"title":"Technology","items":["Processes that turn","inputs into outputs"]}],
 "steps":[{"stage":0,"say":"हर ऑर्गेनाइज़ेशन के चार कंपोनेंट्स हैं। पहला, टास्क, यानी उसका मिशन, मक़सद, उसके होने की वजह।"},
          {"stage":1,"say":"दूसरा, पीपल, यानी उसके ह्यूमन रिसोर्सेज़।"},
          {"stage":2,"say":"तीसरा, स्ट्रक्चर। माइक्रो लेवल पर ये कि एक बंदे का काम कैसे डिज़ाइन हुआ, और मैक्रो लेवल पर डिपार्टमेंट्स और डिवीज़न्स कैसे बने।"},
          {"stage":3,"say":"और चौथा, टेक्नोलॉजी, यानी वो ज़ेहनी और मशीनी प्रोसेसेज़ जो इनपुट को प्रोडक्ट या सर्विस में बदलते हैं। और याद रहे, माहौल ग़ैर यक़ीनी हो तो जल्दी और क्रिएटिव रिस्पॉन्स चाहिए, स्टेबल हो तो प्रेडिक्टेबल बर्ताव से परफ़ॉर्मेंस बढ़ती है।"}]})
S.append({"type":"compare","heading":"Formal vs Informal Organization","chapter":"Formal vs Informal Organization","handout":H("Formal vs. Informal Organization"),
 "left":{"title":"Formal","items":["Has legitimacy","Official recognition","Org chart, job titles"]},
 "right":{"title":"Informal","items":["Unofficial part","Friendships, lunch groups","Grapevine news"]},
 "say":"फ़ॉर्मल ऑर्गेनाइज़ेशन वो हिस्सा है जिसे बाक़ायदा मान्यता हासिल है, जो ऑर्ग चार्ट पर नज़र आता है। इनफ़ॉर्मल वो ग़ैर सरकारी हिस्सा है, कौन किसके साथ लंच करता है, कौन सी ख़बर कैंटीन से फैलती है। अक्सर असल काम इसी इनफ़ॉर्मल रास्ते से तेज़ी से होता है।"})
S.append({"type":"anim","preset":"cycle","heading":"How Does an Organization Create Value?","chapter":"How an Organization Creates Value","handout":H("How does an Organization Create Value?"),
 "center":"Value creation",
 "items":[{"label":"Inputs","sub":"Raw material, capital, HR, info"},{"label":"Conversion","sub":"Machinery, computers, skills"},
          {"label":"Outputs","sub":"Goods, services, dividends"},{"label":"Environment","sub":"Customers, shareholders, suppliers"}],
 "steps":[{"stage":0,"say":"ऑर्गेनाइज़ेशन वैल्यू कैसे पैदा करती है? पहले इनपुट्स, यानी रॉ मटीरियल, कैपिटल, एच आर, और इन्फ़ॉर्मेशन और नॉलेज।"},
          {"stage":1,"say":"फिर कन्वर्ज़न प्रोसेस, मशीनरी, कंप्यूटर्स, और लोगों की स्किल्स और एबिलिटीज़।"},
          {"stage":2,"say":"इससे निकलते हैं आउटपुट्स, फ़िनिश्ड गुड्स, सर्विसेज़, डिविडेंड्स, और स्टेकहोल्डर्स के लिए वैल्यू।"},
          {"stage":3,"say":"और ये सब एनवायरनमेंट को जाता है, कस्टमर्स, शेयरहोल्डर्स, सप्लायर्स, डिस्ट्रीब्यूटर्स, जहाँ से फिर पैसा और नए इनपुट्स आते हैं, और चक्कर चलता रहता है। एक बेकरी सोचिए, आटा और अंडे अंदर, ओवन और कारीगर बीच में, केक बाहर, और कस्टमर का पैसा फिर अगले आटे में।"}]})
S.append({"type":"points","heading":"Why Do Organizations Exist?","chapter":"Why Organizations Exist","handout":H("Why do Organizations Exist?"),
 "points":[
  {"text":"Increase specialization and division of labor","say":"ऑर्गेनाइज़ेशन्स पाँच वजहों से बनती हैं। पहली, स्पेशलाइज़ेशन और काम का बँटवारा, हर बंदा एक काम में माहिर।"},
  {"text":"Use large-scale technology","say":"दूसरी, बड़े पैमाने की टेक्नोलॉजी इस्तेमाल करना, जो अकेला बंदा नहीं ख़रीद सकता।"},
  {"text":"Manage the external environment","say":"तीसरी, बाहर के माहौल को संभालना।"},
  {"text":"Economize on transaction costs","say":"चौथी, ट्रांज़ैक्शन कॉस्ट्स बचाना। हर रोज़ नए बंदे से नया सौदा करने के बजाय एक बार नौकरी पर रख लेना सस्ता पड़ता है।"},
  {"text":"Exert power and control","say":"और पाँचवीं, पावर और कंट्रोल। ये पाँचों वजहें एम सी क्यू में किसी छठी ग़लत वजह के साथ आती हैं।"}]})
S.append({"type":"compare","heading":"Factors Affecting Organizations","chapter":"Environment & Technology","handout":H("Factors Affecting Organizations, Organizational Process"),
 "left":{"title":"Organizational Environment","items":["Resources around the org","Inputs, conversion tools, customers","Scarce → competition","Uncertainty in getting them"]},
 "right":{"title":"Technology","items":["Second design contingency","Human skills + equipment","Converts raw material to goods","Each job is part of it"]},
 "say":["ऑर्गेनाइज़ेशन पर दो बड़े फ़ैक्टर्स असर डालते हैं। पहला, ऑर्गेनाइज़ेशनल एनवायरनमेंट, यानी इर्द गिर्द के सारे रिसोर्सेज़, इनपुट्स, उन्हें बदलने के साधन, और कस्टमर्स। ये कम हैं, इसलिए इन पर मुक़ाबला होता है, और इन्हें हासिल करने में बहुत ग़ैर यक़ीनी होती है। इसी लिए ऑर्गेनाइज़ेशन्स अपना स्ट्रक्चर और कल्चर इन्हें बचाने के हिसाब से बनाती हैं।",
        "दूसरा, टेक्नोलॉजी, जिसे हैंडआउट दूसरी डिज़ाइन कंटिंजेंसी कहता है। ये लोगों की स्किल्स और मशीनों का मेल है जिससे रॉ मटीरियल सामान और सर्विस में बदलता है, और हर जॉब इसी का हिस्सा है। और इन दोनों के मुक़ाबले में कामयाब होने के लिए जो प्लान्स ऑफ़ एक्शन बनते हैं, उन्हें स्ट्रैटेजीज़ कहते हैं।"]})
S.append({"type":"points","heading":"Organizational Change","chapter":"Organizational Change","handout":H("Organizational change, Rapid Pace of Change"),
 "points":[
  {"text":"An ongoing process","detail":"Affects performance and members' well-being","say":"चेंज एक लगातार चलने वाला प्रोसेस है, जो परफ़ॉर्मेंस और लोगों की भलाई दोनों पर असर डालता है।"},
  {"text":"Revolutionary change often comes from ignoring small changes","detail":"Restructuring & reengineering","say":"एक दिलचस्प बात, रीस्ट्रक्चरिंग और रीइंजीनियरिंग जैसी बड़ी इंक़िलाबी तब्दीलियाँ अक्सर इसलिए करनी पड़ती हैं कि मैनेजर्स ने छोटी छोटी तब्दीलियाँ वक़्त पर नहीं कीं। जैसे गाड़ी की छोटी सर्विस टालते रहें तो आख़िर में पूरा इंजन खोलना पड़ता है।"},
  {"text":"The more an organization changes, the easier change becomes","say":"और जितना ज़्यादा कोई ऑर्गेनाइज़ेशन बदलती है, उतना बदलना आसान होता जाता है।"},
  {"text":"Managers are the primary change agents","detail":"Their decisions & role-modeling shape the change culture","say":"इसके सबसे बड़े एजेंट मैनेजर्स हैं। उनके फ़ैसले, स्ट्रक्चर, कल्चर और एच आर पॉलिसीज़, तय करते हैं कि ऑर्गेनाइज़ेशन में कितनी इनोवेशन होगी और वो कितना सीखेगी।"}]})
S.append({"type":"points","heading":"Globalization and Culture","chapter":"Globalization and Culture","handout":H("Globalization and Culture"),
 "points":[
  {"text":"Global organization: goods/services in more than one country","detail":"Treats the world as one large market","say":"ग्लोबल ऑर्गेनाइज़ेशन वो है जो एक से ज़्यादा मुल्कों में चीज़ें बनाती या बेचती है, और पूरी दुनिया को एक बड़ी मार्केट समझती है। इतनी आम हो चुकी हैं कि लोग इन्हें अपनी लोकल कंपनी समझते हैं।"},
  {"text":"Why expand: cheaper inputs, expertise, customers","detail":"e.g. Italian design, German engineering","say":"बाहर क्यों जाती हैं? सस्ती लेबर और रॉ मटीरियल, दूसरे मुल्कों की महारत, जैसे इटली का डिज़ाइन या जर्मनी की इंजीनियरिंग, और नए कस्टमर्स।"},
  {"text":"National culture = economic, political, social values","say":"इसके लिए नेशनल कल्चर समझना ज़रूरी है, यानी किसी मुल्क की इकोनॉमिक, पॉलिटिकल और सोशल वैल्यूज़।"},
  {"text":"Culture shock: confusion in a foreign country","detail":"Homesickness; seeking home-style food & newspapers","say":"और जब कोई दूसरे मुल्क जाए और वहाँ के तौर तरीक़ों से परेशान हो जाए, तो इसे कल्चर शॉक कहते हैं। होमसिकनेस होती है, लोग अपने मुल्क के अख़बार ढूँढते हैं, अपने जैसे रेस्टोरेंट्स। बाहर रहने वाले पाकिस्तानी जब देसी ढाबा ढूँढते हैं, वो यही है।"}]})
S.append({"type":"points","heading":"Technology & Work Today","chapter":"Quality, e-Organization & Work Design","handout":H("High Quality and Low Cost, e-organization"),
 "points":[
  {"text":"Quality management can raise employee stress","detail":"Expectations keep rising","say":"टेक्नोलॉजी लोगों का काम बदल रही है। क्वालिटी मैनेजमेंट में लगातार बेहतरी पर ज़ोर होता है, तो उम्मीदें बढ़ती रहती हैं और एम्प्लॉईज़ का स्ट्रेस भी।"},
  {"text":"Reengineering removes jobs; mass customization needs new skills","say":"प्रोसेस रीइंजीनियरिंग बहुत सी जॉब्स ख़त्म कर रही है, और मास कस्टमाइज़ेशन के लिए नई स्किल्स सीखनी पड़ती हैं।"},
  {"text":"e-organization: cyber-loafing, virtual-team decisions","detail":"Rewriting the rules of communication","say":"ई ऑर्गेनाइज़ेशन इंटरनेट पर चलती है, तो साइबर लोफ़िंग का ख़तरा है, यानी काम के वक़्त इंटरनेट पर वक़्त ज़ाया करना। फ़ैसले वर्चुअल टीम्स में होते हैं, और सबसे बड़ा असर ये कि कम्युनिकेशन के पुराने उसूल बदल रहे हैं।"},
  {"text":"Work design: skill variety, task identity, autonomy, feedback","say":"जॉब डिज़ाइन में स्किल वैरायटी, टास्क आइडेंटिटी, ऑटोनॉमी और फ़ीडबैक मोटिवेशन बढ़ाते हैं। और हैंडआउट कहता है कि एम्प्लॉई का ये महसूस करना कि जॉब कॉम्प्लेक्स है, असल ख़ूबियों से ज़्यादा अहम है।"},
  {"text":"Workspace: size, arrangement, privacy","detail":"Enclosed office conveys more status than a cubicle","say":"वर्कस्पेस का साइज़, तरतीब और प्राइवेसी भी असर डालते हैं। बंद दफ़्तर खुले क्यूबिकल से ज़्यादा स्टेटस दिखाता है।"}]})
S.append({"type":"points","heading":"Multiple Stakeholders & Stress","chapter":"Multiple Stakeholders & Stress","handout":H("Multiple Stakeholders, Rapid Pace of Change"),
 "points":[
  {"text":"Expand into countries with similar national culture","detail":"Least conflict; cost may drive the decision","say":"ग्लोबल फ़ैलाव में कंपनियाँ आम तौर पर उन मुल्कों में जाती हैं जिनका कल्चर उनसे मिलता जुलता हो, ताकि झगड़ा कम हो, और आख़िरी फ़ैसला अक्सर लागत पर होता है।"},
  {"text":"Global culture via e-media, global networks & teams","detail":"Transfer managers between subsidiaries","say":"मज़बूत ग्लोबल कल्चर बनाने के लिए इलेक्ट्रॉनिक मीडिया, ग्लोबल नेटवर्क्स और टीम्स, और मैनेजर्स को एक ब्रांच से दूसरी में भेजना, और ऊपर से साफ़ वैल्यूज़ नीचे तक पहुँचाना।"},
  {"text":"Low–moderate stress can improve performance","say":"आख़िर में स्ट्रेस के बारे में एक अहम बात। थोड़ा या दरमियाना स्ट्रेस परफ़ॉर्मेंस बेहतर कर सकता है, अलर्टनेस और रफ़्तार बढ़ा कर, जैसे पेपर से एक दिन पहले की पढ़ाई।"},
  {"text":"High or long stress lowers performance","detail":"Stress always reduces job satisfaction","say":"लेकिन ज़्यादा स्ट्रेस, या दरमियाना मगर लंबे अरसे तक, परफ़ॉर्मेंस गिरा देता है। और सैटिस्फ़ैक्शन पर असर सीधा है, जॉब का तनाव हमेशा सैटिस्फ़ैक्शन कम करता है। तो परफ़ॉर्मेंस पर असर दोनों तरफ़, सैटिस्फ़ैक्शन पर सिर्फ़ मन्फ़ी।"}]})
MC = [
 ("Organizational structure is the ___ system of task and reporting relationships.", ["Informal","Formal","Cultural","Virtual"],1,
  "ऑर्गेनाइज़ेशनल स्ट्रक्चर टास्क और रिपोर्टिंग रिलेशनशिप्स का कैसा सिस्टम है?",
  "बी, फ़ॉर्मल। इनफ़ॉर्मल वैल्यूज़ और नॉर्म्स कल्चर की बात है।"),
 ("Which of the following is NOT a component of an organization?", ["Task","People","Technology","Profit"],3,
  "इनमें से कौन सा ऑर्गेनाइज़ेशन का कंपोनेंट नहीं है?",
  "डी, प्रॉफ़िट। चार कंपोनेंट्स हैं, टास्क, पीपल, स्ट्रक्चर और टेक्नोलॉजी।"),
 ("The unofficial part of an organization is called the:", ["Informal organization","Formal organization","Matrix structure","Virtual structure"],0,
  "ऑर्गेनाइज़ेशन का ग़ैर सरकारी, अनऑफ़िशियल हिस्सा क्या कहलाता है?",
  "ए, इनफ़ॉर्मल ऑर्गेनाइज़ेशन। जिसे मान्यता हासिल हो वो फ़ॉर्मल है।"),
 ("Confusion and difficulty in adapting to a foreign country's customs is known as:", ["Cyber-loafing","Socialization","Culture shock","Mutual adjustment"],2,
  "दूसरे मुल्क के तौर तरीक़ों में ढलने की परेशानी को क्या कहते हैं?",
  "कल्चर शॉक, यानी सी। साइबर लोफ़िंग इंटरनेट पर वक़्त ज़ाया करना है।"),
 ("According to the handout, low to moderate levels of stress:", ["Always lower performance","Can improve job performance","Increase job satisfaction","Have no effect"],1,
  "हैंडआउट के मुताबिक़ थोड़ा या दरमियाना स्ट्रेस क्या करता है?",
  "बी, परफ़ॉर्मेंस बेहतर कर सकता है। लेकिन सैटिस्फ़ैक्शन फिर भी कम करता है, इसलिए सी ग़लत है।"),
]
for q,o,a,s,r in MC:
    S.append({"type":"mcq","question":q,"options":o,"answer":a,"say":s,"reveal_say":r})
S.append({"type":"summary","heading":"Quick Revision","chapter":"Quick Revision","points":[
  "Structure = formal • Culture = informal values & norms",
  "Organization: 2+ people, continuous, common goal",
  "Components: task, people, structure, technology",
  "Value: inputs → conversion → outputs → environment",
  "5 reasons to exist: specialization … power & control",
  "Culture shock • moderate stress can help performance"],
 "say":["दोहरा लेते हैं। स्ट्रक्चर फ़ॉर्मल, कल्चर इनफ़ॉर्मल।",
        "ऑर्गेनाइज़ेशन, दो या ज़्यादा लोग, लगातार, एक कॉमन गोल के लिए।",
        "चार कंपोनेंट्स, टास्क, पीपल, स्ट्रक्चर, टेक्नोलॉजी।",
        "वैल्यू, इनपुट से कन्वर्ज़न, फिर आउटपुट, और एनवायरनमेंट।",
        "होने की पाँच वजहें, स्पेशलाइज़ेशन से ले कर पावर और कंट्रोल तक।",
        "और कल्चर शॉक, और ये कि थोड़ा स्ट्रेस परफ़ॉर्मेंस में मदद कर सकता है।"]})
S.append({"type":"outro","heading":"Lecture 3 Complete!","next":"Lecture 4 in the next video",
 "say":"अगली बार जब आप किसी दुकान, बैंक या अपने दफ़्तर में जाएँ, तो देखिए कि इसका स्ट्रक्चर क्या है और कल्चर कैसा है, ये लेक्चर ख़ुद ब ख़ुद याद हो जाएगा। अगला लेक्चर जल्द आएगा। काम का लगा हो तो क्लास ग्रुप में शेयर कर दीजिए।"})
out = {"subject":"MGT502","lecture":3,"title":"Organizations: The Important Component","thumb_title":"Organizations: Structure, Culture & Value","slides":S,
 "youtube":{"titles":["MGT502 Lecture 3 in Urdu | Organizations: Structure, Culture & Components | VU",
   "MGT502 Organizational Behaviour Lecture 3 | Easy Urdu Explanation | Virtual University",
   "MGT502 Short Lecture 3: Why Organizations Exist, Value Creation & Culture Shock in Urdu | VU"],
  "description":"Easy Urdu explanation of MGT502 Lecture 3 (Organizations: The Important Component): organizational structure vs culture, types of structures and integration, what an organization is, its components, formal vs informal organization, how organizations create value, why organizations exist, environment and technology, organizational change, globalization and culture shock, work design and stress.",
  "tags":["mgt502 lecture 3","organizational behaviour urdu","organizational structure and culture","components of an organization","formal vs informal organization","why organizations exist","culture shock","mgt502 handouts","mgt502 midterm preparation"],
  "hashtags":["#OrganizationalBehavior","#MGT502"]}}
json.dump(out, open("subjects/MGT502/lectures/L03.json","w"), ensure_ascii=False, indent=1)
print(len(S))
