"""CS501 Lecture 6 script. Run from repo root -> subjects/CS501/lectures/L06.json
Owner rule 2026-12-14 (permanent): every beat opens with an easy word, short clear sentences, talk with the students."""
import json
H = lambda t: f"Lecture 6 › {t}"
S = []
S.append({"type":"title","heading":"RTL Using Digital Logic Circuits",
 "sub":"D Flip-Flop • Registers • Multiplexer • Tri-state Buffer • Buses • Adder Path • Barrel Shifter",
 "say":"अब तक हमने आर टी एल में लिखा कि मशीन क्या करती है। आज देखेंगे कि ये सब असल में तारों और गेट्स से बनता कैसे है। रजिस्टर्स, बस, ऐडर, और एक बहुत ही प्यारी चीज़, बैरल शिफ़्टर। आख़िर में क्विज़ भी है।"})
S.append({"type":"points","heading":"Your Handout: Lecture 6 Topics","chapter":"Lecture 6 Topics","handout":H("Summary"),
 "points":[
  {"text":"Behavioral RTL of the SRC (continued)","detail":"Same iE list as Lecture 5 — quick recap","say":"हैंडआउट में दो हिस्से हैं। पहला, एस आर सी का बिहेवियरल आर टी एल। ये वही इंस्ट्रक्शन सेट वाली लिस्ट है जो हमने पिछले लेक्चर में पूरी देख ली थी, तो उसे बस एक मिनट में दोहराएँगे।"},
  {"text":"Implementing register transfers using digital logic circuits","say":"और दूसरा, असल नया हिस्सा, रजिस्टर ट्रांसफ़र्स को डिजिटल लॉजिक सर्किट्स से बनाना। आज का सारा वक़्त इसी को देंगे।"}]})
S.append({"type":"points","heading":"Quick Recap: iE, the Instruction Set in RTL","chapter":"Recap: iE in RTL","handout":H("Using behavioral RTL to describe the SRC"),
 "points":[
  {"text":"iE = long list of disjoint conditional statements","say":"तो याद कीजिए, आई ई कंडीशनल स्टेटमेंट्स की एक लंबी लिस्ट है, और एक वक़्त में उनमें से सिर्फ़ एक चलता है।"},
  {"text":"op 1-6 load/store • 8-9 branch • 12-24 ALU • 26-29 shift","say":"एक से छह लोड स्टोर, आठ और नौ ब्रांच, बारह से चौबीस ए एल यू, और छब्बीस से उनतीस शिफ़्ट्स।"},
  {"text":"op 0 nop (stall) • op 31 stop (Run ← 0)","say":"ज़ीरो नो ऑप और इकत्तीस स्टॉप।"},
  {"text":"After every iE → iF again: the fetch-execute cycle","say":"और हर इंस्ट्रक्शन के बाद फिर फ़ेच। ये सब आप पिछले लेक्चर में तफ़सील से देख चुके हैं। अब सवाल ये है कि ये बाईं तरफ़ वाला तीर, यानी रजिस्टर में कुछ डालना, हार्डवेयर में होता कैसे है?"}]})
S.append({"type":"definition","heading":"The Basic D Flip-Flop","chapter":"D Flip-Flop","handout":H("The basic D flip flop"),
 "term":"D Flip-Flop: a bi-stable device that stores ONE bit",
 "meaning":"Positive-edge triggered: on the leading (rising) clock edge it stores the D input — 1 = set, 0 = reset. A low on Clear resets it.",
 "example":"Building block of memory and CPU registers",
 "say":["तो शुरुआत सबसे छोटी ईंट से, डी फ़्लिप फ़्लॉप। ये बाइ स्टेबल डिवाइस है, यानी इसकी दो ही हालतें हैं, और ये एक बिट याद रखता है।",
        "पॉज़िटिव एज ट्रिगर्ड का मतलब ये है कि क्लॉक जब नीचे से ऊपर जाती है, बस उसी लम्हे ये अपने इनपुट को पकड़ लेता है। इनपुट वन हो तो सेट, ज़ीरो हो तो रीसेट।",
        "और क्लियर इनपुट पर लो सिग्नल आए तो ये रीसेट हो जाता है। मेमोरी हो या सी पी यू के रजिस्टर्स, सब इन्हीं ईंटों से बनते हैं।"]})
