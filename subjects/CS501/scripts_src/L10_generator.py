"""CS501 Lecture 10 script. Run from repo root -> subjects/CS501/lectures/L10.json
Owner rules (permanent): easy-word openings, short clear sentences, talk with students, fresh wording,
local real-life examples, steady voice, solid pre-render QA (tools/preqa.py)."""
import json
H = lambda t: f"Lecture 10 › {t}"
S = []
S.append({"type": "title", "heading": "The FALCON-E and ISA Comparison",
 "sub": "FALCON-E • 32-bit Formats • Little-endian • Comparing EAGLE, FALCON-A, FALCON-E and SRC",
 "say": "सुज़ुकी हर कुछ साल बाद अपनी गाड़ी का नया मॉडल निकालती है, इंजन वही सोच, लेकिन ज़्यादा ताक़त। आज फ़ाल्कन का नया मॉडल आ रहा है, फ़ाल्कन ई, जो बत्तीस बिट का है। और फिर अब तक के चारों प्रोसेसर्स को आमने सामने खड़ा कर के देखेंगे कि कौन किस चीज़ में अलग है।"})
S.append({"type": "points", "heading": "Your Handout: Lecture 10 Topics", "chapter": "Lecture 10 Topics", "handout": H("Summary"),
 "points": [
  {"text": "The FALCON-E", "detail": "Registers, memory, notation, four formats, instructions",
   "say": "हैंडआउट के दो हिस्से हैं। पहला, फ़ाल्कन ई, उसके रजिस्टर्स, मेमोरी, चार फ़ॉर्मेट्स और इंस्ट्रक्शन्स।"},
  {"text": "Instruction Set Architecture comparison", "detail": "EAGLE • FALCON-A • FALCON-E • SRC",
   "say": "और दूसरा, चारों प्रोसेसर्स का मुक़ाबला, यानी ईगल, फ़ाल्कन ए, फ़ाल्कन ई और एस आर सी। ये मुक़ाबले वाला हिस्सा पेपर में बहुत पसंद किया जाता है, तो पूरा ध्यान रखिएगा।"}]})
S.append({"type": "anim", "preset": "falcon_e", "heading": "FALCON-E: The Programmer's View", "chapter": "Programmer's View", "handout": H("The FALCON-E"),
 "steps": [{"stage": 0, "say": "तो पहले मिलिए फ़ाल्कन ई से। ये भी जनरल पर्पज़ रजिस्टर मशीन है। आठ रजिस्टर्स, आर ज़ीरो से आर सेवन, लेकिन अब हर रजिस्टर बत्तीस बिट का, यानी चार बाइट। साथ में दो नए ख़ास रजिस्टर्स, बी पी और एस पी, और पुराने दोस्त, पी सी और आई आर। मेमोरी में दो की पावर बत्तीस सेल्स हैं, हर सेल एक बाइट की, और एक वर्ड चार बाइट का।"},
           {"stage": 5, "say": "और एक बड़ा फ़र्क़ ध्यान से सुनिए। फ़ाल्कन ए बिग एंडियन था, लेकिन फ़ाल्कन ई लिटिल एंडियन है। मतलब वर्ड का सबसे छोटा बाइट सबसे कम ऐड्रेस पर जाता है। तो ऐड्रेस आठ वाला वर्ड असल में सेल ग्यारह, दस, नौ और आठ को जोड़ कर बनता है। जैसे हम तारीख़ लिखते हैं, पहले दिन, फिर महीना, फिर साल, छोटी चीज़ पहले।"}]})
