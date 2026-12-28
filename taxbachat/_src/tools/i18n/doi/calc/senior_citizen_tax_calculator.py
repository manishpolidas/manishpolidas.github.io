"""Dogri page doi/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="वरिष्ठ नागरिक टैक्स कैलकुलेटर",
    title=f"वरिष्ठ नागरिक टैक्स कैलकुलेटर डोगरी च, {Y} | {C.SITE_NAME}",
    desc="60 साल जां उप्पर दे लोकें आस्तै: पेंशन, ब्याज, SCSS ते कराए पर दौनें व्यवस्थाएं च टैक्स, 80TTB, TDS, अग्रिम टैक्स ते 75 साल पर रिटर्न नेईं भरने दा नियम।",
    blurb="60 साल ते उप्पर: पेंशन, ब्याज ते कराए पर दौनें व्यवस्थाएं च टैक्स, 80TTB कन्नै।",
    h1="वरिष्ठ नागरिक टैक्स कैलकुलेटर",
    lede="अपनी पेंशन, ब्याज, SCSS ते कराया पाओ। दौनें व्यवस्थाएं च अपना टैक्स दिक्खो, परानी च 80TTB थमां केह् बचदा ऐ, TDS कदूं कटोंदा ऐ, "
         "ते केह् 75 साल पर तुसें गी रिटर्न भरने दी लोड़ नेईं।",
    small=f"मन्नियै चलेआ गेआ ऐ जे {Y} च कुसै बी समां तुंदी उमर 60 साल जां मता ऐ। कराया 30% दी कटौती दे बाद दस्सेआ गेआ ऐ, नगरपालिका टैक्स दे बिना। "
          "SCSS दा ब्याज टैक्स जोग ऐ ते 80TTB च तुंदे दूए जमा दे ब्याज कन्नै, उस्सै ₹50,000 दी इक सीमा च गिनेआ जंदा ऐ। " + SHORT,
    secs=[("एह् कियां कम्म करदा ऐ", [
        "पराने नियोक्ता थमां मिली पेंशन तनखाह आंह्गर टैक्स जोग ऐ, इस करी उस पर मानक कटौती मिलदी ऐ: नमीं व्यवस्था च ₹75,000, परानी च ₹50,000, "
        "पेंशन शा मता नेईं। वार्षिकी (annuity) ते पारिवारिक पेंशन तनखाह नेईं न।",
        "जमा दा ब्याज, SCSS दा ब्याज ते कराया (30% घटाइयै) स्लैब दरें पर जुड़दे न।",
        "नमीं व्यवस्था: कुसै बी उमर च ₹4 लाख तगर शून्य, ते छूट (rebate) ₹12 लाख तगर दी आमदनी गी टैक्स-मुक्त करी दिंदी ऐ। परानी व्यवस्था: निवासियें आस्तै "
        "60 थमां ₹3 लाख ते 80 थमां ₹5 लाख तगर शून्य, जमा दे ब्याज दे ₹50,000 तगर 80TTB, ते तुंदी दूई कटौतियां।",
        "कारोबार दी आमदनी नेईं होऐ तां तुस हर साल रिटर्न भरदे समां व्यवस्था चुनदे ओ।"]),
          ("TDS, अग्रिम टैक्स ते रिटर्न", [
        "बैंक, सहकारी बैंक जां डाकघर वरिष्ठ नागरिक दे ब्याज पर TDS तां गै कट्टदा ऐ जदूं उस बैंक च ब्याज साल च ₹1 लाख शा उप्पर जा। साल दा टैक्स शून्य होऐ तां "
        "हर बैंक गी Form 121 देओ (इसनै Form 15G ते 15H दी थाह्र लैती ऐ)।",
        "60 साल जां उप्पर दे निवासी जिंदी कोई कारोबार जां पेशे दी आमदनी नेईं ऐ, अग्रिम टैक्स नेईं भरदे। बाकी टैक्स रिटर्न भरने शा पैह्लें स्व-निर्धारण टैक्स (self-assessment tax) दे रूपै च भरो।",
        "75 साल जां उप्पर दे निवासी जिंदी आमदनी सिर्फ पेंशन ते उस्सै बैंक दा ब्याज ऐ जेह्ड़ा पेंशन दिंदा ऐ, उस बैंक गी Form 125 (पराना Form 12BBA) दिंदे न ते "
        "बैंक टैक्स कट्टी लैंदा ऐ। तां रिटर्न भरना जरूरी नेईं; रिफंड आस्तै जां दूई आमदनी होऐ तां भरो।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS दे ब्याज समेत", "60 to 79": "60 थमां 79", "80 or older": "80 जां मता",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "तुंदे बारै च", "60 to 79, or 80 and over": "60 थमां 79, जां 80 ते उप्पर",
    "Only residents get the higher old-regime limit and 80TTB": "परानी व्यवस्था दी उच्ची सीमा ते 80TTB सिर्फ निवासियें गी मिलदे न",
    "Your income for the year": "साल दी तुंदी आमदनी",
    "Pension from a former employer": "पराने नियोक्ता थमां पेंशन",
    "Taxed as salary; the standard deduction comes off": "तनखाह आंह्गर टैक्स जोग; मानक कटौती घटदी ऐ",
    "Interest on bank, co-operative bank and post office deposits": "बैंक, सहकारी बैंक ते डाकघर जमा पर ब्याज",
    "Savings, fixed and recurring deposits": "बचत खाता, सावधि (FD) ते आवर्ती (RD) जमा",
    "Senior Citizens Savings Scheme interest": "वरिष्ठ नागरिक बचत योजना (SCSS) दा ब्याज",
    "Taxable; counts for 80TTB with your deposit interest": "टैक्स जोग; तुंदे जमा दे ब्याज कन्नै 80TTB च गिनेआ जंदा ऐ",
    "Annuity and other income": "वार्षिकी (annuity) ते दूई आमदनी",
    "Annuity from an insurer, dividends and the like": "बीमा कंपनी थमां वार्षिकी, लाभांश (dividend) वगैरह",
    "Rent received a year": "साल च मिलेआ कराया", "30% comes off automatically": "30% अपने-तुस घटी जंदा ऐ",
    "Deductions and other facts": "कटौतियां ते दूई गल्लां", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB वगैरह",
    "I have business or professional income": "मेरी कारोबार जां पेशे दी आमदनी ऐ",
    "No advance tax exemption then": "तां अग्रिम टैक्स थमां छूट नेईं मिलदी",
    "My pension and interest are all with the one bank that pays my pension": "मेरी पेंशन ते सारा ब्याज उस्सै इक बैंक च ऐ जेह्ड़ा मेरी पेंशन दिंदा ऐ",
    "For the 75-and-over no-return rule": "75 ते उप्पर दी उमर च रिटर्न नेईं भरने दे नियम आस्तै",
    "Can you file Form 15H?": "केह् तुस Form 15H देई सकदे ओ?",
    "Senior Citizens Savings Scheme": "वरिष्ठ नागरिक बचत योजना (SCSS)",
    "Health insurance deduction (80D)": "स्वास्थ्य बीमा कटौती (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "साल दी अपनी पेंशन, ब्याज जां कराया पाओ।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 मार्च 2027 गी अपनी उमर पाओ। परानी व्यवस्था दी उच्ची टैक्स-मुक्त सीमा 60 पर शुरू होंदी ऐ ते 80 पर फ्ही बधदी ऐ।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "एह् कैलकुलेटर उंदे आस्तै ऐ जेह्ड़ा साल च कुसै बी समां 60 जां मता उमर दे न। घट्ट उमर दे करदाता इन्कम टैक्स कैलकुलेटर इस्तेमाल करो।",
    "Check the age: it should be your age in years.": "उमर जांचो: एह् सालें च तुंदी उमर होनी चाहिदा।",
    "Both regimes give the same tax.": "दौनें व्यवस्थाएं च टैक्स बराबर ऐ।",
    "Non-resident.": "अनिवासी।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "अनिवासी आस्तै नेईं उच्ची टैक्स-मुक्त सीमा ऐ, नेईं 80TTB, नेईं छूट (rebate), इस करी परानी व्यवस्था च टैक्स ₹2.5 लाख शा उप्पर दी आमदनी पर शुरू होंदा ऐ।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "साल दा तुंदा टैक्स शून्य ऐ, इस करी ब्याज पर TDS रोकने आस्तै तुस हर बैंक गी Form 121 घोषणा (पराना Form 15H) देई सकदे ओ।",
    "No advance tax.": "अग्रिम टैक्स नेईं।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "तुस 60 जां मता उमर दे निवासी ओ ते तुंदी कोई कारोबारी आमदनी नेईं ऐ, इस करी बकाया टैक्स रिटर्न भरने शा पैह्लें इक बारी च भरी सकदे न।",
    "Advance tax applies.": "अग्रिम टैक्स लागू ऐ।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "कारोबार जां पेशे दी आमदनी होने पर वरिष्ठ नागरिकें आह्ली छूट नेईं मिलदी, इस करी TDS दे बाद बचेआ टैक्स ₹10,000 जां मता होऐ तां किस्तें च टैक्स भरो।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "अनिवासी होने दे कारण, TDS दे बाद बचेआ टैक्स ₹10,000 जां मता होऐ तां किस्तें च टैक्स भरो।",
    "You may not need to file a return.": "शायद तुसें गी रिटर्न भरने दी लोड़ नेईं।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 जां मता उमर च, जेकर सिर्फ पेंशन ते ब्याज ऐ ते सब उस्सै इक बैंक च ऐ जेह्ड़ा तुंदी पेंशन दिंदा ऐ, तां तुस उस बैंक गी Form 125 (इसनै Form 12BBA दी थाह्र लैती ऐ) "
        "देई सकदे न ते बैंक तुंदा टैक्स कट्टी लैंदा ऐ। मता कटे टैक्स दा रिफंड चाहिदा जां दूई आमदनी ऐ, तां फ्ही बी रिटर्न भरना होग।",
    "The no-return rule for age 75 and over does not apply yet.": "75 ते उप्पर दी उमर च रिटर्न नेईं भरने दा नियम अजें लागू नेईं होंदा।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "इसदे आस्तै सिर्फ पेंशन ते ब्याज होना चाहिदा, ब्याज उस्सै बैंक थमां जेह्ड़ा तुंदी पेंशन दिंदा ऐ, ते कराया, SCSS जां वार्षिकी जनेही कोई दूई आमदनी नेईं।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "इसदे आस्तै सिर्फ पेंशन ते ब्याज होना चाहिदा, ब्याज उस्सै बैंक थमां जेह्ड़ा तुंदी पेंशन दिंदा ऐ, ते कराया, SCSS जां वार्षिकी जनेही कोई दूई आमदनी नेईं। "
        "जेकर तुंदी पेंशन ते ब्याज इक गै बैंक च न तां बॉक्स पर निशान लाओ।",
    "Taxed as salary": "तनखाह आंह्गर टैक्स जोग", "Standard deduction on it": "उस पर मानक कटौती",
    "Bank, co-operative and post office deposit interest": "बैंक, सहकारी बैंक ते डाकघर जमा दा ब्याज",
    "SCSS interest": "SCSS दा ब्याज", "No standard deduction": "कोई मानक कटौती नेईं",
    "Rent after the 30% deduction": "30% कटौती दे बाद कराया",
    "New regime: income taxed at slab rates": "नमीं व्यवस्था: स्लैब दरें पर टैक्स आह्ली आमदनी",
    "New regime: tax with cess": "नमीं व्यवस्था: उपकर (cess) समेत टैक्स",
    "Old regime: income before deductions": "परानी व्यवस्था: कटौतियें शा पैह्लें आमदनी",
    "Less 80TTB": "घटा: 80TTB", "Less other old-regime deductions": "घटा: परानी व्यवस्था दी दूई कटौतियां",
    "80C, 80D and the like": "80C, 80D वगैरह",
    "Old regime: income taxed at slab rates": "परानी व्यवस्था: स्लैब दरें पर टैक्स आह्ली आमदनी",
    "Old regime: tax with cess": "परानी व्यवस्था: उपकर (cess) समेत टैक्स", "The cheaper regime": "सस्ती व्यवस्था",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "ब्याज पर टैक्स लगदा ऐ, चाहे TDS कटेआ होऐ जां नेईं; अपना Form 26AS ते AIS जांचो। कराया 30% कटौती दे बाद दस्सेआ गेआ ऐ, नगरपालिका टैक्स दे बिना; "
        "होम लोन दे ब्याज दी कटौती परानी व्यवस्था दी कटौतियें च जोड़ो।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "तुंदा टैक्स: $2 व्यवस्था च <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "तुंदा टैक्स: $2 व्यवस्था च $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "कोई टैक्स नेईं: $1 व्यवस्था च <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "कोई टैक्स नेईं: $1 व्यवस्था च ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 व्यवस्था $2 सस्ती ऐ।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "बैंक, सहकारी बैंक ते डाकघर जमा दे तुंदे ब्याज च थमां $1 परानी व्यवस्था च घटाया जाई सकदा ऐ$2। वार्षिकी ते दूई आमदनी नेईं गिनी जंदियां।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "जेकर जमा दा तुंदा पूरा ब्याज $1 इक गै बैंक च ऐ, तां ओह् बैंक उस पर 10% TDS ($2) कट्टदा ऐ कीजे एह् ₹1 लाख शा मता ऐ, जदूं तगर तुस Form 121 नेईं देओ। "
     "कई बैंकें दा ब्याज हर बैंक च बक्खरा गिनेआ जंदा ऐ।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "जदूं तगर हर बैंक, डाकघर जां सहकारी बैंक च ब्याज साल च ₹1 लाख जां घट्ट रेह्, जमा दे तुंदे $1 दे ब्याज पर TDS नेईं कटोंदा।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "नमीं व्यवस्था च $1, परानी च $2, पेंशन शा मता नेईं"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 तगर शून्य; छूट (rebate) $2 तगर दी आमदनी गी टैक्स-मुक्त करदी ऐ"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "जमा ते SCSS दे ब्याज दे $1 तगर"),
    (r"^Nil up to " + A + r" for your age$", "तुंदी उमर आस्तै $1 तगर शून्य"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 साल दी उमर च तुस $2 आह्ले समूह च ओ: परानी व्यवस्था च आमदनी दे पैह्लें $3 टैक्स-मुक्त न।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 साल दी उमर च तुस $2 आह्ले समूह च ओ: परानी व्यवस्था च आमदनी दे पैह्लें $3 सिर्फ निवासियें आस्तै टैक्स-मुक्त न, इस करी अनिवासियें पर टैक्स ₹2.5 लाख शा उप्पर शुरू होंदा ऐ।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "वरिष्ठ नागरिक दे रूपै च $1 आस्तै मेरा टैक्स: $3 व्यवस्था च $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, एन्युटी जां कराया",
    "Open if you have any other income":
        "कोई होर आमदनी होऐ तां खोह्‌लो",
})