S.append({"type":"points","heading":"The n-bit Register","chapter":"n-bit Register","handout":H("The n-bit register"),
 "points":[
  {"text":"n flip-flops grouped together, working synchronously","say":"अब एन फ़्लिप फ़्लॉप्स को साथ जोड़ दें, तो एन बिट का रजिस्टर बन जाता है। सब एक साथ, एक ही क्लॉक पर काम करते हैं।"},
  {"text":"Clock inputs tied together, enable inputs tied together","say":"इनकी क्लॉक लाइनें भी आपस में जुड़ी होती हैं, और इनेबल लाइनें भी।"},
  {"text":"4-bit register: In0-In3, Out0-Out3, Clk, En","say":"हैंडआउट में चार बिट का रजिस्टर है। चार इनपुट्स, चार आउटपुट्स, एक क्लॉक, और एक इनेबल।"},
  {"text":"Store 1000: apply it to the inputs, En = 1, rising clock edge","detail":"If En is low, nothing is stored","say":"अब अगर इसमें वन ज़ीरो ज़ीरो ज़ीरो रखना है, तो ये नंबर इनपुट्स पर डालिए, इनेबल हाई कीजिए, और क्लॉक के ऊपर जाते ही नंबर अंदर। ध्यान रहे, इनेबल लो हो तो क्लॉक आने पर भी कुछ नहीं बदलेगा। यही चीज़ आगे पूरे डिज़ाइन की चाबी है।"}]})
S.append({"type":"definition","heading":"The n-to-1 Multiplexer","chapter":"Multiplexer","handout":H("The n-to-1 multiplexer"),
 "term":"n inputs → log₂ n select lines → 1 output",
 "meaning":"A combinational device that passes ONE of its n inputs to the output; the select (control) lines decide which one.",
 "example":"4-to-1 mux: 2 select lines; select = 11 → input line 3 goes out",
 "say":["अब मल्टीप्लेक्सर। इसे एक रेलवे का कांटा समझिए। बहुत सी पटरियाँ आती हैं, लेकिन आगे सिर्फ़ एक जाती है, और कांटा तय करता है कि कौन सी।",
        "ये कांटा सेलेक्ट लाइनें हैं। एन इनपुट्स हों तो लॉग बेस टू एन सेलेक्ट लाइनें चाहिएँ। चार इनपुट्स के लिए दो लाइनें।",
        "तो अगर चार टू वन मक्स से लाइन नंबर तीन बाहर निकालनी है, तो सेलेक्ट पर वन वन लगाइए, क्योंकि वन वन बाइनरी में तीन है। ये न्यूमेरिकल शक्ल में पेपर में अक्सर आता है।"]})
S.append({"type":"definition","heading":"Tri-state Buffers","chapter":"Tri-state Buffer","handout":H("Tri-state buffers"),
 "term":"Tri-state buffer: 1 input, 1 output, 1 enable",
 "meaning":"Enabled → the input reaches the output. Not enabled → HIGH IMPEDANCE (Z): electrically disconnected.",
 "example":"Inverting and non-inverting types • 4-bit unit: inputs 1100 appear only when enable is high",
 "say":["अब वो पुर्ज़ा जिसके बग़ैर बस बन ही नहीं सकती, ट्राई स्टेट बफ़र। इसका एक इनपुट, एक आउटपुट, और एक इनेबल लाइन है।",
        "इनेबल हो तो इनपुट सीधा आउटपुट तक पहुँचता है। इनेबल न हो तो आउटपुट हाई इम्पीडेंस हो जाता है, यानी तार ही कट गई हो जैसे। इसी तीसरी हालत की वजह से नाम ट्राई स्टेट है।",
        "इसकी दो क़िस्में हैं। नॉन इनवर्टिंग, जो इनपुट जैसा का तैसा देता है, और इनवर्टिंग, जो उल्टा करके देता है। आप सोच रहे होंगे कि तार काटने का क्या फ़ायदा? बस दो मिनट रुकिए, अगली स्लाइड पर जवाब है।"]})
