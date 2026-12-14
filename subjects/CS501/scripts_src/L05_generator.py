"""CS501 Lecture 5 script. Run from repo root -> subjects/CS501/lectures/L05.json
Owner rule 2026-12-14: every beat opens with an easy word, short clear sentences, talk with the students."""
import json
H = lambda t: f"Lecture 5 › {t}"
S = []
S.append({"type":"title","heading":"Reverse Assembly & Describing SRC in RTL",
 "sub":"Hex → Assembly • RTL Fields • Processor State • Fetch-Execute in RTL • Instruction Set in RTL",
 "say":"पिछली बार हमने असेंबली को हेक्स में बदला था। आज उल्टा काम करेंगे, हेक्स देख कर असेंबली निकालेंगे। फिर एस आर सी की पूरी मशीन को आर टी एल में लिखना सीखेंगे। आख़िर में पाँच सवालों का क्विज़ भी है, तो ध्यान से रहिएगा।"})
S.append({"type":"points","heading":"Your Handout: Lecture 5 Topics","chapter":"Lecture 5 Topics","handout":H("Summary"),
 "points":[
  {"text":"Reverse assembly","say":"हैंडआउट में आज तीन टॉपिक्स हैं। पहला, रिवर्स असेंबली।"},
  {"text":"Description of SRC in the form of RTL","say":"दूसरा, एस आर सी को आर टी एल की शक्ल में लिखना।"},
  {"text":"Behavioral and structural description in RTL","say":"और तीसरा, बिहेवियरल और स्ट्रक्चरल डिस्क्रिप्शन। आख़िरी दोनों हिस्से पहली नज़र में थोड़े ड्राई लगते हैं, लेकिन आगे के सारे डिज़ाइन वाले लेक्चर्स इन्हीं पर खड़े हैं।"}]})
S.append({"type":"code","heading":"Reverse Assembly: 68C2003A h","chapter":"Reverse Assembly","handout":H("Reverse Assembly"),
 "lang":"text","compile":False,
 "code":"Step 1: hex -> binary\n0110 1000 1100 0010 0000 0000 0011 1010\n\nStep 2: first 5 bits = op-code\n01101 = 13 -> addi (Type C)\n\nStep 3: split the other fields\nra = 00011 -> R3\nrb = 00001 -> R1\nc2 = 0 0000 0000 0011 1010 = 58\n\nAnswer: addi R3, R1, 58",
 "steps":[{"lines":[[1,2]],"note":"Each hex digit = 4 bits","say":"तो सवाल ये होता है, एक हेक्स कोड दिया है, बताइए ये कौन सी इंस्ट्रक्शन है। पहला क़दम आसान है। हर हेक्स डिजिट को चार बिट्स में लिख दीजिए।"},
          {"lines":[[4,5]],"note":"Op-code table in ascending order","say":"अब शुरू के पाँच बिट्स देखिए, यही ऑप कोड है। ये बनता है तेरह, और तेरह का मतलब ऐड आई। तो पता चल गया कि ये टाइप सी फ़ॉर्मेट है।"},
          {"lines":[[7,10]],"note":"Type C: ra, rb, then a 17-bit constant","say":"अब फ़ॉर्मेट पता है, तो बाक़ी फ़ील्ड्स ख़ुद खुल जाते हैं। अगले पाँच बिट्स आर ए, यानी आर थ्री। उसके बाद आर बी, यानी आर वन। और आख़िरी सत्रह बिट्स कॉन्स्टेंट हैं, जो अट्ठावन बनता है।"},
          {"lines":[12],"output":"addi R3, R1, 58","say":"यानी जवाब है, ऐड आई आर थ्री, आर वन, अट्ठावन। याद रखिए, सबसे इम्पॉर्टेंट क़दम ऑप कोड वाला है, क्योंकि उसी से फ़ॉर्मेट पता चलता है और बाक़ी सब उसी पर टिका है।"}]})
