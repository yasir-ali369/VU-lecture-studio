import json
H = lambda t: f"Lecture 3 › {t}"
S = []
S.append({"type":"title","heading":"Performance Measures & the SRC Processor",
 "sub":"Execution Time • MIPS • Benchmarks • SPEC • SRC Notation • Instruction Formats",
 "say":"आज दो बड़ी चीज़ें हैं। पहली, किसी कंप्यूटर की स्पीड असल में नापी कैसे जाती है, और कौन सा पैमाना धोखा दे सकता है। दूसरी, एस आर सी, वो छोटा सा प्रोसेसर जो इस पूरे कोर्स में बार बार आएगा। आख़िर में पाँच सवालों का क्विज़ भी है।"})
S.append({"type":"points","heading":"Your Handout: Lecture 3 Topics","chapter":"Lecture 3 Topics","handout":H("Summary"),
 "points":[
  {"text":"Measures of performance","say":"हैंडआउट में आज के चार टॉपिक्स हैं। पहला, परफ़ॉर्मेंस के मेज़र्स।"},
  {"text":"Introduction to an example processor: SRC","say":"फिर एक एग्ज़ाम्पल प्रोसेसर, एस आर सी।"},
  {"text":"SRC notation","say":"उसकी नोटेशन, यानी उसे लिखने का तरीक़ा।"},
  {"text":"SRC features and instruction formats","say":"और उसके फ़ीचर्स और इंस्ट्रक्शन फ़ॉर्मेट्स। आख़िरी हिस्सा सबसे लंबा है, और मिडटर्म में सबसे ज़्यादा यहीं से आता है।"}]})
S.append({"type":"points","heading":"Why Benchmark Programs?","chapter":"Performance Testing","handout":H("Performance testing"),
 "points":[
  {"text":"Run programs and measure execution time","say":"दो मशीनों में कौन तेज़ है, ये जानने का सीधा तरीक़ा है कि दोनों पर प्रोग्राम चला कर टाइम देख लें।"},
  {"text":"Problem: speed depends on which program runs","detail":"Hard to match the customer's real needs",
   "say":"मसला ये है कि नतीजा इस बात पर टिका है कि प्रोग्राम कौन सा चलाया। एक मशीन गेम्स में तेज़ हो सकती है और बैंक के हिसाब किताब में धीमी।"},
  {"text":"Solution: standard 'benchmark programs'","detail":"Approximate the user's real workload",
   "say":"इसी लिए स्टैंडर्ड प्रोग्राम्स बनाए गए, जिन्हें बेंचमार्क प्रोग्राम्स कहते हैं। ये उस असल काम की नक़ल करते हैं जो यूज़र मशीन पर करना चाहता है।"}],
 "say_after":"और हर पैमाने की बुनियाद एक ही चीज़ है, टाइम।"})
S.append({"type":"anim","preset":"categories","heading":"Common Measures of Performance","chapter":"Measures of Performance","handout":H("Commonly used measures"),
 "groups":[{"title":"Time & rates","items":["Execution time","MIPS","MFLOPS"]},{"title":"Benchmarks","items":["Whetstones","Dhrystones","SPEC"]}],
 "steps":[{"stage":0,"say":"हैंडआउट छह मेज़र्स गिनवाता है। पहले तीन सीधे टाइम और रफ़्तार वाले हैं, एग्ज़ीक्यूशन टाइम, एम आई पी एस, और एम फ़्लॉप्स।"},
          {"stage":1,"say":"और बाक़ी तीन बेंचमार्क्स हैं, व्हेटस्टोन, ड्राइस्टोन, और स्पेक। ये छह के छह नाम याद कर लीजिए, ऑप्शन्स में अक्सर कोई सातवाँ ग़लत नाम डाल देते हैं।"}]})
S.append({"type":"definition","heading":"Execution Time","chapter":"Execution Time","handout":H("Execution time"),
 "term":"Execution Time = IC × CPI × T",
 "meaning":"IC = instruction count • CPI = average clock periods per instruction • T = clock period",
 "example":"Ignores I/O waits, instruction fetch times, pipeline delays",
 "say":["एग्ज़ीक्यूशन टाइम का मतलब है प्रोसेसर को एक प्रोग्राम चलाने में कितना वक़्त लगा। फ़ॉर्मूला है आई सी गुणा सी पी आई गुणा टी।",
        "आई सी यानी कितनी इंस्ट्रक्शन्स चलीं। सी पी आई यानी एक इंस्ट्रक्शन औसतन कितने क्लॉक पीरियड्स लेती है। और टी एक क्लॉक पीरियड की लंबाई।",
        "एक बारीक बात, औसत सी पी आई लेना असल में एक शॉर्टकट है। सही तरीक़ा हर इंस्ट्रक्शन के क्लॉक पीरियड्स अलग अलग जमा करना है, और ये टेबल मैन्युफ़ैक्चरर देता है।",
        "और ये पैमाना आई ओ का इंतज़ार, फ़ेच टाइम और पाइपलाइन डिलेज़ जैसी चीज़ों को नज़रअंदाज़ कर देता है।"]})
