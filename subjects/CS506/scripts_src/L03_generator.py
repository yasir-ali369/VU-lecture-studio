"""CS506 Lecture 3 script. Run from repo root -> subjects/CS506/lectures/L03.json"""
import json
H = lambda t: f"Lecture 3 › {t}"
S = []
S.append({"type":"title","heading":"Learning Java Basics",
 "sub":"Strings • Command Line Arguments • Primitives vs Objects • Stack vs Heap • Wrapper Classes • GUI Input",
 "say":"आज जावा की वो बुनियादी चीज़ें जिन पर आगे का सारा कोड खड़ा होगा। स्ट्रिंग्स, और उनका वो एक जाल जिसमें हर नया प्रोग्रामर फँसता है, कमांड लाइन से इनपुट, स्टैक और हीप, रैपर क्लासेज़, और पहली बार एक छोटी सी विंडो में इनपुट लेना। आख़िर में क्विज़ भी है।"})
S.append({"type":"points","heading":"Your Handout: Lecture 3 Topics","chapter":"Lecture 3 Topics","handout":H("Learning Basics"),
 "points":[
  {"text":"3.1 Strings: concatenation & comparison","say":"हैंडआउट में ये टॉपिक्स हैं। थ्री पॉइंट वन, स्ट्रिंग्स, उन्हें जोड़ना और कम्पेयर करना।"},
  {"text":"3.2 Command line arguments","say":"थ्री पॉइंट टू, कमांड लाइन आर्ग्युमेंट्स।"},
  {"text":"3.3 Primitives vs Objects • 3.4 Stack vs Heap","say":"फिर प्रिमिटिव्स और ऑब्जेक्ट्स का फ़र्क़, और स्टैक और हीप।"},
  {"text":"3.5 Wrapper classes + GUI input/output","say":"थ्री पॉइंट फ़ाइव, रैपर क्लासेज़, और जे ऑप्शन पेन से इनपुट आउटपुट।"},
  {"text":"3.6 Selection & control structures","say":"और आख़िर में सेलेक्शन और कंट्रोल स्ट्रक्चर्स, जो सी प्लस प्लस जैसे ही हैं।"}]})
S.append({"type":"points","heading":"3.1 Strings & Concatenation","chapter":"Strings & Concatenation","handout":H("3.1 Strings, 3.1.1 String Concatenation"),
 "points":[
  {"text":"String = sequence of characters, used as a unit","detail":"In Java, strings are objects","say":"स्ट्रिंग कैरेक्टर्स की एक लड़ी है जिसे एक ही यूनिट की तरह इस्तेमाल किया जाता है। और जावा में स्ट्रिंग एक ऑब्जेक्ट है, ये बात अभी बहुत काम आएगी।"},
  {"text":"+ joins strings: \"Hello\" + \"World\"","say":"दो स्ट्रिंग्स को जोड़ने के लिए प्लस का निशान।"},
  {"text":"String + int → the int becomes a String","detail":"\"Hello\" + 4 → Hello4","say":"अगर स्ट्रिंग के साथ कोई इंट जोड़ दें, तो वो इंट भी स्ट्रिंग बन जाता है। हेलो प्लस चार, जवाब हेलो फ़ोर, यानी जोड़ नहीं, साथ लिख दिया।"},
  {"text":"int + int → normal addition","detail":"i + j → 9","say":"लेकिन अगर दोनों तरफ़ इंट हों, जैसे चार और पाँच, तो आम जमा होगा, नौ। एम सी क्यू में यही दोनों लाइनें साथ दे कर पूछते हैं कि आउटपुट क्या है।"}]})