S.append({"type":"code","heading":"The Whole Example, Decoded","handout":H("Reverse Assembly"),
 "lang":"text","compile":False,
 "code":"68C2003A  op 13  addi R3, R1, 58\nE1C60004  op 28  shl  R7, R3, 4\n61885000  op 12  add  R6, R4, R5\n724E8000  op 14  sub  R9, R7, R8\n1A4000D4  op 3   st   R9, 212\n084000D0  op 1   ld   R1, 208",
 "steps":[{"lines":[[1,3]],"note":"Same program as Lecture 4, read backwards","say":"अब पूरी लिस्ट देखिए। ये वही प्रोग्राम है जो हमने पिछले लेक्चर में हाथ से असेंबल किया था। हैंडआउट बाक़ी फ़ील्ड्स स्टूडेंट्स पर छोड़ देता है, तो मैंने आपके लिए हल कर दिए हैं।"},
          {"lines":[[4,6]],"note":"212 = address of z, 208 = address of c","say":"ग़ौर कीजिए, आख़िरी दो लाइनों में दो सौ बारह और दो सौ आठ आए। ये असल में ज़ेड और सी के एड्रेस हैं। मशीन को नाम नहीं पता, उसे बस एड्रेस पता है। पेपर में ऐसा कोई कोड आए, तो घबराइए नहीं, बस यही तीन क़दम लगाइए।"}]})
S.append({"type":"compare","heading":"RTL: Behavioral vs Structural","chapter":"Behavioral vs Structural RTL","handout":H("Using RTL to describe the SRC"),
 "left":{"title":"Behavioral RTL","items":["WHAT the machine does","Functionality only","Used first (top-down)"]},
 "right":{"title":"Structural RTL","items":["HOW it is implemented","Hardware structure","Comes later, module by module"]},
 "say":["अब आर टी एल, यानी रजिस्टर ट्रांसफ़र लैंग्वेज। ये कंप्यूटर को बयान करने का एक फ़ॉर्मल और मैथमेटिकल तरीक़ा है।",
        "इसकी दो शक्लें हैं। बिहेवियरल आर टी एल बताता है कि मशीन करती क्या है। और स्ट्रक्चरल आर टी एल बताता है कि हार्डवेयर में वो काम कैसे होता है।",
        "डिज़ाइन हमेशा ऊपर से नीचे चलता है। पहले पूरे सिस्टम का बिहेवियर, फिर हर मॉड्यूल का, और आख़िर में उनका स्ट्रक्चर। सोचिए, घर बनाने से पहले आप ये तय करते हैं कि कितने कमरे चाहिएँ, ईंटें बाद में आती हैं।"]})
S.append({"type":"code","heading":"Specifying Registers & the Naming Operator","chapter":"Specifying Registers","handout":H("Specifying Registers, Naming using :="),
 "lang":"text","compile":False,
 "code":"IR<31..0>          bits 31 to 0 of register IR\n\nop<4..0> := IR<31..27>\n\n:=  gives a NEW NAME (alias)\n    it does NOT create a new register",
 "steps":[{"lines":[1],"note":"Register name<bits>","say":"तो रजिस्टर लिखने का तरीक़ा ये है। पहले नाम, फिर ऐंगल ब्रैकेट में बिट्स। आई आर इकत्तीस से ज़ीरो का मतलब, आई आर रजिस्टर के इकत्तीस से ज़ीरो तक सारे बिट्स।"},
          {"lines":[3],"note":"Top 5 bits of IR are called op","say":"अब ये कोलन इक्वल वाला निशान देखिए। इसे नेमिंग ऑपरेटर कहते हैं। यहाँ आई आर के ऊपर वाले पाँच बिट्स को ऑप का नाम दिया गया है।"},
          {"lines":[[5,6]],"note":"Exam point: no new hardware is made","say":"और यही एग्ज़ाम वाली बात है। ये कोई नया रजिस्टर नहीं बनाता, बस पहले से मौजूद बिट्स को एक और नाम देता है। जैसे घर में किसी को प्यार से छोटा नाम दे दिया, बंदा तो वही है।"}]})
