"""CS501 Lecture 7 script. Run from repo root -> subjects/CS501/lectures/L07.json
Owner rules (permanent): every beat opens with an easy word, short clear sentences, talk with the students,
steady voice, solid pre-render QA (tools/preqa.py)."""
import json
H = lambda t: f"Lecture 7 › {t}"
S = []
S.append({"type":"title","heading":"Design Process for the ISA of FALCON-A",
 "sub":"Elements of an ISA • 8 Design Steps • Op-codes • Operands • Memory • Programmer's View",
 "say":"आज एक नया सफ़र शुरू हो रहा है। अब तक हमने एस आर सी देखा, जो किसी और ने बनाया था। आज हम ख़ुद एक प्रोसेसर का इंस्ट्रक्शन सेट डिज़ाइन करने का तरीक़ा सीखेंगे। उस प्रोसेसर का नाम है फ़ाल्कन ए।"})
S.append({"type":"points","heading":"Your Handout: Lecture 7 Topics","chapter":"Lecture 7 Topics","handout":H("Summary"),
 "points":[
  {"text":"Outline of the thinking process for ISA design","say":"हैंडआउट में दो हिस्से हैं। पहला, आई एस ए डिज़ाइन करते वक़्त सोचने का तरीक़ा, क़दम ब क़दम।"},
  {"text":"Introduction to the ISA of FALCON-A","say":"और दूसरा, फ़ाल्कन ए का तआरुफ़, यानी प्रोग्रामर को ये प्रोसेसर कैसा दिखता है। आगे के कई लेक्चर्स इसी पर हैं, तो आज की बुनियाद पक्की कर लीजिए।"}]})
S.append({"type":"definition","heading":"What is FALCON-A?","chapter":"FALCON-A Name","handout":H("Instruction Set Architecture (ISA) Design"),
 "term":"FALCON = First Architecture for Learning Computer Organization and Networks",
 "meaning":"Version A of a teaching processor. Here 'Organization' also includes Architecture and Design.",
 "example":"A simple 'RISC-like' general-purpose processor, used as the teaching aid of this course",
 "say":["सबसे पहले नाम। फ़ाल्कन असल में एक एक्रोनिम है। फ़र्स्ट आर्किटेक्चर फ़ॉर लर्निंग कंप्यूटर ऑर्गनाइज़ेशन एंड नेटवर्क्स। और ए का मतलब है वर्ज़न ए।",
        "ये पूरा नाम एक बार ज़रूर याद कर लीजिए। पेपर में एक्रोनिम की फ़ुल फ़ॉर्म वाला एम सी क्यू आसानी से बन जाता है।"]})
S.append({"type":"points","heading":"Elements of an ISA","chapter":"Elements of an ISA","handout":H("Elements of the ISA"),
 "points":[
  {"text":"1. The operations the processor can execute","say":"अब बुनियादी सवाल। किसी भी इंस्ट्रक्शन सेट आर्किटेक्चर को तीन चीज़ें मिल कर बनाती हैं। पहली, प्रोसेसर कौन कौन से ऑपरेशन्स कर सकता है।"},
  {"text":"2. Data access mode for the operands","say":"दूसरी, उन ऑपरेशन्स के ऑपरेंड्स, यानी डेटा, कहाँ से और कैसे लिया जाएगा।"},
  {"text":"3. Representation of the operations in memory","say":"और तीसरी, ये इंस्ट्रक्शन्स मेमोरी में किस शक्ल में रखी जाएँगी, यानी बिट्स में कैसे लिखी जाएँगी। अब इन तीनों को एक एक करके फ़ाल्कन ए पर लगाते हैं।"}]})
S.append({"type":"points","heading":"Operations: Three Categories","chapter":"Instruction Categories","handout":H("The operations the processor can execute"),
 "points":[
  {"text":"Arithmetic, Logic, Shift","say":"हर प्रोसेसर में कम से कम तीन तरह की इंस्ट्रक्शन्स होती हैं। पहली, अरिथमेटिक, लॉजिक और शिफ़्ट।"},
  {"text":"Data Transfer","say":"दूसरी, डेटा ट्रांसफ़र, यानी डेटा को एक जगह से दूसरी जगह ले जाना।"},
  {"text":"Control","say":"और तीसरी, कंट्रोल, यानी प्रोग्राम का रास्ता बदलना, जैसे जम्प।"}]})
