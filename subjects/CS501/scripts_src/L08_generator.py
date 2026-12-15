"""CS501 Lecture 8 script. Run from repo root -> subjects/CS501/lectures/L08.json
Owner rules (permanent): easy-word openings, short clear sentences, talk with students, steady voice, solid pre-QA."""
import json
H = lambda t: f"Lecture 8 › {t}"
S = []
S.append({"type":"title","heading":"ISA of the FALCON-A",
 "sub":"Notation • Four Instruction Formats • Register Encoding • All 32 Instructions • Encoding Example",
 "say":"पिछले लेक्चर में हमने फ़ाल्कन ए का डिज़ाइन सोचा था। आज उसकी हर इंस्ट्रक्शन खोल कर देखेंगे। कौन सी इंस्ट्रक्शन किस फ़ॉर्मेट में है, और उसे बिट्स में कैसे लिखते हैं। ये लेक्चर पेपर के लिए बहुत अहम है।"})
S.append({"type":"points","heading":"Your Handout: Lecture 8 Topics","chapter":"Lecture 8 Topics","handout":H("Summary"),
 "points":[
  {"text":"Introduction to the ISA of the FALCON-A","detail":"Notation, formats, register encoding, instructions","say":"हैंडआउट में दो हिस्से हैं। पहला, फ़ाल्कन ए का आई एस ए, यानी नोटेशन, चार फ़ॉर्मेट्स, और सारी इंस्ट्रक्शन्स।"},
  {"text":"Examples for the FALCON-A","detail":"Types, RTL, branch condition, binary encoding","say":"और दूसरा, एग्ज़ाम्पल्स। इंस्ट्रक्शन की टाइप पहचानना, उसका मतलब लिखना, और उसे बाइनरी में बदलना। एग्ज़ाम में सवाल इसी तरह के आते हैं।"}]})
S.append({"type":"code","heading":"The Notation We Use","chapter":"Notation","handout":H("Introduction to the ISA of the FALCON-A"),
 "lang":"text","compile":False,
 "code":"R[3]            contents of register 3\nM[8]            contents of memory cell 8 (1 byte)\nM[8]<15..0> := M[8] © M[9]     16-bit word at address 8\n©  = concatenation (joining)\nBytes: big-endian    •    bits inside a byte: little-endian",
 "steps":[{"lines":[[1,2]],"note":"Square brackets = 'contents of'","say":"सबसे पहले लिखने का तरीक़ा। आर ब्रैकेट थ्री का मतलब है रजिस्टर थ्री के अंदर की वैल्यू। और एम ब्रैकेट एट का मतलब है मेमोरी के सेल नंबर आठ की वैल्यू, जो एक बाइट है।"},
          {"lines":[[3,4]],"note":"A word = two adjacent cells","say":"लेकिन वर्ड दो बाइट्स का है। तो ऐड्रेस आठ वाला वर्ड, सेल आठ और सेल नौ को जोड़ कर बनता है। इस जोड़ने को कॉनकैटिनेशन कहते हैं, और इसका निशान एक गोल दायरे में सी है।"},
          {"lines":[5],"note":"Big-endian bytes, little-endian bits","say":"और याद रखिए, बाइट्स की तरतीब बिग एंडियन है, लेकिन एक बाइट के अंदर बिट्स की तरतीब लिटिल एंडियन है। ये बारीक फ़र्क़ एम सी क्यू में आ सकता है।"}]})