S.append({"type":"code","heading":"Simple Conditional Transfer","chapter":"Conditional & Two-way Transfer","handout":H("Simple conditional transfer, Two-way transfers"),
 "lang":"text","compile":False,
 "code":"Cond : RD <- RS\n\nRS output -> RD input (wired)\ntransfer happens ONLY when RD is enabled\ncontrol signal: LRD = 1  (the condition)\n\nTwo-way transfer needs a path back:\nCond1 : RD <- RS\nCond2 : RS <- RD",
 "steps":[{"lines":[1],"note":"If Cond is true, copy RS into RD","say":"तो सबसे सादा ट्रांसफ़र देखिए। अगर कंडीशन सच है, तो सोर्स रजिस्टर आर एस का डेटा डेस्टिनेशन आर डी में चला जाए।"},
          {"lines":[[3,5]],"note":"The enable line = the control signal","say":"हार्डवेयर में आर एस का आउटपुट आर डी के इनपुट से तार से जुड़ा है। लेकिन डेटा तभी जाएगा जब आर डी इनेबल हो। यानी कंट्रोल सिग्नल ही असल में कंडीशन है। यहाँ एल आर डी बराबर वन।"},
          {"lines":[[7,9]],"note":"One path per direction","say":"और अगर दोनों तरफ़ ट्रांसफ़र चाहिए, तो आर डी से वापस आर एस तक भी एक रास्ता देना होगा। तब दो अलग कंडीशन्स पर दोनों तरफ़ कॉपी हो सकती है।"}]})
S.append({"type":"anim","preset":"register_bus","heading":"Connecting Many Registers: Why a Bus?","chapter":"Point-to-point vs Bus","handout":H("Connecting multiple registers, Buses, Register file"),
 "steps":[{"stage":0,"say":"अब असली प्रॉब्लम। मशीन में दो नहीं, बहुत से रजिस्टर्स हैं। अगर हर एक को हर दूसरे से तार से जोड़ें, तो देखिए कितना जाल बनता है। पाँच रजिस्टर्स के लिए बीस कनेक्शन्स, और आम फ़ॉर्मूला है एन गुणा एन माइनस वन। रजिस्टर्स बढ़े तो ये तरीक़ा चल ही नहीं सकता।"},
          {"stage":1,"say":"इसका हल है बस, यानी तारों का एक साझा रास्ता। हर रजिस्टर एक ट्राई स्टेट बफ़र के ज़रिए बस से जुड़ा है। अब जब आर वन आउट को हाई किया, तो सिर्फ़ आर वन का बफ़र खुला, और उसका डेटा बस पर आ गया। बाक़ी सब हाई इम्पीडेंस पर, यानी चुप। फिर एल आर फ़ाइव हाई किया, और आर फ़ाइव ने वो डेटा पढ़ लिया। तो उस सवाल का जवाब यही था, तार काटने वाली हालत की वजह से ही एक बस पर बहुत से रजिस्टर्स बैठ सकते हैं।"},
          {"stage":2,"say":"अब हिसाब वाला ट्रांसफ़र, आर फ़ोर बराबर आर थ्री जमा आर टू। एक बस पर एक वक़्त में एक ही चीज़ आ सकती है, तो ये तीन क़दमों में होता है। पहले आर थ्री बस पर, और ए रजिस्टर में। फिर आर टू बस पर, ऐडर ए और बस को जोड़ता है, और जवाब सी में। और आख़िर में सी बस पर, और आर फ़ोर में।"},
          {"stage":3,"say":"और आख़िर में बैरल शिफ़्टर। इनपुट वन ज़ीरो वन वन है, और कंट्रोल पर वन ज़ीरो, यानी दो जगह। देखिए, एक ही क्लॉक में पूरा नंबर दो जगह घूम गया। यही इसकी ख़ूबी है, जितनी चाहे शिफ़्ट्स, एक ही क्लॉक पीरियड में।"}]})
