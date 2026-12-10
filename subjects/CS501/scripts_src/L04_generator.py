"""CS501 Lecture 4 script. Run from repo root -> subjects/CS501/lectures/L04.json"""
import json
H = lambda t: f"Lecture 4 › {t}"
S = []
S.append({"type":"title","heading":"SRC Type D, Branches & Hand Assembly",
 "sub":"Type D Instructions • Branch Conditions • Assembler Directives • Assembly → Machine Code",
 "say":"पिछली बार एस आर सी के तीन फ़ॉर्मेट्स देखे थे। आज चौथा फ़ॉर्मेट, ब्रांच इंस्ट्रक्शन्स, और फिर वो काम जो पेपर में अक्सर आता है, एक पूरा प्रोग्राम लिख कर उसे हाथ से ज़ीरो और वन में बदलना। आख़िर में क्विज़ भी है।"})
S.append({"type":"points","heading":"Your Handout: Lecture 4 Topics","chapter":"Lecture 4 Topics","handout":H("Summary"),
 "points":[
  {"text":"Introduction to ISA and instruction formats","detail":"SRC recap + Type D","say":"हैंडआउट में आज दो हिस्से हैं। पहला, आई एस ए और इंस्ट्रक्शन फ़ॉर्मेट्स। इसका शुरू का हिस्सा पिछले लेक्चर वाला ही है, तो वो बस एक मिनट में दोहराएँगे, और असल वक़्त टाइप डी को देंगे।"},
  {"text":"Coding examples and hand assembly","say":"दूसरा, कोडिंग एग्ज़ाम्पल्स और हैंड असेंबली।"}]})
S.append({"type":"points","heading":"Quick Recap: SRC So Far","chapter":"SRC Recap","handout":H("SRC introduction, Types A, B, C"),
 "points":[
  {"text":"32 registers × 32 bits, 2^32 bytes, big-endian","say":"ज़रा याद ताज़ा कर लें। बत्तीस रजिस्टर्स, हर एक बत्तीस बिट का, मेमोरी दो की पावर बत्तीस बाइट्स, और बिग एंडियन।"},
  {"text":"Type A: nop (0), stop (31)","say":"टाइप ए में नो ऑप और स्टॉप।"},
  {"text":"Type B: ldr, lar, str (relative to PC)","say":"टाइप बी में पी सी के हिसाब से चलने वाली एल डी आर, एल ए आर, और एस टी आर।"},
  {"text":"Type C: ld, la, st, addi, andi, ori, shifts","detail":"17-bit constant c2; rb = 0 → no operand","say":"और टाइप सी में लोड स्टोर, इमीडिएट वाली ए एल यू इंस्ट्रक्शन्स, और कॉन्स्टेंट वाली शिफ़्ट्स। आर बी ज़ीरो का मतलब कोई ऑपरेंड नहीं, ये बात आज हैंड असेंबली में फिर काम आएगी।"}]})
S.append({"type":"anim","preset":"categories","heading":"Type D: 12 Instructions","chapter":"Type D Overview","handout":H("Type D"),
 "groups":[{"title":"ALU","items":["add","sub","and","or"]},{"title":"Register shifts","items":["shr","shra","shl","shc"]},
           {"title":"Logical","items":["neg","not"]},{"title":"Branch","items":["br","brl"]}],
 "steps":[{"stage":0,"say":"टाइप डी में कुल बारह इंस्ट्रक्शन्स हैं, चार ग्रुप्स में। पहले चार ए एल यू वाली।"},
          {"stage":1,"say":"फिर चार शिफ़्ट्स, जिनमें गिनती कॉन्स्टेंट से नहीं, रजिस्टर से आती है।"},
          {"stage":2,"say":"दो लॉजिकल, नेग और नॉट।"},
          {"stage":3,"say":"और दो ब्रांच इंस्ट्रक्शन्स। चार, चार, दो, दो। ये गिनती अपने आप में एक एम सी क्यू है।"}]})