S.append({"type": "points", "heading": "FALCON-E Features", "chapter": "FALCON-E Features", "handout": H("FALCON-E Features"),
 "points": [
  {"text": "Fixed instruction size: 32 bits (one word)", "say": "अब इसकी ख़ूबियाँ। हर इंस्ट्रक्शन पूरे बत्तीस बिट की है, यानी एक वर्ड। साइज़ फ़िक्स है, घटता बढ़ता नहीं।"},
  {"text": "All ALU instructions have three operands", "say": "इसी तरह, ए एल यू की हर इंस्ट्रक्शन में तीन ऑपरेंड्स होते हैं, दो सोर्स और एक डेस्टिनेशन।"},
  {"text": "Memory only through load and store", "detail": "Only a limited set of addressing modes",
   "say": "और मेमोरी तक सिर्फ़ लोड और स्टोर जा सकती हैं, बिल्कुल फ़ाल्कन ए की तरह। ऐड्रेसिंग मोड्स भी गिने चुने हैं, ताकि डिज़ाइन सादा रहे।"}]})
S.append({"type": "anim", "preset": "falcon_e", "heading": "The Four Instruction Formats", "chapter": "Four Formats", "handout": H("FALCON-E Instruction Formats"),
 "steps": [{"stage": 1, "say": "अब चार फ़ॉर्मेट्स, इस दफ़ा नाम ए, बी, सी और डी हैं। हर एक में पहले पाँच बिट ऑप कोड के। टाइप ए में बस ऑप कोड, और बाक़ी बिट्स या ख़ाली या डिस्प्लेसमेंट।"},
           {"stage": 2, "say": "टाइप बी में ऑप कोड के बाद एक रजिस्टर, आर ए, और फिर इमीडिएट या डिस्प्लेसमेंट की लंबी फ़ील्ड।"},
           {"stage": 3, "say": "टाइप सी में दो रजिस्टर्स हैं, आर बी सोर्स और आर ए डेस्टिनेशन, फिर सत्रह बिट का इमीडिएट, और आख़िर में फ़ंक्शन फ़ील्ड। ये फ़ंक्शन फ़ील्ड नई चीज़ है, ये बताती है कि एक ही ऑप कोड वाली इंस्ट्रक्शन्स में से कौन सी चलानी है।"},
           {"stage": 4, "say": "और टाइप डी में तीन रजिस्टर्स, आर ए, आर बी और आर सी, फिर चौदह बिट ख़ाली, और आख़िर में फ़ंक्शन फ़ील्ड। ऐड, सब, एंड, ऑर, सब यहीं हैं।"}]})
S.append({"type": "code", "heading": "Encoding the Registers", "chapter": "Register Encoding", "handout": H("Encoding for the GPRs"),
 "lang": "text", "compile": False,
 "code": "R0 = 000   R1 = 001   R2 = 010   R3 = 011\nR4 = 100   R5 = 101   R6 = 110   R7 = 111\n\nSpecial registers (only in place of rb, in load/store):\nSP = 000   BP = 001",
 "steps": [{"lines": [[1, 2]], "note": "8 registers → 3 bits per register field",
            "say": "रजिस्टर्स आठ हैं, तो हर रजिस्टर को लिखने के लिए तीन बिट काफ़ी हैं। आर ज़ीरो, ज़ीरो ज़ीरो ज़ीरो, और आर सेवन, वन वन वन। ध्यान रहे, इंस्ट्रक्शन में आर ए, आर बी, आर सी सिर्फ़ जगहें हैं, असल में इनमें कोई भी रजिस्टर आ सकता है।"},
           {"lines": [[4, 5]], "note": "SP and BP reuse codes 000 and 001",
            "say": "अब सवाल ये कि एस पी और बी पी को कैसे लिखें? इन्हें सिर्फ़ लोड और स्टोर में, आर बी की जगह इस्तेमाल करते हैं। वहाँ एस पी ज़ीरो ज़ीरो ज़ीरो है, और बी पी ज़ीरो ज़ीरो वन। जैसे एक ही नंबर प्लेट दो शहरों में हो सकती है, शहर पता हो तो गाड़ी पहचानी जाती है।"}]})