S.append({"type":"points","heading":"Buses and the Register File","chapter":"Register File with a Bus","handout":H("Buses, Register file implementation using the bus architecture"),
 "points":[
  {"text":"Bus = shared data path through a set of wires","say":"तो बस की डेफ़िनिशन, एक साझा डेटा रास्ता, यानी तारों का एक सेट जिससे बहुत से डिवाइसेज़ जुड़े हों।"},
  {"text":"Control: open-collector gates, tri-state buffers or multiplexers","say":"कौन से दो बात करेंगे, ये कंट्रोल सिग्नल्स तय करते हैं। और ये तीन तरह से बन सकते हैं, ओपन कलेक्टर गेट्स से, ट्राई स्टेट बफ़र्स से, या मल्टीप्लेक्सर्स से।"},
  {"text":"Register file: eight 4-bit registers R0-R7 on a 4-bit bus","detail":"4-bit tri-state units, e.g. R1out enables R1","say":"हैंडआउट वाली रजिस्टर फ़ाइल में आठ रजिस्टर्स हैं, आर ज़ीरो से आर सेवन, हर एक चार बिट का, और एक चार बिट की बस।"},
  {"text":"Only ONE register writes on the bus at a time","detail":"More than one may read it","say":"और सबसे इम्पॉर्टेंट उसूल। बस पर एक वक़्त में सिर्फ़ एक रजिस्टर लिख सकता है। पढ़ने वाले एक से ज़्यादा हो सकते हैं। ये लाइन एम सी क्यू में उलट कर भी पूछी जाती है, तो ध्यान से।"}]})
S.append({"type":"code","heading":"Transfer with Math: R4 ← R3 + R2","chapter":"Register Transfer with Addition","handout":H("Implementing register transfers with mathematical operations"),
 "lang":"text","compile":False,
 "code":"(opc=1) : R4 <- R3 + R2;\n\nStep  Control signals    Action\n1     R3out, LA          A  <- R3\n2     R2out, LC          C  <- A + bus\n3     Cout,  LR4         R4 <- C",
 "steps":[{"lines":[1],"note":"Extra hardware: register A, 4-bit adder, register C","say":"तो ये रहा वही आर फ़ोर बराबर आर थ्री जमा आर टू, कंट्रोल सिग्नल्स के साथ। इसके लिए बस के साथ दो और रजिस्टर्स चाहिएँ। ए, जो एक ऑपरेंड पकड़ कर रखे, और सी, जो जवाब को कुछ देर संभाले।"},
          {"lines":[[3,4]],"note":"A feeds one adder input","say":"पहला क़दम, आर थ्री आउट और एल ए। आर थ्री बस पर आया, और ए ने उसे पकड़ लिया। ऐडर का एक इनपुट ए है।"},
          {"lines":[5],"note":"The bus itself is the adder's other input","say":"दूसरा क़दम, आर टू आउट और एल सी। अब आर टू बस पर है, और ऐडर का दूसरा इनपुट ख़ुद बस है। दोनों जुड़े, और जवाब सी में चला गया।"},
          {"lines":[6],"note":"Result goes over the bus into R4","say":"तीसरा क़दम, सी आउट और एल आर फ़ोर। जवाब बस पर, और वहाँ से आर फ़ोर में। अगर ये तीन क़दम समझ आ गए, तो आगे डेटा पाथ वाले सारे लेक्चर्स आपको बहुत आसान लगेंगे।"}]})