S.append({"type":"code","heading":"Type D: ALU Instructions","chapter":"Type D: ALU","handout":H("Type D ALU instructions"),
 "lang":"text","compile":False,
 "code":"add R3, R5, R6   ; 12  R[3] <- R[5] + R[6]\nsub R3, R5, R6   ; 14  R[3] <- R[5] - R[6]\n\nand R8, R3, R4   ; 20  R[8] <- R[3] AND R[4]\nor  R8, R3, R4   ; 22  R[8] <- R[3] OR R[4]",
 "steps":[{"lines":[[1,2]],"note":"2's complement add (12) and subtract (14)","say":"ऐड और सब, ऑप कोड्स बारह और चौदह। फ़र्क़ ये कि अब दोनों ऑपरेंड्स रजिस्टर्स में हैं, कोई कॉन्स्टेंट नहीं। इसे रजिस्टर एड्रेसिंग मोड कहते हैं।"},
          {"lines":[[4,5]],"note":"Logical AND (20) and OR (22) — register addressing","say":"ऐंड और ऑर, ऑप कोड्स बीस और बाईस। दिलचस्प बात, पूरे एस आर सी में मल्टिप्लाई की कोई इंस्ट्रक्शन नहीं। ये याद रखिए, अभी इसी की वजह से एक तरकीब लगानी पड़ेगी।"}]})
S.append({"type":"code","heading":"Type D: Register-Based Shifts","chapter":"Register Shifts","handout":H("Register based shift instructions"),
 "lang":"text","compile":False,
 "code":"shr  R3, R4, R5   ; 26  right, count in R5\nshra R3, R4, R5   ; 27  arith. right\nshl  R8, R5, R6   ; 28  left, count in R6\nshc  R3, R4, R6   ; 29  left circular",
 "steps":[{"lines":[[1,2]],"note":"shr fills zeros from the left; shra copies the msb","say":"ऑप कोड्स वही छब्बीस से उनतीस, लेकिन अब तीसरा ऑपरेंड रजिस्टर है, यानी कितनी बार खिसकाना है ये आर फ़ाइव के अंदर लिखा है। एस एच आर बाईं तरफ़ से ज़ीरो भरती है, और एस एच आर ए सबसे बाएँ वाला बिट, यानी साइन, कॉपी करती रहती है, ताकि नेगेटिव नंबर नेगेटिव ही रहे।"},
          {"lines":[[3,4]],"note":"shl fills zeros from the right; shc wraps bits around","say":"एस एच एल दाईं तरफ़ से ज़ीरो भरती है, और एस एच सी में जो बिट बाईं तरफ़ से गिरता है वो दाईं तरफ़ से वापस आ जाता है, जैसे घूमता हुआ झूला।"}]})
S.append({"type":"code","heading":"Type D: neg and not","chapter":"neg & not","handout":H("Logical instructions"),
 "lang":"text","compile":False,
 "code":"neg R3, R4   ; op-code 15\n             ; R[3] <- 2's complement of R[4]\n\nnot R3, R4   ; op-code 24\n             ; R[3] <- 1's complement of R[4]",
 "steps":[{"lines":[[1,2]],"note":"2-address format, register addressing","say":"नेग, ऑप कोड पंद्रह, आर फ़ोर का टूज़ कॉम्प्लीमेंट निकाल कर आर थ्री में रखती है, यानी नंबर का साइन उलट देती है।"},
          {"lines":[[4,5]],"note":"not = invert every bit","say":"और नॉट, ऑप कोड चौबीस, वन्स कॉम्प्लीमेंट, यानी हर ज़ीरो वन और हर वन ज़ीरो। दोनों टू एड्रेस फ़ॉर्मेट में हैं, बस दो रजिस्टर्स। पेपर में अक्सर पूछते हैं कि नेग टूज़ कॉम्प्लीमेंट है या वन्स, तो नेग टूज़, नॉट वन्स।"}]})