S.append({"type": "code", "heading": "Type A and Type B Instructions", "chapter": "Type A & Type B", "handout": H("Type A instructions, Type B instructions"),
 "lang": "text", "compile": False,
 "code": "Type A:\nnop  (op-code 0)    do nothing (useful in pipelining)\nret  (op-code 15)   return after a call or an interrupt\niret (op-code 17)   PC ← immediate field\njmp  (op-code 18)   near jump: PC ← PC + displacement\n\nType B:\npush R4 (8)     pop R7 (9)\nld R7, 1254h  (10)     st R7, 1254h  (12)",
 "steps": [{"lines": [[2, 3]], "note": "Type A: four instructions",
            "say": "टाइप ए में चार इंस्ट्रक्शन्स हैं। नो ऑप, जिसका ऑप कोड ज़ीरो है, कुछ नहीं करती, लेकिन पाइपलाइनिंग में बहुत काम आती है। और रेट, ऑप कोड पंद्रह, किसी कॉल या इंटरप्ट के बाद वापस लाती है।"},
           {"lines": [[4, 5]], "note": "iret 17 • near jmp 18 (PC-relative)",
            "say": "आई रेट, ऑप कोड सत्रह, पी सी में इमीडिएट वाला ऐड्रेस डाल देती है। और नियर जम्प, ऑप कोड अठारह, पी सी रिलेटिव है, यानी पी सी में डिस्प्लेसमेंट जुड़ जाता है।"},
           {"lines": [[8, 9]], "note": "Type B: push, pop, ld, st",
            "say": "अब टाइप बी। पुश, ऑप कोड आठ, रजिस्टर को स्टैक पर रखता है, और पॉप, ऑप कोड नौ, स्टैक से उठा कर रजिस्टर में। लोड, ऑप कोड दस, और स्टोर, ऑप कोड बारह, सीधे दिए गए ऐड्रेस से पढ़ते और लिखते हैं।"}]})
S.append({"type": "code", "heading": "Type C and Type D Instructions", "chapter": "Type C & Type D", "handout": H("Type C instructions, Type D Instructions"),
 "lang": "text", "compile": False,
 "code": "Type C (data transfer):\nlds R3, R4(56)    (4)   R[3] ← M[R[4] + 56]\nsts R3, R4(56)    (5)   M[R[4] + 56] ← R[3]\nin  R5, R4(100)   (6)   R[5] ← IO[R[4] + 100]\nout R6, R4(36)    (7)   IO[R[4] + 36] ← R[6]\nType C (ALU): addi, andi, ori ... op-code 2, func decides\n\nType D: add, sub, and, or ... op-code 1, func decides\nadd R3, R5, R6         R[3] ← R[5] + R[6]",
 "steps": [{"lines": [[2, 3]], "note": "Effective address = R[rb] + immediate",
            "say": "टाइप सी में पहले चार डेटा ट्रांसफ़र वाली इंस्ट्रक्शन्स। एल डी एस, ऑप कोड चार, पहले आर फ़ोर में छप्पन जोड़ कर ऐड्रेस बनाती है, फिर वहाँ से पढ़ कर आर थ्री में रखती है। एस टी एस, ऑप कोड पाँच, बिल्कुल उल्टा काम करती है।"},
           {"lines": [[4, 5]], "note": "Same idea for I/O devices",
            "say": "इन और आउट, ऑप कोड छह और सात, यही काम इनपुट आउटपुट डिवाइसेज़ के साथ करती हैं।"},
           {"lines": [6], "note": "Same op-code, different function field",
            "say": "अब दिलचस्प बात। ऐड आई, एंड आई और ऑर आई, तीनों का ऑप कोड एक ही है, दो। फ़र्क़ फ़ंक्शन फ़ील्ड से पड़ता है। जैसे एक ही बिल्डिंग में फ़्लैट नंबर से पता चलता है कि किसके घर जाना है।"},
           {"lines": [[8, 9]], "note": "Type D: three registers, op-code 1",
            "say": "और टाइप डी में ऐड, सब, एंड और ऑर, सबका ऑप कोड एक है, और यहाँ भी फ़ंक्शन फ़ील्ड फ़ैसला करती है। ऐड आर थ्री, आर फ़ाइव, आर सिक्स, यानी आर फ़ाइव और आर सिक्स जमा कर के आर थ्री में।"}]})