S.append({"type":"code","heading":"Steps 1 & 2: Choose the Instructions and Their Mnemonics","chapter":"Steps 1-2: Instructions & Mnemonics","handout":H("ISA Design Steps – Step 1, Step 2"),
 "lang":"text","compile":False,
 "code":"Arithmetic : add, addi, sub, subi, mul, div\nLogic      : and, andi, or, ori, not\nShift      : shiftl, shiftr, asr\nData moves : load, store, in, out, mov, movi\nControl    : jpl, jmi, jnz, jz, jump, call, ret, int, iret\nMisc       : nop, reset, halt",
 "steps":[{"lines":[1],"note":"Step 1 = decide WHAT to support; Step 2 = pick a short name (mnemonic)","say":"तो पहला क़दम, सोचिए कि प्रोसेसर क्या क्या करेगा। और दूसरा क़दम, हर इंस्ट्रक्शन को एक छोटा सा नाम दीजिए, जिसे मनेमॉनिक कहते हैं। अरिथमेटिक में ऐड, सब, मल, डिव हैं, और जिनके आख़िर में आई है वो इमीडिएट वाली हैं, जैसे ऐड आई।"},
          {"lines":[[2,3]],"note":"i = immediate (a constant inside the instruction)","say":"लॉजिक में एंड, ऑर और नॉट हैं, और यहाँ भी एंड आई और ऑर आई। शिफ़्ट में तीन हैं, लेफ़्ट, राइट, और अरिथमेटिक शिफ़्ट राइट, यानी ए एस आर।"},
          {"lines":[4],"note":"Register ↔ register, constant, memory, I/O","say":"डेटा ट्रांसफ़र में लोड और स्टोर मेमोरी के लिए हैं, इन और आउट इनपुट आउटपुट डिवाइसेज़ के लिए, और मूव और मूव आई रजिस्टर्स के लिए।"},
          {"lines":[[5,6]],"note":"Conditional jumps, call/return, interrupts • misc","say":"कंट्रोल में कंडीशन वाले जम्प्स हैं, कॉल और रिटर्न, और इंटरप्ट वाली इंस्ट्रक्शन्स। और आख़िर में तीन मुतफ़र्रिक़, नो ऑप, यानी कुछ न करो, रीसेट, और हॉल्ट, यानी प्रोसेसर रोक दो।"}]})
S.append({"type":"code","heading":"Steps 3 & 4: Op-code Size and Op-codes","chapter":"Steps 3-4: Op-codes","handout":H("ISA Design Steps – Step 3, Step 4"),
 "lang":"text","compile":False,
 "code":"32 instructions  ->  5-bit op-code   (2^5 = 32)\n\nadd 0   addi 1   sub 2   subi 3   mul 4   div 5\nmov 6   movi 7   and 8   andi 9   or 10   ori 11\nshiftl 12   shiftr 13   not 14   asr 15\njpl 16   jmi 17   jnz 18   jz 19   jump 20\nnop 21   call 22   ret 23   in 24   out 25\nint 26   iret 27   store 28   load 29\nreset 30   halt 31",
 "steps":[{"lines":[1],"note":"Step 3: how many op-code bits?","say":"अब तीसरा क़दम। ऑप कोड के लिए कितने बिट्स रखें? गिनिए, कुल बत्तीस इंस्ट्रक्शन्स हैं। और दो की पावर पाँच बत्तीस है, तो पाँच बिट्स काफ़ी हैं।"},
          {"lines":[[3,5]],"note":"Step 4: assign a number to every instruction","say":"चौथा क़दम, हर इंस्ट्रक्शन को एक नंबर देना। ऐड ज़ीरो, ऐड आई एक, सब दो, और इसी तरह मूव छह और मूव आई सात।"},
          {"lines":[[6,7]],"note":"Jumps 16-20 • nop 21 • call 22 • ret 23","say":"जम्प्स सोलह से बीस तक हैं। जे एम आई सत्रह, और सीधा जम्प बीस। नो ऑप इक्कीस है।"},
          {"lines":[[8,9]],"note":"store 28 • load 29 • reset 30 • halt 31","say":"और आख़िरी, स्टोर अट्ठाईस, लोड उनतीस, रीसेट तीस, और हॉल्ट इकत्तीस। ये सारे नंबर रटने की ज़रूरत नहीं, लेकिन जम्प, लोड, स्टोर और हॉल्ट के नंबर एक नज़र देख लीजिए।"}]})