S.append({"type":"compare","heading":"Shift Register vs Barrel Shifter","chapter":"Barrel Shifter","handout":H("The barrel shifter"),
 "left":{"title":"Bi-directional shift register","items":["One shift per clock","9-bit shift → 9 clock periods","Delay depends on shift count"]},
 "right":{"title":"Barrel shifter","items":["Any number of shifts in ONE clock","Combinational: n-bit uses n muxes","Shift with 0s or rotate"]},
 "say":["अब शिफ़्ट्स। शिफ़्ट से ज़र्ब और तक़सीम जैसे काम होते हैं, इसलिए ये बहुत इस्तेमाल होती हैं। एक तरीक़ा है शिफ़्ट रजिस्टर, लेकिन वो हर क्लॉक में एक ही शिफ़्ट करता है। नौ शिफ़्ट्स चाहिएँ तो नौ क्लॉक पीरियड्स।",
        "बैरल शिफ़्टर ये मसला हल कर देता है। ये कॉम्बिनेशनल सर्किट है, और एन बिट का बैरल शिफ़्टर एन मल्टीप्लेक्सर्स से बनता है। जितनी चाहे शिफ़्ट्स, एक ही क्लॉक में। और ये ज़ीरोज़ भी भर सकता है, या नंबर को घुमा भी सकता है।"]})
S.append({"type":"code","heading":"Barrel Shifter: Control Inputs & ror Example","chapter":"Barrel Shifter Example","handout":H("The barrel shifter, function table"),
 "lang":"text","compile":False,
 "code":"S1 S0   shifts\n0  0    0\n0  1    1\n1  0    2\n1  1    3\n\nR4 <- ror R3 (2 times);\nStep 1: R3out, nb1 = 1, nb0 = 0, LC   C <- ror R3\nStep 2: Cout, LR4                     R4 <- C",
 "steps":[{"lines":[[1,5]],"note":"Control bits = shift count in binary","say":"तो कितनी बार शिफ़्ट करना है, ये कंट्रोल इनपुट्स बताते हैं। देखिए, ये बस शिफ़्ट्स की गिनती बाइनरी में है। ज़ीरो वन यानी एक, वन ज़ीरो यानी दो, और वन वन यानी तीन जगह।"},
          {"lines":[[7,9]],"note":"Bus → barrel shifter input → register C → bus → R4","say":"अब हैंडआउट की मिसाल, आर फ़ोर बराबर आर थ्री को दो बार दाएँ घुमाओ। पहले क़दम में आर थ्री आउट, एन बी वन हाई, एन बी ज़ीरो लो, यानी दो जगह, और एल सी। दूसरे क़दम में सी आउट और एल आर फ़ोर। बस, सिर्फ़ दो क़दम।"}]})
MC = [
 ("A D flip-flop is a bi-stable device that can store:", ["One byte","One bit","Four bits","One word"],1,
  "तो पहला सवाल। डी फ़्लिप फ़्लॉप कितना डेटा रखता है?",
  "जवाब है बी, एक बिट। बाइ स्टेबल यानी दो ही हालतें, ज़ीरो या वन।"),
 ("An n-to-1 multiplexer has how many select (control) lines?", ["n","n − 1","log₂ n","2n"],2,
  "अब ये बताइए, एन टू वन मल्टीप्लेक्सर में कितनी सेलेक्ट लाइनें होती हैं?",
  "सही जवाब सी, लॉग बेस टू एन। चार इनपुट्स के लिए दो, आठ के लिए तीन।"),
 ("When a tri-state buffer is NOT enabled, its output is:", ["Logic 0","Logic 1","High impedance","Same as input"],2,
  "अगला। जब ट्राई स्टेट बफ़र इनेबल न हो, तो आउटपुट क्या होता है?",
  "ये भी सी है, हाई इम्पीडेंस, यानी बिजली के लिहाज़ से कटा हुआ।"),
 ("In a point-to-point scheme, n registers require how many connections?", ["n","2n","n(n − 1)","n²/2"],2,
  "ये वाला ध्यान से। पॉइंट टू पॉइंट तरीक़े में एन रजिस्टर्स के लिए कितने कनेक्शन्स चाहिएँ?",
  "जवाब सी, एन गुणा एन माइनस वन। पाँच रजिस्टर्स के लिए बीस।"),
 ("A barrel shifter performs any number of shifts in:", ["n clock periods","A single clock period","Two clock periods","log₂ n clock periods"],1,
  "और आख़िरी सवाल। बैरल शिफ़्टर कितनी भी शिफ़्ट्स कितने क्लॉक में करता है?",
  "सही जवाब बी, एक ही क्लॉक पीरियड में। एक एक क्लॉक में शिफ़्ट करना शिफ़्ट रजिस्टर का तरीक़ा है। कितने सही हुए? कमेंट में बताइए, मैं पढ़ता हूँ।"),
]
for q,o,a,s,r in MC:
    S.append({"type":"mcq","question":q,"options":o,"answer":a,"say":s,"reveal_say":r})