S.append({"type":"code","heading":"Fields in the SRC Instruction","chapter":"Instruction Fields","handout":H("Fields in the SRC instruction"),
 "lang":"text","compile":False,
 "code":"op<4..0>  := IR<31..27>  operation code\nra<4..0>  := IR<26..22>  target register\nrb<4..0>  := IR<21..17>  operand / index\nrc<4..0>  := IR<16..12>  2nd operand / test\nc1<21..0> := IR<21..0>   long displacement\nc2<16..0> := IR<16..0>   short / immediate\nc3<11..0> := IR<11..0>   count / modifier",
 "steps":[{"lines":[[1,4]],"note":"Four 5-bit fields, one after another","say":"अब एस आर सी इंस्ट्रक्शन के फ़ील्ड्स, आर टी एल में। ऊपर से ऑप, फिर आर ए, यानी टार्गेट रजिस्टर, फिर आर बी, और फिर आर सी। चारों पाँच पाँच बिट के।"},
          {"lines":[[5,7]],"note":"c1, c2, c3 OVERLAP with rb and rc","say":"नीचे वाले तीनों कॉन्स्टेंट्स हैं। यहाँ एक बात लोग मिस कर देते हैं। ये फ़ील्ड्स आपस में ओवरलैप करते हैं। सी वन, आर बी वाले बिट्स भी घेर लेता है। कौन सा फ़ील्ड लागू होगा, ये इंस्ट्रक्शन के ऑप कोड से तय होता है।"}]})
S.append({"type":"points","heading":"The Processor State","chapter":"Processor State","handout":H("Describing the processor state using RTL"),
 "points":[
  {"text":"PC<31..0>: address of the next instruction","say":"अब प्रोसेसर स्टेट, यानी वो चीज़ें जिनसे पता चलता है कि मशीन इस वक़्त किस हाल में है। पहला, प्रोग्राम काउंटर, जिसमें अगली इंस्ट्रक्शन का एड्रेस है।"},
  {"text":"IR<31..0>: the current instruction","say":"दूसरा, इंस्ट्रक्शन रजिस्टर, जिसमें इस वक़्त चल रही इंस्ट्रक्शन है।"},
  {"text":"Run: one-bit run / halt indicator","say":"तीसरा, रन, ये बस एक बिट है जो बताता है कि मशीन चल रही है या रुकी हुई है।"},
  {"text":"Strt: the start signal","say":"चौथा, स्टार्ट सिग्नल।"},
  {"text":"R[0..31]<31..0>: 32 GPRs of 32 bits","say":"और आख़िर में बत्तीस जनरल पर्पज़ रजिस्टर्स, हर एक बत्तीस बिट का। अगर ये पाँचों याद हैं, तो प्रोसेसर स्टेट वाला कोई भी एम सी क्यू आप आसानी से कर लेंगे।"}]})
S.append({"type":"compare","heading":"Comma vs Semicolon in RTL","chapter":"Comma vs Semicolon","handout":H("Difference between , and ; in RTL"),
 "left":{"title":"Comma  ,","items":["Same clock pulse","Order does not matter","All right sides read first"]},
 "right":{"title":"Semicolon  ;","items":["Successive clock pulses","Left completes before right","One after another"]},
 "say":["अब एक छोटी सी चीज़ जो बहुत बड़ा फ़र्क़ डालती है। आर टी एल में कॉमा और सेमीकोलन का मतलब अलग है।",
        "देखिए, कॉमा से अलग किए गए स्टेटमेंट्स एक ही क्लॉक पल्स में होते हैं, तो उनकी तरतीब मायने नहीं रखती। और एक बारीक बात, सबसे पहले सारी दाईं तरफ़ की वैल्यूज़ पढ़ी जाती हैं, फिर बाईं तरफ़ कुछ बदलता है।",
        "सेमीकोलन का मतलब है अगली क्लॉक में। बाईं तरफ़ वाला पूरा हो, फिर दाईं तरफ़ वाला शुरू हो। आसान लफ़्ज़ों में, कॉमा यानी साथ साथ, सेमीकोलन यानी बारी बारी।"]})