S.append({"type": "points", "heading": "Comparing ISAs: What Do We Compare?", "chapter": "ISA Comparison Basics", "handout": H("Classifying Instruction Set Architectures"),
 "points": [
  {"text": "Code density, cycles per instruction, cycle time", "detail": "ISA choices affect all three",
   "say": "अब दूसरा हिस्सा, मुक़ाबला। आई एस ए के फ़ैसले तीन चीज़ों पर असर डालते हैं। कोड डेंसिटी, यानी एक काम के लिए कितनी इंस्ट्रक्शन्स, फिर एक इंस्ट्रक्शन कितने साइकल लेती है, और साइकल टाइम।"},
  {"text": "Fixed vs variable instruction length", "detail": "Fixed = simple design, easy pipelining; can waste code density • all RISC machines are fixed",
   "say": "पहला फ़ैसला, इंस्ट्रक्शन की लंबाई फ़िक्स हो या बदलने वाली। फ़िक्स से डिज़ाइन सादा और पाइपलाइनिंग आसान, लेकिन कुछ बिट्स ज़ाया हो सकते हैं। सारी रिस्क मशीनें फ़िक्स लंबाई रखती हैं।"},
  {"text": "Length depends on: instructions, registers, operands", "detail": "and the size of the immediate field",
   "say": "और लंबाई किस पर मुनहसिर है? इंस्ट्रक्शन्स ज़्यादा तो ऑप कोड के बिट ज़्यादा, रजिस्टर्स ज़्यादा तो उनके बिट ज़्यादा, और ऑपरेंड्स और इमीडिएट फ़ील्ड बड़ी तो इंस्ट्रक्शन भी लंबी।"}]})
S.append({"type": "compare", "heading": "Operands: EAGLE vs the Others", "chapter": "Number of Operands", "handout": H("Number of operands in the instructions"),
 "left": {"title": "FALCON-A, FALCON-E, SRC", "items": ["Up to 3 operands", "Also 2, 1 or no operands", "Operands are explicit"]},
 "right": {"title": "EAGLE", "items": ["Maximum 2 operands", "Also 1 or none", "Implicit accumulator", "Result goes to the accumulator automatically"]},
 "say": ["ऑपरेंड्स की बात करें तो फ़ाल्कन ए, फ़ाल्कन ई और एस आर सी में ज़्यादा से ज़्यादा तीन ऑपरेंड्स, और कम भी हो सकते हैं।",
         "लेकिन ईगल में ज़्यादा से ज़्यादा दो, क्योंकि उसका एक्यूमुलेटर छुपा हुआ ऑपरेंड है, उसे लिखना नहीं पड़ता। इससे इंस्ट्रक्शन छोटी होती है। जैसे घर में अम्मी बस कहें बर्तन धो दो, किसने धोने हैं ये बताने की ज़रूरत नहीं, सबको पता है।"]})
S.append({"type": "points", "heading": "Registers and Data Transfers", "chapter": "Registers & Data Transfers", "handout": H("Number and Size of GPRs, Data transfer instructions"),
 "points": [
  {"text": "More registers → less memory traffic", "detail": "But more bits are needed to encode them",
   "say": "रजिस्टर्स ज़्यादा हों तो मेमोरी के चक्कर कम, क्योंकि वेरिएबल्स रजिस्टर्स में ही रहते हैं। लेकिन बहुत ज़्यादा रजिस्टर्स के लिए इंस्ट्रक्शन में बिट्स भी ज़्यादा चाहिएँ। जैसे जेब में ज़्यादा चीज़ें हों तो बार बार बैग खोलना नहीं पड़ता, मगर जेबें भारी हो जाती हैं।"},
  {"text": "SRC has no register-to-register move", "detail": "Better way: addi with constant 0 (or go through memory, which is slow)",
   "say": "अब एक मज़े की बात, एस आर सी में एक रजिस्टर से दूसरे में सीधा मूव करने की कोई इंस्ट्रक्शन नहीं। तरकीब ये है कि ऐड आई लगाओ और कॉन्स्टेंट ज़ीरो रखो। मेमोरी के रास्ते से भी हो सकता है, लेकिन वो सुस्त है। ये सवाल पेपर में आ सकता है, याद रखिए।"},
  {"text": "No memory-to-memory transfers in any of the four", "detail": "EAGLE: memory only to/from the accumulator",
   "say": "और चारों में से किसी में भी मेमोरी से सीधा मेमोरी में डेटा नहीं जाता। ईगल में तो मेमोरी सिर्फ़ एक्यूमुलेटर से बात करती है।"}]})
