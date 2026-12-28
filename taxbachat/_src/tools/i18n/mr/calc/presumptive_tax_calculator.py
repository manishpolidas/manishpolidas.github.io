"""Marathi page mr/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="अनुमानित कर (presumptive tax) कॅल्क्युलेटर",
    title=f"अनुमानित कर कॅल्क्युलेटर: 44AD, 44ADA, 44AE, मराठीत, {Y} | {C.SITE_NAME}",
    desc="लहान व्यवसाय, पेशा किंवा मालवाहू गाड्यांची मिळकत भरा: 44AD, 44ADA किंवा 44AE मध्ये मानलेला नफा, दोन्ही करप्रणालींमध्ये कर आणि खऱ्या नफ्याशी तुलना.",
    blurb="44AD, 44ADA किंवा 44AE मध्ये मानलेला नफा आणि दोन्ही करप्रणालींमध्ये कर.",
    h1="अनुमानित कर (presumptive tax) कॅल्क्युलेटर",
    lede="लहान व्यावसायिक, यादीतील व्यावसायिक आणि 10 पर्यंत मालवाहू गाड्यांचे मालक हिशोबाच्या वह्या ठेवण्याऐवजी त्यांच्या मिळकतीच्या एका ठरावीक भागावर कर "
         "भरू शकतात. तुमची मिळकत भरा आणि पाहा की कायदा किती नफा मानतो, दोन्ही करप्रणालींमध्ये तुमचा कर किती आहे, आणि "
         "खरा नफा जाहीर केल्यास कमी कर लागेल का.",
    small=f"एका व्यक्तीसाठी (individual), कर वर्ष {Y} च्या मिळकतीसह. व्यवसायाचा तोटा पगारातून वजा केलेला नाही. " + SHORT,
    secs=[("अनुमानित कर कसा चालतो", [
        "हिशोबाच्या वह्यांतून नफा काढण्याऐवजी तुम्ही मिळकतीचा एक ठरावीक भाग नफा म्हणून जाहीर करता: व्यवसायात 6% किंवा 8%, पेशात 50%, "
        "किंवा प्रत्येक मालवाहू गाडीसाठी दरमहा एक ठरावीक रक्कम. खर्च आणि घसारा (depreciation) आधीच धरलेले आहेत.",
        "व्यवसाय: बँक, UPI किंवा कार्डने आलेल्या रकमेच्या 6% आणि उरलेल्या (रोख) रकमेच्या 8%. मर्यादा ₹2 कोटी, किंवा रोख 5% किंवा कमी असल्यास ₹3 कोटी.",
        "पेशा (डॉक्टर, वकील, इंजिनिअर, आर्किटेक्ट, अकाउंटंट इत्यादी): मिळकतीच्या 50%. मर्यादा ₹50 लाख, किंवा रोख 5% किंवा कमी असल्यास ₹75 लाख.",
        "मालवाहू गाड्या: 12,000 किलोपेक्षा जड गाडीसाठी प्रत्येक टनामागे दरमहा ₹1,000, इतर प्रत्येक गाडीसाठी दरमहा ₹7,500. वर्षात कधीही 10 पेक्षा जास्त नसाव्यात.",
        "हा नफा तुमच्या पगार आणि इतर उत्पन्नात जोडून स्लॅब दराने करपात्र आहे. आयकर कायदा, 2025 मध्ये तिन्ही योजना आता कलम 58 मध्ये आहेत."]),
          ("लक्षात ठेवा", [
        "व्यवसाय किंवा पेशावर अनुमानित कर भरणारे संपूर्ण आगाऊ कर 15 मार्च 2027 पर्यंत एकरकमी भरू शकतात; मालवाहू गाड्या असणारे चार हप्त्यांत भरतात.",
        "मानलेल्या नफ्यापेक्षा कमी जाहीर केला आणि एकूण उत्पन्न मूळ सूट मर्यादेपेक्षा जास्त असेल, तर हिशोबाच्या वह्या आणि कर ऑडिट (tax audit) आवश्यक आहे (कलम 58(3)).",
        "व्यवसायाच्या उत्पन्नासह तुम्ही नवीन करप्रणालीत राहता, जोपर्यंत वेळेवर भरलेल्या रिटर्नमध्ये जुनी निवडत नाही; नवीनमध्ये परत येणे फक्त एकदाच होऊ शकते.",
        "अनिवासी (non-resident) व्यवसाय आणि पेशाची योजना घेऊ शकत नाहीत; LLP आणि कंपन्याही नाही."])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "मानलेल्या नफ्याच्या", "your actual profit": "तुमच्या खऱ्या नफ्याच्या",
    "not change your tax": "तुमचा कर बदलणार नाही", "5% or less": "5% किंवा कमी", "more than 5%": "5% पेक्षा जास्त",
    "business": "व्यवसाय", "profession": "पेशा", "goods vehicles": "मालवाहू गाड्या", ", salary": ", पगार", ", other income": ", इतर उत्पन्न",
}

E = {
    # shared by the three pages
    "Tax with cess": "उपकरासह (cess) कर", "new regime": "नवीन करप्रणाली", "old regime": "जुनी करप्रणाली",
    "Step": "टप्पा", "How": "कसे", "Share": "वाटा", "All of it": "संपूर्ण", "Advance tax": "आगाऊ कर",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "तुमचे काम", "What you do": "तुम्ही काय करता",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "पेशा: डॉक्टर, वकील, इंजिनिअर, आर्किटेक्ट, अकाउंटंट, तांत्रिक सल्लागार, इंटिरियर डेकोरेटर, IT व्यावसायिक, चित्रपट कलाकार, कंपनी सचिव",
    "Business": "व्यवसाय", "Profession": "पेशा", "Vehicles": "मालवाहू गाड्या",
    "Receipts for tax year 2026-27": "कर वर्ष 2026-27 ची मिळकत",
    "Received by bank, UPI or card": "बँक, UPI किंवा कार्डने मिळालेली",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "बँक ट्रान्सफर, UPI, कार्ड आणि अकाउंट-पेयी चेक, जे वर्षात किंवा रिटर्नच्या शेवटच्या तारखेपर्यंत मिळाले",
    "Received in cash": "रोख मिळालेली",
    "Cash, and cheques or drafts that aren’t account payee": "रोख, आणि अकाउंट-पेयी नसलेले चेक किंवा ड्राफ्ट",
    "Your goods vehicles": "तुमच्या मालवाहू गाड्या",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ट्रक, टेम्पो आणि इतर मालवाहू गाड्या ज्या तुमच्या आहेत, किंवा ज्या तुम्ही भाड्याने किंवा लीजवर देता. टॅक्सी किंवा बस नाहीत.",
    "Vehicle": "गाडी", "Type": "प्रकार", "Weight": "वजन", "Profit taken": "मानलेला नफा",
    "Gross vehicle weight on the registration certificate": "नोंदणी प्रमाणपत्रावर (RC) लिहिलेले एकूण वाहन वजन",
    "Over 12,000 kg": "12,000 किलोपेक्षा जास्त", "12,000 kg or less": "12,000 किलो किंवा कमी",
    "Gross vehicle weight in tonnes": "एकूण वाहन वजन, टनांमध्ये",
    "Heavy vehicles only, for example 16.2": "फक्त जड गाड्यांसाठी, उदा. 16.2",
    "Months you owned it in 2026-27": "2026-27 मध्ये किती महिने ही तुमची होती",
    "A part of a month counts as a whole month": "महिन्याचा काही भागही पूर्ण महिना धरला जातो",
    "Add a vehicle": "गाडी जोडा",
    "Your actual profit": "तुमचा खरा नफा",
    "Profit from your books, if you keep them": "तुमच्या हिशोबाच्या वह्यांतील नफा, जर तुम्ही ठेवत असाल",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "मिळकत वजा व्यवसायाचा खरा खर्च. तोटा उणे (माइनस) मध्ये भरा. माहीत नसल्यास रिकामे ठेवा",
    "Your other income, deductions and tax paid": "तुमचे इतर उत्पन्न, वजावटी आणि भरलेला कर",
    "Salary for the year": "वर्षाचा पगार",
    "Gross salary, before the standard deduction": "एकूण पगार, प्रमाणित वजावटीपूर्वी",
    "Interest, rent after its 30% deduction, and the rest": "व्याज, 30% वजावटीनंतरचे भाडे, आणि इतर",
    "Deductions, old regime only": "वजावटी, फक्त जुनी करप्रणाली",
    "80C, 80D and the rest": "80C, 80D आणि इतर",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D आणि इतर (आता कलम 123 ते 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "आधीच भरलेला TDS आणि आगाऊ कर",
    "From your AIS or Form 26AS": "तुमच्या AIS किंवा Form 26AS मधून",
    "Do you need a tax audit?": "तुम्हाला कर ऑडिटची (tax audit) गरज आहे का?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "प्रत्येक मालवाहू गाडी जोडा: तिचा प्रकार, तिचे वजन आणि 2026-27 मध्ये किती महिने ती तुमची होती.",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 ची तुमची उलाढाल भरा: बँक, UPI किंवा कार्डने किती आले, आणि रोख किती.",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 चे तुमचे शुल्क भरा: बँक, UPI किंवा कार्डने किती आले, आणि रोख किती.",
    "Limit for presumptive tax": "अनुमानित कर: मर्यादा", "Presumptive profit": "मानलेला नफा", "No turnover limit for goods vehicles": "मालवाहू गाड्यांसाठी उलाढालीची कोणतीही मर्यादा नाही",
    "Up to 12 tonnes": "12 टनांपर्यंत", "Up to 10 vehicles at any time.": "कोणत्याही वेळी 10 गाड्यांपर्यंत.",
    "Not a heavy vehicle.": "जड गाडी नाही.",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 टन किंवा कमी एकूण वजनाची गाडी दरमहा ₹7,500 वर धरली जाते, म्हणून तेच घेतले आहे.",
    "A year has 12 months, so months above 12 are left out.": "वर्षात 12 महिने असतात, म्हणून 12 पेक्षा जास्त महिने सोडून दिले आहेत.",
    "Turnover": "उलाढाल", "Gross receipts": "एकूण मिळकत",
    "6% of what came in by bank, UPI or card": "बँक, UPI किंवा कार्डने आलेल्या रकमेच्या 6%",
    "8% of what came in cash": "रोखीने आलेल्या रकमेच्या 8%", "The two added together": "दोन्हींची बेरीज",
    "Presumptive tax isn’t open to you": "अनुमानित कर (presumptive tax) तुमच्यासाठी उपलब्ध नाही",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "व्यवसाय किंवा पेशाच्या योजना फक्त रहिवाशांसाठी आहेत; अनिवासी हिशोबाच्या वह्यांतील खऱ्या नफ्यावर कर भरतात.",
    "Keep books instead.": "त्याऐवजी हिशोबाच्या वह्या ठेवा.",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "तुमचा नफा तोच आहे जो तुमचे हिशोब दाखवतात. एखाद्या CA ला विचारा की तुम्हाला कर ऑडिटचीही (tax audit) गरज आहे का.",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "तुमचा नफा तोच आहे जो तुमचे हिशोब दाखवतात. उलाढाल ₹1 कोटीपेक्षा जास्त असेल तर कर ऑडिट (tax audit) आवश्यक आहे, किंवा ₹10 कोटींपेक्षा जास्त, "
        "जर रोख मिळकत आणि रोख भरणे दोन्ही 5% किंवा कमी असतील: कर ऑडिट तपासणीने पाहा.",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "तुमचा नफा तोच आहे जो तुमचे हिशोब दाखवतात, आणि ₹50 लाखांपेक्षा जास्त मिळकतीवर कर ऑडिट (tax audit) आवश्यक आहे.",
    "Enter your actual profit to see the tax on it.": "त्यावरील कर पाहण्यासाठी तुमचा खरा नफा भरा.",
    "TDS and advance tax paid": "भरलेला TDS आणि आगाऊ कर", "Advance tax still to pay": "अजून भरायचा बाकी आगाऊ कर",
    "Tax still to pay, no advance tax needed": "भरायचा बाकी कर, आगाऊ कराची गरज नाही",
    "Less TDS and advance tax paid": "वजा: भरलेला TDS आणि आगाऊ कर",
    "Advance tax to pay": "भरायचा आगाऊ कर", "Left to pay with your return": "रिटर्नसोबत भरायचे बाकी",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "अनुमानित करावर हा 15 मार्च 2027 पर्यंत देय होता; कमतरतेवर व्याज लागू शकते",
    "All by 15 March 2027 on presumptive tax": "अनुमानित करावर संपूर्ण 15 मार्च 2027 पर्यंत",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 जून, सप्टेंबर, डिसेंबर आणि मार्चपर्यंत 15%, 45%, 75% आणि 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 पेक्षा कमी, म्हणून आगाऊ कर नाही",
    "TDS is more than the tax": "TDS करापेक्षा जास्त आहे",
    "The old regime costs less.": "जुनी करप्रणाली स्वस्त आहे.",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "व्यवसायाच्या उत्पन्नासह तुम्ही नवीन करप्रणालीत राहता, जोपर्यंत शेवटच्या तारखेपर्यंत भरलेल्या रिटर्नमध्ये जुनी करप्रणाली निवडत नाही (जुन्या नियमांत Form 10-IEA; "
        "आता ही निवड रिटर्नमध्येच होते), आणि नवीन करप्रणालीत तुम्ही फक्त एकदाच परत येऊ शकता.",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "उशिरा भरलेल्या आगाऊ करावर 1% व्याज लागते; 31 मार्चनंतर भरेपर्यंत दर महिन्याला 1% लागते.",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "गाडी $1"),
    (r"^Vehicle (\d+), heavy$", "गाडी $1, जड"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "गाडी $1, जड, $2 टन"),
    (r"^Vehicle (\d+), not heavy$", "गाडी $1, जड नाही"),
    (r"^([\d.]+) tonnes$", "$1 टन"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 टन × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "गाडी $1 $2 मध्ये किती महिने तुमची होती, ते भरा."),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "गाडी $1 चे एकूण वाहन वजन टनांमध्ये भरा."),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "ही योजना फक्त त्यांच्यासाठी आहे ज्यांच्याकडे वर्षात प्रत्येक वेळी 10 किंवा कमी गाड्या असतात. या $1 गाड्या चालतील, जर एकाच वेळी कधीही 10 पेक्षा जास्त नव्हत्या."),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "तुम्ही $1 मालवाहू गाड्या लिहिल्या. ही योजना फक्त त्यांच्यासाठी आहे ज्यांच्याकडे वर्षात कोणत्याही वेळी 10 किंवा कमी गाड्या असतात, म्हणून एकाच वेळी 10 पेक्षा जास्त होत्या तर ही उपलब्ध नाही."),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "यात रोख $1 आहे, $2, म्हणून मर्यादा $3 आहे"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 च्या 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "तुमची उलाढाल $1 आहे, जी $2 च्या मर्यादेपेक्षा जास्त आहे."),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "तुमची उलाढाल $1 आहे, जी $2 च्या मर्यादेपेक्षा जास्त आहे; ही मर्यादा लागू आहे कारण 5% पेक्षा जास्त रक्कम रोखीने आली."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "तुमची मिळकत $1 आहे, जी $2 च्या मर्यादेपेक्षा जास्त आहे."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "तुमची मिळकत $1 आहे, जी $2 च्या मर्यादेपेक्षा जास्त आहे; ही मर्यादा लागू आहे कारण 5% पेक्षा जास्त रक्कम रोखीने आली."),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 साठी अनुमानित कर (presumptive tax) माझ्यासाठी उपलब्ध नाही."),
    (r"^Your tax: <em>" + A + r"</em>$", "तुमचा कर: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "तुमचा कर: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 वर, $3 करप्रणालीत, जो $5 करप्रणालीपेक्षा $4 कमी आहे."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 वर, दोन्ही करप्रणालींमध्ये सारखा."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 वर. कोणत्याही करप्रणालीत कर नाही."),
    (r"^Tax, (new|old) regime$", "कर, $1 करप्रणाली"),
    (r"^Tax in the (new|old) regime$", "$1 करप्रणालीतील कर"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "नफा ($1)$2$3, स्लॅब दराने"),
    (r"^Your books show less: " + A + r"\.$", "तुमचे हिशोब कमी दाखवतात: $1."),
    (r"^cut your tax by " + A + r"$", "तुमचा कर $1 ने कमी होईल"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "तुम्हाला हिशोबाच्या वह्या ठेवाव्या लागतील आणि कर ऑडिट (tax audit) करून घ्यावे लागेल, कारण तुमचे एकूण उत्पन्न $1 आहे, जे $2 च्या मूळ सूट मर्यादेपेक्षा जास्त आहे (कलम 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "तुम्हाला हिशोबाच्या वह्या ठेवाव्या लागतील; ऑडिट नाही, कारण तुमचे एकूण उत्पन्न $1 च्या मूळ सूट मर्यादेत आहे"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 ऐवजी हे जाहीर केल्याने $2, पण $3. जर तुम्ही मागील पाच वर्षांत कोणत्याही वर्षी ही योजना घेतली होती, तर पुढची पाच वर्षेही ती घेता येणार नाही."),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 ऐवजी हे जाहीर केल्याने $2, पण $3."),
    (r"^Your books show more: " + A + r"\.$", "तुमचे हिशोब जास्त दाखवतात: $1."),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "तुमची खरी कमाई कितीही असो, योजना $1 हा तुमचा नफा मानते; तुम्हाला हवे तर जास्त जाहीर करू शकता."),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 पर्यंत: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 पर्यंत"),
    (r"^(\d+%) in all$", "एकूण $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 पर्यंत"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "उशीर: शेवटची तारीख उलटून गेली आहे, आणि उशिराचे रिटर्न $1 पर्यंत भरता येते, ₹1,000 शुल्कासह, किंवा उत्पन्न ₹5 लाखांपेक्षा जास्त असेल तर ₹5,000 सह"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "हिशोबाच्या वह्या किंवा ऑडिटची गरज नाही, जर तुम्ही किमान $1 जाहीर केले. $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "हिशोबाच्या वह्या किंवा ऑडिटची गरज नाही. $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "जर तुमचे एकूण उत्पन्न $1 पर्यंत आहे, कोणताही अल्पकालीन भांडवली नफा नाही, दोनपेक्षा जास्त घरे नाहीत आणि शेतीचे उत्पन्न $2 पेक्षा जास्त नाही, "
     "तर ITR-4 (सुगम) भरा (इतर अटी $3ITR फॉर्म शोधक$4 तपासतो); नाहीतर ITR-3, $5."),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 लाखांपेक्षा जास्त उलाढाल: $1GST नोंदणी तपासणी$2 ने पाहा की तुम्हाला GST नोंदणी लागते का."),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 लाखांपेक्षा जास्त उलाढाल: मणिपूर, मिझोराम, नागालँड आणि त्रिपुरामध्ये सेवा देणाऱ्या व्यवसायांना ₹10 लाखांपासून GST नोंदणी लागते; $1GST नोंदणी तपासणी$2 ने पाहा."),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 साठी माझा मानलेला नफा $2 आहे. माझा आयकर: $4 करप्रणालीत $3."),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "माझा आयकर: $2 करप्रणालीत $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "दुकान, व्यापार, वर्कशॉप, खाद्यपदार्थांचा गाडा किंवा कंत्राटी काम: व्यवसाय निवडा. तुमचे स्वतःचे ट्रक किंवा टेम्पो: मालवाहू गाड्या निवडा.",
})