S.append({"type":"code","heading":"Branch: br (op-code 8)","chapter":"Branch Instructions","handout":H("Branch instructions"),
 "lang":"text","compile":False,
 "code":"brzr R3, R4   ; to R[3] if R[4] == 0\nbrnz R3, R4   ; to R[3] if R[4] != 0\nbrpl R3, R4   ; to R[3] if R[4] >= 0\nbrmi R3, R4   ; to R[3] if R[4] <  0\nbr   R3, R4   ; to R[3] always",
 "steps":[{"lines":[[1,2]],"note":"rb = target address, rc = value tested","say":"अब ब्रांच, यानी प्रोग्राम में छलाँग। बी आर का ऑप कोड आठ है, और ये पाँच शक्लों में आती है। पहला रजिस्टर बताता है कहाँ जाना है, दूसरा वो वैल्यू जिसे चेक करना है। बी आर ज़ेड आर, अगर आर फ़ोर ज़ीरो हो। बी आर एन ज़ेड, अगर ज़ीरो न हो।"},
          {"lines":[[3,4]],"note":"pl = plus (≥ 0), mi = minus (< 0)","say":"बी आर पी एल, यानी प्लस, अगर वैल्यू ज़ीरो या उससे ज़्यादा हो। और बी आर एम आई, यानी माइनस, अगर ज़ीरो से कम हो। ध्यान दीजिए, ज़ीरो प्लस वाले में गिना जाता है।"},
          {"lines":[5],"note":"Unconditional","say":"और सादा बी आर, बिना किसी शर्त के, हमेशा छलाँग लगाती है। सारी ब्रांचेज़ रजिस्टर एड्रेसिंग मोड इस्तेमाल करती हैं।"}]})
S.append({"type":"code","heading":"Branch and Link: brl (op-code 9)","chapter":"Branch and Link","handout":H("brl instruction"),
 "lang":"text","compile":False,
 "code":"brlzr R1, R3, R4 ; R1<-PC, if R[4]==0\nbrl   R1, R3, R4 ; R1<-PC, ALWAYS\nbrlnv R1, R3, R4 ; R1<-PC, NEVER",
 "steps":[{"lines":[1],"note":"Saves the PC in ra before branching","say":"बी आर एल वही काम करती है, लेकिन छलाँग से पहले पी सी की कॉपी पहले रजिस्टर में रख लेती है। सोचिए आप किताब पढ़ते पढ़ते डिक्शनरी देखने जाएँ, तो पहले पेज नंबर नोट कर लेते हैं ताकि वापस वहीं आ सकें। फ़ंक्शन कॉल में यही होता है।"},
          {"lines":[[2,3]],"note":"brlnv: stores PC but never branches","say":"इसकी भी पाँच कंडीशन्स हैं, और एक ख़ास छठी, बी आर एल एन वी, यानी नेवर। ये पी सी तो सेव कर लेती है लेकिन छलाँग कभी नहीं लगाती। ये अजीब सी इंस्ट्रक्शन एग्ज़ाम वालों की पसंदीदा है।"}]})
S.append({"type":"definition","heading":"Condition Codes","chapter":"Condition Codes","handout":H("Condition codes"),
 "term":"Bits <2..0> = condition (c3)",
 "meaning":"All br instructions share op-code 8 (all brl: op-code 9). The 3-bit condition field tells them apart.",
 "example":"The condition field is, in effect, an op-code extension",
 "say":["अब सवाल ये कि ब्रांच की इतनी शक्लें हैं, तो सबका ऑप कोड एक ही आठ कैसे?",
        "जवाब, इंस्ट्रक्शन के आख़िरी तीन बिट्स, दो से ज़ीरो तक, कंडीशन बताते हैं। ऑप कोड सबका एक, फ़र्क़ कंडीशन कोड से पड़ता है। इसी लिए हैंडआउट इसे ऑप कोड एक्सटेंशन कहता है, यानी ऑप कोड का बढ़ा हुआ हिस्सा।"]})