S.append({"type":"code","heading":"Dynamic Properties: Conditions & Addresses","chapter":"Conditions & Effective Address","handout":H("Using RTL to describe the dynamic properties"),
 "lang":"text","compile":False,
 "code":"(op=14) : R[ra] <- R[rb] - R[rc];\n\ndisp<31..0> := ((rb=0) : c2 {sign extend},\n  (rb!=0) : R[rb] + c2 {sign extend}),\n\nrel<31..0> := PC + c1<21..0> {sign extend},",
 "steps":[{"lines":[1],"note":"IF op = 14 THEN ... (that is sub)","say":"अब मशीन चलती कैसे है, यानी डायनामिक प्रॉपर्टीज़। ये पहली लाइन एक कंडीशन है। मतलब, अगर ऑप चौदह है, तो आर बी में से आर सी घटा कर आर ए में रख दो। ये असल में सब इंस्ट्रक्शन है।"},
          {"lines":[[3,4]],"note":"rb = 0 → no register is added (R0 can't be used here)","say":"दूसरी लाइन डिस्प्लेसमेंट एड्रेस है। यहाँ फिर वही पुराना दोस्त आया, आर बी ज़ीरो। अगर आर बी ज़ीरो है, तो सिर्फ़ कॉन्स्टेंट लो। वरना रजिस्टर की वैल्यू में कॉन्स्टेंट जोड़ो। यानी आर ज़ीरो को डिस्प्लेसमेंट में जोड़ा ही नहीं जा सकता।"},
          {"lines":[6],"note":"Relative address: from the PC","say":"और तीसरी, रिलेटिव एड्रेस। ये पी सी में सी वन जोड़ कर बनता है, साइन एक्सटेंड करके। बिल्कुल वही जो एल डी आर में होता है।"}]})
S.append({"type":"points","heading":"Range of Memory Addresses","chapter":"Range of Addresses","handout":H("Range of memory addresses"),
 "points":[
  {"text":"Direct, c2<16> = 0: 00000000h to 0000FFFFh","say":"अब ये एड्रेसेज़ कितनी दूर तक जा सकते हैं? डायरेक्ट एड्रेसिंग में, अगर सी टू का सबसे ऊपर वाला बिट ज़ीरो है, तो मेमोरी के बिल्कुल शुरू वाले हिस्से तक, यानी ज़ीरो से एफ़ एफ़ एफ़ एफ़ हेक्स तक।"},
  {"text":"Direct, c2<16> = 1: FFFF0000h to FFFFFFFFh","say":"और अगर वो बिट वन है, यानी नेगेटिव, तो मेमोरी के बिल्कुल आख़िरी हिस्से तक।"},
  {"text":"Relative: about 2^21 forward, 2^21 backward from PC","say":"रिलेटिव में सी वन बाईस बिट का है, तो पी सी से तक़रीबन दो की पावर इक्कीस आगे और उतना ही पीछे। मतलब डायरेक्ट से कहीं ज़्यादा रेंज। अगर किसी को ये हिस्सा अभी थोड़ा भारी लग रहा है, तो कोई बात नहीं, पहली बार में सबको लगता है।"}]})
S.append({"type":"code","heading":"Instruction Fetch in RTL","chapter":"Instruction Fetch","handout":H("Instruction Interpretation"),
 "lang":"text","compile":False,
 "code":"instruction_Fetch := (\n  !Run & Strt : Run <- 1 ;\n  Run : (IR <- M[PC], PC <- PC + 4;\n         instruction_Execution) );",
 "steps":[{"lines":[2],"note":"! = NOT, & = AND","say":"अब असली मज़ा। फ़ेच को आर टी एल में ऐसे लिखते हैं। पहली लाइन, अगर मशीन नहीं चल रही और स्टार्ट आ गया, तो रन को वन कर दो। यानी मशीन चालू।"},
          {"lines":[3],"note":"Comma → both in the SAME clock","say":"अब जब मशीन चल रही है, तो दो काम होते हैं। मेमोरी से पी सी वाली इंस्ट्रक्शन आई आर में आती है, और पी सी में चार जुड़ता है। ग़ौर कीजिए, बीच में कॉमा है, तो दोनों एक ही क्लॉक में।"},
          {"lines":[4],"note":"PC + 4 because every instruction is 4 bytes","say":"चार इसलिए, क्योंकि हर इंस्ट्रक्शन बत्तीस बिट, यानी चार बाइट की है। और इसके बाद एग्ज़ीक्यूशन शुरू। इसी पूरे काम को इंस्ट्रक्शन इंटरप्रिटेशन कहते हैं, जो हर इंस्ट्रक्शन के डिकोड होने से पहले होता है।"}]})