S.append({"type":"points","heading":"Step 5: Number and Type of Operands","chapter":"Step 5: Operands","handout":H("Data access mode for operations, Step 5"),
 "points":[
  {"text":"ALU instructions: 2 or 3 registers","detail":"With 2 operands, a constant (immediate) may be included","say":"अब पाँचवाँ क़दम, ऑपरेंड्स। ए एल यू वाली इंस्ट्रक्शन्स में दो या तीन रजिस्टर्स होते हैं। और अगर दो ही हों, तो साथ में एक कॉन्स्टेंट, यानी इमीडिएट वैल्यू, भी आ सकती है।"},
  {"text":"Load/store: data register + base register + displacement","say":"लोड और स्टोर में तीन चीज़ें चाहिएँ। एक रजिस्टर डेटा के लिए, एक रजिस्टर बेस ऐड्रेस के लिए, और एक कॉन्स्टेंट, यानी डिस्प्लेसमेंट, जो बेस में जुड़ता है।"},
  {"text":"Jump: condition register + destination constant","say":"जम्प में एक रजिस्टर चाहिए जिसकी वैल्यू कंडीशन के लिए चेक हो, और एक कॉन्स्टेंट, यानी कहाँ जाना है।"},
  {"text":"8 general-purpose registers → 3 bits per register field","detail":"4 instruction formats in all","say":"फ़ाल्कन ए में आठ जनरल पर्पज़ रजिस्टर्स हैं, तो हर रजिस्टर को लिखने के लिए तीन बिट्स चाहिएँ। और इन ऑपरेंड्स के हिसाब से इंस्ट्रक्शन्स के कुल चार फ़ॉर्मेट्स बनते हैं।"}]})
S.append({"type":"anim","preset":"falcon_a","heading":"Bits in a FALCON-A Instruction","chapter":"Instruction Bits","handout":H("Step 5, general instruction format"),
 "steps":[{"stage":1,"say":"तो अब ये सब एक तस्वीर में देखिए। बत्तीस इंस्ट्रक्शन्स, इसलिए पाँच बिट का ऑप कोड। आठ रजिस्टर्स, इसलिए हर रजिस्टर फ़ील्ड तीन बिट की। ऐड जैसी तीन रजिस्टर वाली इंस्ट्रक्शन में पाँच जमा तीन, जमा तीन, जमा तीन, यानी चौदह बिट्स, और दो बच गए। यूँ हर इंस्ट्रक्शन पूरे सोलह बिट्स की है। आप सोचिए, अगर रजिस्टर्स सोलह होते तो कितने बिट्स चाहिए होते? जी हाँ, चार।"}]})
S.append({"type":"points","heading":"Steps 6-8: Memory Decisions","chapter":"Steps 6-8: Memory","handout":H("ISA Design Steps – Step 6, Step 7, Step 8"),
 "points":[
  {"text":"Step 6: memory size depends on the PC and address-bus size","detail":"Data-bus size limits the word read in one clock","say":"छठा क़दम, मेमोरी का डिज़ाइन। मेमोरी में कितने सेल्स हो सकते हैं, ये प्रोग्राम काउंटर और ऐड्रेस बस के साइज़ पर है। और एक क्लॉक में कितना बड़ा वर्ड आएगा, ये डेटा बस तय करती है।"},
  {"text":"Step 7: only load/store may access memory","detail":"Because FALCON-A is RISC-like","say":"सातवाँ क़दम, कौन सी इंस्ट्रक्शन्स मेमोरी तक जा सकती हैं। फ़ाल्कन ए रिस्क जैसी मशीन है, इसलिए सिर्फ़ लोड और स्टोर। ये बात एम सी क्यू में बहुत आती है।"},
  {"text":"Step 8: choose the memory-addressing modes for load/store","say":"और आठवाँ क़दम, लोड और स्टोर के लिए ऐड्रेसिंग मोड्स चुनना। इनकी टेबल हैंडआउट में है, एक बार उसे ज़रूर देखिए।"}]})