S.append({"type":"anim","preset":"falcon_formats","heading":"The Four Instruction Formats","chapter":"Four Instruction Formats","handout":H("FALCON-A Instruction Formats"),
 "steps":[{"stage":0,"say":"अब असल चीज़, चार फ़ॉर्मेट्स। हर फ़ॉर्मेट में ऑप कोड हमेशा पहले पाँच बिट्स में है, यानी बिट पंद्रह से ग्यारह तक। टाइप वन सबसे सादा है, सिर्फ़ ऑप कोड, और बाक़ी ग्यारह बिट्स ख़ाली।"},
          {"stage":1,"say":"टाइप टू में ऑप कोड के बाद एक रजिस्टर, आर ए, तीन बिट का। और फिर आठ बिट का कॉन्स्टेंट, जिसे सी टू कहते हैं।"},
          {"stage":2,"say":"टाइप थ्री में दो रजिस्टर्स हैं, आर ए और आर बी, और फिर पाँच बिट का कॉन्स्टेंट, सी वन।"},
          {"stage":3,"say":"और टाइप फ़ोर में तीन रजिस्टर्स हैं, आर ए, आर बी और आर सी, और आख़िरी दो बिट्स ख़ाली। आप ख़ुद गिन कर देखिए, हर फ़ॉर्मेट पूरा सोलह बिट्स का बनता है।"}]})
S.append({"type":"points","heading":"Encoding of Registers","chapter":"Register Encoding","handout":H("Encoding of registers"),
 "points":[
  {"text":"8 registers → log₂(8) = 3 bits","detail":"R0 = 000, R1 = 001 … R7 = 111","say":"अब रजिस्टर्स को बाइनरी में कैसे लिखें। आठ रजिस्टर्स हैं, तो तीन बिट्स चाहिएँ। आर ज़ीरो होगा ज़ीरो ज़ीरो ज़ीरो, और आर सेवन होगा वन वन वन।"},
  {"text":"R0 is special in load/store","detail":"Used as the second operand, its value is taken as zero","say":"और एक ख़ास बात। आर ज़ीरो कुछ जगहों पर अलग काम करता है। लोड और स्टोर में अगर आर ज़ीरो दूसरे ऑपरेंड की जगह हो, तो उसकी वैल्यू ज़ीरो मानी जाती है।"},
  {"text":"R0 is also used by mul and div","say":"इसी तरह मल और डिव में भी आर ज़ीरो इस्तेमाल होता है। ये हम आगे टाइप फ़ोर में देखेंगे।"}]})
S.append({"type":"code","heading":"Type I and Type II Instructions","chapter":"Type I & Type II","handout":H("Type I, Type II"),
 "lang":"text","compile":False,
 "code":"Type I  (no operands):  nop 21, reset 30, halt 31, int 26, iret 27\n\nType II:\nmovi R3, 56      R[3] ← 56\nin   R3, 57      R[3] ← IO[57]\nout  R7, 34      IO[34] ← R[7]\nret  R3          PC ← R[3]",
 "steps":[{"lines":[1],"note":"5 instructions, no operands","say":"अब देखते हैं कौन सी इंस्ट्रक्शन किस टाइप में है। टाइप वन में पाँच इंस्ट्रक्शन्स हैं, नो ऑप, रीसेट, हॉल्ट, इंट और आई रेट। इनमें कोई ऑपरेंड नहीं। नो ऑप, यानी कुछ न करो, पाइपलाइनिंग में काम आता है।"},
          {"lines":[4],"note":"movi: register ← constant","say":"टाइप टू में नौ इंस्ट्रक्शन्स हैं। पहली, मूव आई। मूव आई आर थ्री, फ़िफ़्टी सिक्स का मतलब है, रजिस्टर थ्री में फ़िफ़्टी सिक्स रख दो।"},
          {"lines":[[5,6]],"note":"in: from input port • out: to output port","say":"इन इंस्ट्रक्शन इनपुट डिवाइस से डेटा रजिस्टर में लाती है, और आउट रजिस्टर से डेटा आउटपुट डिवाइस को भेजती है।"},
          {"lines":[7],"note":"ret: return from a subroutine","say":"और रिटर्न, यानी रेट, सबरूटीन से वापस आती है। रिटर्न ऐड्रेस एक रजिस्टर में होता है, और वो प्रोग्राम काउंटर में रख दिया जाता है।"}]})