S.append({"type":"code","heading":"Worked Example: ET and MIPS","chapter":"Worked Example","handout":H("Execution time, MIPS"),
 "lang":"text","compile":False,
 "code":"Given:\n  IC  = 2,000,000 instructions\n  CPI = 2\n  T   = 1 ns  (1 GHz clock)\n\nET   = IC x CPI x T\n     = 2,000,000 x 2 x 1 ns\n     = 4 ms\n\nMIPS = IC / (ET x 10^6)\n     = 2,000,000 / (0.004 x 10^6)\n     = 500 MIPS",
 "steps":[{"lines":[[1,4]],"note":"Clock 1 GHz → one period = 1 ns","say":"एक छोटा सा हिसाब कर लेते हैं, पेपर में ऐसा न्यूमेरिकल आ सकता है। बीस लाख इंस्ट्रक्शन्स, सी पी आई दो, और क्लॉक वन गीगाहर्ट्ज़, यानी एक पीरियड एक नैनो सेकंड।"},
          {"lines":[[6,8]],"output":"ET = 4 ms","say":"तीनों गुणा करें तो चालीस लाख नैनो सेकंड, यानी चार मिली सेकंड।"},
          {"lines":[[10,12]],"output":"500 MIPS","say":"अब एम आई पी एस। इंस्ट्रक्शन्स को टाइम गुणा दस लाख से तक़सीम करें, जवाब आता है पाँच सौ एम आई पी एस। यूनिट्स का ध्यान रखिए, सारी ग़लती मिली और नैनो के कन्वर्ज़न में होती है।"}]})
S.append({"type":"points","heading":"MIPS: Millions of Instructions per Second","chapter":"MIPS","handout":H("MIPS"),
 "points":[
  {"text":"MIPS = IC / (ET × 10^6)","say":"एम आई पी एस बताता है कि प्रोसेसर एक सेकंड में कितने मिलियन इंस्ट्रक्शन्स चलाता है।"},
  {"text":"Not an accurate basis to compare processors","detail":"Architectures differ in instructions per job",
   "say":"सुनने में अच्छा लगता है, लेकिन अलग प्रोसेसर्स का मुक़ाबला करने के लिए ये भरोसे का नहीं। वजह ये कि एक ही काम के लिए हर मशीन को अलग गिनती की इंस्ट्रक्शन्स चाहिएँ।"},
  {"text":"RISC needs more (simpler) instructions","detail":"Higher MIPS ≠ faster job",
   "say":"रिस्क मशीन की इंस्ट्रक्शन्स सिंपल हैं, तो उसे वही काम करने में ज़्यादा इंस्ट्रक्शन्स लगती हैं। उसका एम आई पी एस ज़्यादा दिख सकता है, लेकिन काम ज़रूरी नहीं कि जल्दी ख़त्म हो।"},
  {"text":"Popular in late 70s – early 80s","detail":"VAX 11/780 was the reference",
   "say":"ये पैमाना सत्तर की दहाई के आख़िर और अस्सी की शुरुआत में मशहूर था, जब वैक्स इलेवन सेवन एटी को रेफ़रेंस माना जाता था।"}]})
S.append({"type":"points","heading":"MFLOPS","chapter":"MFLOPS","handout":H("MFLOPS"),
 "points":[
  {"text":"Millions of Floating Point Instructions per Second","detail":"For computation-heavy applications",
   "say":"जहाँ भारी कैलकुलेशन हो, जैसे साइंटिफ़िक या इंजीनियरिंग सॉफ़्टवेयर, वहाँ सिंपल इंस्ट्रक्शन्स गिनने से बेहतर है फ़्लोटिंग पॉइंट इंस्ट्रक्शन्स गिनना। इसी के लिए एम फ़्लॉप्स बना।"},
  {"text":"Advantage 1: floating point ops are complex","detail":"Better picture of the hardware",
   "say":"एम आई पी एस के मुक़ाबले इसके दो फ़ायदे हैं। पहला, फ़्लोटिंग पॉइंट ऑपरेशन्स कॉम्प्लेक्स होते हैं, तो हार्डवेयर की असल ताक़त बेहतर दिखती है।"},
  {"text":"Advantage 2: overheads lumped in","detail":"Operand fetch & result store counted with the op",
   "say":"दूसरा, मेमोरी से ऑपरेंड लाना और रिज़ल्ट वापस रखना, ये ओवरहेड्स उसी ऑपरेशन के साथ गिन लिए जाते हैं जिसके लिए वो हुए।"}]})
