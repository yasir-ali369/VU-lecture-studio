"""CS501 Lecture 23: I/O Subsystems. Run from the repo root: python subjects/CS501/scripts_src/L23_generator.py"""
import json
from pathlib import Path

H = "Lecture 23 › "


def P(text, say, detail=None):
    r = {"text": text, "say": say}
    if detail:
        r["detail"] = detail
    return r


def points(heading, chapter, hand, pts):
    return {"type": "points", "heading": heading, "chapter": chapter, "handout": H + hand, "points": pts}


def anim(preset, heading, chapter, hand, says, first=0):
    return {"type": "anim", "preset": preset, "heading": heading, "chapter": chapter, "handout": H + hand,
            "steps": [{"stage": first + i, "say": x} for i, x in enumerate(says)]}


def mcq(q, opts, ans, say, rev):
    return {"type": "mcq", "question": q, "options": opts, "answer": ans, "say": say, "reveal_say": rev}


S = [
    {"type": "title", "heading": "I/O Subsystems",
     "sub": "I/O interface • Memory-mapped vs isolated I/O • Synchronization • Serial vs parallel • I/O buses",
     "say": "फ़र्ज़ कीजिए आपके पास दुनिया का सबसे तेज़ प्रोसेसर है, लेकिन न कीबोर्ड, न स्क्रीन, न हार्ड डिस्क। किसी काम का नहीं, है ना? अब तक हम सी पी यू के अंदर थे। आज बाहर निकलते हैं, और देखते हैं कि सी पी यू इन डिवाइसेज़ से बात कैसे करता है।"},
    points("Your Handout: Lecture 23 Topics", "Lecture 23 Topics", "Summary", [
        P("Introduction and major components of I/O", "तो आज का रास्ता कुछ यूँ है। पहले ये कि आई ओ सबसिस्टम मेमोरी से डिफ़रेंट क्यों है, और उसके हिस्से कौन से हैं।"),
        P("Computer interface • memory-mapped vs isolated I/O", "फिर इंटरफ़ेस, और ये कि डिवाइस को ऐड्रेस देने के दो तरीक़े कौन से हैं।"),
        P("Design considerations: location, transfer, synchronization", "उसके बाद डिज़ाइन की तीन बातें, जिनमें टाइमिंग वाले डायग्राम सबसे इम्पॉर्टेंट हैं।"),
        P("Serial and parallel transfers • I/O buses", "और फिर सीरियल, पैरेलल, और आई ओ बसेज़, दो न्यूमेरिकल एग्ज़ाम्पल्स के साथ।"),
    ]),
    points("Input or Output? Ask the CPU", "What Is I/O?", "Introduction to I/O Subsystems", [
        P("Input: the CPU receives data from a device", "एक छोटी सी बात जिसमें लोग फिसल जाते हैं। इनपुट और आउटपुट हमेशा सी पी यू की नज़र से बोले जाते हैं। इनपुट मतलब डिवाइस दे रही है, और सी पी यू ले रहा है।"),
        P("Output: the CPU sends data to a device", "और आउटपुट मतलब सी पी यू भेज रहा है, डिवाइस ले रही है। जैसे प्रिंटर को पेज भेजना।"),
        P("Like memory: CPU sends an address, subsystem decodes it", "काम का तरीक़ा मेमोरी जैसा ही है। सी पी यू ऐड्रेस भेजता है, सबसिस्टम उसे डीकोड कर के सही डिवाइस चुनता है, और फिर डेटा का लेन देन होता है।", "then the data is exchanged"),
    ]),
    points("How I/O Differs from Memory", "I/O vs Memory", "Introduction to I/O Subsystems", [
        P("1. Wider range of speed", "लेकिन चार बातों में आई ओ मेमोरी से अलग है। पहली, रफ़्तार। आप कीबोर्ड पर एक के बाद दूसरा बटन शायद एक सेकंड बाद दबाएँ, जबकि डिस्क से बाइट्स माइक्रो या नैनो सेकंड्स में आती हैं।", "keyboard: seconds • disk, network: micro or nanoseconds"),
        P("2. Asynchronous activity", "दूसरी, मेमोरी सी पी यू की क्लॉक पर चलती है, डिवाइसेज़ आम तौर पर नहीं चलतीं। इसलिए एक्स्ट्रा सिग्नल्स चाहिए, जिन्हें हैंडशेकिंग सिग्नल्स कहते हैं।", "needs handshaking signals"),
        P("3. Larger degradation in data quality", "तीसरी, डेटा ख़राब होने का ख़तरा ज़्यादा है। लाइन में शोर आ गया, या हार्ड ड्राइव पर कोई ख़राब जगह निकल आई। तो एरर पकड़ने और ठीक करने के तरीक़े चाहिए।", "needs error detection and correction"),
        P("4. Mechanical parts fail more often", "और चौथी, इनमें घूमने और हिलने वाले पुर्ज़े होते हैं, जो जल्दी जवाब दे जाते हैं। प्रिंटर में पेपर ख़त्म हो जाए, तो बाक़ी डेटा बफ़र में रुकता है, वरना सी पी यू भी वहीं खड़ा रह जाए।", "CPU's data must be buffered meanwhile"),
    ]),
    {"type": "definition", "term": "Device Driver", "chapter": "Device Drivers", "handout": H + "Introduction to I/O Subsystems",
     "meaning": "Special software, part of the operating system, that deals with the differences between I/O devices and memory.",
     "example": "A device usually gets a block of contiguous addresses and has its own internal buffers",
     "say": "अब इन चारों मसलों को संभाले कौन? डिवाइस ड्राइवर। ये ऑपरेटिंग सिस्टम का हिस्सा होता है, और हैंडआउट के मुताबिक़ ज़्यादातर असेंबली में लिखा जाता है। नया प्रिंटर लगाते ही विंडोज़ जो ड्राइवर इंस्टॉल करती है, यही है। साथ में ये भी नोट कीजिए कि डिवाइस को एक नहीं, लगातार ऐड्रेसेज़ का पूरा ब्लॉक मिलता है।"},
    anim("io_share", "Why I/O Performance Matters", "Why I/O Performance Matters", "Introduction to I/O Subsystems", [
        "पहले लोग सिर्फ़ सी पी यू तेज़ करने में लगे रहे, और आई ओ को इतना भूल गए कि उसे कंप्यूटर आर्किटेक्चर का यतीम कहा जाने लगा। नुक़सान क्या हुआ? एक प्रोग्राम दो सौ सेकंड लेता है। एक सौ अस्सी सी पी यू के, और बीस आई ओ के, यानी सिर्फ़ दस परसेंट।",
        "अब सी पी यू हर साल चालीस परसेंट बेहतर होता है, और आई ओ वही बीस सेकंड। हर साल सी पी यू टाइम को एक पॉइंट चार से डिवाइड करते जाइए। सातवें साल सी पी यू टाइम रह गया सत्रह, कुल सैंतीस, और आई ओ का हिस्सा चौवन परसेंट। यानी आधे से ज़्यादा वक़्त सिर्फ़ डिवाइस का इंतज़ार। ए टी एम और एयरलाइन बुकिंग में तो आई ओ और भी ज़्यादा होता है।"]),
    anim("io_modules", "The I/O Subsystem", "Interface and I/O Ports", "Major Components / Computer Interface", [
        "अब आई ओ सबसिस्टम के दो बड़े हिस्से देखिए। पेरिफ़ेरल्स, यानी ख़ुद डिवाइसेज़, और उनके बीच में आई ओ इंटरफ़ेस, यानी वो सर्किट जो डिवाइस को सी पी यू से जोड़ता है। सिस्टम बस रीढ़ की हड्डी की तरह बीच में है, और हर डिवाइस अपने आई ओ मॉड्यूल से हो कर इससे जुड़ी है। सीधी कोई नहीं लगी।",
        "ज़रा एक मॉड्यूल के अंदर झाँकें। इंटरफ़ेस का काम है दोनों तरफ़ के वोल्टेज और टाइमिंग मैच करना, जैसे मोबाइल का चार्जर दीवार की बिजली को फ़ोन के लायक़ बनाता है। अंदर डिकोडर देखता है कि ऐड्रेस मेरा है या नहीं। डेटा रजिस्टर बाइट को थोड़ी देर संभालता है, यही बफ़रिंग है। स्टेटस रजिस्टर सी पी यू को ख़बर देता है, जैसे पेपर ख़त्म। और कंट्रोल रजिस्टर से सी पी यू हुक्म देता है, जैसे नया पेज शुरू करो।"]),
    points("Three Purposes of an I/O Port", "Purposes of an I/O Port", "Computer Interface", [
        P("Buffering data to and from the computer bus", "जो इंटरफ़ेस माइक्रोकंप्यूटर की बस को डिवाइस से जोड़े, वो आई ओ पोर्ट है। और उसके तीन मक़सद अभी आपने तस्वीर में देख लिए। डेटा की बफ़रिंग।"),
        P("Holding control information: how to do the transfer", "कंट्रोल इन्फ़ॉर्मेशन रखना, यानी ट्रांसफ़र कैसे करना है।", "from the CPU"),
        P("Holding status information: what is going on", "और स्टेटस इन्फ़ॉर्मेशन रखना, ताकि प्रोसेसर नज़र रख सके। शॉर्ट क्वेश्चन में ये तीन लाइनें पूरे नंबर दिलाती हैं।", "from the device"),
        P("\"Buffer\" has three meanings", "एक चीज़ और, बफ़र लफ़्ज़ तीन जगह बोला जाता है। इंटरफ़ेस के रजिस्टर्स के लिए, मेमोरी के उस ब्लॉक के लिए जहाँ डेटा थोड़ी देर रुके, और वोल्टेज या करंट मैच करने वाले सर्किट के लिए।", "I/O registers • memory block • voltage/current matching circuit"),
    ]),
    anim("io_space", "Isolated I/O vs Memory-Mapped I/O", "Memory-Mapped vs Isolated", "Memory Mapped I/O versus Isolated I/O", [
        "अब सवाल ये कि डिवाइस को ऐड्रेस कहाँ से मिले। पहला तरीक़ा, आइसोलेटेड आई ओ। मेमोरी की ऐड्रेस स्पेस अलग, डिवाइसेज़ की अलग। पेंटियम में आई ओ स्पेस चौंसठ किलोबाइट है, आठ बैंक्स में। इसके लिए ख़ास इंस्ट्रक्शन्स हैं, इन और आउट। इन चले तो आई ओ आर सिग्नल एक्टिव होता है, और मूव मेमोरी से पढ़े तो मेम आर। इसी कंट्रोल सिग्नल से पता चलता है कि बात किससे हो रही है।",
        "दूसरा तरीक़ा, मेमोरी मैप्ड आई ओ, जो हमारा एस आर सी इस्तेमाल करता है। यहाँ एक ही ऐड्रेस स्पेस है, और उसी में से कुछ जगह डिवाइसेज़ को दे दी। फ़ायदा, लोड और स्टोर जैसी आम इंस्ट्रक्शन्स ही डिवाइस पर चल जाती हैं। नुक़सान, इंटरफ़ेस मुश्किल हो जाता है। और अगर उसे आसान करने के लिए पार्शियल डिकोडिंग करें, तो बहुत से मेमोरी ऐड्रेसेज़ ज़ाया हो जाते हैं।"]),
    points("Design Considerations", "Design Considerations", "Considerations during I/O Subsystem Design", [
        P("Data location: which device, which address?", "अब आप डिज़ाइनर की कुर्सी पर बैठिए। पहला सवाल, डेटा है कहाँ? जैसे डाकिये को शहर, गली और मकान नंबर चाहिए, वैसे ही हार्ड ड्राइव को प्लैटर, ट्रैक और सेक्टर नंबर चाहिए।", "e.g. platter 3, track 2, sector 4"),
        P("Data transfer: direction, amount and rate", "दूसरा, किस तरफ़ जाना है, कितना जाना है, और कितनी तेज़ी से। माउस की एक क्लिक के लिए एक बिट काफ़ी है, जबकि हार्ड ड्राइव का ब्लॉक कई किलोबाइट का होता है।", "mouse click: 1 bit • disk block: several KB"),
        P("Data synchronization: only when the device is ready", "और तीसरा, सिंक्रोनाइज़ेशन। डेटा तभी लो जब डिवाइस देने को तैयार हो, और तभी भेजो जब वो लेने को तैयार हो। इसके तीन तरीक़े हैं, और अब उन्हीं की वेवफ़ॉर्म्स देखेंगे।", "synchronous • semi-synchronous • asynchronous"),
    ]),
    anim("bus_timing", "Synchronization: Three Schemes", "Synchronization Schemes", "Data synchronization", [
        "वेवफ़ॉर्म देख कर डरना नहीं, बस बाएँ से दाएँ कहानी की तरह पढ़िए। एम मास्टर है, एस स्लेव। सिंक्रोनस में मास्टर रीड ऑन करता है, स्लेव डेटा रख देता है, और मास्टर इनेबल से उसे पकड़ लेता है। सब कुछ क्लॉक पर। यहाँ मान लिया गया है कि स्लेव भी उतना ही तेज़ है, इसलिए किसी हैंडशेक की ज़रूरत नहीं।",
        "अब सेमी सिंक्रोनस। क्लॉक अब भी है, मगर स्लेव कभी कभी लेट हो जाता है। तो मास्टर कुछ पूरे क्लॉक पीरियड्स एक्स्ट्रा रुकता है। जब स्लेव तैयार हो, वो कम्प्लीट सिग्नल देता है, और तब मास्टर डेटा उठाता है। सी पी यू और मेन मेमोरी इसी तरह बात करते हैं।",
        "और एसिंक्रोनस में कोई साझी क्लॉक नहीं। बिल्कुल फ़ोन कॉल की तरह। मास्टर रेडी ऑन करता है, यानी हेलो। स्लेव डेटा रखता है और एक्नॉलेज देता है, यानी जी, सुन रहा हूँ। मास्टर इनेबल से डेटा ले कर रेडी बंद करता है। फिर स्लेव डेटा हटाता है, और एक्नॉलेज भी बंद। ये ऑर्डर याद कर लीजिए, लॉन्ग क्वेश्चन में यही लिखना होता है।"]),
    anim("serial_parallel", "Serial vs Parallel Transfer", "Serial vs Parallel", "Serial and Parallel Transfers", [
        "अब तार कितने हों? सीरियल में एक जोड़ी तार है, और बिट्स एक एक कर के जाते हैं, जैसे तंग गली में लोग लाइन बना कर चलें। सस्ता है, दूर तक जाता है, और यू आर्ट चिप से आसानी से बन जाता है। बस रफ़्तार कम है।",
        "और पैरेलल में आठ या सोलह बिट्स अपने अपने तार पर एक साथ, जैसे मोटरवे की कई लेन। तेज़ है, मगर तार ज़्यादा, ख़र्चा ज़्यादा, और फ़ासला बढ़े तो शोर भी ज़्यादा। एक ट्रिक भी सुन लीजिए, सीरियल और पैरेलल का नाम आई ओ पोर्ट के हिसाब से है। सी पी यू ख़ुद हमेशा पैरेलल में ही डेटा देता है।"]),
    anim("serial_frames", "Types of Serial Communication", "Asynchronous vs Synchronous Serial", "Types of serial communication", [
        "सीरियल की भी दो क़िस्में हैं। एसिंक्रोनस में हर कैरेक्टर अपना लिफ़ाफ़ा साथ लाता है। शुरू में स्टार्ट बिट ज़ीरो, आख़िर में स्टॉप बिट वन। दो कैरेक्टर्स के बीच जितनी मर्ज़ी ख़ामोशी हो, चलेगा। और दोनों तरफ़ की क्लॉक्स में थोड़ा सा डिफ़रेंस भी चल जाता है।",
        "सिंक्रोनस में कैरेक्टर्स जुड़े हुए आते हैं, ट्रेन के डिब्बों की तरह। शुरू में सिंक कैरेक्टर्स, और भेजने को कुछ न हो तो आइडल कैरेक्टर। दोनों सिरों पर एक ही क्लॉक, जो डेटा के साथ भेजी जाती है। बिट रेट बराबर हो, तब भी इसमें ज़्यादा इन्फ़ॉर्मेशन जाती है, क्योंकि हर कैरेक्टर पर एक्स्ट्रा बिट्स नहीं लगते।"]),
    points("Serial Communication Errors", "Serial Errors", "Error conditions related to serial communication", [
        P("Framing error: 0 received instead of the stop bit", "ये चार एरर्स एम सी क्यू वालों के फ़ेवरेट हैं। फ़्रेमिंग एरर, जब स्टॉप बिट की जगह ज़ीरो आ जाए, हालाँकि स्टॉप बिट हमेशा वन होता है।", "asynchronous • the stop bit is always 1"),
        P("Parity error: number of 1s is not as expected", "पैरिटी एरर, जब वन की गिनती हिसाब से न निकले। ईवन पैरिटी में पैरिटी बिट मिला कर वन की कुल गिनती जुफ़्त होनी चाहिए। मसलन डेटा में तीन वन हैं, तो पैरिटी बिट भी वन होगा।", "even parity: 1011000 has three 1s, so parity bit = 1"),
        P("Overrun error: old character overwritten before it was read", "ओवररन, जब सी पी यू ने पिछला कैरेक्टर पढ़ा ही नहीं, और नया उसके ऊपर आ कर लिख गया। पहला गया हाथ से, दोबारा मँगवाना पड़ेगा।", "asynchronous • the first character is lost"),
        P("Under-run error: no character ready to send", "और अंडररन इसका उल्टा है। भेजने का वक़्त आ गया, मगर कैरेक्टर तैयार नहीं। तो ट्रांसमीटर आइडल कैरेक्टर डाल देता है।", "synchronous • transmitter inserts an idle character"),
    ]),
    anim("io_bus", "System Bus and I/O Bus", "I/O Buses", "I/O Buses", [
        "अब आख़िरी बड़ा टॉपिक, आई ओ बसेज़। पुराने कंप्यूटर्स में एक ही बस थी। मेमोरी भी उसी पर, डिवाइसेज़ भी उसी पर, यानी बैंडविड्थ सब में बँट जाती थी। घर का एक वाई फ़ाई और दस मोबाइल, बिल्कुल वही हाल।",
        "फिर मेमोरी के लिए अलग बस बनी, और डिवाइसेज़ के लिए अलग, जैसे पी सी आई और आई एस ए। ये बसेज़ स्टैंडर्ड होती हैं, इसलिए किसी भी कंपनी का कार्ड लगा लो, चल जाएगा, और सिस्टम अपग्रेड करना आसान हो जाता है।",
        "मगर हर बस की बैंडविड्थ फ़िक्स है। एग्ज़ाम्पल देखिए। बस एक साइकल में चार बाइट्स देती है, और तीस मेगाहर्ट्ज़ पर चलती है। तीस ज़र्ब चार, एक सौ बीस मेगाबाइट पर सेकंड। हार्ड ड्राइव को चालीस चाहिए, वीडियो कार्ड को एक सौ अट्ठाईस, कुल एक सौ अड़सठ। बस इतना दे ही नहीं सकती, तो एक या दोनों डिवाइसेज़ धीमी चलेंगी।"]),
    points("Bus Arbitration", "Bus Arbitration", "Bus arbitration", [
        P("Many devices want the bus: who goes first?", "सोचिए, अगर दो डिवाइसेज़ एक ही वक़्त में बस माँग लें, तो किसे मिले? इसका फ़ैसला आर्बिट्रेशन स्कीम करती है।", "decided by the bus arbiter"),
        P("Highest priority first (SCSI: every device has an ID)", "एक तरीक़ा, जिसकी प्रायोरिटी ज़्यादा, वो पहले। स्कज़ी में हर डिवाइस का अपना आई डी होता है। बनाना आसान है।", "+ easy to implement"),
        P("Problem: starvation of low-priority devices", "लेकिन कम प्रायोरिटी वाली डिवाइस को शायद कभी बारी ही न मिले। इसे स्टारवेशन कहते हैं। बैंक की लाइन में अगर हर बार कोई वी आई पी आगे घुस जाए, तो आप शाम तक वहीं खड़े रहेंगे।"),
        P("Better: the longest-waiting device goes first", "दूसरा तरीक़ा ज़्यादा इंसाफ़ वाला है। जो सबसे देर से इंतज़ार कर रहा है, पहले उसकी बारी।"),
    ]),
    {"type": "code", "heading": "Example 2: 50 Million IOPS?", "chapter": "IOPS Example", "handout": H + "Example # 2", "lang": "text", "compile": False,
     "code": "Bus request        = 10 ns\nArbitration        = 10 ns\nOperation          = 15 ns\n\nTime allowed = 1 / (50 x 10^6) = 20 ns\nTime needed  = 10 + 10 + 15   = 35 ns\n\nMax IOPS = 1 / (35 x 10^-9)\n         = 28.6 million",
     "steps": [
         {"lines": [[1, 3]], "note": "Can this bus do 50 million IOPS?", "say": "चलिए दूसरा न्यूमेरिकल भी कर लेते हैं, ये पेपर में सीधा आ सकता है। बस माँगने में दस नैनो सेकंड, आर्बिट्रेशन में दस, और ऑपरेशन में पंद्रह। क्या ये बस एक सेकंड में पचास मिलियन आई ओ ऑपरेशन्स कर लेगी?"},
         {"lines": [5, 6], "note": "35 ns > 20 ns", "say": "पहले देखिए वक़्त कितना मिल रहा है। एक को पचास मिलियन से डिवाइड किया, तो हर ऑपरेशन के लिए बीस नैनो सेकंड। और ज़रूरत कितने की है? तीनों जमा कीजिए, पैंतीस।"},
         {"lines": [[8, 9]], "note": "Answer: NO", "output": "28.6 million < 50 million", "say": "बीस में पैंतीस का काम नहीं होगा। तो असल हद निकालिए, एक बटा पैंतीस नैनो सेकंड, यानी अट्ठाईस पॉइंट छह मिलियन। जवाब है, नहीं कर सकती। यूनिट्स ध्यान से लिखिएगा, नंबर वहीं कटते हैं।"}]},
    mcq("If the I/O time stays 20 s while the CPU time falls from 180 s to 17 s, the I/O share becomes about:",
        ["10%", "20%", "54%", "85%"], 2,
        "क़लम उठा लीजिए, छह सवालों का छोटा सा टेस्ट है। सी पी यू टाइम सत्रह सेकंड रह गया, आई ओ वही बीस। आई ओ का हिस्सा कितना बना?",
        "यहाँ सी ठीक है। बीस को सैंतीस से डिवाइड किया, तक़रीबन चौवन परसेंट।"),
    mcq("Which processor uses memory-mapped I/O, with no separate I/O space?",
        ["SRC", "Pentium", "Every x86 processor", "None of these"], 0,
        "अगला। किस प्रोसेसर में अलग आई ओ स्पेस नहीं है, और डिवाइसेज़ मेमोरी के ऐड्रेसेज़ पर ही लगती हैं?",
        "इसका जवाब ए है, हमारा एस आर सी। पेंटियम और बाक़ी एक्स एटी सिक्स वाले इन और आउट के साथ अलग स्पेस रखते हैं।"),
    mcq("Transfers between the CPU and main memory are an example of:",
        ["Synchronous transmission", "Semi-synchronous transmission", "Asynchronous transmission", "Serial transmission"], 1,
        "तीसरा सवाल। सी पी यू और मेन मेमोरी के बीच का ट्रांसफ़र कौन सी क़िस्म का है?",
        "सही चॉइस बी है, सेमी सिंक्रोनस। रजिस्टर से रजिस्टर होता, तो सिंक्रोनस कहते। ये दोनों एग्ज़ाम्पल्स अक्सर आपस में मिला दिए जाते हैं।"),
    mcq("A 0 is received where the stop bit should be. This is a(n):",
        ["Parity error", "Overrun error", "Under-run error", "Framing error"], 3,
        "चौथे पर चलें। स्टॉप बिट की जगह ज़ीरो आ गया, ये कौन सी एरर हुई?",
        "बिल्कुल, डी, फ़्रेमिंग एरर। कैरेक्टर का फ़्रेम ही ठीक से बंद नहीं हुआ।"),
    mcq("A bus runs at 30 MHz and moves 4 bytes per cycle. Its maximum bandwidth is:",
        ["7.5 MB/s", "120 MB/s", "168 MB/s", "34 MB/s"], 1,
        "ये पाँचवाँ ज़बानी हो जाएगा। तीस मेगाहर्ट्ज़ की बस, हर साइकल में चार बाइट्स। बैंडविड्थ कितनी?",
        "हाँ जी, बी, एक सौ बीस मेगाबाइट पर सेकंड। एक सौ अड़सठ तो डिवाइसेज़ की डिमांड थी, इसमें मत फँसिएगा।"),
    mcq("With fixed priorities, a low-priority device may never get the bus. This is called:",
        ["Starvation", "Buffering", "Handshaking", "Partial decoding"], 0,
        "और छठा, इसी के साथ टेस्ट पूरा। कम प्रायोरिटी वाली डिवाइस को बारी ही न मिले, इसका नाम?",
        "वही बैंक की लाइन वाली बात, ए, स्टारवेशन। अपना स्कोर कमेंट में छोड़ जाइए, देखते हैं छह में से छह किसके आए।"),
    {"type": "summary", "heading": "Quick Revision", "chapter": "Quick Revision",
     "points": ["I/O vs memory: speed, asynchronous, noise, mechanical",
                "I/O port: buffering + control + status information",
                "Isolated: separate space, in/out • memory-mapped: one space",
                "Synchronous • semi-synchronous • asynchronous (handshake)",
                "Serial: cheap, far, slow • parallel: fast, costly",
                "Shared bus: fixed bandwidth, arbitration, starvation"],
     "say": ["कॉपी बंद करने से पहले छह लाइनें। आई ओ मेमोरी से चार चीज़ों में अलग है, रफ़्तार, क्लॉक, शोर और मैकेनिकल पुर्ज़े।",
             "फिर आई ओ पोर्ट, जो डेटा रोकता है, हुक्म रखता है, और ख़बर देता है।",
             "आइसोलेटेड में दो ऐड्रेस स्पेस, मेमोरी मैप्ड में एक।",
             "टाइमिंग के तीन तरीक़े, और हैंडशेक सिर्फ़ एसिंक्रोनस वाले में रेडी और एक्नॉलेज से।",
             "सीरियल सस्ता और दूर तक, पैरेलल तेज़ मगर महँगा।",
             "और बस की बैंडविड्थ सब में बँटती है, बारी का फ़ैसला आर्बिट्रेशन करता है।"]},
    {"type": "outro", "heading": "Lecture 23 Complete!", "next": "Lecture 24: Designing Parallel I/O Ports",
     "say": "घर में जो भी डिवाइस पड़ी है, माउस, प्रिंटर या यू एस बी, उसे उठा कर ख़ुद से पूछिए, इसका डेटा सीरियल जाता है या पैरेलल? यू एस बी के नाम में ही जवाब छुपा है। अगली बार हम अपने हाथ से पैरेलल इनपुट और आउटपुट पोर्ट डिज़ाइन करेंगे, डिकोडर समेत।"},
]