S.append({"type": "points", "heading": "Conditional Branches and Jumps", "chapter": "Branches & Jumps", "handout": H("Control Flow Instructions"),
 "points": [
  {"text": "Condition codes (flags)", "detail": "Used by EAGLE",
   "say": "कंडीशनल ब्रांच तीन तरह से तय होती है। पहला, कंडीशन कोड्स, यानी फ़्लैग्स, जो ईगल इस्तेमाल करता है।"},
  {"text": "Condition register", "detail": "Used by none of our four processors",
   "say": "दूसरा, कंडीशन रजिस्टर, जो हमारे चारों में से कोई इस्तेमाल नहीं करता।"},
  {"text": "Compare and branch", "detail": "Used by all four processors",
   "say": "और तीसरा, कम्पेयर एंड ब्रांच, जिसमें मुक़ाबला ब्रांच इंस्ट्रक्शन के अंदर ही होता है, और ये चारों इस्तेमाल करते हैं।"},
  {"text": "PC-relative jumps: all except SRC", "detail": "Wider constant field → longer jump",
   "say": "और पी सी रिलेटिव जम्प, एस आर सी के सिवा सब में है। कॉन्स्टेंट फ़ील्ड जितनी चौड़ी, जम्प उतना लंबा।"}]})
S.append({"type": "code", "heading": "Common Addressing Modes", "chapter": "Addressing Modes", "handout": H("Addressing Modes"),
 "lang": "text", "compile": False,
 "code": "Immediate           123\nRegister            R4\nDirect              M[123]\nRegister indirect   M[R3]\nDisplacement        M[R3 + 123]\nRelative            M[PC + 123]\nIndexed / scaled    M[R1 + R2]\nAuto inc / dec      M[R4]+   ,   -M[R4]",
 "steps": [{"lines": [[1, 4]], "note": "Simple modes",
            "say": "अब ऐड्रेसिंग मोड्स, यानी किसी चीज़ का पता बताने के तरीक़े। इमीडिएट में वैल्यू ख़ुद इंस्ट्रक्शन में, रजिस्टर में वैल्यू रजिस्टर में, डायरेक्ट में मेमोरी का पता सीधा लिखा, और रजिस्टर इनडायरेक्ट में पता रजिस्टर के अंदर।"},
           {"lines": [5], "note": "Most common mode in general-purpose processors",
            "say": "डिस्प्लेसमेंट मोड में रजिस्टर की वैल्यू में कॉन्स्टेंट जोड़ कर पता बनता है। ये आम प्रोसेसर्स का सबसे ज़्यादा इस्तेमाल होने वाला मोड है, और कई दूसरे मोड्स इसी की बदली हुई शक्लें हैं।"},
           {"lines": [[6, 8]], "note": "Complex modes: fewer instructions, harder hardware",
            "say": "रिलेटिव में पी सी में कॉन्स्टेंट जुड़ता है, इंडेक्स्ड में दो रजिस्टर्स जुड़ते हैं, और ऑटो इंक्रीमेंट में इस्तेमाल के बाद रजिस्टर ख़ुद बढ़ जाता है। मुश्किल मोड्स इंस्ट्रक्शन्स कम कर देते हैं, लेकिन हार्डवेयर पेचीदा हो जाता है।"}]})
