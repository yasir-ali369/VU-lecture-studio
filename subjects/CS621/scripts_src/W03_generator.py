"""CS621 Week 3 script. Run from repo root -> subjects/CS621/lectures/W03.json"""
import json
H = lambda t: f"Week 3 › {t}"
S = []
S.append({"type":"title","heading":"Shared vs Distributed Memory & Flynn's Classification",
 "sub":"Shared Memory • Distributed Memory • SISD • SIMD • MISD • MIMD • SIMD vs MIMD",
 "say":"मेमोरी कैसे बाँटी जाए, ये पैरेलल कंप्यूटिंग का सबसे बुनियादी सवाल है, और आज इसी से बात शुरू होगी। फिर उन्नीस सौ छियासठ की वो क्लासिफ़िकेशन जिसके चार नाम हर पेपर में आते हैं, सिस्ड, सिम्ड, मिस्ड और मिम्ड। आख़िर में क्विज़ है।"})
S.append({"type":"points","heading":"Your Handout: Week 3 Topics","chapter":"Week 3 Topics","handout":"Week 3 • 7 topics",
 "points":[
  {"text":"Shared Memory & Distributed Memory","say":"हैंडआउट में इस वीक के सात टॉपिक्स हैं। पहला, शेयर्ड मेमोरी और डिस्ट्रीब्यूटेड मेमोरी।"},
  {"text":"Flynn's classification of computer architectures","say":"फिर फ़्लिन्स क्लासिफ़िकेशन।"},
  {"text":"SISD, SIMD, MISD, MIMD","detail":"One topic for each","say":"उसके बाद चारों क़िस्में, हर एक का अलग टॉपिक।"},
  {"text":"SIMD – MIMD comparison","say":"और आख़िर में सिम्ड और मिम्ड का मुक़ाबला।"}]})
S.append({"type":"definition","heading":"Shared Memory","chapter":"Shared Memory","handout":H("Shared Memory"),
 "term":"Shared Memory",
 "meaning":"A memory architecture that allows multiple processors or threads to access the same memory space.",
 "example":"Used for communication and synchronization between processes or threads",
 "say":["शेयर्ड मेमोरी का मतलब, कई प्रोसेसर्स या थ्रेड्स एक ही मेमोरी स्पेस इस्तेमाल करते हैं।",
        "एक ऑफ़िस सोचिए जहाँ सबके सामने एक ही वाइटबोर्ड है। कोई कुछ लिखे, बाक़ी सब फ़ौरन पढ़ सकते हैं। बातचीत और आपस का तालमेल इसी बोर्ड के ज़रिए होता है।"]})
S.append({"type":"points","heading":"Shared Memory: Key Points","handout":H("Shared Memory"),
 "points":[
  {"text":"Direct access to global memory and I/O","detail":"Through a bus or fast switching network","say":"हर प्रोसेसर को ग्लोबल मेमोरी और आई ओ तक सीधी पहुँच है, बस के ज़रिए या एक तेज़ स्विचिंग नेटवर्क से।"},
  {"text":"Each processor also has its own cache","say":"साथ में हर प्रोसेसर का अपना कैश भी होता है।"},
  {"text":"Cache coherency protocol keeps data consistent","say":"अब मसला ये कि अगर एक प्रोसेसर ने अपने कैश में वैल्यू बदल दी, तो दूसरे के पास पुरानी तो नहीं रह गई? ये गड़बड़ कैश कोहेरेंसी प्रोटोकॉल रोकता है।"},
  {"text":"Data structures shared in a global address space","say":"डेटा स्ट्रक्चर्स एक ही ग्लोबल एड्रेस स्पेस में होते हैं।"},
  {"text":"Concurrent access must be coordinated","say":"और चूँकि सब एक साथ लिख पढ़ सकते हैं, इसलिए उनको तरतीब देना पड़ती है, वरना दो लोग एक ही जगह एक साथ लिख देंगे।"},
  {"text":"Programming: multithreading, OpenMP","say":"इसके प्रोग्रामिंग मॉडल्स हैं मल्टीथ्रेडिंग, यानी थ्रेड लाइब्रेरीज़, और ओपन एम पी।"}]})