S.append({"type":"code","heading":"Type II: The Conditional Jumps","chapter":"Conditional Jumps","handout":H("Type II – jz, jnz, jpl, jmi"),
 "lang":"text","compile":False,
 "code":"jz   r3, [4]          (R[3] = 0): PC ← PC + 4\njnz  r4, [variable]   (R[4] ≠ 0): PC ← PC + variable\njpl  r3, [label]      (R[3] ≥ 0): PC ← PC + (label - PC)\njmi  r7, [address]    (R[7] < 0): PC ← PC + address\n\nJump amount: constant, variable (.equ), label or address (.db / .dw)\n8-bit field → range -128 to +127",
 "steps":[{"lines":[[1,2]],"note":"jz: if zero • jnz: if not zero","say":"टाइप टू में चार कंडीशन वाले जम्प्स भी हैं। जे ज़ेड में रजिस्टर चेक होता है, अगर ज़ीरो है तो प्रोग्राम काउंटर आगे बढ़ जाता है। और जे एन ज़ेड इसका उल्टा है, ज़ीरो न हो तब जम्प।"},
          {"lines":[[3,4]],"note":"jpl: if positive • jmi: if negative","say":"और जे पी एल में अगर वैल्यू पॉज़िटिव है तो जम्प, और जे एम आई में अगर नेगेटिव है तो जम्प। याद रखने का तरीक़ा, पी एल यानी प्लस, एम आई यानी माइनस।"},
          {"lines":[[6,7]],"note":"Labels: 128 back or 127 forward","say":"जम्प कितना होगा, ये कॉन्स्टेंट, वेरिएबल, लेबल या ऐड्रेस से बता सकते हैं। लेकिन मशीन कोड में ये सिर्फ़ आठ बिट का नंबर है। इसलिए जम्प एक सौ अट्ठाईस पीछे, या एक सौ सत्ताईस आगे तक ही हो सकता है।"}]})
S.append({"type":"anim","preset":"falcon_formats","heading":"The jump Instruction: Near vs Far","chapter":"Near vs Far Jump","handout":H("Type II – jump"),
 "steps":[{"stage":5,"say":"और टाइप टू की आख़िरी इंस्ट्रक्शन, सीधा जम्प, बिना किसी कंडीशन के। इसमें एक दिलचस्प बात है। अगर आर ए ज़ीरो हो, तो प्रोग्राम काउंटर में ही सी टू जुड़ता है, इसे नियर जम्प, यानी पी सी रिलेटिव कहते हैं। और अगर आर ए ज़ीरो न हो, तो उस रजिस्टर की वैल्यू में सी टू जुड़ कर नया पी सी बनता है, ये फ़ार जम्प है, यानी रजिस्टर रिलेटिव। एक और बात, अगर सी टू ऐड्रेस हो तो वो हमेशा ईवन होना चाहिए, क्योंकि हर इंस्ट्रक्शन दो सेल्स की है।"}]})