S.append({"type": "points", "heading": "Instructions Unique to Each Processor", "chapter": "Unique Instructions", "handout": H("Instructions unique to each processor"),
 "points": [
  {"text": "EAGLE: movia, a2r, r2a, cla", "detail": "All about the accumulator",
   "say": "आख़िर में हर प्रोसेसर की अपनी ख़ास इंस्ट्रक्शन्स। ईगल की सब एक्यूमुलेटर के गिर्द हैं, मूव आई ए, ए टू आर, आर टू ए, और सी एल ए, यानी एक्यूमुलेटर साफ़ करो।"},
  {"text": "FALCON-A: ret", "detail": "PC ← R[ra]",
   "say": "फ़ाल्कन ए की सिर्फ़ एक ख़ास इंस्ट्रक्शन है, रेट, जो रजिस्टर से पी सी वापस लाती है।"},
  {"text": "FALCON-E: push, pop, bl, bg, muli, divi, xor, ror ...",
   "say": "फ़ाल्कन ई की ख़ास इंस्ट्रक्शन्स में पुश और पॉप हैं, बी एल और बी जी वाले ब्रांच, मल आई और डिव आई, और एक्स ऑर और रोटेट।"},
  {"text": "SRC: ldr, lar, str (relative) • brlnv, brlpl, brlmi, brlzr ...",
   "say": "और एस आर सी की अपनी, रिलेटिव ऐड्रेस वाले लोड और स्टोर, और ब्रांच एंड लिंक वाली इंस्ट्रक्शन्स, जो वापसी का पता बचा कर रखती हैं।"}]})
MC = [
 ("Each general-purpose register of the FALCON-E is:", ["8 bits", "16 bits", "32 bits", "64 bits"], 2,
  "चलिए, अब क्विज़। फ़ाल्कन ई का हर जनरल पर्पज़ रजिस्टर कितने बिट का है?",
  "अच्छा तो जवाब सी, बत्तीस बिट्स। फ़ाल्कन ए में ये सोलह बिट थे, ये फ़र्क़ याद रखिए।"),
 ("The FALCON-E stores words in memory in which format?", ["Big-endian", "Little-endian", "Middle-endian", "Bi-endian"], 1,
  "अब बताइए, फ़ाल्कन ई मेमोरी में वर्ड किस तरतीब में रखता है?",
  "तो सही है बी, लिटिल एंडियन। और फ़ाल्कन ए बिग एंडियन था।"),
 ("In FALCON-E, the function field is used to:", ["Store the immediate value", "Tell apart instructions with the same op-code", "Select the memory bank", "Hold the return address"], 1,
  "अगला सवाल। फ़ाल्कन ई में फ़ंक्शन फ़ील्ड का काम क्या है?",
  "जी हाँ, जवाब बी, एक ही ऑप कोड वाली इंस्ट्रक्शन्स में फ़र्क़ करना, जैसे ऐड और सब।"),
 ("Which processor has a maximum of TWO operands in its instructions?", ["FALCON-A", "FALCON-E", "SRC", "EAGLE"], 3,
  "ये वाला मुक़ाबले से है। किस प्रोसेसर में ज़्यादा से ज़्यादा दो ऑपरेंड्स होते हैं?",
  "देखिए, जवाब डी, ईगल, क्योंकि उसका एक्यूमुलेटर छुपा हुआ ऑपरेंड है।"),
 ("The SRC has no register-to-register move. The better way to copy a register is:", ["Use addi with constant 0", "Use a memory-to-memory move", "Use the accumulator", "It is impossible"], 0,
  "थोड़ा ध्यान से। एस आर सी में एक रजिस्टर दूसरे में कॉपी करने का बेहतर तरीक़ा क्या है?",
  "बिल्कुल, ए, ऐड आई और कॉन्स्टेंट ज़ीरो। मेमोरी के रास्ते से सुस्त है।"),
 ("Which method of conditional branching is used by ALL four processors studied?", ["Condition codes", "Condition register", "Compare and branch", "None"], 2,
  "और आख़िरी सवाल। कौन सा कंडीशनल ब्रांचिंग का तरीक़ा चारों प्रोसेसर्स इस्तेमाल करते हैं?",
  "तो जवाब सी, कम्पेयर एंड ब्रांच। कितने सही हुए? कमेंट में अपना स्कोर ज़रूर लिखिए।"),
]
for q, o, a, s, r in MC:
    S.append({"type": "mcq", "question": q, "options": o, "answer": a, "say": s, "reveal_say": r})