S.append({"type":"compare","heading":"Whetstone vs Dhrystone","chapter":"Whetstones & Dhrystones","handout":H("Whetstones, Dhrystones"),
 "left":{"title":"Whetstone","items":["FIRST benchmark program","Tests floating point","Result in MWIPS","Named after Whetstone Algol","Algol → FORTRAN, Pascal, C"]},
 "right":{"title":"Dhrystone","items":["Developed in 1984","Tests integer instructions","~100 HLL statements","Compiles to ~1 – 1.5 KB"]},
 "say":["व्हेटस्टोन वो पहला प्रोग्राम है जो ख़ास बेंचमार्क के तौर पर बनाया गया। इसका नाम व्हेटस्टोन अल्गोल कंपाइलर से आया, और ये फ़्लोटिंग पॉइंट इंस्ट्रक्शन्स टेस्ट करता है। रिज़ल्ट एम विप्स में आता है, यानी मिलियन व्हेटस्टोन इंस्ट्रक्शन्स पर सेकंड।",
        "ड्राइस्टोन उन्नीस सौ चौरासी में आया, और इसका ज़ोर इंटीजर इंस्ट्रक्शन्स पर है। बहुत छोटा प्रोग्राम है, क़रीब सौ हाई लेवल स्टेटमेंट्स।",
        "याद रखने का आसान तरीक़ा, व्हेटस्टोन पहले आया और पॉइंट वाले नंबर्स पर, ड्राइस्टोन बाद में और पूरे नंबर्स पर।"]})
S.append({"type":"points","heading":"Why They Are Obsolete Now","chapter":"Disadvantages of Whetstones & Dhrystones","handout":H("Disadvantages"),
 "points":[
  {"text":"Small, fit in cache","say":"आज ये दोनों पुराने माने जाते हैं। पहली वजह, ये इतने छोटे हैं कि पूरे के पूरे कैश में आ जाते हैं, तो असल प्रोग्राम जैसी मेमोरी की मुश्किल दिखती ही नहीं।"},
  {"text":"Obsolete instruction mix","say":"इनमें इंस्ट्रक्शन्स का मिक्स भी पुराना है।"},
  {"text":"Prone to compiler tricks","detail":"Encourage 'over-optimization' → distorted results",
   "say":"और सबसे बड़ी बात, कंपाइलर इनके साथ चालाकी कर सकता है। छोटे प्रोग्राम को ज़रूरत से ज़्यादा ऑप्टिमाइज़ करके नतीजा बढ़ा चढ़ा कर दिखाया जा सकता है।"},
  {"text":"Hard to reproduce results","say":"नतीजे दोबारा वैसे ही लाना मुश्किल है।"},
  {"text":"Uncontrolled source code","say":"और सोर्स कोड पर किसी का कंट्रोल नहीं, हर कोई अपना वर्ज़न चला लेता है।"}]})
S.append({"type":"points","heading":"SPEC Benchmarks","chapter":"SPEC","handout":H("SPEC"),
 "points":[
  {"text":"System Performance Evaluation Cooperative","detail":"Association of computer companies",
   "say":"इन मसलों का हल स्पेक है, सिस्टम परफ़ॉर्मेंस इवैल्युएशन कोऑपरेटिव। ये कंप्यूटर कंपनियों की एक एसोसिएशन है जो फ़ेयर कम्पैरिज़न के लिए स्टैंडर्ड बेंचमार्क्स तय करती है।"},
  {"text":"Suite: a compiler, Boolean minimization","detail":"+ a spreadsheet + arithmetic-heavy programs",
   "say":"इसके सूट में असल प्रोग्राम्स हैं, एक कंपाइलर, एक बूलियन मिनिमाइज़ेशन प्रोग्राम, एक स्प्रेडशीट, और कुछ प्रोग्राम्स जो अरिथमेटिक स्पीड पर ज़ोर डालते हैं।"},
  {"text":"Latest version (handout): SPEC CPU2000","say":"हैंडआउट के मुताबिक़ इसका लेटेस्ट वर्ज़न स्पेक सी पी यू टू थाउज़ेंड है। एम सी क्यू में यही लिखिएगा।"}]})