S.append({"type":"definition","heading":"Distributed Memory","chapter":"Distributed Memory","handout":H("Distributed Memory"),
 "term":"Distributed Memory",
 "meaning":"Each processor has its own private memory; processors communicate only by sending and receiving messages.",
 "example":"One processor's memory is NOT directly accessible by the others",
 "say":["डिस्ट्रीब्यूटेड मेमोरी में हर प्रोसेसर की अपनी प्राइवेट मेमोरी है, और दूसरा प्रोसेसर उसे सीधे नहीं देख सकता।",
        "अब वाइटबोर्ड नहीं रहा, हर बंदे की अपनी डायरी है। किसी को कुछ बताना हो तो बाक़ायदा मैसेज भेजना पड़ता है, जैसे व्हाट्सऐप पर। इसी को मैसेज पासिंग कहते हैं।"]})
S.append({"type":"points","heading":"Distributed Memory: Key Points","handout":H("Distributed Memory"),
 "points":[
  {"text":"Direct access only to local memory","say":"हर प्रोसेसर सिर्फ़ अपनी लोकल मेमोरी तक सीधा पहुँचता है।"},
  {"text":"Connected via a high-speed interconnect","say":"प्रोसेसर्स एक तेज़ इंटरकनेक्ट से जुड़े होते हैं।"},
  {"text":"Data structures must be distributed","say":"डेटा भी बाँटना पड़ता है, हर एक के पास अपना हिस्सा।"},
  {"text":"Explicit send / receive messages","say":"और डेटा का लेन देन साफ़ साफ़ सेंड और रिसीव मैसेजेज़ से होता है।"},
  {"text":"Standard: MPI","detail":"Others: PVM, PARMACS, Express, P4, Chameleon","say":"यहाँ का सबसे आम स्टैंडर्ड एम पी आई है। बाक़ी नाम भी हैं, पी वी एम, पारमैक्स, एक्सप्रेस, पी फ़ोर, कमीलियन। एम सी क्यू में ओपन एम पी और एम पी आई की जगह बदल कर देते हैं, तो जोड़ी याद रखें, शेयर्ड के साथ ओपन एम पी, डिस्ट्रीब्यूटेड के साथ एम पी आई।"}]})
S.append({"type":"anim","preset":"parallel_vs_distributed","heading":"Shared vs Distributed Memory: Watch","chapter":"Shared vs Distributed (animation)","handout":H("Architecture of Shared / Distributed Memory"),
 "steps":[{"stage":0,"say":"तस्वीर में देखिए। एक तरफ़ प्रोसेसर्स, बीच में बस, और सबकी एक ही शेयर्ड मेमोरी।"},
          {"stage":1,"say":"दूसरी तरफ़ हर कंप्यूटर की अपनी मेमोरी है, और बात चीत नेटवर्क पर मैसेजेज़ से हो रही है।"},
          {"stage":2,"say":"दोनों साथ रखें तो फ़र्क़ साफ़ है। एक में मेमोरी साझा, दूसरे में बँटी हुई।"}]})
S.append({"type":"definition","heading":"Flynn's Classification (1966)","chapter":"Flynn's Classification","handout":H("Flynn's classification of computer architectures"),
 "term":"Flynn's Classification",
 "meaning":"Michael J. Flynn classified computers by the multiplicity of instruction streams and data streams.",
 "example":"Basis: instruction stream • data stream • single vs multiple",
 "say":["अब फ़्लिन्स क्लासिफ़िकेशन। माइकल जे फ़्लिन ने उन्नीस सौ छियासठ में कंप्यूटर्स को दो चीज़ों की बुनियाद पर बाँटा, इंस्ट्रक्शन स्ट्रीम और डेटा स्ट्रीम।",
        "सवाल बस ये है कि एक वक़्त में इंस्ट्रक्शन्स की कितनी धारें चल रही हैं, एक या कई, और डेटा की कितनी, एक या कई। दो सवाल, हर एक के दो जवाब, तो चार क़िस्में बनती हैं।"]})