S.append({"type":"code","heading":"Example 1: z = 4(a+b) – 16(c+58)","chapter":"Example 1: Expression Evaluation","handout":H("Example 1: Expression evaluation"),
 "lang":"text","compile":False,
 "code":"ld   R1, c        ; R1 = c\naddi R3, R1, 58   ; R3 = c+58\nshl  R7, R3, 4    ; R7 = 16(c+58)\nld   R4, a\nld   R5, b\nadd  R6, R4, R5   ; R6 = a+b\nshl  R8, R6, 2    ; R8 = 4(a+b)\nsub  R9, R8, R7   ; R9 = 4(a+b) - 16(c+58)\nst   R9, z        ; store result in z",
 "steps":[{"lines":[[1,3]],"note":"No multiply in SRC: × 2^n = shift left n times","say":"अब एक पूरा प्रोग्राम। ज़ेड बराबर चार गुणा ए जमा बी, माइनस सोलह गुणा सी जमा अट्ठावन, और ओरिजिनल वैल्यूज़ नहीं बदलनी। मल्टिप्लाई तो है नहीं, लेकिन दो की पावर से गुणा, बाएँ शिफ़्ट से हो जाता है। सोलह दो की पावर चार है, तो चार बार शिफ़्ट लेफ़्ट।"},
          {"lines":[[4,7]],"note":"4 = 2^2 → shift left 2","say":"फिर ए और बी लाए, जोड़े, और चार से गुणा के लिए दो बार शिफ़्ट। ये बात समझ लीजिए तो किसी भी एक्सप्रेशन में ये तरकीब लग जाएगी।"},
          {"lines":[[8,9]],"output":"z = 4(a+b) – 16(c+58)","note":"Order matters: 4(a+b) first, then minus 16(c+58)","say":"आख़िर में घटाया और जवाब ज़ेड में स्टोर किया। एक बात ध्यान से देखिए, सब में पहले वो रजिस्टर आता है जिसमें से घटाना है। हैंडआउट की लाइन में ये रजिस्टर्स उल्टी तरतीब में लिखे हैं, आर सेवन पहले, जबकि एक्सप्रेशन के हिसाब से आर एट पहले आना चाहिए। मशीन कोड वाले हिस्से में हम हैंडआउट वाली लाइन ही इस्तेमाल करेंगे ताकि आपका जवाब किताब से मिले।"}]})
S.append({"type":"points","heading":"Other Ways to Multiply","chapter":"Solutions B & C","handout":H("Solution B, Solution C"),
 "points":[
  {"text":"Solution B: assume a mul instruction exists","detail":"Same program, shl replaced by mul",
   "say":"हैंडआउट दो और हल बताता है। सॉल्यूशन बी, फ़र्ज़ कर लें कि ऐड जैसी कोई मल इंस्ट्रक्शन मौजूद है, तो शिफ़्ट की जगह सीधा मल लिख दें। बाक़ी प्रोग्राम वही।"},
  {"text":"Solution C: multiplier not a power of 2","detail":"Repeated addition in a loop; loop runs 'multiplier' times",
   "say":"सॉल्यूशन सी, अगर गुणा करने वाला नंबर दो की पावर न हो, जैसे सात, तो लूप में बार बार जोड़ें। लूप उतनी बार चलेगा जितना मल्टिप्लायर है। पुरानी दुकान वाला हिसाब, सात दफ़ा वही रक़म जोड़ते जाओ।"},
  {"text":"Labels a, b, c, z defined with directives","detail":".dw, .db … ; comments start with ;",
   "say":"और ए, बी, सी, ज़ेड, ये मेमोरी के लेबल्स हैं, जिन्हें असेंबलर डायरेक्टिव्स से बनाया जाता है। सेमीकोलन के बाद जो लिखा हो वो कमेंट है।"}]})
S.append({"type":"definition","heading":"Assembler Directives","chapter":"Assembler Directives","handout":H("Assembler directives"),
 "term":"Assembler Directives = Pseudo Op-codes",
 "meaning":"Commands to the assembler that direct the assembly process. They are not CPU instructions.",
 "example":".ORG (where to start) • .DW (reserve a word) • .DB • .EQU",
 "say":["अब असेंबलर डायरेक्टिव्स, जिन्हें स्यूडो ऑप कोड्स भी कहते हैं।",
        "ये प्रोसेसर के लिए नहीं, असेंबलर के लिए हिदायतें हैं, कि कोड कहाँ से शुरू करना है, किस वेरिएबल को कितनी जगह देनी है। मशीन कोड में ये ख़ुद नहीं जातीं। हर असेंबलर में ये थोड़ी अलग हो सकती हैं।"]})