S.append({"type":"points","heading":"Advantages of SPEC","handout":H("SPEC advantages"),
 "points":[
  {"text":"Ease of publication","say":"स्पेक के फ़ायदे देखिए। नतीजे पब्लिश करना आसान है।"},
  {"text":"Each benchmark carries the same weight","say":"हर बेंचमार्क का वज़न बराबर है।"},
  {"text":"SPEC ratio is dimensionless","detail":"No unit","say":"स्पेक रेशियो की कोई यूनिट नहीं होती, ये डाइमेंशनलेस है। ये लाइन एग्ज़ाम वालों को बहुत पसंद है।"},
  {"text":"Not unduly influenced by long programs","say":"कोई एक लंबा प्रोग्राम पूरे नतीजे पर हावी नहीं होता।"},
  {"text":"Immune to variation on one benchmark","detail":"Consistent and fair metric","say":"किसी एक बेंचमार्क में ऊँच नीच हो जाए तो भी नतीजा ज़्यादा नहीं हिलता, और मुक़ाबला मुनासिब और कंसिस्टेंट रहता है।"}]})
S.append({"type":"definition","heading":"An Example Computer","chapter":"SRC Introduction","handout":H("An example computer: the SRC"),
 "term":"SRC = Simple RISC Computer",
 "meaning":"A simple example machine that leaves out real-machine details but is complex enough to show the fundamentals.",
 "say":["अब कोर्स का हीरो, एस आर सी, यानी सिंपल रिस्क कंप्यूटर।",
        "ये असल बाज़ार वाला प्रोसेसर नहीं, पढ़ाने के लिए बनाई गई मशीन है। असल मशीन की बहुत सी पेचीदगियाँ इसमें से निकाल दी गई हैं, लेकिन इतनी जान बाक़ी है कि डिज़ाइन के सारे बुनियादी उसूल इसी पर समझ आ जाएँ। आगे के कई लेक्चर्स इसी के गिर्द घूमेंगे।"]})
S.append({"type":"points","heading":"Attributes of the SRC","chapter":"SRC Attributes","handout":H("Attributes of the SRC"),
 "points":[
  {"text":"32 general purpose registers: R0 … R31","detail":"Each register is 32 bits",
   "say":"एस आर सी में बत्तीस जनरल पर्पज़ रजिस्टर्स हैं, आर ज़ीरो से आर इकत्तीस, और हर एक बत्तीस बिट का।"},
  {"text":"2 special registers: PC and IR","say":"साथ में दो स्पेशल रजिस्टर्स, प्रोग्राम काउंटर और इंस्ट्रक्शन रजिस्टर।"},
  {"text":"Memory word = 32 bits","detail":"Accessed in 4-byte chunks","say":"मेमोरी का वर्ड बत्तीस बिट का है, और मेमोरी चार चार बाइट्स के टुकड़ों में पढ़ी जाती है।"},
  {"text":"Memory space = 2^32 bytes","detail":"Organized as 2^32 × 8 bits → byte addressed",
   "say":"मेमोरी स्पेस दो की पावर बत्तीस बाइट्स है, और हर एड्रेस पर एक बाइट, यानी मेमोरी बाइट एड्रेस्ड है।"},
  {"text":"Big-endian byte storage","say":"और बाइट्स बिग एंडियन तरीक़े से रखी जाती हैं। ये बत्तीस, बत्तीस, बिग एंडियन वाला कॉम्बो अच्छी तरह बिठा लीजिए, आगे फ़ाल्कन प्रोसेसर्स के नंबर्स इससे मिलते जुलते हैं और वहीं लोग कन्फ़्यूज़ होते हैं।"}]})
S.append({"type":"code","heading":"SRC Notation","chapter":"SRC Notation","handout":H("SRC notation"),
 "lang":"text","compile":False,
 "code":"R[3]   contents of register 3\nM[8]   contents of memory location 8\n\nMemory word at address 8 =\n  bytes at 8, 9, 10 and 11\n\nM[8]<31..0> := M[8]#M[9]#M[10]#M[11]\n\n#  means concatenation (join bits)",
 "steps":[{"lines":[[1,2]],"note":"R = register, M = memory","say":"अब एस आर सी को लिखने का तरीक़ा। आर ब्रैकेट थ्री का मतलब रजिस्टर नंबर तीन के अंदर क्या है, और एम ब्रैकेट एट का मतलब मेमोरी लोकेशन आठ का कंटेंट।"},
          {"lines":[[4,5]],"note":"1 word = 4 bytes","say":"चूँकि एक वर्ड चार बाइट का है, तो एड्रेस आठ वाला वर्ड असल में आठ, नौ, दस और ग्यारह, इन चारों बाइट्स से बनता है।"},
          {"lines":[7,9],"note":"Big-endian: M[8] is the most significant byte","say":"इसे लिखने का ख़ास तरीक़ा ये है, और बीच वाला निशान कॉनकैटिनेशन है, यानी बिट्स को साथ साथ जोड़ देना। पहली बाइट, एम आठ, सबसे ऊपर वाले बिट्स में जाती है, यही बिग एंडियन है।"}]})