S.append({"type":"anim","preset":"categories","heading":"The 4 Classes","handout":H("Flynn's classification"),
 "groups":[{"title":"Single Instruction","items":[{"label":"SISD","sub":"Single Data"},{"label":"SIMD","sub":"Multiple Data"}]},
           {"title":"Multiple Instruction","items":[{"label":"MISD","sub":"Single Data"},{"label":"MIMD","sub":"Multiple Data"}]}],
 "steps":[{"stage":0,"say":"एक इंस्ट्रक्शन स्ट्रीम वाली दो, सिस्ड, यानी सिंगल डेटा, और सिम्ड, यानी मल्टिपल डेटा।"},
          {"stage":1,"say":"और कई इंस्ट्रक्शन स्ट्रीम्स वाली दो, मिस्ड और मिम्ड। नाम का पहला हिस्सा इंस्ट्रक्शन बताता है, दूसरा डेटा। ये तरीक़ा याद हो जाए तो चारों की डेफ़िनिशन ख़ुद बन जाती है।"}]})
S.append({"type":"points","heading":"SISD: Single Instruction, Single Data","chapter":"SISD","handout":H("SISD"),
 "points":[
  {"text":"Traditional von Neumann architecture","detail":"One sequential processing element, one data stream","say":"सिस्ड वो पुराना, सीधा सादा वॉन न्यूमैन कंप्यूटर है। एक प्रोसेसिंग एलिमेंट, एक के बाद एक इंस्ट्रक्शन, एक डेटा स्ट्रीम पर।"},
  {"text":"Non-pipelined, GPRs + special registers","detail":"PC, MDR, MAR, IR","say":"आम तौर पर नॉन पाइपलाइन्ड, जनरल पर्पज़ रजिस्टर्स के साथ कुछ स्पेशल रजिस्टर्स, जैसे प्रोग्राम काउंटर, मेमोरी डेटा रजिस्टर, मेमोरी एड्रेस रजिस्टर, और इंस्ट्रक्शन रजिस्टर।"},
  {"text":"A serial computer","say":"यानी ये एक सीरियल कंप्यूटर है।"},
  {"text":"Example: a PC with a single processor","say":"मिसाल, एक प्रोसेसर वाला आम पर्सनल कंप्यूटर।"}]})
S.append({"type":"points","heading":"SIMD: Single Instruction, Multiple Data","chapter":"SIMD","handout":H("SIMD"),
 "points":[
  {"text":"One operation on many data items at once","say":"सिम्ड में एक ही ऑपरेशन एक साथ बहुत सारे डेटा पर होता है।"},
  {"text":"All processors: same instruction, different data","detail":"Synchronous, lockstep","say":"सारे प्रोसेसर्स एक ही इंस्ट्रक्शन चलाते हैं, मगर हर एक अपने अलग डेटा पर, और बिल्कुल साथ साथ क़दम मिला कर, जिसे लॉकस्टेप कहते हैं। पीटी की क्लास सोचिए, एक सीटी पर सारे बच्चे एक ही हरकत करते हैं।"},
  {"text":"Big speedups: linear algebra, image/video","say":"इसी लिए लीनियर अलजेब्रा, या इमेज और वीडियो की एन्कोडिंग डीकोडिंग में बहुत रफ़्तार देता है, जहाँ लाखों पिक्सल्स पर एक ही काम करना होता है।"},
  {"text":"Shared or distributed memory","say":"मेमोरी शेयर्ड भी हो सकती है और डिस्ट्रीब्यूटेड भी।"},
  {"text":"Examples: Wireless MMX unit, CM-1, CM-2, DAP, MasPar MP-1","say":"मिसालें, वायरलेस एम एम एक्स यूनिट, सी एम वन, सी एम टू, डैप, और मासपार एम पी वन।"}]})