S.append({"type":"code","heading":"Source Program with Directives","chapter":"Source Program & Memory Map","handout":H("Source program with directives"),
 "lang":"text","compile":False,
 "code":"   .ORG 200    ; data starts at 200\na: .DW  1      ; a at 200\nb: .DW  1      ; b at 204\nc: .DW  1      ; c at 208\nz: .DW  1      ; z at 212\n   .ORG 400    ; code starts at 400\nld R1, c       ; at 400\naddi R3, R1, 58 ; at 404\n...            ; next one every 4 bytes\nst R9, z       ; at 432",
 "steps":[{"lines":[1],"note":".ORG = 'originate' at this address","say":"डॉट ओ आर जी दो सौ का मतलब, अगली चीज़ एड्रेस दो सौ से शुरू होगी।"},
          {"lines":[[2,5]],"note":".DW 1 = reserve one word (4 bytes)","say":"फिर हर वेरिएबल के लिए डॉट डी डब्ल्यू, यानी एक वर्ड की जगह। एक वर्ड चार बाइट का है, तो ए दो सौ पर, बी दो सौ चार, सी दो सौ आठ, और ज़ेड दो सौ बारह पर। यही एड्रेसेज़ अभी मशीन कोड में लगेंगे।"},
          {"lines":[[6,10]],"note":"9 instructions × 4 bytes: 400 … 432; file saved as .asm","say":"फिर कोड एड्रेस चार सौ से शुरू, और हर इंस्ट्रक्शन बत्तीस बिट, यानी अगली चार बाइट्स आगे। नौ इंस्ट्रक्शन्स, चार सौ से चार सौ बत्तीस तक। और ऐसी फ़ाइल आम तौर पर डॉट ए एस एम एक्सटेंशन से सेव होती है।"}]})
S.append({"type":"code","heading":"Hand Assembly: ld R1, c","chapter":"Hand Assembly","handout":H("Example 2: Hand assembly"),
 "lang":"text","compile":False,
 "code":"Type C:  op(5) ra(5) rb(5) c2(17)\n\nop  ld   = 00001\nra  R1   = 00001\nrb  none = 00000\nc2  c    = 208 = 0 0000 0000 1101 0000\n\n00001 00001 00000 00000000011010000\n= 0000 1000 0100 0000 0000 0000 1101 0000\n= 084000D0 h",
 "steps":[{"lines":[1],"note":"First find the format","say":"अब असल काम, हैंड असेंबली, यानी असेंबली को ख़ुद मशीन लैंग्वेज में बदलना। पहला क़दम, फ़ॉर्मेट पहचानो। एल डी आर वन कॉमा सी टाइप सी है, पाँच बिट ऑप कोड, पाँच पाँच के तीन रजिस्टर फ़ील्ड्स, और सत्रह बिट का कॉन्स्टेंट।"},
          {"lines":[[3,6]],"note":"rb missing → zeros; c = address 208","say":"ऑप कोड एल डी का एक, यानी ज़ीरो ज़ीरो ज़ीरो ज़ीरो वन। आर वन भी वन। आर बी है ही नहीं, तो पाँच ज़ीरो, और यहीं वो उसूल काम आया कि आर बी ज़ीरो मतलब कोई ऑपरेंड नहीं। और सी का एड्रेस दो सौ आठ, सत्रह बिट्स में।"},
          {"lines":[[8,10]],"output":"084000D0 h","note":"Regroup the 32 bits in 4s → hex","say":"अब सब साथ जोड़ें, और बत्तीस बिट्स को चार चार के ग्रुप्स में बाँट कर हेक्स बनाएँ। जवाब आता है ज़ीरो एट फ़ोर ज़ीरो ज़ीरो ज़ीरो डी ज़ीरो। एग्ज़ाम में बिट्स को चार चार में दोबारा ग्रुप करना भूल जाते हैं, और यहीं जवाब ग़लत होता है।"}]})
S.append({"type":"code","heading":"Hand Assembly: Type C and Type D","handout":H("Example 2: Hand assembly"),
 "lang":"text","compile":False,
 "code":"addi R3, R1, 58\n01101 00011 00001 00000000000111010\n= 68C2003A h\n\nadd R6, R4, R5      (Type D)\nop(5) ra(5) rb(5) rc(5) unused(12)\n01100 00110 00100 00101 000000000000\n= 61885000 h",
 "steps":[{"lines":[[1,3]],"note":"addi = 01101 (13); 58 = 111010","say":"अगली, ऐड आई आर थ्री, आर वन, अट्ठावन। ऑप कोड तेरह, रजिस्टर्स तीन और एक, और अट्ठावन सत्रह बिट्स में। जोड़ कर बनता है सिक्स एट सी टू ज़ीरो ज़ीरो थ्री ए।"},
          {"lines":[[5,8]],"note":"Type D: unused 12-bit field = zeros","say":"और ऐड आर सिक्स, आर फ़ोर, आर फ़ाइव टाइप डी है। यहाँ तीन रजिस्टर फ़ील्ड्स भरे, और आख़िरी बारह बिट्स इस्तेमाल नहीं होते, तो ज़ीरो। हेक्स बनता है सिक्स वन एट एट फ़ाइव ज़ीरो ज़ीरो ज़ीरो।"}]})