S.append({"type":"definition","heading":"3.1.2 Comparing Strings","chapter":"Comparing Strings","handout":H("3.1.2 Comparing Strings"),
 "term":"== vs equals()",
 "meaning":"== compares addresses (shallow comparison). equals() compares values (deep comparison).",
 "example":"Rule: never use == for strings → use string1.equals(string2)",
 "say":["अब वो जाल जिसका मैंने ज़िक्र किया था। स्ट्रिंग्स को कम्पेयर करने के लिए डबल इक्वल कभी इस्तेमाल न करें।",
        "डबल इक्वल ये देखता है कि दोनों एक ही मेमोरी एड्रेस पर हैं या नहीं, इसे शैलो कम्पैरिज़न कहते हैं। इक्वल्स मेथड अंदर की वैल्यू मिलाता है, ये डीप कम्पैरिज़न है।",
        "जैसे दो लोगों के पास एक ही किताब की दो अलग कॉपियाँ हों। लिखा एक जैसा है, लेकिन किताबें दो हैं। इक्वल्स कहेगा एक जैसी हैं, डबल इक्वल कहेगा ये एक ही किताब नहीं।"]})
S.append({"type":"code","heading":"Example: StringTest","chapter":"Example: StringTest","handout":H("Example Code: String concatenation and comparison"),
 "lang":"java",
 "code":"public class StringTest {\n  public static void main(String[] args) {\n    int i = 4;\n    int j = 5;\n    System.out.println(\"Hello\" + i);\n    System.out.println(i + j);\n    String s1 = new String(\"pakistan\");\n    String s2 = \"pakistan\";\n    if (s1 == s2) {\n      System.out.println(\"using ==\");\n    }\n    if (s1.equals(s2)) {\n      System.out.println(\"using equals\");\n    }\n  }\n}",
 "steps":[{"lines":[[3,6]],"output":"Hello4\n9","note":"String + int joins; int + int adds","say":"हैंडआउट का प्रोग्राम देखते हैं। पहली प्रिंट हेलो फ़ोर देगी, और दूसरी नौ, वही बात जो अभी कही।"},
          {"lines":[[7,8]],"note":"new String → a NEW object on the heap","say":"अब एस वन, न्यू स्ट्रिंग से बनाया, यानी बिल्कुल नया ऑब्जेक्ट। और एस टू सीधा लिटरल। लिखा दोनों में पाकिस्तान है।"},
          {"lines":[[9,14]],"output":"Hello4\n9\nusing equals","note":"== is false (different objects), equals is true","say":"डबल इक्वल वाली कंडीशन फ़ॉल्स हुई, क्योंकि दोनों अलग ऑब्जेक्ट्स हैं, तो वो लाइन प्रिंट ही नहीं हुई। सिर्फ़ इक्वल्स वाली प्रिंट हुई। आउटपुट में तीन ही लाइनें, ये पेपर में बहुत पूछा जाता है।"}]})
S.append({"type":"code","heading":"3.2 Command Line Arguments","chapter":"Command Line Arguments","handout":H("3.2 Taking in Command Line Arguments"),
 "lang":"java",
 "code":"public class CmdLineArgsApp {\n  public static void main(String[] args) {\n    System.out.println(\"First argument \"\n                       + args[0]);\n    System.out.println(\"Second argument \"\n                       + args[1]);\n  }\n}",
 "steps":[{"lines":[2],"note":"Arguments arrive in the String[] args array","say":"जावा प्रोग्राम चलाते वक़्त कमांड लाइन से कुछ वैल्यूज़ भी भेजी जा सकती हैं। वो सब मेन मेथड के आर्ग्स एरे में आती हैं, और ग़ौर कीजिए, इसकी टाइप स्ट्रिंग है। आप नंबर भी भेजें तो वो स्ट्रिंग बन कर आएगा।"},
          {"lines":[[3,6]],"output":"> java CmdLineArgsApp Hello World\nFirst argument Hello\nSecond argument World","note":"Separate arguments with a space","say":"जावा सी एम डी लाइन आर्ग्स ऐप हेलो वर्ल्ड चलाएँ, तो आर्ग्स ज़ीरो में हेलो और आर्ग्स वन में वर्ल्ड आता है। आर्ग्युमेंट्स स्पेस से अलग किए जाते हैं।"}]})