S.append({"type":"flow","heading":"SIMD Architecture & Schemes","chapter":"SIMD Architecture","handout":H("SIMD Architecture, SIMD Schemes"),
 "steps":[{"label":"Front-end von Neumann computer","say":"सिम्ड के दो हिस्से होते हैं। पहला, एक फ़्रंट एंड वॉन न्यूमैन कंप्यूटर।"},
          {"label":"Processor array","sub":"On the front end's memory bus","say":"दूसरा, प्रोसेसर्स की एक एरे, जो फ़्रंट एंड की मेमोरी बस से जुड़ी होती है।"},
          {"label":"Scheme 1","sub":"Each processor has local memory","say":"इसकी दो कॉन्फ़िगरेशन स्कीम्स हैं। स्कीम वन में हर प्रोसेसर की अपनी लोकल मेमोरी।"},
          {"label":"Scheme 2","sub":"Processors ↔ memory via interconnection network","say":"और स्कीम टू में प्रोसेसर्स और मेमोरी मॉड्यूल्स एक इंटरकनेक्शन नेटवर्क के ज़रिए आपस में बात करते हैं।"}]})
S.append({"type":"points","heading":"MISD: Multiple Instruction, Single Data","chapter":"MISD","handout":H("MISD"),
 "points":[
  {"text":"Pipeline of independent functional units","detail":"Same data stream, result passed to the next unit","say":"मिस्ड में कई फ़ंक्शनल यूनिट्स एक पाइपलाइन की तरह होती हैं। हर यूनिट अपना अलग काम करती है, लेकिन डेटा एक ही है, और नतीजा अगली यूनिट को आगे बढ़ा दिया जाता है।"},
  {"text":"Special purpose; great when fault tolerance is critical","say":"ये स्पेशल पर्पज़ कंप्यूटर है, और वहाँ बेहतरीन जहाँ ग़लती की कोई गुंजाइश नहीं।"},
  {"text":"Different systems, same data, must agree","say":"अलग अलग सिस्टम्स एक ही डेटा पर काम करते हैं और उनका जवाब आपस में मिलना चाहिए। जैसे तीन अकाउंटेंट्स एक ही हिसाब अलग अलग तरीक़े से करें, और तभी मानें जब तीनों का जवाब एक हो।"},
  {"text":"Rarely used: space flight control computers","detail":"Example: systolic array","say":"इसी लिए ये बहुत कम इस्तेमाल होता है, जैसे स्पेस फ़्लाइट कंट्रोल कंप्यूटर्स में, और इसकी मिसाल है सिस्टॉलिक एरे।"}]})
S.append({"type":"points","heading":"MIMD: Multiple Instruction, Multiple Data","chapter":"MIMD","handout":H("MIMD"),
 "points":[
  {"text":"Different instructions on different data, at once","say":"मिम्ड में हर प्रोसेसर एक ही वक़्त में अलग इंस्ट्रक्शन, अलग डेटा पर चला सकता है।"},
  {"text":"Each processor has its own program","detail":"One instruction stream per program","say":"हर प्रोसेसर का अपना प्रोग्राम होता है, और हर प्रोग्राम से अपनी इंस्ट्रक्शन स्ट्रीम निकलती है।"},
  {"text":"Each does any operation, independent of others","say":"कोई प्रोसेसर क्या कर रहा है, इससे दूसरे को कोई फ़र्क़ नहीं पड़ता। जैसे एक किचन में एक शेफ़ रोटी बना रहा है, दूसरा सालन, तीसरा सलाद।"},
  {"text":"Multiple processors + memory modules + network","detail":"Shared or distributed memory","say":"ये कई प्रोसेसर्स और मेमोरी मॉड्यूल्स से बनता है जो किसी इंटरकनेक्शन नेटवर्क से जुड़े हों, और मेमोरी शेयर्ड भी हो सकती है, डिस्ट्रीब्यूटेड भी।"},
  {"text":"Examples: S-1, Cray-3, Cray T90, Cray T3E","detail":"Multiprocessor PCs, 370/168 MP","say":"मिसालें, एस वन, क्रे थ्री, क्रे टी नाइनटी, क्रे टी थ्री ई, मल्टीप्रोसेसर पी सीज़, और थ्री सेवनटी बटा वन सिक्सटी एट एम पी। आज के मल्टी कोर लैपटॉप्स भी इसी ख़ानदान से हैं।"}]})
