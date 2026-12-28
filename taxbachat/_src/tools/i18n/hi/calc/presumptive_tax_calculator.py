"""Hindi page hi/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="अनुमानित कर (presumptive tax) कैलकुलेटर",
    title=f"अनुमानित कर कैलकुलेटर: 44AD, 44ADA, 44AE, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="छोटे कारोबार, पेशे या माल गाड़ियों की प्राप्तियाँ डालें: 44AD, 44ADA या 44AE में माना गया मुनाफ़ा, दोनों व्यवस्थाओं में कर और असली मुनाफ़े से तुलना।",
    blurb="44AD, 44ADA या 44AE में माना गया मुनाफ़ा और दोनों व्यवस्थाओं में कर।",
    h1="अनुमानित कर (presumptive tax) कैलकुलेटर",
    lede="छोटे कारोबारी, सूचीबद्ध पेशेवर और 10 तक माल गाड़ियों के मालिक खाते-बही रखने के बजाय अपनी प्राप्तियों के एक तय हिस्से पर कर "
         "भर सकते हैं। अपनी प्राप्तियाँ डालें और देखें कि क़ानून कितना मुनाफ़ा मानता है, दोनों व्यवस्थाओं में आपका कर कितना है, और "
         "क्या असली मुनाफ़ा घोषित करने में कम कर लगेगा।",
    small=f"एक व्यक्ति (individual) के लिए, कर वर्ष {Y} की प्राप्तियों के साथ। कारोबार का घाटा वेतन से नहीं घटाया गया है। " + SHORT,
    secs=[("अनुमानित कर कैसे काम करता है", [
        "खाते-बही से मुनाफ़ा निकालने के बजाय आप प्राप्तियों का एक तय हिस्सा मुनाफ़ा घोषित करते हैं: कारोबार में 6% या 8%, पेशे में 50%, "
        "या हर माल गाड़ी के लिए हर महीने एक तय रकम। ख़र्च और मूल्यह्रास (depreciation) पहले ही माने हुए हैं।",
        "कारोबार: बैंक, UPI या कार्ड से आई रकम का 6% और बाक़ी (नक़द) का 8%। सीमा ₹2 करोड़, या ₹3 करोड़ अगर नक़द 5% या कम हो।",
        "पेशा (डॉक्टर, वकील, इंजीनियर, आर्किटेक्ट, अकाउंटेंट वग़ैरह): प्राप्तियों का 50%। सीमा ₹50 लाख, या ₹75 लाख अगर नक़द 5% या कम हो।",
        "माल गाड़ियाँ: 12,000 किलो से भारी गाड़ी के लिए हर टन हर महीने ₹1,000, बाक़ी हर गाड़ी के लिए हर महीने ₹7,500। साल में कभी भी 10 से ज़्यादा न हों।",
        "यह मुनाफ़ा आपके वेतन और दूसरी आय में जुड़कर स्लैब दरों पर कर योग्य है। आयकर अधिनियम, 2025 में तीनों योजनाएँ अब धारा 58 में हैं।"]),
          ("ध्यान रखें", [
        "कारोबार या पेशे पर अनुमानित कर वाले पूरा अग्रिम कर 15 मार्च 2027 तक एक बार में भर सकते हैं; माल गाड़ियों वाले चार किस्तों में भरते हैं।",
        "माने गए मुनाफ़े से कम घोषित करें और कुल आय मूल छूट से ऊपर हो, तो खाते-बही और कर ऑडिट (tax audit) ज़रूरी है (धारा 58(3))।",
        "कारोबार की आय के साथ आप नई व्यवस्था में रहते हैं, जब तक समय पर भरे रिटर्न में पुरानी न चुनें; नई में लौटना सिर्फ़ एक बार हो सकता है।",
        "अनिवासी (non-resident) कारोबार और पेशे की योजना नहीं ले सकते; LLP और कंपनियाँ भी नहीं।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "माने गए मुनाफ़े", "your actual profit": "आपके असली मुनाफ़े",
    "not change your tax": "आपका कर नहीं बदलेगा", "5% or less": "5% या कम", "more than 5%": "5% से ज़्यादा",
    "business": "कारोबार", "profession": "पेशे", "goods vehicles": "माल गाड़ियों", ", salary": ", वेतन", ", other income": ", दूसरी आय",
}

E = {
    # shared by the three pages
    "Tax with cess": "उपकर (cess) समेत कर", "new regime": "नई व्यवस्था", "old regime": "पुरानी व्यवस्था",
    "Step": "क़दम", "How": "कैसे", "Share": "हिस्सा", "All of it": "पूरा", "Advance tax": "अग्रिम कर",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    # round-111 I36
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "दुकान, ख़रीद-बिक्री, वर्कशॉप, खाने का ठेला या ठेके का काम: कारोबार चुनें। अपने ट्रक या टेम्पो: माल गाड़ियाँ चुनें।",
    "Limit for presumptive tax": "अनुमानित कर की सीमा",
    "Your work": "आपका काम", "What you do": "आप क्या करते हैं",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "पेशा: डॉक्टर, वकील, इंजीनियर, आर्किटेक्ट, अकाउंटेंट, तकनीकी सलाहकार, इंटीरियर डेकोरेटर, IT पेशेवर, फ़िल्म कलाकार, कंपनी सचिव",
    "Business": "कारोबार", "Profession": "पेशा", "Vehicles": "माल गाड़ियाँ",
    "Receipts for tax year 2026-27": "कर वर्ष 2026-27 की प्राप्तियाँ",
    "Received by bank, UPI or card": "बैंक, UPI या कार्ड से मिला",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "बैंक ट्रांसफ़र, UPI, कार्ड और अकाउंट-पेयी चेक, जो साल में या रिटर्न की अंतिम तारीख़ तक मिले",
    "Received in cash": "नक़द मिला",
    "Cash, and cheques or drafts that aren’t account payee": "नक़द, और ऐसे चेक या ड्राफ़्ट जो अकाउंट-पेयी नहीं हैं",
    "Your goods vehicles": "आपकी माल गाड़ियाँ",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ट्रक, टेम्पो और दूसरी माल गाड़ियाँ जो आपकी हैं, या जिन्हें आप किराये या लीज़ पर देते हैं। टैक्सी या बसें नहीं।",
    "Vehicle": "गाड़ी", "Type": "किस्म", "Weight": "वज़न", "Profit taken": "माना गया मुनाफ़ा",
    "Gross vehicle weight on the registration certificate": "पंजीकरण प्रमाणपत्र (RC) पर लिखा कुल वाहन वज़न",
    "Over 12,000 kg": "12,000 किलो से ज़्यादा", "12,000 kg or less": "12,000 किलो या कम",
    "Gross vehicle weight in tonnes": "कुल वाहन वज़न, टन में",
    "Heavy vehicles only, for example 16.2": "सिर्फ़ भारी गाड़ियों के लिए, जैसे 16.2",
    "Months you owned it in 2026-27": "2026-27 में कितने महीने यह आपकी रही",
    "A part of a month counts as a whole month": "महीने का कुछ हिस्सा भी पूरा महीना गिना जाता है",
    "Add a vehicle": "गाड़ी जोड़ें",
    "Your actual profit": "आपका असली मुनाफ़ा",
    "Profit from your books, if you keep them": "आपकी खाते-बही से मुनाफ़ा, अगर आप रखते हैं",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "प्राप्तियाँ घटा असली कारोबारी ख़र्च। घाटा माइनस में डालें। न पता हो तो खाली छोड़ें",
    "Your other income, deductions and tax paid": "आपकी दूसरी आय, कटौतियाँ और भरा हुआ कर",
    "Salary for the year": "साल का वेतन",
    "Gross salary, before the standard deduction": "कुल वेतन, मानक कटौती से पहले",
    "Interest, rent after its 30% deduction, and the rest": "ब्याज, 30% कटौती के बाद किराया, और बाक़ी",
    "Deductions, old regime only": "कटौतियाँ, सिर्फ़ पुरानी व्यवस्था",
    "80C, 80D and the rest": "80C, 80D और बाक़ी",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D और बाक़ी (अब धारा 123 से 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "पहले ही भरा TDS और अग्रिम कर",
    "From your AIS or Form 26AS": "अपने AIS या Form 26AS से",
    "Do you need a tax audit?": "क्या आपको कर ऑडिट (tax audit) चाहिए?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "हर माल गाड़ी जोड़ें: उसकी किस्म, उसका वज़न और 2026-27 में कितने महीने वह आपकी रही।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 का अपना टर्नओवर डालें: बैंक, UPI या कार्ड से कितना आया, और नक़द कितना।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 की अपनी फ़ीस डालें: बैंक, UPI या कार्ड से कितनी आई, और नक़द कितनी।",
    "Presumptive profit": "माना गया मुनाफ़ा", "No turnover limit for goods vehicles": "माल गाड़ियों के लिए टर्नओवर की कोई सीमा नहीं",
    "Up to 12 tonnes": "12 टन तक", "Up to 10 vehicles at any time.": "किसी भी समय 10 गाड़ियों तक।",
    "Not a heavy vehicle.": "भारी गाड़ी नहीं।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 टन या कम कुल वज़न वाली गाड़ी हर महीने ₹7,500 पर मानी जाती है, इसलिए वही लिया गया है।",
    "A year has 12 months, so months above 12 are left out.": "साल में 12 महीने होते हैं, इसलिए 12 से ऊपर के महीने छोड़ दिए गए हैं।",
    "Turnover": "टर्नओवर", "Gross receipts": "कुल प्राप्तियाँ",
    "6% of what came in by bank, UPI or card": "बैंक, UPI या कार्ड से आई रकम का 6%",
    "8% of what came in cash": "नक़द आई रकम का 8%", "The two added together": "दोनों का जोड़",
    "Presumptive tax isn’t open to you": "अनुमानित कर (presumptive tax) आपके लिए उपलब्ध नहीं",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "कारोबार या पेशे की योजनाएँ सिर्फ़ निवासियों के लिए हैं; अनिवासी खाते-बही के असली मुनाफ़े पर कर भरते हैं।",
    "Keep books instead.": "इसके बजाय खाते-बही रखें।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "आपका मुनाफ़ा वही है जो आपके खाते दिखाते हैं। किसी CA से पूछें कि क्या आपको कर ऑडिट (tax audit) भी चाहिए।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "आपका मुनाफ़ा वही है जो आपके खाते दिखाते हैं। टर्नओवर ₹1 करोड़ से ज़्यादा हो तो कर ऑडिट (tax audit) ज़रूरी है, या ₹10 करोड़ से ज़्यादा, "
        "अगर नक़द प्राप्तियाँ और नक़द भुगतान दोनों 5% या कम हों: कर ऑडिट जाँच से देखें।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "आपका मुनाफ़ा वही है जो आपके खाते दिखाते हैं, और ₹50 लाख से ज़्यादा प्राप्तियों पर कर ऑडिट (tax audit) ज़रूरी है।",
    "Enter your actual profit to see the tax on it.": "उस पर कर देखने के लिए अपना असली मुनाफ़ा डालें।",
    "TDS and advance tax paid": "भरा हुआ TDS और अग्रिम कर", "Advance tax still to pay": "अभी भरना बाक़ी अग्रिम कर",
    "Tax still to pay, no advance tax needed": "भरना बाक़ी कर, अग्रिम कर की ज़रूरत नहीं",
    "Less TDS and advance tax paid": "घटा: भरा हुआ TDS और अग्रिम कर",
    "Advance tax to pay": "भरने वाला अग्रिम कर", "Left to pay with your return": "रिटर्न के साथ भरना बाक़ी",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "अनुमानित कर पर यह 15 मार्च 2027 तक देय था; कमी पर ब्याज लग सकता है",
    "All by 15 March 2027 on presumptive tax": "अनुमानित कर पर पूरा 15 मार्च 2027 तक",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 जून, सितंबर, दिसंबर और मार्च तक 15%, 45%, 75% और 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 से कम, इसलिए अग्रिम कर नहीं",
    "TDS is more than the tax": "TDS कर से ज़्यादा है",
    "The old regime costs less.": "पुरानी व्यवस्था सस्ती है।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "कारोबार की आय के साथ आप नई व्यवस्था में रहते हैं, जब तक अंतिम तारीख़ तक भरे रिटर्न में पुरानी व्यवस्था न चुनें (पुराने नियमों में Form 10-IEA; "
        "अब यह चुनाव रिटर्न में ही होता है), और नई व्यवस्था में आप सिर्फ़ एक बार लौट सकते हैं।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "देर से भरे अग्रिम कर पर 1% ब्याज लगता है; 31 मार्च के बाद भुगतान होने तक हर महीने 1% लगता है।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "गाड़ी $1"),
    (r"^Vehicle (\d+), heavy$", "गाड़ी $1, भारी"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "गाड़ी $1, भारी, $2 टन"),
    (r"^Vehicle (\d+), not heavy$", "गाड़ी $1, भारी नहीं"),
    (r"^([\d.]+) tonnes$", "$1 टन"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 टन × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "गाड़ी $1 $2 में कितने महीने आपकी रही, वह डालें।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "गाड़ी $1 का कुल वाहन वज़न टन में डालें।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "यह योजना सिर्फ़ उनके लिए है जिनके पास साल में हर समय 10 या कम गाड़ियाँ हों। ये $1 गाड़ियाँ ठीक हैं, अगर एक साथ कभी 10 से ज़्यादा नहीं रहीं।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "आपने $1 माल गाड़ियाँ लिखीं। यह योजना सिर्फ़ उनके लिए है जिनके पास साल में किसी भी समय 10 या कम गाड़ियाँ हों, इसलिए एक साथ 10 से ज़्यादा रहीं तो यह उपलब्ध नहीं।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "इसमें नक़द $1 है, $2, इसलिए सीमा $3 है"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 का 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "आपका टर्नओवर $1 है, जो $2 की सीमा से ज़्यादा है।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "आपका टर्नओवर $1 है, जो $2 की सीमा से ज़्यादा है; यह सीमा इसलिए लागू है क्योंकि 5% से ज़्यादा रकम नक़द आई।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "आपकी प्राप्तियाँ $1 हैं, जो $2 की सीमा से ज़्यादा हैं।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "आपकी प्राप्तियाँ $1 हैं, जो $2 की सीमा से ज़्यादा हैं; यह सीमा इसलिए लागू है क्योंकि 5% से ज़्यादा रकम नक़द आई।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 के लिए अनुमानित कर (presumptive tax) मेरे लिए उपलब्ध नहीं।"),
    (r"^Your tax: <em>" + A + r"</em>$", "आपका कर: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "आपका कर: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 पर, $3 व्यवस्था में, जो $5 व्यवस्था से $4 कम है।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 पर, दोनों व्यवस्थाओं में बराबर।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 पर। किसी भी व्यवस्था में कर नहीं।"),
    (r"^Tax, (new|old) regime$", "कर, $1 व्यवस्था"),
    (r"^Tax in the (new|old) regime$", "$1 व्यवस्था में कर"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "आपके $1 का मुनाफ़ा$2$3, स्लैब दरों पर"),
    (r"^Your books show less: " + A + r"\.$", "आपके खाते कम दिखाते हैं: $1।"),
    (r"^cut your tax by " + A + r"$", "आपका कर $1 घट जाएगा"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "आपको खाते-बही रखनी होगी और कर ऑडिट (tax audit) कराना होगा, क्योंकि आपकी कुल आय $1 है, जो $2 की मूल छूट से ज़्यादा है (धारा 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "आपको खाते-बही रखनी होगी; ऑडिट नहीं, क्योंकि आपकी कुल आय $1 की मूल छूट के भीतर है"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 की जगह यह घोषित करने से $2, पर $3। अगर आपने पिछले पाँच सालों में किसी साल यह योजना ली थी, तो अगले पाँच साल भी इसे नहीं ले सकेंगे।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 की जगह यह घोषित करने से $2, पर $3।"),
    (r"^Your books show more: " + A + r"\.$", "आपके खाते ज़्यादा दिखाते हैं: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "आपकी असली कमाई जो भी हो, योजना $1 को आपका मुनाफ़ा मानती है; आप चाहें तो ज़्यादा घोषित कर सकते हैं।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 तक: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 तक"),
    (r"^(\d+%) in all$", "कुल $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 तक"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "देर से: अंतिम तारीख़ बीत चुकी है, और देर से रिटर्न $1 तक भरा जा सकता है, ₹1,000 के शुल्क के साथ, या आय ₹5 लाख से ज़्यादा हो तो ₹5,000 के साथ"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "खाते-बही या ऑडिट की ज़रूरत नहीं, बशर्ते आप कम से कम $1 घोषित करें। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "खाते-बही या ऑडिट की ज़रूरत नहीं। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "अगर आपकी कुल आय $1 तक है, कोई अल्पकालिक पूँजीगत लाभ नहीं है, दो से ज़्यादा मकान नहीं हैं और खेती की आय $2 से ज़्यादा नहीं है, "
     "तो ITR-4 (सुगम) भरें (बाकी शर्तें $3ITR फ़ॉर्म खोजक$4 जाँचता है); वरना ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 लाख से ज़्यादा टर्नओवर: $1GST पंजीकरण जाँच$2 से देखें कि क्या आपको GST पंजीकरण चाहिए।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 लाख से ज़्यादा टर्नओवर: मणिपुर, मिज़ोरम, नागालैंड और त्रिपुरा में सेवाएँ देने वाले कारोबार को ₹10 लाख से GST पंजीकरण चाहिए; $1GST पंजीकरण जाँच$2 से देखें।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 के लिए मेरा माना गया मुनाफ़ा $2 है। मेरा आयकर: $4 व्यवस्था में $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "मेरा आयकर: $2 व्यवस्था में $1।"),
]