S.append({"type":"anim","preset":"falcon_a","heading":"FALCON-A: The Programmer's View","chapter":"Programmer's View","handout":H("Programmer's view of the FALCON-A"),
 "steps":[{"stage":0,"say":"अब मिलिए फ़ाल्कन ए से, प्रोग्रामर की नज़र से। ये जी पी आर मशीन है, यानी जनरल पर्पज़ रजिस्टर कंप्यूटर। सी पी यू में आठ रजिस्टर्स हैं, आर ज़ीरो से आर सेवन, और हर एक सोलह बिट का। साथ में दो ख़ास रजिस्टर्स, प्रोग्राम काउंटर और इंस्ट्रक्शन रजिस्टर। मेमोरी में दो की पावर सोलह सेल्स हैं, हर सेल एक बाइट की, और एक वर्ड दो बाइट्स का। और इनपुट आउटपुट के लिए दो सौ छप्पन बाइट्स की जगह है।"},
          {"stage":2,"say":"और आख़िरी बात, फ़ाल्कन ए बिग एंडियन है। मान लीजिए सोलह बिट का वर्ड वन टू थ्री फ़ोर है, और उसे ऐड्रेस सौ पर रखना है। तो बड़ा हिस्सा, वन टू, कम वाले ऐड्रेस, यानी सौ पर जाएगा, और थ्री फ़ोर एक सौ एक पर। याद रखने का आसान तरीक़ा, बिग एंड पहले।"}]})
S.append({"type":"compare","heading":"FALCON-A at a Glance","chapter":"FALCON-A Facts","handout":H("FALCON-A: Introduction"),
 "left":{"title":"CPU","items":["8 GPRs R0-R7, 16 bits each","Special: PC and IR","32 instructions, 5-bit op-code","Fixed 16-bit instructions, 4 formats"]},
 "right":{"title":"Memory & I/O","items":["2¹⁶ × 8 bits (1 byte per cell)","Word = 2 bytes","I/O space: 256 bytes (8-bit ports)","Big-endian storage"]},
 "say":["तो एक नज़र में पूरा फ़ाल्कन ए। बाईं तरफ़ सी पी यू, आठ सोलह बिट के रजिस्टर्स, पी सी और आई आर, बत्तीस इंस्ट्रक्शन्स, और हर इंस्ट्रक्शन सोलह बिट की।",
        "दाईं तरफ़ मेमोरी, चौंसठ किलो बाइट्स, वर्ड दो बाइट्स का, दो सौ छप्पन आई ओ पोर्ट्स, और बिग एंडियन। ये स्लाइड मिडटर्म से पहले एक बार ज़रूर दोहरा लीजिए, पूरा लेक्चर इसी में है।"]})
MC = [
 ("FALCON stands for:", ["Fast Architecture for Learning Computer Organization and Networks","First Architecture for Learning Computer Organization and Networks","First Assembly Language for Computer Operations and Networks","Fixed Architecture for Logic Circuits"],1,
  "तो पहला सवाल। फ़ाल्कन की फ़ुल फ़ॉर्म क्या है?",
  "जवाब है बी, फ़र्स्ट आर्किटेक्चर फ़ॉर लर्निंग कंप्यूटर ऑर्गनाइज़ेशन एंड नेटवर्क्स।"),
 ("How many bits are needed for the op-code of FALCON-A's 32 instructions?", ["3","4","5","6"],2,
  "अब ये बताइए, बत्तीस इंस्ट्रक्शन्स के ऑप कोड के लिए कितने बिट्स चाहिएँ?",
  "सही जवाब सी, पाँच बिट्स, क्योंकि दो की पावर पाँच बत्तीस है।"),
 ("In FALCON-A, which instructions can access memory?", ["All ALU instructions","Only jump instructions","Only load and store","Every instruction"],2,
  "अगला। फ़ाल्कन ए में कौन सी इंस्ट्रक्शन्स मेमोरी तक जा सकती हैं?",
  "ये भी सी है, सिर्फ़ लोड और स्टोर, क्योंकि ये रिस्क जैसी मशीन है।"),
 ("Each general-purpose register of FALCON-A is:", ["8 bits","16 bits","32 bits","64 bits"],1,
  "ये वाला आसान है। फ़ाल्कन ए का हर जनरल पर्पज़ रजिस्टर कितने बिट का है?",
  "जवाब बी, सोलह बिट्स। और रजिस्टर्स कुल आठ हैं।"),
 ("The op-code of the jmi instruction in FALCON-A is:", ["16","17","19","20"],1,
  "थोड़ा ध्यान से। जे एम आई का ऑप कोड क्या है?",
  "सही जवाब बी, सत्रह। बीस सीधे जम्प का है, और सोलह जे पी एल का।"),
 ("FALCON-A stores data in memory in which format?", ["Little-endian","Big-endian","Middle-endian","Bi-endian"],1,
  "और आख़िरी सवाल। फ़ाल्कन ए डेटा किस फ़ॉर्मेट में रखता है?",
  "जवाब है बी, बिग एंडियन, यानी बड़ा बाइट कम ऐड्रेस पर। कितने सही हुए? कमेंट में अपना स्कोर लिखिए।"),
]
for q,o,a,s,r in MC:
    S.append({"type":"mcq","question":q,"options":o,"answer":a,"say":s,"reveal_say":r})