S.append({"type":"code","heading":"Type III Instructions","chapter":"Type III","handout":H("Type III"),
 "lang":"text","compile":False,
 "code":"addi r4, r3, 4       R[4] ← R[3] + 4\nsubi r5, r7, 9       R[5] ← R[7] - 9\nandi r4, r3, 5       R[4] ← R[3] & 5\nori  r4, r7, 3       R[4] ← R[7] ~ 3   (~ = or)\nshiftl r4, r3, 7     shift left 7 times\nshiftr r4, r3, 9     shift right 9 times\nasr  r1, r2, 5       arithmetic shift right (sign bit kept)\nload  r1, [r4 + 15]  R[1] ← M[R[4] + 15]\nstore r6, [r7 + 13]  M[R[7] + 13] ← R[6]",
 "steps":[{"lines":[[1,4]],"note":"Register op constant → destination","say":"अब टाइप थ्री, इसमें भी नौ इंस्ट्रक्शन्स हैं। ऐड आई, सब आई, एंड आई और ऑर आई। सब में एक रजिस्टर और एक कॉन्स्टेंट पर काम होता है, और जवाब तीसरे रजिस्टर में जाता है। जैसे ऐड आई आर फ़ोर, आर थ्री, फ़ोर, यानी आर थ्री में चार जोड़ कर आर फ़ोर में रखो।"},
          {"lines":[[5,6]],"note":"The constant = how many times to shift","say":"शिफ़्ट लेफ़्ट और शिफ़्ट राइट में कॉन्स्टेंट बताता है कि कितनी बार शिफ़्ट करना है।"},
          {"lines":[7],"note":"Each shift right = ÷ 2","say":"अब ए एस आर, यानी अरिथमेटिक शिफ़्ट राइट, साइन बिट को नहीं छेड़ता। हर शिफ़्ट पर नंबर दो से भाग हो जाता है। ध्यान दीजिए, हैंडआउट में इस मिसाल के लिए दस से भाग लिखा है, लेकिन पाँच शिफ़्ट्स का मतलब असल में बत्तीस से भाग है।"},
          {"lines":[[8,9]],"note":"Only load/store touch memory","say":"और लोड और स्टोर भी टाइप थ्री में हैं। लोड आर वन, आर फ़ोर जमा फ़िफ़्टीन, यानी आर फ़ोर में पंद्रह जोड़ो, उस ऐड्रेस से मेमोरी पढ़ो, और आर वन में रखो। स्टोर बिल्कुल इसका उल्टा है।"}]})
S.append({"type":"code","heading":"Type III Modified and Type IV","chapter":"Type III Modified & Type IV","handout":H("Type III Modified, Type IV"),
 "lang":"text","compile":False,
 "code":"Type III modified (c1 unused):\nmov  r4, r3        R[4] ← R[3]\nnot  r4, r2        R[4] ← !R[2]\ncall r4, r3        R[4] ← PC,  PC ← R[3]\n\nType IV (three registers):\nadd r4, r3, r5     R[4] ← R[3] + R[5]\nsub r4, r3, r5     R[4] ← R[3] - R[5]\nmul r5, r7, r1     R[0] © R[5] ← R[7] * R[1]\ndiv r4, r7, r2     R[4] ← quotient,  R[0] ← remainder\nand r1, r4, r5   •   or r6, r7, r2",
 "steps":[{"lines":[[1,3]],"note":"Same as Type III, but the constant c1 is not used","say":"टाइप थ्री मॉडिफ़ाइड में तीन इंस्ट्रक्शन्स हैं, जिनमें कॉन्स्टेंट सी वन इस्तेमाल नहीं होता। मूव एक रजिस्टर की कॉपी दूसरे में करता है, और नॉट सारे बिट्स उलट देता है।"},
          {"lines":[4],"note":"Save return address, then jump","say":"और कॉल, सबरूटीन बुलाने के लिए। ये पहले पी सी, यानी रिटर्न ऐड्रेस, आर फ़ोर में बचा लेता है, और फिर आर थ्री की वैल्यू पी सी में डाल देता है।"},
          {"lines":[[6,8]],"note":"add, sub: three registers","say":"अब आख़िरी, टाइप फ़ोर, जिसमें छह इंस्ट्रक्शन्स हैं और तीनों ऑपरेंड्स रजिस्टर्स हैं। ऐड और सब तो सीधे हैं।"},
          {"lines":[[9,10]],"note":"R0 holds the upper half / the remainder","say":"लेकिन मल और डिव ग़ौर से देखिए। दो सोलह बिट के नंबर्स को ज़र्ब दें तो जवाब बत्तीस बिट तक जा सकता है। इसलिए ऊपर का आधा आर ज़ीरो में जाता है। और डिव में भाग का जवाब आर फ़ोर में, और बाक़ी, यानी रिमेंडर, आर ज़ीरो में जाता है।"},
          {"lines":[11],"note":"Bit-wise and / or of two registers","say":"और आख़िर में एंड और ऑर, जो दो रजिस्टर्स के बिट्स पर काम करते हैं।"}]})