S.append({"type":"summary","heading":"Quick Revision","chapter":"Quick Revision","points":[
  "D flip-flop: 1 bit, stores on the rising clock edge",
  "n-bit register = n flip-flops; stores only when En = 1",
  "n-to-1 mux: log₂ n select lines (11 → line 3)",
  "Tri-state: not enabled → high impedance (Z)",
  "Point-to-point n(n−1) links • bus: one writer at a time",
  "R4 ← R3 + R2 in 3 steps • barrel shifter: one clock"],
 "say":["तो जल्दी से दोहरा लें। डी फ़्लिप फ़्लॉप एक बिट, और क्लॉक के ऊपर जाते वक़्त पकड़ता है।",
        "रजिस्टर एन फ़्लिप फ़्लॉप्स, और सिर्फ़ इनेबल हो तो लिखता है।",
        "मक्स में लॉग बेस टू एन सेलेक्ट लाइनें।",
        "ट्राई स्टेट बफ़र इनेबल न हो तो हाई इम्पीडेंस।",
        "पॉइंट टू पॉइंट में एन गुणा एन माइनस वन तार, और बस पर एक वक़्त में एक ही लिखने वाला।",
        "और जोड़ वाला ट्रांसफ़र तीन क़दमों में, जबकि बैरल शिफ़्टर एक ही क्लॉक में।"]})
S.append({"type":"outro","heading":"Lecture 6 Complete!","next":"Lecture 7: The FALCON-A processor",
 "say":"आज आपने देखा कि आर टी एल की हर लाइन के पीछे असल में तार, बफ़र्स और कंट्रोल सिग्नल्स होते हैं। अगले लेक्चर से एक नया प्रोसेसर शुरू होगा, फ़ाल्कन ए, जो इस कोर्स का दूसरा हीरो है। जो बात अटकी हो, कमेंट में लिखिए, और अगर आपका कोई दोस्त इसी कोर्स में है, तो उसे भी भेज दीजिए।"})
out = {"subject":"CS501","lecture":6,"title":"RTL Using Digital Logic Circuits","thumb_title":"RTL with Digital Logic Circuits","slides":S,
 "youtube":{"titles":["CS501 Lecture 6 in Urdu | RTL Using Digital Logic Circuits, Buses & Barrel Shifter | VU",
   "CS501 Lecture 6 | Flip-Flop, Multiplexer, Tri-state Buffer & Register Transfers | Virtual University",
   "CS501 Short Lecture 6: How Registers Talk Over a Bus (Easy Urdu) | VU"],
  "description":"Easy Urdu explanation of CS501 Lecture 6: recap of the SRC instruction set in behavioral RTL, then implementing register transfers with digital logic: D flip-flop, n-bit register, n-to-1 multiplexer, tri-state buffers, simple conditional and two-way transfers, point-to-point vs bus (n(n-1) connections), register file on a bus, R4 ← R3 + R2 with control signals, and the barrel shifter with the ror example.",
  "tags":["cs501 lecture 6","rtl digital logic","d flip flop","multiplexer","tri state buffer","register file bus","barrel shifter","register transfer","cs501 handouts","cs501 midterm preparation"],
  "hashtags":["#ComputerArchitecture","#DigitalLogic"]}}
json.dump(out, open("subjects/CS501/lectures/L06.json","w"), ensure_ascii=False, indent=1)
print(len(S))