L = {"subject": "CS501", "lecture": 23, "title": "I/O Subsystems", "thumb_title": "I/O Subsystems & Buses",
     "youtube": {
         "titles": ["CS501 Lecture 23 in Urdu | I/O Subsystems, Memory-Mapped vs Isolated I/O & I/O Buses | VU",
                    "CS501 Lecture 23 | I/O Interface, Handshaking, Serial vs Parallel Transfer | Virtual University",
                    "CS501 Short Lecture 23: I/O Subsystems Explained in Easy Urdu | VU"],
         "description": "Easy Urdu explanation of CS501 Lecture 23: how I/O subsystems differ from memory, device drivers, why I/O performance matters (worked table), I/O interface and I/O ports, memory-mapped vs isolated I/O, design considerations, synchronous, semi-synchronous and asynchronous transfers with timing diagrams, serial and parallel transfer, serial communication errors, I/O buses, bus arbitration, and the bandwidth and IOPS examples solved step by step.",
         "tags": ["cs501 lecture 23", "io subsystems", "memory mapped io", "isolated io", "handshaking", "serial and parallel transfer",
                  "bus arbitration", "io buses", "framing error overrun error"],
         "hashtags": ["#CS501", "#ComputerArchitecture", "#IOSubsystem"]},
     "slides": S}
Path("subjects/CS501/lectures/L23.json").write_text(json.dumps(L, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