S.append({"type":"code","heading":"Any Number of Arguments: args.length","chapter":"args.length","handout":H("Example Code: Passing any number of arguments"),
 "lang":"java",
 "code":"public class AnyArgsApp {\n  public static void main(String[] args) {\n    for (int i = 0; i < args.length; i++)\n      System.out.println(\"Argument:\" + i\n                 + \" value \" + args[i]);\n  }\n}",
 "steps":[{"lines":[3],"note":"Arrays know their size: length property","say":"अगर पता न हो कि कितने आर्ग्युमेंट्स आएँगे? जावा में हर एरे अपना साइज़ जानता है, लेंथ प्रॉपर्टी से। तो लूप आर्ग्स डॉट लेंथ तक चलाएँ।"},
          {"lines":[[4,5]],"output":"> java AnyArgsApp i can pass\nArgument:0 value i\nArgument:1 value can\nArgument:2 value pass","note":"length is a property, not a method: no ()","say":"हर लफ़्ज़ अलग आर्ग्युमेंट बन कर प्रिंट हो जाता है। एक छोटी बात जो लोग ग़लत लिखते हैं, एरे की लेंथ के आगे ब्रैकेट्स नहीं लगते, ये प्रॉपर्टी है, मेथड नहीं।"}]})
S.append({"type":"compare","heading":"3.3 Primitives vs Objects","chapter":"Primitives vs Objects","handout":H("3.3 Primitives vs. Objects"),
 "left":{"title":"Primitive types","items":["boolean, byte → 1 byte","char, short → 2 bytes","int, float → 4 bytes","long, double → 8 bytes"]},
 "right":{"title":"Objects","items":["Every class inherits Object","Live on the heap","We hold a reference","Passed by reference (handout)"]},
 "say":["जावा में तक़रीबन हर चीज़ ऑब्जेक्ट है, क्योंकि हर क्लास अपने आप ऑब्जेक्ट क्लास से इनहेरिट करती है। सिवाय कुछ प्रिमिटिव टाइप्स के, जो रफ़्तार की ख़ातिर रखे गए हैं।",
        "इनके साइज़ जोड़ियों में याद करें। बूलियन और बाइट एक बाइट, कैर और शॉर्ट दो, इंट और फ़्लोट चार, लॉन्ग और डबल आठ।",
        "प्रिमिटिव्स आम तौर पर लोकल वेरिएबल्स, पैरामीटर्स और इंस्टेंस वेरिएबल्स में इस्तेमाल होते हैं। हैंडआउट के मुताबिक़ प्रिमिटिव्स पास बाय वैल्यू जाते हैं और ऑब्जेक्ट्स पास बाय रेफ़रेंस, और सी प्लस प्लस वाला एम्परसैंड वाला रेफ़रेंस पैरामीटर जावा में नहीं है। पेपर में यही लिखिए। गहराई में देखें तो जावा ऑब्जेक्ट के रेफ़रेंस की कॉपी भेजता है, ये बात आगे काम आएगी।"]})
S.append({"type":"compare","heading":"3.4 Stack vs Heap","chapter":"Stack vs Heap","handout":H("3.4 Stack vs. Heap"),
 "left":{"title":"Stack","items":["Primitives are created here","We access the value directly","int num = 5;"]},
 "right":{"title":"Heap","items":["Objects are created here","Stack holds only a reference","new String(\"pakistan\")"]},
 "say":["स्टैक और हीप मेमोरी के दो अहम हिस्से हैं। प्रिमिटिव्स स्टैक पर बनते हैं, और हम सीधे उनकी वैल्यू तक पहुँचते हैं।",
        "ऑब्जेक्ट्स हीप पर बनते हैं, और स्टैक पर बस उनका पता, यानी रेफ़रेंस रखा होता है। जैसे बटुए में घर की चाबी, घर नहीं। अब समझ आया ना कि एस वन और एस टू की चाबियाँ अलग अलग घरों की थीं, इसलिए डबल इक्वल फ़ॉल्स आया।"]})