S.append({"type":"summary","heading":"Quick Revision","chapter":"Quick Revision","points":[
  "ISA = operations + operand access + representation in memory",
  "3 categories: arithmetic/logic/shift, data transfer, control",
  "32 instructions → 5-bit op-code • 8 registers → 3 bits",
  "Only load/store access memory (RISC-like)",
  "8 × 16-bit GPRs + PC + IR • memory 2¹⁶ × 8 • I/O 256 bytes",
  "Big-endian: MSB at the lower address"],
 "say":["तो जल्दी से दोहरा लें। आई एस ए की तीन चीज़ें, ऑपरेशन्स, ऑपरेंड्स तक पहुँच, और मेमोरी में शक्ल।",
        "इंस्ट्रक्शन्स की तीन क़िस्में, अरिथमेटिक लॉजिक शिफ़्ट, डेटा ट्रांसफ़र, और कंट्रोल।",
        "बत्तीस इंस्ट्रक्शन्स के लिए पाँच बिट्स, और आठ रजिस्टर्स के लिए तीन।",
        "मेमोरी तक सिर्फ़ लोड और स्टोर।",
        "आठ सोलह बिट के रजिस्टर्स, पी सी, आई आर, चौंसठ के बी मेमोरी, और दो सौ छप्पन आई ओ पोर्ट्स।",
        "और बिग एंडियन, यानी बड़ा बाइट पहले।"]})
S.append({"type":"outro","heading":"Lecture 7 Complete!","next":"Lecture 8: FALCON-A instruction formats",
 "say":"आज आपने देखा कि एक प्रोसेसर का इंस्ट्रक्शन सेट ख़ाली हवा में नहीं बनता, हर बिट का हिसाब होता है। अगले लेक्चर में फ़ाल्कन ए के चारों फ़ॉर्मेट्स तफ़सील से देखेंगे। कोई बात समझ न आई हो तो कमेंट में पूछिए, और अपने क्लास फ़ेलोज़ को भी ये वीडियो भेज दीजिए।"})
out = {"subject":"CS501","lecture":7,"title":"Design Process for the ISA of FALCON-A","thumb_title":"ISA Design of FALCON-A","slides":S,
 "youtube":{"titles":["CS501 Lecture 7 in Urdu | ISA Design Process of FALCON-A | Op-codes, Operands & Memory | VU",
   "CS501 Lecture 7 | FALCON-A: Programmer's View, 5-bit Op-code, Big-endian | Virtual University",
   "CS501 Short Lecture 7: How to Design an Instruction Set (FALCON-A) in Easy Urdu | VU"],
  "description":"Easy Urdu explanation of CS501 Lecture 7: the thinking process for designing an instruction set architecture, applied to the FALCON-A processor. Elements of an ISA, the three instruction categories, design steps 1-8 (instructions, mnemonics, 5-bit op-code for 32 instructions, op-code numbers, operands and 3-bit register fields, memory size, load/store-only memory access, addressing modes), and the programmer's view of FALCON-A: eight 16-bit registers R0-R7, PC and IR, 2^16 x 8 memory, 2-byte word, 256-byte I/O space and big-endian storage.",
  "tags":["cs501 lecture 7","falcon-a","falcon a processor","isa design","instruction set architecture","op-code","big endian","risc","cs501 handouts","cs501 midterm preparation"],
  "hashtags":["#ComputerArchitecture","#FALCONA"]}}
json.dump(out, open("subjects/CS501/lectures/L07.json","w"), ensure_ascii=False, indent=1)
print(len(S))