S.append({"type":"points","heading":"Some More SRC Attributes","handout":H("Some more SRC attributes"),
 "points":[
  {"text":"All instructions are 32 bits (1 word)","say":"कुछ और बातें। एस आर सी की हर इंस्ट्रक्शन बत्तीस बिट की है, यानी पूरा एक वर्ड।"},
  {"text":"All ALU instructions have 3 operands","say":"हर ए एल यू इंस्ट्रक्शन के तीन ऑपरेंड्स होते हैं, दो सोर्स और एक डेस्टिनेशन।"},
  {"text":"Memory only through load and store","say":"मेमोरी तक पहुँचने का एक ही रास्ता है, लोड और स्टोर।"},
  {"text":"Only a few addressing modes","say":"और एड्रेसिंग मोड्स थोड़े से हैं। ग़ौर कीजिए, ये चारों बातें पिछले लेक्चर के रिस्क फ़ीचर्स से हू ब हू मिलती हैं, इसी लिए इसका नाम सिंपल रिस्क कंप्यूटर है।"}]})
S.append({"type":"definition","heading":"Encoding of General Purpose Registers","chapter":"SRC Instruction Formats","handout":H("Encoding of the general purpose registers"),
 "term":"ra, rb, rc → 5-bit fields",
 "meaning":"Place-holders that can name any of the 32 registers (00000 = R0 … 11111 = R31).",
 "example":"Exception: rb = 0 does NOT mean R0 — it means 'no operand'",
 "say":["एस आर सी चार तरह के इंस्ट्रक्शन फ़ॉर्मेट्स सपोर्ट करता है। उनमें जाने से पहले रजिस्टर फ़ील्ड्स समझ लें।",
        "आर ए, आर बी, आर सी, ये तीनों पाँच बिट की जगहें हैं। पाँच बिट्स से बत्तीस कॉम्बिनेशन्स बनते हैं, तो इनमें बत्तीस में से कोई भी रजिस्टर लिखा जा सकता है।",
        "सिर्फ़ एक अपवाद है, और यही पेपर में पकड़ा जाता है। अगर आर बी ज़ीरो हो, तो इसका मतलब रजिस्टर आर ज़ीरो नहीं, बल्कि ये कि कोई ऑपरेंड है ही नहीं। अभी लोड इंस्ट्रक्शन में इसका फ़ायदा दिखेगा।"]})
S.append({"type":"points","heading":"Type A Format","chapter":"Type A","handout":H("Type A"),
 "points":[
  {"text":"Used for only two instructions","say":"टाइप ए सबसे आसान है, सिर्फ़ दो इंस्ट्रक्शन्स के लिए।"},
  {"text":"nop → op-code 0","detail":"No operation; useful in pipelining","say":"नो ऑप, जिसका ऑप कोड ज़ीरो है। ये कुछ नहीं करती, लेकिन पाइपलाइनिंग में बहुत काम आती है, जब किसी इंस्ट्रक्शन को एक क्लॉक रुकवाना हो।"},
  {"text":"stop → op-code 31","say":"और स्टॉप, जिसका ऑप कोड इकत्तीस है।"},
  {"text":"Both are 0-operand instructions","say":"दोनों को कोई ऑपरेंड नहीं चाहिए। ज़ीरो और इकत्तीस, यानी पहला और आख़िरी ऑप कोड, ऐसे याद रखिए।"}]})
S.append({"type":"code","heading":"Type B Format: Relative Addressing","chapter":"Type B","handout":H("Type B"),
 "lang":"text","compile":False,
 "code":"ldr R3, 56    ; op-code 2\n              ; R[3] <- M[PC + 56]\n\nlar R3, 56    ; op-code 6\n              ; R[3] <- PC + 56\n\nstr R8, 34    ; op-code 4\n              ; M[PC + 34] <- R[8]",
 "steps":[{"lines":[[1,2]],"note":"Load register from a relative address","say":"टाइप बी में तीन इंस्ट्रक्शन्स हैं, और तीनों रिलेटिव एड्रेसिंग इस्तेमाल करती हैं, यानी एड्रेस पी सी के हिसाब से। पहली, एल डी आर। ये आर थ्री में वो डेटा लाती है जो पी सी जमा छप्पन वाली मेमोरी लोकेशन पर पड़ा है।"},
          {"lines":[[4,5]],"note":"Loads the ADDRESS itself, not memory","say":"दूसरी, एल ए आर। फ़र्क़ ग़ौर से देखिए। ये मेमोरी में नहीं जाती, बस पी सी जमा छप्पन वाला एड्रेस ख़ुद आर थ्री में रख देती है।"},
          {"lines":[[7,8]],"note":"Effective address computed at run-time → relocatable","say":"तीसरी, एस टी आर, जो आर एट का डेटा पी सी जमा चौंतीस वाली लोकेशन में स्टोर करती है। एड्रेस रन टाइम पर पी सी में जोड़ कर बनता है, इसी लिए ये इंस्ट्रक्शन्स रीलोकेटेबल हैं, प्रोग्राम मेमोरी में कहीं भी रख दें, चलता रहेगा।"}]})