S.append({"type":"code","heading":"3.5 Wrapper Classes","chapter":"Wrapper Classes","handout":H("3.5 Wrapper Classes, 3.5.1 Wrapper Use"),
 "lang":"java",
 "code":"// byte→Byte, short→Short, int→Integer\n// long→Long, float→Float, double→Double\n// char→Character, boolean→Boolean\npublic class WrapperUse {\n  public static void main(String[] args) {\n    Integer num = new Integer(4);\n    Integer num2 = new Integer(\"4\");\n    int primNum = num.intValue();\n    System.out.println(primNum + num2);\n  }\n}",
 "steps":[{"lines":[[1,3]],"note":"Two irregular names: Integer and Character","say":"हर प्रिमिटिव टाइप का एक साथी ऑब्जेक्ट होता है, जिसे रैपर क्लास कहते हैं। ये वो काम कर सकते हैं जो प्रिमिटिव नहीं कर सकता, जैसे कन्वर्ज़न और साइज़ चेक करना। ज़्यादातर के नाम वही हैं बस पहला अक्षर बड़ा, सिर्फ़ दो अलग हैं, इंट का इंटीजर और कैर का कैरेक्टर। एम सी क्यू में यही दो पूछे जाते हैं।"},
          {"lines":[[6,7]],"note":"From a primitive OR from a String; num is an object","say":"रैपर ऑब्जेक्ट प्रिमिटिव से भी बनता है और स्ट्रिंग से भी। और याद रहे, यहाँ नम एक ऑब्जेक्ट है, प्रिमिटिव नहीं। नए जावा वर्ज़न्स में इसकी जगह इंटीजर डॉट वैल्यू ऑफ़ पसंद किया जाता है, लेकिन पेपर हैंडआउट वाला ही है।"},
          {"lines":[[8,9]],"output":"8","note":"intValue() gives back the primitive","say":"और वापस प्रिमिटिव चाहिए तो इंट वैल्यू मेथड। चार जमा चार, आउटपुट आठ।"}]})
S.append({"type":"code","heading":"3.5.2 String → Number: parseXxx","chapter":"Converting Strings to Numbers","handout":H("3.5.2 Converting Strings to Numeric Primitive Data Types"),
 "lang":"java",
 "code":"public class ParseTest {\n  public static void main(String[] args) {\n    String value = \"532\";\n    int d = Integer.parseInt(value);\n    String v2 = \"3.14e6\";\n    double e = Double.parseDouble(v2);\n    System.out.println(d + 1);\n    System.out.println(e);\n  }\n}",
 "steps":[{"lines":[[3,4]],"note":"Byte.parseByte, Short.parseShort, Long.parseLong ...","say":"सबसे ज़्यादा काम आने वाला रैपर फ़ंक्शन, पार्स। जिस स्ट्रिंग में अंक लिखे हों, उसे असल नंबर बनाने के लिए इंटीजर डॉट पार्स इंट। हैंडआउट की टेबल में एक जगह पार्स इंटीजर छप गया है, सही नाम पार्स इंट है।"},
          {"lines":[[5,8]],"output":"533\n3140000.0","note":"Other way: new Integer(s).intValue()","say":"इसी तरह डबल डॉट पार्स डबल। स्ट्रिंग पाँच सौ बत्तीस नंबर बन गया, तो एक जमा करने पर पाँच सौ तैंतीस आया, स्ट्रिंग होती तो पाँच सौ बत्तीस एक लिखा आता। हर टाइप के लिए एक दूसरा तरीक़ा भी है, न्यू इंटीजर से ऑब्जेक्ट बना कर इंट वैल्यू।"}]})