S.append({"type":"compare","heading":"How Many Instructions in Each Type?","chapter":"Instruction Count","handout":H("Instructions and instruction formats"),
 "left":{"title":"Type I, II","items":["Type I: 5 (nop, reset, halt, int, iret)","Type II: 9 (movi, in, out, ret, jz, jnz, jpl, jmi, jump)"]},
 "right":{"title":"Type III, IV","items":["Type III: 9 (addi … load, store)","Type III modified: 3 (mov, not, call)","Type IV: 6 (add, sub, mul, div, and, or)"]},
 "say":["तो गिनती याद कर लीजिए। टाइप वन में पाँच, और टाइप टू में नौ।",
        "टाइप थ्री में नौ, मॉडिफ़ाइड में तीन, और टाइप फ़ोर में छह। सब मिला कर पूरी बत्तीस, जितनी पिछले लेक्चर में गिनी थीं।"]})
S.append({"type":"anim","preset":"falcon_formats","heading":"Example: Binary Encoding of an Instruction","chapter":"Encoding Example","handout":H("Examples for FALCON-A – Example 4"),
 "steps":[{"stage":4,"say":"अब एक एग्ज़ाम्पल, जो पेपर में ज़रूर आता है। ऐड आई आर फ़ोर, आर थ्री, फ़ोर को बाइनरी में लिखिए। ऐड आई टाइप थ्री है, और उसका ऑप कोड एक है, तो पाँच बिट्स में ज़ीरो ज़ीरो ज़ीरो ज़ीरो वन। आर फ़ोर है वन ज़ीरो ज़ीरो, आर थ्री है ज़ीरो वन वन, और कॉन्स्टेंट चार पाँच बिट्स में ज़ीरो ज़ीरो वन ज़ीरो ज़ीरो। इन्हें मिला कर चार चार बिट्स के ग्रुप बनाइए, तो हेक्स में बनता है ज़ीरो सी सिक्स फ़ोर। आप एक बार ख़ुद काग़ज़ पर कर के देखिए, फिर कभी नहीं भूलेगा।"}]})
MC = [
 ("In FALCON-A, the op-code is always in bits:", ["0 to 4","8 to 12","11 to 15","12 to 15"],2,
  "चलिए क्विज़। पहला सवाल, फ़ाल्कन ए में ऑप कोड किन बिट्स में होता है?",
  "जवाब है सी, बिट ग्यारह से पंद्रह, यानी पहले पाँच बिट्स।"),
 ("Which instruction format has an 8-bit constant field (c2)?", ["Type I","Type II","Type III","Type IV"],1,
  "अगला। आठ बिट का कॉन्स्टेंट, यानी सी टू, किस फ़ॉर्मेट में है?",
  "सही जवाब बी, टाइप टू। टाइप थ्री का कॉन्स्टेंट सी वन पाँच बिट का है।"),
 ("load and store belong to which instruction type?", ["Type I","Type II","Type III","Type IV"],2,
  "अब बताइए, लोड और स्टोर किस टाइप की इंस्ट्रक्शन्स हैं?",
  "जवाब सी, टाइप थ्री, क्योंकि इनमें दो रजिस्टर्स और एक कॉन्स्टेंट है।"),
 ("In 'jump [ra + C2]', if ra = 0 the jump is:", ["Register-relative (far)","PC-relative (near)","Indirect only","Not allowed"],1,
  "थोड़ा ध्यान से। जम्प में अगर आर ए ज़ीरो हो, तो वो कौन सा जम्प है?",
  "सही जवाब बी, पी सी रिलेटिव, यानी नियर जम्प।"),
 ("After 'mul r5, r7, r1', where is the upper half of the product?", ["R1","R5","R7","R0"],3,
  "ये वाला बहुत अहम है। मल के बाद जवाब का ऊपर वाला आधा किस रजिस्टर में जाता है?",
  "जवाब डी, आर ज़ीरो। और नीचे का आधा आर फ़ाइव में।"),
 ("The machine code of 'addi r4, r3, 4' in hexadecimal is:", ["0C64h","1C64h","0C46h","0864h"],0,
  "और आख़िरी सवाल। ऐड आई आर फ़ोर, आर थ्री, फ़ोर का हेक्स कोड क्या है?",
  "जवाब है ए, ज़ीरो सी सिक्स फ़ोर। कितने सही हुए? कमेंट में अपना स्कोर ज़रूर लिखिए।"),
]
for q,o,a,s,r in MC:
    S.append({"type":"mcq","question":q,"options":o,"answer":a,"say":s,"reveal_say":r})