S.append({"type":"code","heading":"Type C: Load and Store","chapter":"Type C: ld, la, st","handout":H("Type C"),
 "lang":"text","compile":False,
 "code":"ld R3, 56      ; R[3] <- M[56]\nld R3, 56(R5)  ; R[3] <- M[56+R[5]]\n\nla R3, 56      ; R[3] <- 56\nla R3, 56(R5)  ; R[3] <- 56+R[5]\n\nst R8, 34      ; M[34] <- R[8]\nst R8, 34(R6)  ; M[34+R[6]] <- R[8]",
 "steps":[{"lines":[[1,2]],"note":"ld (op-code 1): direct, then indexed","say":"टाइप सी में तीन लोड स्टोर और तीन ए एल यू इंस्ट्रक्शन्स हैं। पहले एल डी, ऑप कोड एक। एल डी आर थ्री कॉमा छप्पन में आर बी ज़ीरो है, यानी कोई रजिस्टर नहीं जुड़ता, तो सीधे लोकेशन छप्पन से डेटा आता है। ये डायरेक्ट एड्रेसिंग है। ब्रैकेट में आर फ़ाइव लिख दें तो छप्पन में आर फ़ाइव जुड़ता है, ये इंडेक्स्ड है।"},
          {"lines":[[4,5]],"note":"la (op-code 5): immediate, then indexed","say":"एल ए, ऑप कोड पाँच, मेमोरी को हाथ नहीं लगाती। एल ए आर थ्री कॉमा छप्पन, आर थ्री में सीधा छप्पन रख देती है, ये इमीडिएट मोड है। और आर फ़ाइव के साथ हो तो जोड़ा हुआ एड्रेस रख देती है।"},
          {"lines":[[7,8]],"note":"st (op-code 3): direct, then indexed","say":"और एस टी, ऑप कोड तीन, रजिस्टर का डेटा मेमोरी में रखती है, वही डायरेक्ट और इंडेक्स्ड दो शक्लें। अब समझ आया कि आर बी ज़ीरो वाला उसूल क्यों रखा गया, एक ही इंस्ट्रक्शन से दो एड्रेसिंग मोड्स निकल आते हैं।"}]})
S.append({"type":"compare","heading":"Don't Mix Them Up: ld vs la","chapter":"ld vs la","handout":H("Type B and Type C"),
 "left":{"title":"ld / ldr (load)","items":["Goes to memory","Brings the DATA stored there","ld R3,56 → R3 = M[56]"]},
 "right":{"title":"la / lar (load address)","items":["Does not touch memory","Keeps the address/value","la R3,56 → R3 = 56"]},
 "say":"एग्ज़ाम के लिहाज़ से ये सबसे अहम फ़र्क़ है। एल डी मेमोरी में जा कर वहाँ रखा सामान लाती है, जैसे किसी के घर के पते पर जा कर पार्सल उठाना। एल ए सिर्फ़ पता लिख कर रख लेती है, घर नहीं जाती। आख़िर में आर वाली शक्लें, एल डी आर और एल ए आर, वही काम पी सी के हिसाब से करती हैं।"})
S.append({"type":"code","heading":"Type C: Immediate ALU Instructions","chapter":"Type C: ALU instructions","handout":H("ALU instructions"),
 "lang":"text","compile":False,
 "code":"addi R3, R4, 56   ; R[3] <- R[4] + 56\n                  ; 2's complement add\n\nandi R3, R4, 56   ; R[3] <- R[4] AND 56\n\nori  R3, R4, 56   ; R[3] <- R[4] OR 56",
 "steps":[{"lines":[[1,2]],"note":"addi: op-code 13; rb field = R4","say":"टाइप सी की ए एल यू वाली तीनों इंस्ट्रक्शन्स के आख़िर में आई है, यानी इमीडिएट। ऐड आई, ऑप कोड तेरह, आर फ़ोर में छप्पन टूज़ कॉम्प्लीमेंट तरीक़े से जोड़ कर आर थ्री में रखती है। यहाँ आर फ़ोर, आर बी वाली फ़ील्ड में बैठा है।"},
          {"lines":[4,6],"note":"ori: op-code 23","say":"ऐंड आई उसी तरह लॉजिकल ऐंड करती है, और ऑर आई, जिसका ऑप कोड तेईस है, लॉजिकल ऑर। तीनों में तीन ऑपरेंड्स हैं, वही बात जो पहले कही थी कि हर ए एल यू इंस्ट्रक्शन तीन ऑपरेंड वाली है।"}]})