S.append({"type":"code","heading":"Taking Input / Output with JOptionPane","chapter":"GUI Input / Output","handout":H("Example Code: Taking Input / Output"),
 "lang":"java",
 "code":"import javax.swing.*;\npublic class InputOutputTest {\n  public static void main(String[] args) {\n    String input = JOptionPane\n        .showInputDialog(\"Enter number\");\n    int number = Integer.parseInt(input);\n    int square = number * number;\n    System.out.println(\"square:\" + square);\n    JOptionPane.showMessageDialog(null,\n        \"square:\" + square);\n    System.exit(0);\n  }\n}",
 "steps":[{"lines":[1],"note":"swing has JOptionPane (like a C++ header)","say":"कंसोल से इनपुट लेना जावा में सी प्लस प्लस जितना सीधा नहीं, इसलिए हैंडआउट पहले एक छोटी विंडो से इनपुट लेना सिखाता है। सबसे पहले स्विंग पैकेज इम्पोर्ट, जिसमें जे ऑप्शन पेन क्लास है, ये सी प्लस प्लस के हेडर जैसा है।"},
          {"lines":[[4,6]],"note":"showInputDialog ALWAYS returns a String","say":"शो इनपुट डायलॉग एक बॉक्स खोलता है। आप इसमें बारह लिखें या कुछ और, ये हमेशा स्ट्रिंग ही लौटाता है। इसी लिए अगली लाइन में पार्स इंट से उसे नंबर बनाया। यही वजह है कि पिछली स्लाइड वाला पार्स इतना ज़रूरी है।"},
          {"lines":[[7,10]],"output":"square:144","note":"showMessageDialog(null, String)","say":"अब स्क्वेयर निकाला, कंसोल पर प्रिंट किया, और शो मैसेज डायलॉग से विंडो में भी दिखाया। इसका पहला आर्ग्युमेंट नल है और दूसरा स्ट्रिंग होना चाहिए, इसी लिए स्ट्रिंग जोड़ी।"},
          {"lines":[11],"note":"Returns control to the command prompt","say":"और आख़िर में सिस्टम डॉट एग्ज़िट ज़ीरो। जे ऑप्शन पेन इस्तेमाल करें तो कंट्रोल वापस कमांड प्रॉम्प्ट को देने के लिए ये लाइन ज़रूरी है, वरना प्रोग्राम वहीं रुका रहता है।"}]})
S.append({"type":"points","heading":"3.6 Selection & Control Structures","chapter":"Selection & Control Structures","handout":H("3.6 Selection & Control Structure"),
 "points":[
  {"text":"if-else and switch: same as C++","say":"आख़िरी टॉपिक सबसे आसान है। इफ़ एल्स और स्विच बिल्कुल सी प्लस प्लस जैसे हैं।"},
  {"text":"Relational operators: same behavior","say":"कम्पेयर करने वाले सारे ऑपरेटर्स भी वही, वैसा ही काम।"},
  {"text":"for, while, do-while: alike to C++","say":"और फ़ॉर, वाइल, डू वाइल लूप्स भी वैसे ही। यानी जो सी प्लस प्लस में सीखा, वो यहाँ सीधा काम आएगा। बस स्ट्रिंग्स पर डबल इक्वल वाली ग़लती मत दोहराइएगा।"}]})