S.append({"type":"anim","preset":"cycle","heading":"The Fetch-Execute Loop","chapter":"Fetch-Execute Loop","handout":H("Instruction Execution, Flow diagram"),
 "center":"iF + iE",
 "items":[{"label":"Fetch (iF)","sub":"IR ← M[PC], PC ← PC + 4"},{"label":"Decode","sub":"look at op, 0 … 31"},
          {"label":"Execute (iE)","sub":"one disjoint statement"},{"label":"Back to iF","sub":"until op = 31 (stop)"}],
 "steps":[{"stage":0,"say":"तो पूरा चक्कर ऐसे चलता है। पहले फ़ेच, जिसे हैंडआउट आई एफ़ लिखता है।"},
          {"stage":1,"say":"फिर डिकोड, यानी पहले पाँच बिट्स देख कर पता करना कि ऑप कोड ज़ीरो से इकत्तीस में से कौन सा है।"},
          {"stage":2,"say":"फिर एग्ज़ीक्यूशन, आई ई। यहाँ लंबी लिस्ट में से सिर्फ़ एक स्टेटमेंट चलता है, क्योंकि सारी कंडीशन्स डिसजॉइंट हैं, एक वक़्त में एक ही सच हो सकती है।"},
          {"stage":3,"say":"और फिर वापस फ़ेच। आई एफ़ और आई ई एक दूसरे को लूप में बुलाते रहते हैं, जब तक ऑप कोड इकत्तीस, यानी स्टॉप, न आ जाए। यही फ़्लो डायग्राम है जो हैंडआउट के आख़िर में बना है।"}]})
S.append({"type":"code","heading":"iE: Load and Store Instructions","chapter":"Load-Store in RTL","handout":H("Load-Store Instructions"),
 "lang":"text","compile":False,
 "code":"(op=1) : R[ra] <- M[disp],   ld\n(op=2) : R[ra] <- M[rel],    ldr\n(op=3) : M[disp] <- R[ra],   st\n(op=4) : M[rel] <- R[ra],    str\n(op=5) : R[ra] <- disp,      la\n(op=6) : R[ra] <- rel,       lar",
 "steps":[{"lines":[[1,4]],"note":"Odd/even: disp vs rel","say":"अब आई ई की लंबी लिस्ट, यानी पूरा इंस्ट्रक्शन सेट, आर टी एल में। ये लोड स्टोर वाली हैं। एक से चार तक देखिए, एक और तीन डिस्प्लेसमेंट वाली, दो और चार रिलेटिव वाली।"},
          {"lines":[[5,6]],"note":"No M[...]: la and lar don't touch memory","say":"और पाँच और छह, यानी एल ए और एल ए आर। यहाँ एम ब्रैकेट है ही नहीं। यही तो वो बात है जो हमने पिछले लेक्चर्स में कही थी, ये मेमोरी में जाती ही नहीं, बस एड्रेस रख लेती हैं। अब आर टी एल ने ख़ुद साबित कर दिया।"}]})