S.append({"type":"code","heading":"Complete Memory Map","chapter":"Memory Map","handout":H("Memory map"),
 "lang":"text","compile":False,
 "code":"400  ld   R1, c        084000D0\n404  addi R3, R1, 58   68C2003A\n408  shl  R7, R3, 4    E1C60004\n412  ld   R4, a        090000C8\n416  ld   R5, b        094000CC\n420  add  R6, R4, R5   61885000\n424  shl  R8, R6, 2    E20C0002\n428  sub  R9, R7, R8   724E8000\n432  st   R9, z        1A4000D4",
 "steps":[{"lines":[[1,5]],"note":"shl = 11100 (28)","say":"इसी तरीक़े से सारी इंस्ट्रक्शन्स बदलें तो ये पूरा मेमोरी मैप बनता है। ये वैल्यूज़ हैंडआउट वाली ही हैं, तो पेपर में यही लिखिए।"},
          {"lines":[[6,9]],"note":"sub = 01110 (14), st = 00011 (3)","say":"ग़ौर कीजिए, एक ही ऑप कोड वाली इंस्ट्रक्शन्स का हेक्स शुरू में मिलता जुलता है, जैसे दोनों एल डी ज़ीरो से और दोनों एस एच एल ई से शुरू होती हैं। ये एक अच्छा तरीक़ा है अपना जवाब ख़ुद जाँचने का।"}]})
S.append({"type":"points","heading":"Real Byte-by-Byte Memory","handout":H("Memory map (byte aligned)"),
 "points":[
  {"text":"Map above shows 4-byte cells","say":"एक आख़िरी बारीकी। ऊपर वाला मैप चार चार बाइट्स के ख़ानों में दिखाया गया है।"},
  {"text":"SRC memory is really 8-bit cells","detail":"Byte aligned","say":"लेकिन एस आर सी की मेमोरी असल में एक एक बाइट के ख़ानों में है।"},
  {"text":"400: 08 • 401: 40 • 402: 00 • 403: D0","detail":"Big-endian: most significant byte at the lowest address",
   "say":"तो पहली इंस्ट्रक्शन असल में ऐसे बैठती है, चार सौ पर ज़ीरो एट, चार सौ एक पर फ़ोर ज़ीरो, फिर ज़ीरो ज़ीरो, और चार सौ तीन पर डी ज़ीरो। बड़ा हिस्सा छोटे एड्रेस पर, यही बिग एंडियन है।"}]})
MC = [
 ("How many instructions are included in the SRC Type D format?", ["4","8","10","12"],3,
  "टाइप डी फ़ॉर्मेट में कुल कितनी इंस्ट्रक्शन्स हैं?",
  "डी, बारह। चार ए एल यू, चार शिफ़्ट्स, दो लॉजिकल, और दो ब्रांच।"),
 ("The SRC instruction  neg R3, R4  stores in R3:", ["1's complement of R4","2's complement of R4","R4 shifted left","Absolute value of R4"],1,
  "नेग आर थ्री, आर फ़ोर, आर थ्री में क्या रखती है?",
  "बी, टूज़ कॉम्प्लीमेंट। वन्स कॉम्प्लीमेंट नॉट का काम है।"),
 ("brmi R3, R4 branches to the address in R3 if:", ["R4 = 0","R4 ≥ 0","R4 < 0","R4 ≠ 0"],2,
  "बी आर एम आई आर थ्री, आर फ़ोर, कब छलाँग लगाती है?",
  "सी, जब आर फ़ोर ज़ीरो से कम हो। एम आई यानी माइनस। और ज़ीरो वाला केस पी एल में जाता है।"),
 ("Which branch instruction stores the PC but never branches?", ["brlnv","brl","brzr","brnz"],0,
  "वो कौन सी इंस्ट्रक्शन है जो पी सी सेव करती है लेकिन कभी ब्रांच नहीं करती?",
  "ए, बी आर एल एन वी, नेवर ब्रांच।"),
 ("Assembler directives are also called:", ["Macros","Pseudo op-codes","Micro-instructions","Condition codes"],1,
  "आख़िरी सवाल। असेंबलर डायरेक्टिव्स का दूसरा नाम क्या है?",
  "बी, स्यूडो ऑप कोड्स। ये असेंबलर के लिए हिदायतें हैं, प्रोसेसर के लिए नहीं।"),
]
for i,(q,o,a,s,r) in enumerate(MC):
    m = {"type":"mcq","question":q,"options":o,"answer":a,"say":s,"reveal_say":r}
    if i == 0: m["chapter"] = "Quiz"
    S.append(m)