S.append({"type":"points","heading":"Note: the 17-bit Constant c2","chapter":"The c2 Field","handout":H("Note on c2"),
 "points":[
  {"text":"Direct mode reaches only the first 2^16 bytes","detail":"(or the last 2^16 bytes if c2 is negative)",
   "say":"टाइप सी में कॉन्स्टेंट वाली फ़ील्ड, सी टू, सिर्फ़ सत्रह बिट की है, और इसके तीन नतीजे निकलते हैं। पहला, डायरेक्ट मोड में सिर्फ़ शुरू के दो की पावर सोलह बाइट्स तक पहुँच है, या सी टू नेगेटिव हो तो आख़िरी दो की पावर सोलह बाइट्स।"},
  {"text":"la loads constants only below ±2^16","say":"दूसरा, एल ए से सिर्फ़ वो कॉन्स्टेंट्स लोड हो सकते हैं जिनकी वैल्यू प्लस माइनस दो की पावर सोलह से कम हो।"},
  {"text":"Sign-extend to 32 bits before adding","say":"और तीसरा, एड्रेस बनाने से पहले सी टू को साइन एक्सटेंड करके बत्तीस बिट का बनाना पड़ता है। सत्रह में से एक बिट साइन का है, इसी लिए रेंज सोलह बिट्स वाली बनती है।"}]})
S.append({"type":"code","heading":"Shift Instructions (modified Type C)","chapter":"Shift Instructions","handout":H("Shift instructions"),
 "lang":"text","compile":False,
 "code":"shr  R3, R4, 7   ; 26  right\nshra R3, R4, 7   ; 27  arith. right\nshl  R8, R5, 6   ; 28  left\nshc  R3, R4, 3   ; 29  left circular\n\nc3 = 5-bit shift count",
 "steps":[{"lines":[[1,2]],"note":"shra keeps the sign bit","say":"टाइप सी में थोड़ी तब्दीली करके चार शिफ़्ट इंस्ट्रक्शन्स भी बनती हैं। एस एच आर, आर फ़ोर को सात बार दाएँ खिसका कर आर थ्री में रखती है। एस एच आर ए भी दाएँ, मगर अरिथमेटिक, यानी साइन बिट बचा कर रखती है।"},
          {"lines":[[3,4]],"note":"shc: bits that fall out come back in","say":"एस एच एल बाएँ शिफ़्ट करती है, और एस एच सी सर्कुलर, यानी जो बिट एक तरफ़ से निकले वो दूसरी तरफ़ से वापस आ जाता है।"},
          {"lines":[6],"note":"Op-codes 26, 27, 28, 29 in a row (immediate mode)","say":"गिनती सी थ्री नाम की पाँच बिट फ़ील्ड से आती है, और सब में इमीडिएट मोड है। ऑप कोड्स छब्बीस, सत्ताईस, अट्ठाईस, उनतीस, लगातार हैं, तो एक बार में याद हो जाते हैं।"}]})
MC = [
 ("Execution time of a program is given by:", ["IC × CPI × T","IC ÷ (CPI × T)","CPI × T","IC + CPI + T"],0,
  "शुरू करते हैं सबसे आसान से। किसी प्रोग्राम का एग्ज़ीक्यूशन टाइम किस फ़ॉर्मूले से निकलता है?",
  "ए, आई सी गुणा सी पी आई गुणा टी। तीनों में से कोई एक भी बढ़े तो टाइम बढ़ता है।"),
 ("Which was the first program developed specifically as a benchmark?", ["Dhrystone","SPEC","Whetstone","MIPS"],2,
  "कौन सा प्रोग्राम सबसे पहले ख़ास बेंचमार्क के तौर पर बनाया गया?",
  "सी, व्हेटस्टोन, जो फ़्लोटिंग पॉइंट टेस्ट करता है। ड्राइस्टोन बाद में, उन्नीस सौ चौरासी में, इंटीजर के लिए आया।"),
 ("The SPEC ratio is:", ["Measured in seconds","Measured in MIPS","Dimensionless","Measured in MWIPS"],2,
  "स्पेक रेशियो किस चीज़ में नापा जाता है?",
  "किसी चीज़ में नहीं, ये डाइमेंशनलेस है, यानी सी। एम विप्स व्हेटस्टोन की यूनिट है।"),
 ("In SRC instruction formats, rb = 0 means:", ["Register R0","No operand","Stop instruction","Overflow"],1,
  "ये वाला ध्यान से। एस आर सी में आर बी ज़ीरो का क्या मतलब है?",
  "बी, कोई ऑपरेंड नहीं। इसी वजह से एल डी आर थ्री कॉमा छप्पन डायरेक्ट एड्रेसिंग बन जाती है।"),
 ("The instruction  la R3, 56  does what?", ["R3 ← M[56]","M[56] ← R3","R3 ← M[PC+56]","R3 ← 56"],3,
  "आख़िरी सवाल। एल ए आर थ्री कॉमा छप्पन क्या करती है?",
  "डी, आर थ्री में सीधा छप्पन आ जाता है, मेमोरी में जाए बग़ैर। अगर आपने ए चुना तो आप एल डी और एल ए को मिला रहे थे, एक बार फिर वो पार्सल वाली मिसाल सोचिए।"),
]
for q,o,a,s,r in MC:
    S.append({"type":"mcq","question":q,"options":o,"answer":a,"say":s,"reveal_say":r,"chapter":"Quiz" if q==MC[0][0] else None})