S.append({"type":"code","heading":"iE: Branch Conditions (c3<2..0>)","chapter":"Branch Conditions","handout":H("Branch Instructions"),
 "lang":"text","compile":False,
 "code":"(op=8) : (cond : PC <- R[rb]),\n(op=9) : (R[ra] <- PC, cond : PC <- R[rb]),\n\nc3=0 : never\nc3=1 : always\nc3=2 : R[rc] = 0\nc3=3 : R[rc] != 0\nc3=4 : R[rc]<31> = 0   (zero or positive)\nc3=5 : R[rc]<31> = 1   (negative)",
 "steps":[{"lines":[[1,2]],"note":"brl saves the PC in ra first","say":"अब ब्रांच। ऑप आठ, अगर कंडीशन सच है तो पी सी में आर बी का एड्रेस। और ऑप नौ, यानी बी आर एल, पहले पी सी को आर ए में सेव करती है, ताकि बाद में वापस आ सकें।"},
          {"lines":[[4,7]],"note":"0 never, 1 always","say":"अब कंडीशन कहाँ से आती है? सी थ्री के आख़िरी तीन बिट्स से। ज़ीरो का मतलब कभी नहीं, वन का मतलब हमेशा। दो का मतलब रजिस्टर ज़ीरो है, और तीन का मतलब ज़ीरो नहीं।"},
          {"lines":[[8,9]],"note":"Bit 31 = sign bit","say":"और चार और पाँच, साइन बिट देखते हैं। बिट इकत्तीस ज़ीरो है तो वैल्यू ज़ीरो या पॉज़िटिव, वन है तो नेगेटिव। ये छह वैल्यूज़ एक बार टेबल की तरह याद कर लीजिए, एम सी क्यू में सीधा पूछा जाता है कि सी थ्री दो का क्या मतलब है।"}]})
S.append({"type":"code","heading":"iE: Arithmetic and Logical","chapter":"Arithmetic & Logic in RTL","handout":H("Arithmetic and Logical instructions"),
 "lang":"text","compile":False,
 "code":"(op=12) : R[ra] <- R[rb] + R[rc],     add\n(op=13) : R[ra] <- R[rb] + c2,        addi\n(op=14) : R[ra] <- R[rb] - R[rc],     sub\n(op=15) : R[ra] <- -R[rc],            neg\n(op=20) : R[ra] <- R[rb] AND R[rc],   and\n(op=21) : R[ra] <- R[rb] AND c2,      andi\n(op=22) : R[ra] <- R[rb] OR R[rc],    or\n(op=23) : R[ra] <- R[rb] OR c2,       ori\n(op=24) : R[ra] <- NOT R[rc],         not",
 "steps":[{"lines":[[1,4]],"note":"c2 is always sign extended","say":"अब अरिथमेटिक और लॉजिक। बारह ऐड, तेरह ऐड आई, चौदह सब, पंद्रह नेग। यहाँ एक पैटर्न देखिए, जहाँ भी आई आता है, वहाँ आर सी की जगह सी टू आ जाता है।"},
          {"lines":[[5,9]],"note":"Pairs: register version, then immediate version","say":"और बीस से चौबीस तक लॉजिक। बीस ऐंड, इक्कीस ऐंड आई, बाईस ऑर, तेईस ऑर आई, और चौबीस नॉट। जोड़ियाँ बना कर याद करेंगे तो आसान लगेगा, पहले रजिस्टर वाली, फिर उसके साथ इमीडिएट वाली।"}]})
S.append({"type":"code","heading":"iE: Shift Instructions in RTL","chapter":"Shifts in RTL","handout":H("Shift instructions"),
 "lang":"text","compile":False,
 "code":"n := ((c3<4..0> = 0) : R[rc],\n      (c3<4..0> != 0) : c3<4..0>),\n\n26 shr : n zeros  # R[rb]<31..n>\n27 shra: n copies of R[rb]<31> # R[rb]<31..n>\n28 shl : R[rb]<31-n..0> # n zeros\n29 shc : R[rb]<31-n..0> # R[rb]<31..32-n>\n\n#  concatenation  (handout symbol: ©)\nn copies = replication (handout: α)",
 "steps":[{"lines":[[1,2]],"note":"Count from c3, or from rc if c3 = 0","say":"अब शिफ़्ट्स। सबसे पहले ये देखिए कि कितनी बार शिफ़्ट करना है, यानी एन कहाँ से आता है। अगर सी थ्री ज़ीरो है तो गिनती आर सी रजिस्टर से, वरना सीधा सी थ्री से। इसी लिए पिछले लेक्चर में दोनों शक्लें आई थीं।"},
          {"lines":[[4,5]],"note":"Right shifts: zeros vs sign bit copies","say":"छब्बीस में बाईं तरफ़ एन ज़ीरोज़ जुड़ते हैं। सत्ताईस में ज़ीरोज़ की जगह साइन बिट की कॉपियाँ, ताकि नेगेटिव नंबर नेगेटिव रहे।"},
          {"lines":[[6,7]],"note":"shc: bits that leave come back","say":"अट्ठाईस में दाईं तरफ़ ज़ीरोज़। और उनतीस में जो बिट्स बाहर निकले, वही दूसरी तरफ़ से वापस लगा दिए जाते हैं।"},
          {"lines":[[9,10]],"note":"Two symbols the handout uses","say":"हैंडआउट दो ख़ास निशान इस्तेमाल करता है। कॉपी राइट जैसा निशान कॉनकैटिनेशन के लिए, और अल्फ़ा रेप्लिकेशन के लिए, यानी एक बिट की कई कॉपियाँ। पेपर में यही दो निशान पूछे जाते हैं।"}]})
