"""Hindi page hi/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="वरिष्ठ नागरिक कर कैलकुलेटर",
    title=f"वरिष्ठ नागरिक आयकर कैलकुलेटर हिन्दी में, वित्त वर्ष {Y} | {C.SITE_NAME}",
    desc="60 साल या ऊपर के लोगों के लिए: पेंशन, ब्याज, SCSS और किराये पर दोनों व्यवस्थाओं में कर, 80TTB, TDS, अग्रिम कर और 75 साल पर रिटर्न न भरने का नियम।",
    blurb="60 साल और ऊपर: पेंशन, ब्याज और किराये पर दोनों व्यवस्थाओं में कर, 80TTB के साथ।",
    h1="वरिष्ठ नागरिक कर कैलकुलेटर",
    lede="अपनी पेंशन, ब्याज, SCSS और किराया डालें। दोनों व्यवस्थाओं में अपना कर देखें, पुरानी में 80TTB से क्या बचता है, TDS कब कटता है, "
         "और क्या 75 साल पर आपको रिटर्न भरने की ज़रूरत नहीं।",
    small=f"मानकर चला गया है कि {Y} में किसी भी समय आपकी उम्र 60 साल या ज़्यादा है। किराया 30% की कटौती के बाद दिखाया गया है, नगरपालिका कर के बिना। "
          "SCSS का ब्याज कर योग्य है और 80TTB में आपके दूसरे जमा के ब्याज के साथ, उसी ₹50,000 की एक सीमा में गिना जाता है। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "पुराने नियोक्ता से मिली पेंशन वेतन की तरह कर योग्य है, इसलिए उस पर मानक कटौती मिलती है: नई व्यवस्था में ₹75,000, पुरानी में ₹50,000, "
        "पेंशन से ज़्यादा नहीं। वार्षिकी (annuity) और पारिवारिक पेंशन वेतन नहीं हैं।",
        "जमा का ब्याज, SCSS का ब्याज और किराया (30% घटाकर) स्लैब दरों पर जुड़ते हैं।",
        "नई व्यवस्था: किसी भी उम्र में ₹4 लाख तक शून्य, और छूट (rebate) ₹12 लाख तक की आय को कर-मुक्त कर देती है। पुरानी व्यवस्था: निवासियों के लिए "
        "60 से ₹3 लाख और 80 से ₹5 लाख तक शून्य, जमा के ब्याज के ₹50,000 तक 80TTB, और आपकी दूसरी कटौतियाँ।",
        "कारोबार की आय न हो तो आप हर साल रिटर्न भरते समय व्यवस्था चुनते हैं।"]),
          ("TDS, अग्रिम कर और रिटर्न", [
        "बैंक, सहकारी बैंक या डाकघर वरिष्ठ नागरिक के ब्याज पर TDS तभी काटता है जब उस बैंक में ब्याज साल में ₹1 लाख से ऊपर जाए। साल का कर शून्य हो तो "
        "हर बैंक को Form 121 दें (इसने Form 15G और 15H की जगह ली है)।",
        "60 साल या ऊपर के निवासी जिनकी कोई कारोबार या पेशे की आय नहीं है, अग्रिम कर नहीं भरते। बाक़ी कर रिटर्न भरने से पहले स्व-निर्धारण कर (self-assessment tax) के रूप में भरें।",
        "75 साल या ऊपर के निवासी जिनकी आय सिर्फ़ पेंशन और उसी बैंक का ब्याज है जो पेंशन देता है, उस बैंक को Form 125 (पुराना Form 12BBA) देते हैं और "
        "बैंक कर काट लेता है। तब रिटर्न भरना ज़रूरी नहीं; रिफंड के लिए या दूसरी आय हो तो भरें।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS के ब्याज समेत", "60 to 79": "60 से 79", "80 or older": "80 या ज़्यादा",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "आपके बारे में", "60 to 79, or 80 and over": "60 से 79, या 80 और ऊपर",
    "Only residents get the higher old-regime limit and 80TTB": "पुरानी व्यवस्था की ऊँची सीमा और 80TTB सिर्फ़ निवासियों को मिलते हैं",
    "Your income for the year": "साल की आपकी आय",
    "Pension from a former employer": "पुराने नियोक्ता से पेंशन",
    "Taxed as salary; the standard deduction comes off": "वेतन की तरह कर योग्य; मानक कटौती घटती है",
    "Interest on bank, co-operative bank and post office deposits": "बैंक, सहकारी बैंक और डाकघर जमा पर ब्याज",
    "Savings, fixed and recurring deposits": "बचत खाता, सावधि (FD) और आवर्ती (RD) जमा",
    "Senior Citizens Savings Scheme interest": "वरिष्ठ नागरिक बचत योजना (SCSS) का ब्याज",
    "Taxable; counts for 80TTB with your deposit interest": "कर योग्य; आपके जमा के ब्याज के साथ 80TTB में गिना जाता है",
    "Annuity and other income": "वार्षिकी (annuity) और दूसरी आय",
    "Annuity from an insurer, dividends and the like": "बीमा कंपनी से वार्षिकी, लाभांश (dividend) वग़ैरह",
    "Rent received a year": "साल में मिला किराया", "30% comes off automatically": "30% अपने-आप घट जाता है",
    "Deductions and other facts": "कटौतियाँ और दूसरी बातें", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB वग़ैरह",
    "I have business or professional income": "मेरी कारोबार या पेशे की आय है",
    "No advance tax exemption then": "तब अग्रिम कर से छूट नहीं मिलती",
    "My pension and interest are all with the one bank that pays my pension": "मेरी पेंशन और सारा ब्याज उसी एक बैंक में है जो मेरी पेंशन देता है",
    "For the 75-and-over no-return rule": "75 और ऊपर की उम्र में रिटर्न न भरने के नियम के लिए",
    "Can you file Form 15H?": "क्या आप Form 15H दे सकते हैं?",
    "Senior Citizens Savings Scheme": "वरिष्ठ नागरिक बचत योजना (SCSS)",
    "Health insurance deduction (80D)": "स्वास्थ्य बीमा कटौती (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "साल की अपनी पेंशन, ब्याज या किराया डालें।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 मार्च 2027 को अपनी उम्र डालें। पुरानी व्यवस्था की ऊँची कर-मुक्त सीमा 60 पर शुरू होती है और 80 पर फिर बढ़ती है।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "यह कैलकुलेटर उनके लिए है जो साल में किसी भी समय 60 या ज़्यादा उम्र के हैं। कम उम्र के करदाता आयकर कैलकुलेटर इस्तेमाल करें।",
    "Check the age: it should be your age in years.": "उम्र जाँचें: यह सालों में आपकी उम्र होनी चाहिए।",
    "Both regimes give the same tax.": "दोनों व्यवस्थाओं में कर बराबर है।",
    "Non-resident.": "अनिवासी।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "अनिवासी के लिए न ऊँची कर-मुक्त सीमा है, न 80TTB, न छूट (rebate), इसलिए पुरानी व्यवस्था में कर ₹2.5 लाख से ऊपर की आय पर शुरू होता है।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "साल का आपका कर शून्य है, इसलिए ब्याज पर TDS रोकने के लिए आप हर बैंक को Form 121 घोषणा (पुराना Form 15H) दे सकते हैं।",
    "No advance tax.": "अग्रिम कर नहीं।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "आप 60 या ज़्यादा उम्र के निवासी हैं और आपकी कोई कारोबारी आय नहीं है, इसलिए बकाया कर रिटर्न भरने से पहले एक बार में भर सकते हैं।",
    "Advance tax applies.": "अग्रिम कर लागू है।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "कारोबार या पेशे की आय होने पर वरिष्ठ नागरिकों वाली छूट नहीं मिलती, इसलिए TDS के बाद बचा कर ₹10,000 या ज़्यादा हो तो किस्तों में कर भरें।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "अनिवासी होने के कारण, TDS के बाद बचा कर ₹10,000 या ज़्यादा हो तो किस्तों में कर भरें।",
    "You may not need to file a return.": "शायद आपको रिटर्न भरने की ज़रूरत नहीं।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 या ज़्यादा उम्र में, अगर सिर्फ़ पेंशन और ब्याज है और सब उसी एक बैंक में है जो आपकी पेंशन देता है, तो आप उस बैंक को Form 125 (इसने Form 12BBA की जगह ली है) "
        "दे सकते हैं और बैंक आपका कर काट लेता है। ज़्यादा कटे कर का रिफंड चाहिए या दूसरी आय है, तो फिर भी रिटर्न भरना होगा।",
    "The no-return rule for age 75 and over does not apply yet.": "75 और ऊपर की उम्र में रिटर्न न भरने का नियम अभी लागू नहीं होता।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "इसके लिए सिर्फ़ पेंशन और ब्याज होना चाहिए, ब्याज उसी बैंक से जो आपकी पेंशन देता है, और किराया, SCSS या वार्षिकी जैसी कोई दूसरी आय नहीं।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "इसके लिए सिर्फ़ पेंशन और ब्याज होना चाहिए, ब्याज उसी बैंक से जो आपकी पेंशन देता है, और किराया, SCSS या वार्षिकी जैसी कोई दूसरी आय नहीं। "
        "अगर आपकी पेंशन और ब्याज एक ही बैंक में हैं तो बॉक्स पर निशान लगाएँ।",
    "Taxed as salary": "वेतन की तरह कर योग्य", "Standard deduction on it": "उस पर मानक कटौती",
    "Bank, co-operative and post office deposit interest": "बैंक, सहकारी बैंक और डाकघर जमा का ब्याज",
    "SCSS interest": "SCSS का ब्याज", "No standard deduction": "कोई मानक कटौती नहीं",
    "Rent after the 30% deduction": "30% कटौती के बाद किराया",
    "New regime: income taxed at slab rates": "नई व्यवस्था: स्लैब दरों पर कर वाली आय",
    "New regime: tax with cess": "नई व्यवस्था: उपकर (cess) समेत कर",
    "Old regime: income before deductions": "पुरानी व्यवस्था: कटौतियों से पहले आय",
    "Less 80TTB": "घटा: 80TTB", "Less other old-regime deductions": "घटा: पुरानी व्यवस्था की दूसरी कटौतियाँ",
    "80C, 80D and the like": "80C, 80D वग़ैरह",
    "Old regime: income taxed at slab rates": "पुरानी व्यवस्था: स्लैब दरों पर कर वाली आय",
    "Old regime: tax with cess": "पुरानी व्यवस्था: उपकर (cess) समेत कर", "The cheaper regime": "सस्ती व्यवस्था",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "ब्याज पर कर लगता है, चाहे TDS कटा हो या नहीं; अपना Form 26AS और AIS जाँचें। किराया 30% कटौती के बाद दिखाया गया है, नगरपालिका कर के बिना; "
        "गृह ऋण के ब्याज की कटौती पुरानी व्यवस्था की कटौतियों में जोड़ें।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "आपका कर: $2 व्यवस्था में <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "आपका कर: $2 व्यवस्था में $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "कोई कर नहीं: $1 व्यवस्था में <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "कोई कर नहीं: $1 व्यवस्था में ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 व्यवस्था $2 सस्ती है।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "बैंक, सहकारी बैंक और डाकघर जमा के आपके ब्याज में से $1 पुरानी व्यवस्था में घटाया जा सकता है$2। वार्षिकी और दूसरी आय नहीं गिनी जातीं।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "अगर जमा का आपका पूरा ब्याज $1 एक ही बैंक में है, तो वह बैंक उस पर 10% TDS ($2) काटता है क्योंकि यह ₹1 लाख से ज़्यादा है, जब तक आप Form 121 न दें। "
     "कई बैंकों का ब्याज हर बैंक में अलग गिना जाता है।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "जब तक हर बैंक, डाकघर या सहकारी बैंक में ब्याज साल में ₹1 लाख या कम रहे, जमा के आपके $1 के ब्याज पर TDS नहीं कटता।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "नई व्यवस्था में $1, पुरानी में $2, पेंशन से ज़्यादा नहीं"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 तक शून्य; छूट (rebate) $2 तक की आय को कर-मुक्त करती है"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "जमा और SCSS के ब्याज के $1 तक"),
    (r"^Nil up to " + A + r" for your age$", "आपकी उम्र के लिए $1 तक शून्य"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 साल की उम्र में आप $2 वाले समूह में हैं: पुरानी व्यवस्था में आय के पहले $3 कर-मुक्त हैं।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 साल की उम्र में आप $2 वाले समूह में हैं: पुरानी व्यवस्था में आय के पहले $3 सिर्फ़ निवासियों के लिए कर-मुक्त हैं, इसलिए अनिवासियों पर कर ₹2.5 लाख से ऊपर शुरू होता है।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "वरिष्ठ नागरिक के रूप में $1 के लिए मेरा कर: $3 व्यवस्था में $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, एन्युटी या किराया",
    "Open if you have any other income":
        "कोई और आय हो तो खोलें",
})