for s in S:
    if s.get("chapter") is None and "chapter" in s: del s["chapter"]
S.append({"type":"summary","heading":"Quick Revision","chapter":"Quick Revision","points":[
  "ET = IC × CPI × T • MIPS = IC / (ET × 10^6)",
  "MIPS misleads across architectures (RISC)",
  "Whetstone: first, floating point • Dhrystone: 1984, integer",
  "SPEC: fair suite, CPU2000, ratio dimensionless",
  "SRC: 32 × 32-bit regs, 2^32 bytes, big-endian",
  "rb = 0 → no operand • ld = data, la = address"],
 "say":["एक नज़र में दोहरा लेते हैं। एग्ज़ीक्यूशन टाइम आई सी गुणा सी पी आई गुणा टी, और एम आई पी एस उसी से निकलता है।",
        "एम आई पी एस अलग आर्किटेक्चर्स में धोखा देता है, ख़ास तौर पर रिस्क के साथ।",
        "व्हेटस्टोन पहला बेंचमार्क, फ़्लोटिंग पॉइंट। ड्राइस्टोन उन्नीस सौ चौरासी, इंटीजर।",
        "स्पेक फ़ेयर सूट है, वर्ज़न सी पी यू टू थाउज़ेंड, और रेशियो की कोई यूनिट नहीं।",
        "एस आर सी, बत्तीस रजिस्टर्स बत्तीस बिट के, दो की पावर बत्तीस बाइट्स, बिग एंडियन।",
        "और आर बी ज़ीरो मतलब कोई ऑपरेंड नहीं, एल डी डेटा लाती है, एल ए सिर्फ़ एड्रेस।"]})
S.append({"type":"outro","heading":"Lecture 3 Complete!","next":"Lecture 4: ISA, instruction formats & hand assembly",
 "say":"आज के बाद एस आर सी आपके लिए अजनबी नहीं रहा। अगले लेक्चर में बाक़ी फ़ॉर्मेट्स और हैंड असेंबली करेंगे, यानी इंस्ट्रक्शन को ख़ुद ज़ीरो और वन में बदलना। अगर ये लेक्चर काम आया तो अपने क्लास ग्रुप में भेज दीजिए, और जो बात समझ न आई हो वो कमेंट में लिख दीजिए।"})
out = {"subject":"CS501","lecture":3,"title":"Performance Measures & the SRC Processor","thumb_title":"Performance Measures & SRC Processor","slides":S,
 "youtube":{"titles":["CS501 Lecture 3 in Urdu | Measures of Performance, Benchmarks & SRC Processor | VU",
   "CS501 Lecture 3 | MIPS, SPEC & SRC Instruction Formats | Virtual University",
   "CS501 Short Lecture 3: Execution Time, Whetstone vs Dhrystone & SRC Notation in Urdu | VU"],
  "description":"Easy Urdu explanation of CS501 Lecture 3: measures of performance (execution time, MIPS, MFLOPS), benchmark programs (Whetstone, Dhrystone, SPEC), the SRC (Simple RISC Computer) attributes and notation, register encoding, and the Type A, B and C instruction formats with load, store, ALU and shift instructions.",
  "tags":["cs501 lecture 3","measures of performance","mips mflops","whetstone dhrystone","spec benchmark","src processor","simple risc computer","src instruction formats","cs501 handouts","cs501 midterm preparation"],
  "hashtags":["#ComputerArchitecture","#SRCProcessor"]}}
json.dump(out, open("subjects/CS501/lectures/L03.json","w"), ensure_ascii=False, indent=1)
print(len(S))