S.append({"type":"points","heading":"Miscellaneous: nop and stop","chapter":"nop & stop","handout":H("Miscellaneous instructions"),
 "points":[
  {"text":"op = 0: nop, no operation for that clock","detail":"Used as a stall in pipelining","say":"आख़िर में दो छोटी इंस्ट्रक्शन्स। ऑप ज़ीरो, यानी नो ऑप। उस क्लॉक में कुछ नहीं होता, और पाइपलाइनिंग में इसे स्टॉल के तौर पर इस्तेमाल करते हैं।"},
  {"text":"op = 31: Run ← 0, the processor halts","say":"और ऑप इकत्तीस, यानी स्टॉप। ये रन को ज़ीरो कर देती है, और प्रोसेसर रुक जाता है।"},
  {"text":"After any iE statement → iF again","say":"इनके अलावा जो भी इंस्ट्रक्शन चले, उसके बाद फिर से आई एफ़, और चक्कर चलता रहता है। तो अब आपके पास पूरी एस आर सी मशीन आर टी एल में मौजूद है। यकीन मानिए, यही चीज़ आगे डेटा पाथ डिज़ाइन में बहुत काम आएगी।"}]})
MC = [
 ("In reverse assembly, the FIRST field we examine after converting hex to binary is:", ["The constant c2","The ra field","The first 5 bits (op-code)","The last 12 bits"],2,
  "तो पहला सवाल। रिवर्स असेंबली में हेक्स को बाइनरी बनाने के बाद सबसे पहले कौन सा फ़ील्ड देखते हैं?",
  "सी, पहले पाँच बिट्स, यानी ऑप कोड। उसी से फ़ॉर्मेट पता चलता है।"),
 ("The RTL operator  :=  is used to:", ["Assign a value in one clock","Give a name (alias) to a register or its part","Create a new register","Compare two registers"],1,
  "अब ये बताइए, आर टी एल में कोलन इक्वल वाला ऑपरेटर किस लिए है?",
  "बी, नाम देने के लिए। ये नया रजिस्टर नहीं बनाता, इसलिए सी ग़लत है।"),
 ("In RTL, statements separated by a COMMA are executed:", ["On successive clock pulses","In the same clock pulse","Only when Run = 0","Never"],1,
  "अगला सवाल। आर टी एल में कॉमा से अलग किए गए स्टेटमेंट्स कब चलते हैं?",
  "बी, एक ही क्लॉक पल्स में। अलग अलग क्लॉक्स सेमीकोलन का मतलब है।"),
 ("In SRC branch instructions, c3<2..0> = 1 means the branch is taken:", ["Never","Always","If R[rc] = 0","If R[rc] is negative"],1,
  "ये वाला ध्यान से। ब्रांच में सी थ्री वन होने का क्या मतलब है?",
  "बी, हमेशा। ज़ीरो का मतलब कभी नहीं, ये जोड़ी अक्सर उलट कर दी जाती है।"),
 ("During instruction fetch, the PC is incremented by 4 because:", ["There are 4 registers","Every SRC instruction is 4 bytes (32 bits)","The memory has 4 banks","It is a convention only"],1,
  "और आख़िरी सवाल। फ़ेच के दौरान पी सी में चार क्यों जुड़ता है?",
  "बी, क्योंकि हर एस आर सी इंस्ट्रक्शन बत्तीस बिट, यानी चार बाइट की है, और मेमोरी बाइट एड्रेस्ड है। कितने सही हुए? कमेंट में ज़रूर बताइए।"),
]
for q,o,a,s,r in MC:
    S.append({"type":"mcq","question":q,"options":o,"answer":a,"say":s,"reveal_say":r})