S.append({"type":"compare","heading":"MIMD: Two Organizations","chapter":"MIMD Shared Memory & Message Passing","handout":H("MIMD Shared Memory & Message Passing"),
 "left":{"title":"Shared Memory","items":["Read/write a global memory","Any processor reaches any memory","Bus + cache controller"]},
 "right":{"title":"Message Passing","items":["Point-to-point","Own local memory only","Send / receive operations","Static networks, synchronized"]},
 "say":["मिम्ड की दो कॉन्फ़िगरेशन्स हैं। शेयर्ड मेमोरी ऑर्गेनाइज़ेशन में तालमेल एक ग्लोबल मेमोरी में लिख पढ़ कर होता है, और आम तौर पर सर्वर्स एक बस और कैश मेमोरी कंट्रोलर के ज़रिए बात करते हैं।",
        "मैसेज पासिंग में पॉइंट टू पॉइंट बात होती है। हर प्रोसेसर सिर्फ़ अपनी मेमोरी देखता है, सेंड और रिसीव से बात करता है, लोकल बात चीत के लिए स्टैटिक नेटवर्क्स इस्तेमाल होते हैं, और सबको आपस में सिंक्रोनाइज़ रहना पड़ता है। यानी वही दो रास्ते जो वीडियो के शुरू में देखे थे, अब मिम्ड के अंदर।"]})
S.append({"type":"compare","heading":"SIMD vs MIMD","chapter":"SIMD-MIMD Comparison","handout":H("SIMD-MIMD Comparison"),
 "left":{"title":"SIMD","items":["Less hardware (1 control unit)","Less expensive","Synchronous","One program copy → less memory"]},
 "right":{"title":"MIMD","items":["More hardware","More expensive","Asynchronous","Program copy per PE → more memory","More complex & efficient"]},
 "say":["आख़िर में सिम्ड और मिम्ड का मुक़ाबला, जो पेपर का पक्का सवाल है। सिम्ड में एक ही कंट्रोल यूनिट है, तो हार्डवेयर कम और ख़र्चा भी कम।",
        "सिम्ड सिंक्रोनस है, सब एक ताल पर, जबकि मिम्ड एसिंक्रोनस, हर कोई अपनी रफ़्तार से।",
        "मिम्ड में हर प्रोसेसिंग एलिमेंट प्रोग्राम की अपनी कॉपी रखता है, इसलिए मेमोरी ज़्यादा लगती है, जबकि सिम्ड में एक ही कॉपी काफ़ी है। और हैंडआउट के मुताबिक़ मिम्ड ज़्यादा कॉम्प्लेक्स भी है और ज़्यादा एफ़िशिएंट भी।"]})
MC = [
 ("Which programming model is most widely used for distributed memory systems?", ["OpenMP","MPI","Thread libraries","Cache coherency"],1,
  "डिस्ट्रीब्यूटेड मेमोरी सिस्टम्स के लिए सबसे ज़्यादा इस्तेमाल होने वाला प्रोग्रामिंग स्टैंडर्ड कौन सा है?",
  "बी, एम पी आई। ओपन एम पी और थ्रेड्स शेयर्ड मेमोरी वाले हैं।"),
 ("Flynn classified computers on the basis of:", ["Memory size","Clock speed","Instruction and data streams","Number of buses"],2,
  "फ़्लिन ने कंप्यूटर्स को किस बुनियाद पर बाँटा था?",
  "सी, इंस्ट्रक्शन स्ट्रीम्स और डेटा स्ट्रीम्स की गिनती पर।"),
 ("A conventional single-processor von Neumann computer is classified as:", ["SISD","SIMD","MISD","MIMD"],0,
  "एक प्रोसेसर वाला आम वॉन न्यूमैन कंप्यूटर किस क़िस्म में आता है?",
  "ए, सिस्ड। एक इंस्ट्रक्शन, एक डेटा।"),
 ("Systolic array is an example of:", ["SIMD","MIMD","SISD","MISD"],3,
  "सिस्टॉलिक एरे किसकी मिसाल है?",
  "डी, मिस्ड। ये वाला अक्सर ग़लत होता है, क्योंकि मिस्ड की मिसालें कम ही याद रहती हैं।"),
 ("Compared to MIMD, SIMD:", ["Needs more hardware","Is asynchronous","Needs less memory (one program copy)","Is more expensive"],2,
  "मिम्ड के मुक़ाबले सिम्ड के बारे में कौन सी बात सही है?",
  "सी, सिम्ड कम मेमोरी लेता है क्योंकि प्रोग्राम की एक ही कॉपी रखता है। बाक़ी तीनों बातें मिम्ड की हैं।"),
]
for q,o,a,s,r in MC:
    S.append({"type":"mcq","question":q,"options":o,"answer":a,"say":s,"reveal_say":r})
