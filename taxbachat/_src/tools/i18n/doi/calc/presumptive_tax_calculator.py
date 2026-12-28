"""Dogri page doi/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="अनुमानित टैक्स (presumptive tax) कैलकुलेटर",
    title=f"अनुमानित टैक्स कैलकुलेटर: 44AD, 44ADA, 44AE, डोगरी च, {Y} | {C.SITE_NAME}",
    desc="निक्के कारोबार, पेशे जां माल गड्डियें दी प्राप्तियां पाओ: 44AD, 44ADA जां 44AE च मन्नेआ गेआ मुनाफा, दौनें व्यवस्थाएं च टैक्स ते असली मुनाफे थमां तुलना।",
    blurb="44AD, 44ADA जां 44AE च मन्नेआ गेआ मुनाफा ते दौनें व्यवस्थाएं च टैक्स।",
    h1="अनुमानित टैक्स (presumptive tax) कैलकुलेटर",
    lede="निक्के कारोबारी, सूचीबद्ध पेशेवर ते 10 तगर माल गड्डियें दे मालिक खाते-बही रक्खने दी बजाए अपनी प्राप्तियें दे इक तय हिस्से पर टैक्स "
         "भरी सकदे न। अपनी प्राप्तियां पाओ ते दिक्खो जे कानून किन्ना मुनाफा मनदा ऐ, दौनें व्यवस्थाएं च तुंदा टैक्स किन्ना ऐ, ते "
         "केह् असली मुनाफा घोषित करने च घट्ट टैक्स लग्गग।",
    small=f"इक व्यक्ति (individual) आस्तै, टैक्स साल {Y} दी प्राप्तियें कन्नै। कारोबार दा घाटा तनखाह थमां नेईं घटाया गेआ ऐ। " + SHORT,
    secs=[("अनुमानित टैक्स कियां कम्म करदा ऐ", [
        "खाते-बही थमां मुनाफा कड्ढने दी बजाए तुस प्राप्तियें दा इक तय हिस्सा मुनाफा घोषित करदे ओ: कारोबार च 6% जां 8%, पेशे च 50%, "
        "जां हर माल गड्डी आस्तै हर म्हीने इक तय रकम। खर्च ते मूल्यह्रास (depreciation) पैह्लें गै मन्ने होए न।",
        "कारोबार: बैंक, UPI जां कार्ड थमां आई रकम दा 6% ते बाकी (नकद) दा 8%। सीमा ₹2 करोड़, जां ₹3 करोड़ जेकर नकद 5% जां घट्ट होऐ।",
        "पेशा (डॉक्टर, वकील, इंजीनियर, आर्किटेक्ट, अकाउंटेंट वगैरह): प्राप्तियें दा 50%। सीमा ₹50 लाख, जां ₹75 लाख जेकर नकद 5% जां घट्ट होऐ।",
        "माल गड्डियां: 12,000 किलो थमां भारी गड्डी आस्तै हर टन हर म्हीने ₹1,000, बाकी हर गड्डी आस्तै हर म्हीने ₹7,500। साल च कदें बी 10 शा मता नेईं होन।",
        "एह् मुनाफा तुंदे तनखाह ते दूई आमदनी च जुड़ियै स्लैब दरें पर टैक्स जोग ऐ। इन्कम टैक्स अधिनियम, 2025 च त्रौनें योजनां हून धारा 58 च न।"]),
          ("ध्यान रक्खो", [
        "कारोबार जां पेशे पर अनुमानित टैक्स आह्ले पूरा अग्रिम टैक्स 15 मार्च 2027 तगर इक बारी च भरी सकदे न; माल गड्डियें आह्ले चार किस्तें च भरदे न।",
        "मन्ने गे मुनाफे शा घट्ट घोषित करो ते कुल आमदनी मूल छूट शा उप्पर होऐ, तां खाते-बही ते टैक्स ऑडिट (tax audit) जरूरी ऐ (धारा 58(3))।",
        "कारोबार दी आमदनी कन्नै तुस नमीं व्यवस्था च रौंह्दे ओ, जदूं तगर बेल्लै सिर भरे रिटर्न च परानी नेईं चुनो; नमीं च लौटना सिर्फ इक बारी होई सकदा ऐ।",
        "अनिवासी (non-resident) कारोबार ते पेशे दी योजना नेईं लेई सकदे; LLP ते कंपनियां बी नेईं।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "मन्ने गे मुनाफे", "your actual profit": "तुंदे असली मुनाफे",
    "not change your tax": "तुंदा टैक्स नेईं बदलग", "5% or less": "5% जां घट्ट", "more than 5%": "5% शा मता",
    "business": "कारोबार", "profession": "पेशे", "goods vehicles": "माल गड्डियें", ", salary": ", तनखाह", ", other income": ", दूई आमदनी",
}

E = {
    # shared by the three pages
    "Tax with cess": "उपकर (cess) समेत टैक्स", "new regime": "नमीं व्यवस्था", "old regime": "परानी व्यवस्था",
    "Step": "कदम", "How": "कियां", "Share": "हिस्सा", "All of it": "पूरा", "Advance tax": "अग्रिम टैक्स",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "तुंदा कम्म", "What you do": "तुस केह् करदे ओ",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "पेशा: डॉक्टर, वकील, इंजीनियर, आर्किटेक्ट, अकाउंटेंट, तकनीकी सलाहकार, इंटीरियर डेकोरेटर, IT पेशेवर, फिल्म कलाकार, कंपनी सचिव",
    "Business": "कारोबार", "Profession": "पेशा", "Vehicles": "माल गड्डियां",
    "Receipts for tax year 2026-27": "टैक्स साल 2026-27 दी प्राप्तियां",
    "Received by bank, UPI or card": "बैंक, UPI जां कार्ड थमां मिलेआ",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "बैंक ट्रांसफर, UPI, कार्ड ते अकाउंट-पेयी चेक, जेह्ड़ा साल च जां रिटर्न दी आखरी तरीक तगर मिले",
    "Received in cash": "नकद मिलेआ",
    "Cash, and cheques or drafts that aren’t account payee": "नकद, ते ऐसे चेक जां ड्राफ्ट जेह्ड़ा अकाउंट-पेयी नेईं न",
    "Your goods vehicles": "तुंदी माल गड्डियां",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ट्रक, टेम्पो ते दूई माल गड्डियां जेह्ड़ा तुंदी न, जां जिनेंगी तुस कराए जां लीज पर दिंदे ओ। टैक्सी जां बसां नेईं।",
    "Vehicle": "गड्डी", "Type": "किस्म", "Weight": "वजन", "Profit taken": "मन्नेआ गेआ मुनाफा",
    "Gross vehicle weight on the registration certificate": "पंजीकरण प्रमाणपत्र (RC) पर लिखेआ कुल वाहन वजन",
    "Over 12,000 kg": "12,000 किलो शा मता", "12,000 kg or less": "12,000 किलो जां घट्ट",
    "Gross vehicle weight in tonnes": "कुल वाहन वजन, टन च",
    "Heavy vehicles only, for example 16.2": "सिर्फ भारी गड्डियें आस्तै, जियां 16.2",
    "Months you owned it in 2026-27": "2026-27 च किन्ने म्हीने एह् तुंदी रेही",
    "A part of a month counts as a whole month": "म्हीने दा किश हिस्सा बी पूरा म्हीना गिनेआ जंदा ऐ",
    "Add a vehicle": "गड्डी जोड़ो",
    "Your actual profit": "तुंदा असली मुनाफा",
    "Profit from your books, if you keep them": "तुंदी खाते-बही थमां मुनाफा, जेकर तुस रखदे ओ",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "प्राप्तियां घटा असली कारोबारी खर्च। घाटा माइनस च पाओ। नेईं पता होऐ तां खाल्ली छोड़ो",
    "Your other income, deductions and tax paid": "तुंदी दूई आमदनी, कटौतियां ते भरेआ होआ टैक्स",
    "Salary for the year": "साल दी तनखाह",
    "Gross salary, before the standard deduction": "कुल तनखाह, मानक कटौती शा पैह्लें",
    "Interest, rent after its 30% deduction, and the rest": "ब्याज, 30% कटौती दे बाद कराया, ते बाकी",
    "Deductions, old regime only": "कटौतियां, सिर्फ परानी व्यवस्था",
    "80C, 80D and the rest": "80C, 80D ते बाकी",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D ते बाकी (हून धारा 123 थमां 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "पैह्लें गै भरेआ TDS ते अग्रिम टैक्स",
    "From your AIS or Form 26AS": "अपने AIS जां Form 26AS थमां",
    "Do you need a tax audit?": "केह् तुसें गी टैक्स ऑडिट (tax audit) चाहिदा?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "हर माल गड्डी जोड़ो: उसदी किस्म, उसदा वजन ते 2026-27 च किन्ने म्हीने ओह् तुंदी रेही।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 दा अपना टर्नओवर पाओ: बैंक, UPI जां कार्ड थमां किन्ना आया, ते नकद किन्ना।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 दी अपनी फीस पाओ: बैंक, UPI जां कार्ड थमां किन्नी आई, ते नकद किन्नी।",
    "Limit for presumptive tax": "अनुमानित टैक्स: सीमा", "Presumptive profit": "मन्नेआ गेआ मुनाफा", "No turnover limit for goods vehicles": "माल गड्डियें आस्तै टर्नओवर दी कोई सीमा नेईं",
    "Up to 12 tonnes": "12 टन तगर", "Up to 10 vehicles at any time.": "कुसै बी समां 10 गड्डियें तगर।",
    "Not a heavy vehicle.": "भारी गड्डी नेईं।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 टन जां घट्ट कुल वजन आह्ली गड्डी हर म्हीने ₹7,500 पर मन्नी जंदी ऐ, इस करी उऐ लैता गेआ ऐ।",
    "A year has 12 months, so months above 12 are left out.": "साल च 12 म्हीने होंदे न, इस करी 12 शा उप्पर दे म्हीने छोड़ी दित्ते गे न।",
    "Turnover": "टर्नओवर", "Gross receipts": "कुल प्राप्तियां",
    "6% of what came in by bank, UPI or card": "बैंक, UPI जां कार्ड थमां आई रकम दा 6%",
    "8% of what came in cash": "नकद आई रकम दा 8%", "The two added together": "दौनें दा जोड़ी",
    "Presumptive tax isn’t open to you": "अनुमानित टैक्स (presumptive tax) तुंदे आस्तै उपलब्ध नेईं",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "कारोबार जां पेशे दी योजनां सिर्फ निवासियें आस्तै न; अनिवासी खाते-बही दे असली मुनाफे पर टैक्स भरदे न।",
    "Keep books instead.": "इसदे बजाय खाते-बही रक्खो।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "तुंदा मुनाफा उऐ ऐ जेह्ड़ा तुंदे खाते दसदे न। कुसै CA थमां पुच्छो जे केह् तुसें गी टैक्स ऑडिट (tax audit) बी चाहिदा।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "तुंदा मुनाफा उऐ ऐ जेह्ड़ा तुंदे खाते दसदे न। टर्नओवर ₹1 करोड़ शा मता होऐ तां टैक्स ऑडिट (tax audit) जरूरी ऐ, जां ₹10 करोड़ शा मता, "
        "जेकर नकद प्राप्तियां ते नकद भुगतान दौनें 5% जां घट्ट होन: टैक्स ऑडिट जांच थमां दिक्खो।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "तुंदा मुनाफा उऐ ऐ जेह्ड़ा तुंदे खाते दसदे न, ते ₹50 लाख शा मता प्राप्तियें पर टैक्स ऑडिट (tax audit) जरूरी ऐ।",
    "Enter your actual profit to see the tax on it.": "उस पर टैक्स दिक्खने आस्तै अपना असली मुनाफा पाओ।",
    "TDS and advance tax paid": "भरेआ होआ TDS ते अग्रिम टैक्स", "Advance tax still to pay": "अजें भरना बाकी अग्रिम टैक्स",
    "Tax still to pay, no advance tax needed": "भरना बाकी टैक्स, अग्रिम टैक्स दी लोड़ नेईं",
    "Less TDS and advance tax paid": "घटा: भरेआ होआ TDS ते अग्रिम टैक्स",
    "Advance tax to pay": "भरने आह्ला अग्रिम टैक्स", "Left to pay with your return": "रिटर्न कन्नै भरना बाकी",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "अनुमानित टैक्स पर एह् 15 मार्च 2027 तगर देय हा; कमी पर ब्याज लग्गी सकदा ऐ",
    "All by 15 March 2027 on presumptive tax": "अनुमानित टैक्स पर पूरा 15 मार्च 2027 तगर",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 जून, सितंबर, दिसंबर ते मार्च तगर 15%, 45%, 75% ते 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 शा घट्ट, इस करी अग्रिम टैक्स नेईं",
    "TDS is more than the tax": "TDS टैक्स शा मता ऐ",
    "The old regime costs less.": "परानी व्यवस्था सस्ती ऐ।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "कारोबार दी आमदनी कन्नै तुस नमीं व्यवस्था च रौंह्दे ओ, जदूं तगर आखरी तरीक तगर भरे रिटर्न च परानी व्यवस्था नेईं चुनो (पराने नियमें च Form 10-IEA; "
        "हून एह् चुनाव रिटर्न च गै होंदा ऐ), ते नमीं व्यवस्था च तुस सिर्फ इक बारी परती सकदे ओ।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "चिरें भरे अग्रिम टैक्स पर 1% ब्याज लगदा ऐ; 31 मार्च दे बाद भुगतान होने तगर हर म्हीने 1% लगदा ऐ।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "गड्डी $1"),
    (r"^Vehicle (\d+), heavy$", "गड्डी $1, भारी"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "गड्डी $1, भारी, $2 टन"),
    (r"^Vehicle (\d+), not heavy$", "गड्डी $1, भारी नेईं"),
    (r"^([\d.]+) tonnes$", "$1 टन"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 टन × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "गड्डी $1 $2 च किन्ने म्हीने तुंदी रेही, ओह् पाओ।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "गड्डी $1 दा कुल वाहन वजन टन च पाओ।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "एह् योजना सिर्फ उंदे आस्तै ऐ जिंदे कोल साल च हर समां 10 जां घट्ट गड्डियां होन। एह् $1 गड्डियां ठीक न, जेकर इक कन्नै कदें 10 शा मता नेईं रेहियां।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "तुसें $1 माल गड्डियां लिखीं। एह् योजना सिर्फ उंदे आस्तै ऐ जिंदे कोल साल च कुसै बी समां 10 जां घट्ट गड्डियां होन, इस करी इक कन्नै 10 शा मता रेहियां तां एह् उपलब्ध नेईं।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "इस च नकद $1 ऐ, $2, इस करी सीमा $3 ऐ"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 दा 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "तुंदा टर्नओवर $1 ऐ, जेह्ड़ा $2 दी सीमा शा मता ऐ।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "तुंदा टर्नओवर $1 ऐ, जेह्ड़ा $2 दी सीमा शा मता ऐ; एह् सीमा इस करी लागू ऐ कीजे 5% शा मता रकम नकद आई।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "तुंदी प्राप्तियां $1 न, जेह्ड़ा $2 दी सीमा शा मता न।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "तुंदी प्राप्तियां $1 न, जेह्ड़ा $2 दी सीमा शा मता न; एह् सीमा इस करी लागू ऐ कीजे 5% शा मता रकम नकद आई।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 आस्तै अनुमानित टैक्स (presumptive tax) मेरे आस्तै उपलब्ध नेईं।"),
    (r"^Your tax: <em>" + A + r"</em>$", "तुंदा टैक्स: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "तुंदा टैक्स: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 पर, $3 व्यवस्था च, जेह्ड़ा $5 व्यवस्था थमां $4 घट्ट ऐ।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 पर, दौनें व्यवस्थाएं च बराबर।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 पर। कुसै बी व्यवस्था च टैक्स नेईं।"),
    (r"^Tax, (new|old) regime$", "टैक्स, $1 व्यवस्था"),
    (r"^Tax in the (new|old) regime$", "$1 व्यवस्था च टैक्स"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "तुंदे $1 दा मुनाफा$2$3, स्लैब दरें पर"),
    (r"^Your books show less: " + A + r"\.$", "तुंदे खाते घट्ट दसदे न: $1।"),
    (r"^cut your tax by " + A + r"$", "तुंदा टैक्स $1 घटी जाग"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "तुसें गी खाते-बही रक्खनी होग ते टैक्स ऑडिट (tax audit) कराना होग, कीजे तुंदी कुल आमदनी $1 ऐ, जेह्ड़ा $2 दी मूल छूट शा मता ऐ (धारा 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "तुसें गी खाते-बही रक्खनी होग; ऑडिट नेईं, कीजे तुंदी कुल आमदनी $1 दी मूल छूट दे अंदर ऐ"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 दी थाह्र एह् घोषित करने थमां $2, पर $3। जेकर तुसें पिछले पंज सालें च कुसै साल एह् योजना लैती ही, तां अगले पंज साल बी इसगी नेईं लेई सकगे।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 दी थाह्र एह् घोषित करने थमां $2, पर $3।"),
    (r"^Your books show more: " + A + r"\.$", "तुंदे खाते मता दसदे न: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "तुंदी असली कमाई जेह्ड़ा बी होऐ, योजना $1 गी तुंदा मुनाफा मनदी ऐ; तुस चाहो तां मता घोषित करी सकदे ओ।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 तगर: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 तगर"),
    (r"^(\d+%) in all$", "कुल $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 तगर"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "चिरें: आखरी तरीक बीती चुकी ऐ, ते चिरें रिटर्न $1 तगर भरेआ जाई सकदा ऐ, ₹1,000 दे शुल्क कन्नै, जां आमदनी ₹5 लाख शा मता होऐ तां ₹5,000 कन्नै"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "खाते-बही जां ऑडिट दी लोड़ नेईं, शर्त एह् ऐ जे तुस घट्टोघट्ट $1 घोषित करो। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "खाते-बही जां ऑडिट दी लोड़ नेईं। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "जेकर तुंदी कुल आमदनी $1 तगर ऐ, कोई अल्पकालिक पूंजीगत लाभ नेईं ऐ, दो शा मता मकान नेईं न ते खेती दी आमदनी $2 शा मता नेईं ऐ, "
     "तां ITR-4 (सुगम) भरो (बाकी शर्तां $3ITR फॉर्म खोजक$4 जांचदा ऐ); नेईं तां ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 लाख शा मता टर्नओवर: $1GST पंजीकरण जांच$2 थमां दिक्खो जे केह् तुसें गी GST पंजीकरण चाहिदा।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 लाख शा मता टर्नओवर: मणिपुर, मिजोरम, नागालैंड ते त्रिपुरा च सेवां देने आह्ले कारोबार गी ₹10 लाख थमां GST पंजीकरण चाहिदा; $1GST पंजीकरण जांच$2 थमां दिक्खो।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 आस्तै मेरा मन्नेआ गेआ मुनाफा $2 ऐ। मेरा इन्कम टैक्स: $4 व्यवस्था च $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "मेरा इन्कम टैक्स: $2 व्यवस्था च $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "दुकान, वपार, वर्कशॉप, खाने-पीने दी रेहड़ी जां ठेके दा कम्म: कारोबार चुनो। तुंदे अपने ट्रक जां टेम्पो: माल गड्डियां चुनो।",
})