S.append({"type":"summary","heading":"Quick Revision","chapter":"Quick Revision","points":[
  "Type D: 4 ALU, 4 register shifts, 2 logical, 2 branch",
  "add 12, sub 14, and 20, or 22 • neg = 2's, not = 1's",
  "br (8): zr, nz, pl (≥0), mi (<0), always",
  "brl (9): saves PC in ra • brlnv never branches",
  "No multiply: × 2^n = shift left n",
  ".ORG = start address, .DW = reserve a word"],
 "say":["एक बार जल्दी से दोहरा लें। टाइप डी, चार ए एल यू, चार रजिस्टर शिफ़्ट्स, दो लॉजिकल, दो ब्रांच।",
        "ऐड बारह, सब चौदह, ऐंड बीस, ऑर बाईस। नेग टूज़ कॉम्प्लीमेंट, नॉट वन्स।",
        "बी आर का ऑप कोड आठ, और पाँच कंडीशन्स।",
        "बी आर एल का नौ, जो पी सी सेव करती है, और एन वी वाली कभी ब्रांच नहीं करती।",
        "मल्टिप्लाई नहीं है, तो दो की पावर से गुणा शिफ़्ट लेफ़्ट से।",
        "और डॉट ओ आर जी शुरू का एड्रेस, डॉट डी डब्ल्यू एक वर्ड की जगह।"]})
S.append({"type":"outro","heading":"Lecture 4 Complete!","next":"Lecture 5: Reverse assembly & describing SRC in RTL",
 "say":"आज आपने एक पूरा प्रोग्राम लिख कर उसे मशीन कोड में बदल दिया, और यही इस लेक्चर का असल मक़सद था। अगले लेक्चर में उल्टा काम करेंगे, हेक्स कोड से वापस असेंबली निकालना, और फिर एस आर सी को आर टी एल में लिखना। कोई स्टेप समझ न आया हो तो कमेंट में बताइए, और क्लास ग्रुप में शेयर करना न भूलें।"})
out = {"subject":"CS501","lecture":4,"title":"SRC Type D, Branches & Hand Assembly","thumb_title":"SRC Type D & Hand Assembly","slides":S,
 "youtube":{"titles":["CS501 Lecture 4 in Urdu | SRC Type D Instructions, Branches & Hand Assembly | VU",
   "CS501 Lecture 4 | SRC Assembly to Machine Code Step by Step | Virtual University",
   "CS501 Short Lecture 4: Branch Instructions, Assembler Directives & Memory Map in Urdu | VU"],
  "description":"Easy Urdu explanation of CS501 Lecture 4: SRC Type D instructions (add, sub, and, or, register shifts, neg, not), branch and branch-and-link instructions with condition codes, evaluating z = 4(a+b) - 16(c+58) in SRC assembly, assembler directives (.ORG, .DW) and step-by-step hand assembly into machine code with the full memory map.",
  "tags":["cs501 lecture 4","src type d instructions","src branch instructions","hand assembly","assembler directives","src machine code","memory map","cs501 handouts","cs501 midterm preparation"],
  "hashtags":["#ComputerArchitecture","#SRCProcessor"]}}
json.dump(out, open("subjects/CS501/lectures/L04.json","w"), ensure_ascii=False, indent=1)
print(len(S))