S.append({"type":"summary","heading":"Quick Revision: Week 3","chapter":"Quick Revision","points":[
  "Shared memory: one global space, cache coherency, OpenMP",
  "Distributed memory: private memory, messages, MPI",
  "Flynn (1966): instruction streams × data streams",
  "SISD: von Neumann PC • SIMD: lockstep, CM-2, MasPar",
  "MISD: fault tolerance, systolic array • MIMD: Cray",
  "SIMD: cheaper, synchronous, 1 program copy"],
 "say":["वीक थ्री एक नज़र में। शेयर्ड मेमोरी, एक ग्लोबल स्पेस, कैश कोहेरेंसी, और ओपन एम पी।",
        "डिस्ट्रीब्यूटेड मेमोरी, अपनी अपनी मेमोरी, मैसेजेज़, और एम पी आई।",
        "फ़्लिन, उन्नीस सौ छियासठ, इंस्ट्रक्शन और डेटा स्ट्रीम्स।",
        "सिस्ड आम पी सी, सिम्ड लॉकस्टेप वाला।",
        "मिस्ड फ़ॉल्ट टॉलरेंस और सिस्टॉलिक एरे, मिम्ड क्रे वाले सुपर कंप्यूटर्स।",
        "और सिम्ड सस्ता, सिंक्रोनस, और एक ही प्रोग्राम कॉपी वाला।"]})
S.append({"type":"outro","heading":"Week 3 Complete!","next":"Week 4 in the next video",
 "say":"अब अगर कोई पूछे कि आपका लैपटॉप फ़्लिन के हिसाब से क्या है, तो जवाब आपके पास है। अगले वीक की वीडियो भी जल्द आएगी। ये वाली काम की लगी हो तो क्लास ग्रुप में भेज दीजिए, और कोई बात उलझी रह गई हो तो कमेंट में पूछ लीजिए।"})
out = {"subject":"CS621","lecture":3,"unit":"week","title":"Shared vs Distributed Memory & Flynn's Classification","thumb_title":"Shared Memory & Flynn's Classification","slides":S,
 "youtube":{"titles":["CS621 Week 3 in Urdu | Shared vs Distributed Memory & Flynn's Classification | VU",
   "CS621 Parallel and Distributed Computing Week 3 | Flynn's Taxonomy Easy Urdu | Virtual University",
   "CS621 Short Lecture Week 3: SIMD vs MIMD with Examples in Urdu | VU"],
  "description":"Easy Urdu explanation of CS621 Week 3: shared memory vs distributed memory (OpenMP, MPI), Flynn's classification of computer architectures (1966), SISD, SIMD (architecture and schemes), MISD, MIMD (shared memory and message passing organizations) and the SIMD vs MIMD comparison.",
  "tags":["cs621 week 3","shared memory vs distributed memory","flynn's classification","sisd simd misd mimd","simd vs mimd","flynn taxonomy urdu","cs621 handouts","cs621 midterm preparation"],
  "hashtags":["#ParallelComputing","#FlynnsTaxonomy"]}}
json.dump(out, open("subjects/CS621/lectures/W03.json","w"), ensure_ascii=False, indent=1)
print(len(S))