S.append({"type":"summary","heading":"Quick Revision","chapter":"Quick Revision","points":[
  "Reverse assembly: hex → binary → op-code → fields",
  "Behavioral = what • Structural = how • top-down",
  ":= names bits (alias), no new register",
  "Comma = same clock • semicolon = next clock",
  "Fetch: IR ← M[PC], PC ← PC + 4 • iF, iE loop",
  "c3: 0 never, 1 always, 2 zero, 3 nonzero, 4 ≥ 0, 5 < 0"],
 "say":["तो जल्दी से एक बार दोहरा लें। रिवर्स असेंबली में पहले बाइनरी, फिर ऑप कोड, फिर बाक़ी फ़ील्ड्स।",
        "बिहेवियरल यानी क्या, स्ट्रक्चरल यानी कैसे, और डिज़ाइन ऊपर से नीचे।",
        "नेमिंग ऑपरेटर बस नाम देता है, नया रजिस्टर नहीं।",
        "कॉमा यानी एक ही क्लॉक, सेमीकोलन यानी अगली क्लॉक।",
        "फ़ेच में आई आर में इंस्ट्रक्शन और पी सी जमा चार, और आई एफ़ और आई ई का लूप।",
        "और सी थ्री की छह वैल्यूज़, कभी नहीं, हमेशा, ज़ीरो, नॉन ज़ीरो, पॉज़िटिव, और नेगेटिव।"]})
S.append({"type":"outro","heading":"Lecture 5 Complete!","next":"Lecture 6: RTL notation, digital logic & tri-state buffers",
 "say":"आज आपने मशीन कोड को पढ़ना भी सीखा, और पूरी एस आर सी मशीन को आर टी एल में भी देख लिया। ये लेक्चर थोड़ा भारी था, तो अगर एक बार और देखना पड़े तो बिल्कुल ठीक है। अगले लेक्चर में आर टी एल के बाक़ी निशान, और डिजिटल लॉजिक की चीज़ें, जैसे ट्राई स्टेट बफ़र। कोई बात समझ न आई हो तो कमेंट में पूछिए, और क्लास फ़ेलोज़ के साथ शेयर कर दीजिए।"})
out = {"subject":"CS501","lecture":5,"title":"Reverse Assembly & Describing SRC in RTL","thumb_title":"Reverse Assembly & SRC in RTL","slides":S,
 "youtube":{"titles":["CS501 Lecture 5 in Urdu | Reverse Assembly & Describing SRC in RTL | VU",
   "CS501 Lecture 5 | SRC Fetch-Execute Cycle in RTL Explained | Virtual University",
   "CS501 Short Lecture 5: Hex to Assembly, RTL Fields & Branch Conditions in Urdu | VU"],
  "description":"Easy Urdu explanation of CS501 Lecture 5: reverse assembly of SRC machine code (hex to assembly, step by step), RTL (Register Transfer Language), behavioral vs structural RTL, specifying registers and the naming operator, SRC instruction fields, processor state, comma vs semicolon, conditional expressions, displacement and relative addresses, range of addresses, instruction fetch and execute in RTL, load-store, branch conditions, ALU and shift instructions in RTL.",
  "tags":["cs501 lecture 5","reverse assembly","src rtl","register transfer language","behavioral vs structural rtl","fetch execute cycle rtl","src instruction set","cs501 handouts","cs501 midterm preparation"],
  "hashtags":["#ComputerArchitecture","#SRCProcessor"]}}
json.dump(out, open("subjects/CS501/lectures/L05.json","w"), ensure_ascii=False, indent=1)
print(len(S))