S.append({"type": "summary", "heading": "Quick Revision", "chapter": "Quick Revision", "points": [
  "FALCON-E: 8 × 32-bit GPRs + BP, SP, PC, IR • 2³² × 8 memory • 4-byte word",
  "Little-endian (FALCON-A was big-endian)",
  "Fixed 32-bit instructions • formats A, B, C, D • function field",
  "EAGLE: max 2 operands (implicit accumulator) • others: up to 3",
  "SRC: no reg-to-reg move (addi with 0) • no memory-to-memory anywhere",
  "Compare and branch: all four • displacement mode: most common"],
 "say": ["तो जल्दी से दोहरा लें। फ़ाल्कन ई में आठ बत्तीस बिट रजिस्टर्स, साथ में बी पी, एस पी, पी सी और आई आर, और चार बाइट का वर्ड।",
         "ये लिटिल एंडियन है, जबकि फ़ाल्कन ए बिग एंडियन था।",
         "हर इंस्ट्रक्शन बत्तीस बिट, चार फ़ॉर्मेट्स, और फ़ंक्शन फ़ील्ड।",
         "ईगल में दो ऑपरेंड्स तक, बाक़ियों में तीन तक।",
         "फिर, एस आर सी में रजिस्टर कॉपी ऐड आई से, और मेमोरी से मेमोरी कहीं नहीं।",
         "और कम्पेयर एंड ब्रांच चारों में, जबकि डिस्प्लेसमेंट मोड सबसे आम।"]})
S.append({"type": "outro", "heading": "Lecture 10 Complete!", "next": "Lecture 11: next topic from the CS501 handout",
 "say": "आज के लेक्चर का निचोड़ ये है कि हर प्रोसेसर अपने मक़सद के हिसाब से फ़ैसले करता है, कोई सादगी चुनता है, कोई ताक़त। एक काम कीजिए, चारों प्रोसेसर्स की एक छोटी सी टेबल ख़ुद काग़ज़ पर बनाइए, पेपर से पहले बहुत काम आएगी। कोई सवाल हो तो कमेंट में पूछिए, और ये वीडियो अपने क्लास फ़ेलोज़ को भी भेज दीजिए।"})
out = {"subject": "CS501", "lecture": 10, "title": "The FALCON-E and ISA Comparison", "thumb_title": "FALCON-E & ISA Comparison", "slides": S,
 "youtube": {"titles": ["CS501 Lecture 10 in Urdu | FALCON-E Processor and ISA Comparison | VU",
   "CS501 Lecture 10 | FALCON-E Formats, Little-endian & EAGLE vs FALCON vs SRC | VU",
   "CS501 Short Lecture 10: FALCON-E and Comparing Instruction Set Architectures in Easy Urdu | VU"],
  "description": "Easy Urdu explanation of CS501 Lecture 10: the FALCON-E processor and a comparison of instruction set architectures. FALCON-E programmer's view (eight 32-bit registers, BP, SP, PC, IR, 2^32 x 8 memory, 4-byte words, little-endian storage), its fixed 32-bit instruction formats Type A, B, C and D with the function field, register encoding, Type A to D instructions with op-codes and RTL, and the ISA comparison of EAGLE, FALCON-A, FALCON-E and SRC: instruction length, number of operands, registers, data transfers, conditional branches, jumps, addressing modes and instructions unique to each processor.",
  "tags": ["cs501 lecture 10", "falcon-e", "falcon e processor", "isa comparison", "instruction set architecture", "little endian", "addressing modes", "eagle processor", "src processor", "cs501 handouts"],
  "hashtags": ["#ComputerArchitecture", "#FALCONE"]}}
json.dump(out, open("subjects/CS501/lectures/L10.json", "w"), ensure_ascii=False, indent=1)
print(len(S))