S.append({"type":"summary","heading":"Quick Revision","chapter":"Quick Revision","points":[
  "R[n] = register contents • M[a] = memory byte • M[8]©M[9] = 16-bit word",
  "Op-code always bits 15-11 (5 bits) • registers 3 bits",
  "Type I: op-code only • II: ra + 8-bit c2 • III: ra, rb + 5-bit c1 • IV: ra, rb, rc",
  "jump: ra = 0 → near (PC-relative), ra ≠ 0 → far (register-relative)",
  "mul / div use R0 (upper half / remainder)",
  "addi r4, r3, 4 = 0000 1100 0110 0100 = 0C64h"],
 "say":["तो जल्दी से दोहरा लें। ब्रैकेट का मतलब है अंदर की वैल्यू, और दो सेल्स मिला कर एक वर्ड।",
        "ऑप कोड हमेशा पहले पाँच बिट्स, और हर रजिस्टर तीन बिट्स।",
        "चार फ़ॉर्मेट्स, टाइप वन से टाइप फ़ोर तक।",
        "जम्प में आर ए ज़ीरो तो नियर जम्प, वरना फ़ार जम्प।",
        "मल और डिव में आर ज़ीरो का ख़ास काम।",
        "और एनकोडिंग का तरीक़ा, जैसे ज़ीरो सी सिक्स फ़ोर।"]})
S.append({"type":"outro","heading":"Lecture 8 Complete!","next":"Lecture 9: more FALCON-A examples and the SRC vs FALCON-A view",
 "say":"आज आपने फ़ाल्कन ए की सारी बत्तीस इंस्ट्रक्शन्स उनके फ़ॉर्मेट्स के साथ देख लीं। अब ख़ुद दो तीन इंस्ट्रक्शन्स को बाइनरी में लिखने की प्रैक्टिस कीजिए। कोई बात समझ न आई हो तो कमेंट में पूछिए, और ये वीडियो अपने क्लास फ़ेलोज़ को भी भेज दीजिए।"})
out = {"subject":"CS501","lecture":8,"title":"ISA of the FALCON-A","thumb_title":"FALCON-A Instruction Formats","slides":S,
 "youtube":{"titles":["CS501 Lecture 8 in Urdu | FALCON-A ISA: 4 Instruction Formats, Jumps & Encoding | VU",
   "CS501 Lecture 8 | FALCON-A Type I, II, III, IV Instructions, RTL & Encoding | Virtual University",
   "CS501 Short Lecture 8: FALCON-A Instruction Set Explained in Easy Urdu | VU"],
  "description":"Easy Urdu explanation of CS501 Lecture 8: the ISA of the FALCON-A processor. Register and memory notation (R[n], M[a], concatenation, big-endian bytes), the four instruction formats (Type I, II, III, IV) with their fields, register encoding and the special use of R0, every FALCON-A instruction with its op-code and RTL meaning (movi, in, out, ret, jz, jnz, jpl, jmi, jump, addi, subi, andi, ori, shifts, asr, load, store, mov, not, call, add, sub, mul, div, and, or), near vs far jumps, and a step-by-step binary encoding example (addi r4, r3, 4 = 0C64h).",
  "tags":["cs501 lecture 8","falcon-a isa","falcon-a instruction formats","falcon a instructions","type i ii iii iv","binary encoding","rtl","cs501 handouts","cs501 midterm preparation"],
  "hashtags":["#ComputerArchitecture","#FALCONA"]}}
json.dump(out, open("subjects/CS501/lectures/L08.json","w"), ensure_ascii=False, indent=1)
print(len(S))
