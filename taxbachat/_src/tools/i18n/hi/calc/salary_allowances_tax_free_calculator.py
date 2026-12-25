"""Hindi page hi/salary-allowances-tax-free-calculator/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/salary_allowances.py (the form), static/t/salallow.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="LTA और वेतन भत्ते: कितना कर-मुक्त",
    title=f"LTA और वेतन भत्ते: कितना कर-मुक्त है, {Y} | {C.SITE_NAME}",
    desc="LTA, बच्चों की पढ़ाई, हॉस्टल, वर्दी, विकलांगता परिवहन, दौरा, दैनिक और वाहन भत्ते: कितना कर-मुक्त है और इससे कितना कर बचता है।",
    blurb="LTA, बच्चों की पढ़ाई, हॉस्टल, वर्दी, विकलांगता परिवहन, दौरा, दैनिक और वाहन भत्ते: कर-मुक्त हिस्सा और बचा कर।",
    h1="LTA और वेतन भत्ते: कितना कर-मुक्त है",
    lede="अपनी सैलरी स्लिप का छुट्टी यात्रा भत्ता (LTA) और दूसरे भत्ते लिखें, साथ में आपने कितना ख़र्च किया। आप देखेंगे कि आयकर नियम, 2026 "
         "के नियम 278 और 280 के तहत कितना कर-मुक्त है, कितने पर कर लगता है, और हर व्यवस्था में इससे आपके कर पर क्या असर होता है।",
    small="मान लिया गया है कि हर महीने वाला भत्ता आपके डाले हर महीने एक जैसा है, और आपके डाले किराए आपके और गिने जाने वाले परिवार के सदस्यों "
          "के हैं। यह आपके नियोक्ता के अपने LTA नियम नहीं जाँचता। " + SHORT,
    secs=[("यह कैसे निकलता है", [
        "LTA: सीमा के भीतर किराया: हर यात्रा का कर-मुक्त हिस्सा आपका असल में दिया किराया है, पर यात्रा के साधन की सीमा से ज़्यादा नहीं (नियम "
        "278(1))। सिर्फ़ यात्रा गिनी जाती है: होटल, खाना और घूमना यात्रा नहीं। कुल रकम मिले LTA से ज़्यादा नहीं हो सकती।",
        "LTA: एक ब्लॉक में दो यात्राएँ: नियम 278(2): छूट 2022 से शुरू होकर चार कैलेंडर वर्षों के ब्लॉक में दो यात्राओं के लिए है। यानी ब्लॉक 2022 "
        "से 2025 और 2026 से 2029 हैं। ब्लॉक की तीसरी यात्रा पर कुछ नहीं।",
        "LTA: आगे ले जाना: नियम 278(3) और (4): किसी ब्लॉक में इस्तेमाल न हुई हो तो अगले ब्लॉक के पहले कैलेंडर वर्ष (2026) की पहली यात्रा भी "
        "कर-मुक्त है, और वह उस ब्लॉक की दो में नहीं गिनी जाती।",
        "पढ़ाई और हॉस्टल: हर बच्चे के लिए ₹3,000 और ₹9,000 महीना, ज़्यादा से ज़्यादा दो बच्चों के लिए (नियम 280(2) तालिका क्रम 7 और 8)।",
        "विकलांगता परिवहन: मेट्रो शहर में ₹15,000 और बाक़ी जगह ₹8,000 महीना, उस पर महँगाई भत्ते के साथ (क्रम 10), दृष्टिहीन, मूक-बधिर या हाथ-पैर "
        "की अस्थि-विकलांगता वाले कर्मचारी के लिए।",
        "वर्दी, दौरा, दैनिक और वाहन: जितना आप उस काम पर असल में ख़र्च करें उतना कर-मुक्त (अनुसूची III क्रम 12 और नियम 280(1)), भत्ते से ज़्यादा कभी नहीं।",
        "व्यवस्था: अधिनियम की धारा 202(2)(a) LTA (क्रम 8) को नई व्यवस्था से बाहर रखती है, और नियम 280(3) सिर्फ़ नियम 280(1)(a) से (d) और तालिका "
        "क्रम 10 के भत्ते रखता है। यानी नई व्यवस्था में सिर्फ़ दौरा, तबादला, दैनिक और वाहन भत्ते और विकलांगता परिवहन भत्ता कर-मुक्त रहते हैं।"]),
          ("साधन के हिसाब से LTA किराए की सीमा", [
        "हवाई यात्रा: जिस श्रेणी के आप हक़दार हैं उसका, सबसे छोटे रास्ते से, हवाई किराया।",
        "रेल से जुड़ी जगहें, हवाई के अलावा किसी भी साधन से: सबसे छोटे रास्ते से AC फ़र्स्ट क्लास रेल किराया।",
        "रेल से न जुड़ी, पर मान्य सार्वजनिक परिवहन वाली जगहें: उस परिवहन में सबसे छोटे रास्ते से फ़र्स्ट या डीलक्स क्लास का किराया।",
        "रेल से न जुड़ी और कोई मान्य सार्वजनिक परिवहन नहीं: सबसे छोटे रास्ते की दूरी के लिए ₹30 प्रति किलोमीटर।",
        "रास्ते के किसी हिस्से में रेल न हो तो हर हिस्से की सीमा निकालकर “नियम में अधिकतम” खाने में जोड़ दें।"]),
          ("परिवार में कौन गिना जाता है", [
        "परिवार (अनुसूची III, नोट 2): आपका जीवनसाथी और बच्चे, और आपके माता-पिता, भाई-बहन अगर वे पूरी तरह या मुख्य रूप से आप पर निर्भर हों।",
        "दो बच्चे: नियम 278(5): “दो से ज़्यादा जीवित बच्चे” नहीं। नियम 278(6): यह सीमा 1 अक्टूबर 1998 से पहले जन्मे बच्चों पर, या पहले बच्चे के बाद "
        "जुड़वाँ जैसे एक से ज़्यादा जन्म पर लागू नहीं। जो बच्चा नहीं गिना जाता, उसका किराया छोड़ दें।",
        "भारत के भीतर: क्रम 8 छुट्टी पर “भारत में किसी भी जगह” जाने को, या सेवानिवृत्ति या नौकरी छोड़ने के बाद भारत में किसी जगह जाने को कवर करता है।"]),
          ("सवाल", [
        "क्या नई व्यवस्था में LTA कर-मुक्त है? नहीं। आयकर अधिनियम, 2025 की धारा 202(2)(a)(i) नई व्यवस्था में अनुसूची III क्रम 8 (LTA) की छूट के बिना आय निकालती है।",
        "मैंने 2022 से 2025 में LTA इस्तेमाल नहीं किया। क्या वह ख़त्म हो गया? पूरा नहीं। नियम 278(3) कैलेंडर वर्ष 2026 की पहली यात्रा को, "
        "2026 से 2029 की दो के ऊपर, कर-मुक्त होने देता है।",
        "क्या होटल के बिल गिने जाते हैं? नहीं। सिर्फ़ यात्रा का ख़र्च।",
        "मेरी स्लिप पर परिवहन भत्ता है पर मुझे कोई विकलांगता नहीं। क्या यह कर-मुक्त है? नहीं। सिर्फ़ क्रम 10 में बताए कर्मचारियों का परिवहन "
        "भत्ता कर-मुक्त है; बाक़ियों के लिए यह वेतन है।",
        "क्या नियोक्ता इसे लागू करता है? आमतौर पर, TDS निकालने से पहले, अगर आप उसे बिल और Form 124 (जिसने Form 12BB की जगह ली) दें। Form 130 "
        "(जिसने Form 16 की जगह ली) जाँचें। कर लग गया हो तो पुरानी व्यवस्था में रिटर्न में दावा करें।"])])

_MO = r"([\d.]+) months"

W = {
    "Air": "हवाई", "Rail route": "रेल मार्ग", "Public transport": "सार्वजनिक परिवहन", "Road, no transport": "सड़क, बिना परिवहन",
    ", Jan-Mar 2027": ", जनवरी-मार्च 2027", ", 2026": ", 2026",
    "children’s education allowance": "बच्चों की पढ़ाई का भत्ता", "hostel allowance": "हॉस्टल भत्ता",
    "transport allowance": "परिवहन भत्ता", "uniform allowance": "वर्दी भत्ता", "tour and transfer allowance": "दौरा और तबादला भत्ता",
    "daily allowance": "दैनिक भत्ता", "conveyance allowance": "वाहन भत्ता",
    "elsewhere": "बाक़ी जगह", ", plus one carried into 2026": ", और 2026 में आगे लाई गई एक", "metro city": "मेट्रो शहर", "new": "नई", "old": "पुरानी",
}

E = {
    # salary-allowances-tax-free-calculator: the form (tools/salary_allowances.py)
    "Regime you use for tax year 2026-27": "कर वर्ष 2026-27 के लिए आपकी व्यवस्था",
    "The new regime keeps only work travel, daily, conveyance and the disability transport allowance (rule 280(3))":
        "नई व्यवस्था में सिर्फ़ काम की यात्रा, दैनिक, वाहन और विकलांगता परिवहन भत्ता बचते हैं (नियम 280(3))",
    "LTA in your salary this year": "इस साल आपके वेतन में LTA",
    "What your employer pays or reimburses as LTA": "नियोक्ता LTA के रूप में जो देता या लौटाता है",
    "Journeys you got exempt in 2022 to 2025": "2022 से 2025 में आपकी कितनी यात्राएँ कर-मुक्त हुईं",
    "If fewer than two, one journey can move into 2026 (rule 278(3))": "दो से कम हों तो एक यात्रा 2026 में आगे जा सकती है (नियम 278(3))",
    "Two": "दो", "One": "एक", "None": "कोई नहीं",
    "Journeys already exempt in January to March 2026": "जनवरी से मार्च 2026 में पहले से कर-मुक्त यात्राएँ",
    "From your previous tax year’s pay; they count in the 2026 to 2029 block": "पिछले कर वर्ष के वेतन से; ये 2026 से 2029 के ब्लॉक में गिनी जाती हैं",
    "LTA journeys in tax year 2026-27": "कर वर्ष 2026-27 की LTA यात्राएँ",
    "One row for each journey you claim this year. Only travel within India on leave counts.": "इस साल जिस यात्रा का दावा करें, हर एक की एक पंक्ति। सिर्फ़ छुट्टी पर भारत के भीतर की यात्रा गिनी जाती है।",
    "How you travelled": "आपने कैसे यात्रा की", "The rule sets the most that counts by mode": "नियम साधन के हिसाब से अधिकतम गिनी जाने वाली रकम तय करता है",
    "By air: up to the fare for the class you are entitled to, shortest route (278(1)(i))": "हवाई: जिस श्रेणी के आप हक़दार हैं उसके किराए तक, सबसे छोटा रास्ता (278(1)(i))",
    "Places linked by rail, any mode but air: up to the AC first-class rail fare (278(1)(ii))": "रेल से जुड़ी जगहें, हवाई के अलावा कोई भी साधन: AC फ़र्स्ट क्लास रेल किराए तक (278(1)(ii))",
    "No rail, but recognised public transport: up to its first-class or deluxe fare (278(1)(iii)(A))": "रेल नहीं, पर मान्य सार्वजनिक परिवहन: उसके फ़र्स्ट या डीलक्स क्लास किराए तक (278(1)(iii)(A))",
    "No rail and no recognised public transport: ₹30 a km, shortest route (278(1)(iii)(B))": "न रेल, न मान्य सार्वजनिक परिवहन: ₹30 प्रति km, सबसे छोटा रास्ता (278(1)(iii)(B))",
    "When the journey started": "यात्रा कब शुरू हुई",
    "Decides whether a journey carried over from 2022-2025 can be used": "इससे तय होता है कि 2022-2025 से आगे लाई यात्रा इस्तेमाल हो सकती है या नहीं",
    "April to December 2026": "अप्रैल से दिसंबर 2026", "January to March 2027": "जनवरी से मार्च 2027",
    "Fare you paid": "आपका दिया किराया",
    "Tickets only, for you and family who count; not hotels, food or taxis there": "सिर्फ़ टिकट, आपके और गिने जाने वाले परिवार के; वहाँ के होटल, खाना या टैक्सी नहीं",
    "The most the rule allows": "नियम में अधिकतम",
    "The fare above, but for the class the rule names, by the shortest route. Blank: what you paid is within it": "ऊपर वाला किराया, पर नियम में बताई श्रेणी का, सबसे छोटे रास्ते से। ख़ाली: आपका दिया किराया इसके भीतर है",
    "Distance by the shortest route, km": "सबसे छोटे रास्ते की दूरी, km", "₹30 a km": "₹30 प्रति km",
    "Part of the trip was outside India": "यात्रा का कुछ हिस्सा भारत के बाहर था", "Then the rule does not cover it": "तब नियम इसे कवर नहीं करता",
    "Add another journey": "एक और यात्रा जोड़ें",
    "Children’s education and hostel allowances": "बच्चों की पढ़ाई और हॉस्टल भत्ते", "Old regime only": "सिर्फ़ पुरानी व्यवस्था",
    "Children’s education allowance a month": "महीने का बच्चों की पढ़ाई का भत्ता", "Children it is for": "कितने बच्चों के लिए",
    "Two or more": "दो या ज़्यादा", "Months you got it": "कितने महीने मिला", "Blank is 12": "ख़ाली हो तो 12",
    "Hostel allowance a month": "महीने का हॉस्टल भत्ता", "For a child living in a hostel": "हॉस्टल में रहने वाले बच्चे के लिए",
    "Children in a hostel": "हॉस्टल में बच्चे",
    "Transport allowance for an employee with a disability": "विकलांग कर्मचारी का परिवहन भत्ता", "Both regimes": "दोनों व्यवस्थाएँ",
    "I am blind, deaf and dumb, or orthopaedically handicapped with a disability of the lower or upper limbs": "मैं दृष्टिहीन, मूक-बधिर, या हाथ या पैर की अस्थि-विकलांगता वाला हूँ",
    "The disabilities rule 280(2) Table Sl. No. 10 names": "नियम 280(2) तालिका क्रम सं. 10 में बताई विकलांगताएँ",
    "Transport allowance a month": "महीने का परिवहन भत्ता", "To commute between home and work": "घर और काम के बीच आने-जाने के लिए",
    "Dearness allowance paid on it, a month": "इस पर मिला महँगाई भत्ता, महीने का", "If any; the rule adds it to the limit": "अगर हो; नियम इसे सीमा में जोड़ता है",
    "Where you work": "आप कहाँ काम करते हैं",
    "The rule doesn’t list the metro cities: ask your employer which rate it uses": "नियम मेट्रो शहरों की सूची नहीं देता: नियोक्ता से पूछें कि वह कौन-सी दर लगाता है",
    "Metro city": "मेट्रो शहर", "Uniform allowance": "वर्दी भत्ता", "Uniform allowance this year": "इस साल का वर्दी भत्ता",
    "For a uniform worn on duty": "ड्यूटी पर पहनी जाने वाली वर्दी के लिए", "What you spent on the uniform": "वर्दी पर आपका ख़र्च",
    "Buying, tailoring, washing and repairing it, with bills": "ख़रीदना, सिलाई, धुलाई और मरम्मत, बिलों के साथ",
    "Travel, daily and conveyance allowances for official duty": "सरकारी काम के लिए यात्रा, दैनिक और वाहन भत्ते",
    "Tour and transfer allowance this year": "इस साल का दौरा और तबादला भत्ता",
    "Travel on tour or transfer, and packing and moving your things on a transfer": "दौरे या तबादले पर यात्रा, और तबादले पर सामान पैक करना और ले जाना",
    "What you spent on that travel": "उस यात्रा पर आपका ख़र्च", "Tickets, cabs, movers, with bills": "टिकट, कैब, सामान ढुलाई, बिलों के साथ",
    "Daily allowance this year": "इस साल का दैनिक भत्ता", "For daily costs while away from your normal place of duty": "अपनी सामान्य ड्यूटी की जगह से दूर रहते हुए रोज़ के ख़र्च के लिए",
    "What you spent while away": "दूर रहते हुए आपका ख़र्च", "Food, stay and local costs on duty": "ड्यूटी पर खाना, ठहरना और स्थानीय ख़र्च",
    "Conveyance allowance this year": "इस साल का वाहन भत्ता", "For travel in doing your job, not your commute": "काम करते हुए यात्रा के लिए, रोज़ आने-जाने के लिए नहीं",
    "My employer also gives me free conveyance for the work": "नियोक्ता काम के लिए मुफ़्त वाहन भी देता है",
    "Then the conveyance allowance is not tax-free (rule 280(1)(d))": "तब वाहन भत्ता कर-मुक्त नहीं (नियम 280(1)(d))",
    "Including these allowances; to work out the tax. Blank to skip": "इन भत्तों समेत; कर निकालने के लिए। छोड़ना हो तो ख़ाली रखें",
    "80C, 80D, NPS (now sections 123 to 126), HRA, home-loan interest and the like": "80C, 80D, NPS (अब धारा 123 से 126), HRA, होम लोन का ब्याज वग़ैरह",
    "Remote, field and other special allowances": "दूर-दराज़, फ़ील्ड और दूसरे विशेष भत्ते", "Journey": "यात्रा",
    # the result (static/t/salallow.js)
    "An allowance or a spend can’t be negative.": "भत्ता या ख़र्च ऋणात्मक नहीं हो सकता।",
    "Fares and distances can’t be negative.": "किराया और दूरी ऋणात्मक नहीं हो सकते।",
    "Not covered: the rule is for travel to a place in India": "कवर नहीं: नियम भारत में किसी जगह की यात्रा के लिए है",
    "Outside India.": "भारत के बाहर।",
    "Schedule III Sl. No. 8 covers travel “to any place in India”, so a trip that includes a place abroad gets nothing here.": "अनुसूची III क्रम सं. 8 “भारत में किसी भी जगह” की यात्रा कवर करता है, इसलिए विदेश की जगह वाली यात्रा को यहाँ कुछ नहीं मिलता।",
    "Limit not given: taken as what you paid": "सीमा नहीं दी: आपका दिया किराया माना गया",
    "Nothing: the two journeys for 2026 to 2029 are used (rule 278(2))": "कुछ नहीं: 2026 से 2029 की दोनों यात्राएँ इस्तेमाल हो चुकी हैं (नियम 278(2))",
    "Two journeys a block.": "एक ब्लॉक में दो यात्राएँ।",
    "LTA: capped at the LTA paid": "LTA: मिले LTA तक सीमित", "No LTA in your salary.": "आपके वेतन में LTA नहीं।",
    "The exemption is for a travel concession your employer pays; type the LTA you got.": "छूट नियोक्ता की दी यात्रा रियायत के लिए है; आपको मिला LTA डालें।",
    "No journey yet.": "अभी कोई यात्रा नहीं।",
    "LTA is tax-free only against travel you actually take on leave; add the journey and its fare.": "LTA सिर्फ़ छुट्टी पर असल में की गई यात्रा के बदले कर-मुक्त है; यात्रा और उसका किराया जोड़ें।",
    "Leave travel allowance": "छुट्टी यात्रा भत्ता (LTA)", "Children’s education allowance": "बच्चों की पढ़ाई का भत्ता", "Hostel allowance": "हॉस्टल भत्ता",
    "Nothing: only for the disabilities Sl. No. 10 names": "कुछ नहीं: सिर्फ़ क्रम सं. 10 में बताई विकलांगताओं के लिए",
    "Transport allowance.": "परिवहन भत्ता।",
    "It is tax-free only for an employee who is blind, deaf and dumb, or orthopaedically handicapped with a disability of the lower or upper limbs. For others it is salary.": "यह सिर्फ़ उस कर्मचारी के लिए कर-मुक्त है जो दृष्टिहीन, मूक-बधिर, या हाथ या पैर की अस्थि-विकलांगता वाला हो। बाक़ियों के लिए यह वेतन है।",
    "Transport allowance (disability)": "परिवहन भत्ता (विकलांगता)",
    "Nothing: your employer also gives free conveyance (rule 280(1)(d))": "कुछ नहीं: नियोक्ता मुफ़्त वाहन भी देता है (नियम 280(1)(d))",
    "Enter what you spent.": "आपने कितना ख़र्च किया, वह डालें।",
    "Tour and transfer allowance": "दौरा और तबादला भत्ता", "Daily allowance": "दैनिक भत्ता", "Conveyance allowance": "वाहन भत्ता",
    "Enter your LTA and a journey, or open another allowance.": "अपना LTA और एक यात्रा डालें, या कोई दूसरा भत्ता खोलें।",
    "Your gross salary is less than these allowances. Gross salary includes them: check the figures.": "आपका कुल वेतन इन भत्तों से कम है। कुल वेतन में ये शामिल होते हैं: आँकड़े जाँचें।",
    "Add your gross salary to see the tax it saves.": "इससे कितना कर बचता है, यह देखने के लिए अपना कुल वेतन डालें।",
    "New regime.": "नई व्यवस्था।",
    "LTA, the education, hostel and uniform allowances are taxed in full (section 202(2)(a) and rule 280(3)). You can choose the old regime in your return, filed by the due date, even if your employer used the new one.":
        "LTA, पढ़ाई, हॉस्टल और वर्दी भत्तों पर पूरा कर लगता है (धारा 202(2)(a) और नियम 280(3))। नियोक्ता ने नई व्यवस्था लगाई हो तब भी, समय पर भरे रिटर्न में आप पुरानी व्यवस्था चुन सकते हैं।",
    "Carry-over used.": "आगे लाई यात्रा इस्तेमाल हुई।",
    "Rule 278(3): because you got fewer than two journeys exempt in 2022 to 2025, the first journey you took in 2026 is exempt without using one of the two for 2026 to 2029.":
        "नियम 278(3): 2022 से 2025 में आपकी दो से कम यात्राएँ कर-मुक्त हुईं, इसलिए 2026 की आपकी पहली यात्रा 2026 से 2029 की दो में से एक इस्तेमाल किए बिना कर-मुक्त है।",
    "New regime": "नई व्यवस्था", "Only rule 280(1)(a) to (d) and Sl. No. 10 stay tax-free (rule 280(3))": "सिर्फ़ नियम 280(1)(a) से (d) और क्रम सं. 10 कर-मुक्त रहते हैं (नियम 280(3))",
    "Tax-free": "कर-मुक्त", "Old regime, added up": "पुरानी व्यवस्था, जोड़कर", "Taxed as salary": "वेतन के रूप में कर योग्य",
    "Old regime tax without the exemptions": "छूटों के बिना पुरानी व्यवस्था का कर", "Old regime tax with them": "छूटों के साथ पुरानी व्यवस्था का कर",
    "New regime tax without them": "छूटों के बिना नई व्यवस्था का कर", "New regime tax with them": "छूटों के साथ नई व्यवस्था का कर",
    "Allowance": "भत्ता", "Received": "मिला", "Tax-free (old)": "कर-मुक्त (पुरानी)", "Tax-free (new)": "कर-मुक्त (नई)", "Total": "कुल",
    "Allowances received": "मिले भत्ते", "Tax saved in your regime": "आपकी व्यवस्था में बचा कर",
    "LTA from Schedule III Sl. No. 8 of the Income-tax Act, 2025 and rule 278 of the Income-tax Rules, 2026; the other limits from rule 280(1) and (2), and the new regime from section 202(2)(a) and rule 280(3).":
        "LTA आयकर अधिनियम, 2025 की अनुसूची III क्रम सं. 8 और आयकर नियम, 2026 के नियम 278 से; बाक़ी सीमाएँ नियम 280(1) और (2) से, और नई व्यवस्था धारा 202(2)(a) और नियम 280(3) से।",
    "LTA counts only the fare for travel in India, for you and the family members who count. Keep tickets and boarding passes for your employer (Form 124).":
        "LTA में सिर्फ़ भारत में यात्रा का किराया गिना जाता है, आपका और गिने जाने वाले परिवार के सदस्यों का। नियोक्ता के लिए टिकट और बोर्डिंग पास रखें (Form 124)।",
    "Allowance,Where in the law,Received,Tax-free (old regime),Tax-free (new regime)": "भत्ता,क़ानून में कहाँ,मिला,कर-मुक्त (पुरानी व्यवस्था),कर-मुक्त (नई व्यवस्था)",
    "Table (scrollable)": "तालिका (स्क्रॉल करें)",
    "Not understood: type a number like 12,00,000 or 12 lakh. Minus signs are not accepted here.": "समझ नहीं आया: 12,00,000 या 12 lakh जैसी संख्या लिखें। यहाँ ऋण चिह्न (minus) नहीं चलता।",
    "Not understood: type a number like 12,00,000 or 12 lakh.": "समझ नहीं आया: 12,00,000 या 12 lakh जैसी संख्या लिखें।",
}

P = [
    (r"^Journey (\d+) \((Air|Rail route|Public transport|Road, no transport)(, Jan-Mar 2027|, 2026)\)$", "यात्रा $1 ($2$3)"),
    (r"^LTA: Journey (\d+) \((Air|Rail route|Public transport|Road, no transport)(, Jan-Mar 2027|, 2026)\)$", "LTA: यात्रा $1 ($2$3)"),
    (r"^Enter the distance by the shortest route for journey (\d+): the limit is ₹(\d+) a km\.$", "यात्रा $1 के लिए सबसे छोटे रास्ते की दूरी डालें: सीमा ₹$2 प्रति km है।"),
    (r"^Months for the (.+) should be from 1 to 12\.$", "$1 के महीने 1 से 12 के बीच होने चाहिए।"),
    (r"^Lower of the fare " + A + r" and the limit; (.+)$", "किराया $1 और सीमा, इनमें कम; $2"),
    (r"^₹(\d+) × ([\d.]+) km = " + A + r"(.*)$", "₹$1 × $2 km = $3$4"),
    (r"^Limit " + A + r"(.*)$", "सीमा $1$2"),
    (r"^Limit not given: taken as what you paid(.*)$", "सीमा नहीं दी: आपका दिया किराया माना गया$1"),
    (r"^; carried over from 2022 to 2025 \(rule 278\(3\)\), not one of the two for 2026 to 2029$", "; 2022 से 2025 से आगे लाई गई (नियम 278(3)), 2026 से 2029 की दो में से नहीं"),
    (r"^; journey (\d) of (\d) for 2026 to 2029$", "; 2026 से 2029 की $2 में से यात्रा $1"),
    (r"^ ?Rule 278\(2\) allows two journeys in 2026 to 2029(, plus one carried into 2026|)\. You can choose which journeys to claim: the calculator takes them in the order you took them\.$",
     " नियम 278(2) 2026 से 2029 में दो यात्राओं की अनुमति देता है$1। आप चुन सकते हैं कि किन यात्राओं का दावा करें: कैलकुलेटर उन्हें उसी क्रम में लेता है जिसमें आपने कीं।"),
    (r"^Journeys " + A + r", LTA in salary " + A + r"$", "यात्राएँ $1, वेतन में LTA $2"),
    (r"^ ?Say how many children it is for: with none, all of it is taxed\.$", " बताएँ कि यह कितने बच्चों के लिए है: शून्य हो तो पूरे पर कर लगता है।"),
    (r"^(Children’s education allowance|Hostel allowance)\.$", "$1।"),
    (r"^" + A + r" × (\d+) (?:child|children) = " + A + r" a month against " + A + r", for " + _MO + r"$", "$1 × $2 बच्चे = $3 महीना, मिले $4 के मुक़ाबले, $5 महीनों के लिए"),
    (r"^" + A + r" a month \((elsewhere|metro city)\) against " + A + r", plus the dearness allowance on it " + A + r", for " + _MO + r"$",
     "$1 महीना ($2), मिले $3 के मुक़ाबले, उस पर महँगाई भत्ता $4 जोड़कर, $5 महीनों के लिए"),
    (r"^" + A + r" a month \((elsewhere|metro city)\) against " + A + r", for " + _MO + r"$", "$1 महीना ($2), मिले $3 के मुक़ाबले, $4 महीनों के लिए"),
    (r"^Lower of the allowance " + A + r" and what you spent " + A + r"$", "भत्ता $1 और आपका ख़र्च $2, इनमें कम"),
    (r"^ ?The (uniform allowance|tour and transfer allowance|daily allowance|conveyance allowance) is tax-free only to the extent you spend it on that purpose; with nothing spent, all of it is taxed\.$",
     " $1 सिर्फ़ उतना कर-मुक्त है जितना आप उसी काम पर ख़र्च करें; कुछ ख़र्च न हो तो पूरे पर कर लगता है।"),
    (r"^Tax-free: <em>" + A + r"</em> a year$", "कर-मुक्त: साल में <em>$1</em>"),
    (r"^Tax-free: " + A + r" a year$", "कर-मुक्त: साल में $1"),
    (r"^" + A + r" of your " + A + r" is taxed as salary in the (new|old) regime\.(.*)$", "$3 व्यवस्था में आपके $2 में से $1 पर वेतन की तरह कर लगता है। $4"),
    (r"^All " + A + r" is tax-free in the (new|old) regime\.(.*)$", "$2 व्यवस्था में पूरे $1 कर-मुक्त हैं। $3"),
    (r"^In the old regime " + A + r" would be tax-free\.(.*)$", "पुरानी व्यवस्था में $1 कर-मुक्त होते। $2"),
    (r"^It cuts your (new|old)-regime tax by " + A + r"\. Old regime with it: " + A + r"; new regime: " + A + r"\. The (old|new) regime is cheaper by " + A + r"\.$",
     "इससे $1 व्यवस्था में आपका कर $2 घटता है। इसके साथ पुरानी व्यवस्था: $3; नई व्यवस्था: $4। $5 व्यवस्था $6 सस्ती है।"),
    (r"^It cuts your (new|old)-regime tax by " + A + r"\. Old regime with it: " + A + r"; new regime: " + A + r"\. The (old|new) regime is cheaper\.$",
     "इससे $1 व्यवस्था में आपका कर $2 घटता है। इसके साथ पुरानी व्यवस्था: $3; नई व्यवस्था: $4। $5 व्यवस्था सस्ती है।"),
    (r"^Allowances " + A + r" minus the tax-free part$", "भत्ते $1 घटा कर-मुक्त हिस्सा"),
    (r"^Tax-free salary allowances for 2026-27 in the (new|old) regime: " + A + r" a year\.$", "2026-27 के लिए $1 व्यवस्था में कर-मुक्त वेतन भत्ते: साल में $2।"),
]