MC = [
 ("What will  System.out.println(\"Hello\" + 4)  print?", ["Hello 4","Hello4","4","Compile error"],1,
  "हेलो प्लस चार प्रिंट करें तो क्या आएगा?",
  "बी, हेलो फ़ोर बिना स्पेस के। चार स्ट्रिंग बन कर साथ लग गया।"),
 ("To compare the VALUES of two strings in Java, we should use:", ["== operator","equals() method","= operator","compare operator"],1,
  "दो स्ट्रिंग्स की वैल्यू मिलानी हो तो क्या इस्तेमाल करेंगे?",
  "बी, इक्वल्स मेथड। डबल इक्वल सिर्फ़ एड्रेस देखता है।"),
 ("In Java, objects are created on the:", ["Stack","Heap","Register","Cache"],1,
  "जावा में ऑब्जेक्ट्स कहाँ बनते हैं?",
  "हीप पर, यानी बी। स्टैक पर सिर्फ़ प्रिमिटिव्स और रेफ़रेंसेज़।"),
 ("The wrapper class of the primitive type char is:", ["Char","Character","String","Chr"],1,
  "कैर प्रिमिटिव की रैपर क्लास कौन सी है?",
  "कैरेक्टर, ऑप्शन बी। और इंट की इंटीजर, बाक़ी सब के नाम सीधे हैं।"),
 ("JOptionPane.showInputDialog() returns a value of type:", ["int","double","String","Object[]"],2,
  "शो इनपुट डायलॉग किस टाइप की वैल्यू लौटाता है?",
  "सी, स्ट्रिंग, चाहे यूज़र नंबर ही क्यों न लिखे। इसी लिए पार्स इंट करना पड़ता है।"),
]
for q,o,a,s,r in MC:
    S.append({"type":"mcq","question":q,"options":o,"answer":a,"say":s,"reveal_say":r})
S.append({"type":"summary","heading":"Quick Revision","chapter":"Quick Revision","points":[
  "\"Hello\" + 4 → Hello4 • 4 + 5 → 9",
  "== compares addresses • equals() compares values",
  "Command line args → String[] args, args.length",
  "Primitives on stack • objects on heap",
  "Wrappers: int → Integer, char → Character",
  "parseInt, showInputDialog returns String, System.exit(0)"],
 "say":["जल्दी से दोहरा लें। स्ट्रिंग के साथ नंबर जुड़ कर स्ट्रिंग बनता है, दो इंट्स आपस में जमा होते हैं।",
        "डबल इक्वल एड्रेस देखता है, इक्वल्स वैल्यू।",
        "कमांड लाइन आर्ग्युमेंट्स स्ट्रिंग एरे में आते हैं, और गिनती लेंथ से।",
        "प्रिमिटिव्स स्टैक पर, ऑब्जेक्ट्स हीप पर।",
        "रैपर्स में दो ख़ास नाम, इंटीजर और कैरेक्टर।",
        "और पार्स इंट, शो इनपुट डायलॉग की स्ट्रिंग, और आख़िर में सिस्टम डॉट एग्ज़िट।"]})
S.append({"type":"outro","heading":"Lecture 3 Complete!","next":"Lecture 4 in the next video",
 "say":"आज के बाद स्ट्रिंग्स कम्पेयर करते हुए आपका हाथ ख़ुद इक्वल्स की तरफ़ जाएगा। ये कोड ख़ुद टाइप करके चलाइए, पढ़ने से ज़्यादा चलाने से याद रहता है। अगला लेक्चर जल्द आएगा, और कोई कोड न चले तो कमेंट में एरर लिख दीजिए।"})
out = {"subject":"CS506","lecture":3,"title":"Learning Java Basics","thumb_title":"Strings, Wrappers & Stack vs Heap","slides":S,
 "youtube":{"titles":["CS506 Lecture 3 in Urdu | Java Strings, Wrapper Classes & Stack vs Heap | VU",
   "CS506 Web Design and Development Lecture 3 | Learning Java Basics in Urdu | Virtual University",
   "CS506 Short Lecture 3: == vs equals, Command Line Arguments & JOptionPane in Urdu | VU"],
  "description":"Easy Urdu explanation of CS506 Lecture 3 (Learning Basics): string concatenation, comparing strings with == vs equals(), command line arguments and args.length, primitives vs objects, stack vs heap, wrapper classes, parseInt / parseDouble, taking input and output with JOptionPane, and selection and control structures.",
  "tags":["cs506 lecture 3","java strings urdu","== vs equals java","command line arguments java","wrapper classes java","stack vs heap java","joptionpane","cs506 handouts","cs506 midterm preparation"],
  "hashtags":["#Java","#WebDesignAndDevelopment"]}}
json.dump(out, open("subjects/CS506/lectures/L03.json","w"), ensure_ascii=False, indent=1)
print(len(S))
