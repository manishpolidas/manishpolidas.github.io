"""Bodo page brx/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="सिनियर सिटिजेन खाजना कैलकुलेटर",
    title=f"सिनियर सिटिजेन खाजना कैलकुलेटर बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="60 बोसोर एबा बांसिन बैसोनि मानसिफोरनि थाखाय: पेन्सन, सुद, SCSS आरो भारायाव मोननै बेबस्थायावबो खाजना, 80TTB, TDS, एडभान्स खाजना आरो 75 बोसोराव रिटार्न फाइल खालामनो नाङै आइन।",
    blurb="60 बोसोर आरो बांसिन: पेन्सन, सुद आरो भारायाव मोननै बेबस्थायावबो खाजना, 80TTB लोगो।",
    h1="सिनियर सिटिजेन खाजना कैलकुलेटर",
    lede="नोंथांनि पेन्सन, सुद, SCSS आरो भारा लिर। मोननै बेबस्थायावबो नोंथांनि खाजना नाय, गोजामआव 80TTB जों मा खमो, TDS माब्ला खावो, "
         "आरो 75 बोसोराव नोंथांहा रिटार्न फाइल खालामनो नांगौ नङा नामा।",
    small=f"गनायनाय जादों {Y} आव जेब्लाबो नोंथांनि बैसो 60 बोसोर एबा बांसिन। भाराखौ 30% नि डिडाकसननि उनाव दिन्थिनाय जादों, मिउनिसिपेल खाजना गैयि। "
          "SCSS नि सुदआ खाजना गोनां आरो 80TTB आव नोंथांनि गुबुन जमानि सुदजों, बेखौल' ₹50,000 नि मोनसे सिमायाव सान खालामो। " + SHORT,
    secs=[("बेयो माबोरै हाबा मावो", [
        "गोजाम हाबा होग्रानिफ्राय मोननाय पेन्सनआ दरमाहा बादि खाजना गोनां, बेनिखायनो बेयाव स्टेन्डार्ड डिडाकसन मोनो: गोदान बेबस्थायाव ₹75,000, गोजामआव ₹50,000, "
        "पेन्सननिख्रुइ बांसिन नङा। एनुइटि (annuity) आरो न-खरनि पेन्सन दरमाहा नङा।",
        "जमानि सुद, SCSS नि सुद आरो भारा (30% खमनानै) स्लेबनि दरजों दाजाबो।",
        "गोदान बेबस्था: जेबो बैसोयाव ₹4 लाख सिम लाथि, आरो रिबेट (rebate) आ ₹12 लाख सिमनि आयखौ खाजना-गैयि खालामो। गोजाम बेबस्था: थाग्रानि थाखाय "
        "60 आव ₹3 लाख आरो 80 आव ₹5 लाख सिम लाथि, जमानि सुदनि ₹50,000 सिम 80TTB, आरो नोंथांनि गुबुन डिडाकसनफोर।",
        "बेपारनि आय गैयाब्ला नोंथां बोसोरफ्रोम रिटार्न फाइल खालामनाय समाव बेबस्था सायखो।"]),
          ("TDS, एडभान्स खाजना आरो रिटार्न", [
        "बेंक, समबाय बेंक एबा पस्ट अफिसआ सिनियर सिटिजेननि सुदआव TDS खावो बै बेंकआव सुदआ बोसोराव ₹1 लाखनिख्रुइ बांसिन जायोब्लाल'। बोसोरनि खाजना लाथि जायोब्ला "
        "बेंक फ्रोमबोआव Form 121 हो (बेयो Form 15G आरो 15H नि सलाव फैदों)।",
        "60 बोसोर एबा बांसिन थाग्रा जायनि बेपार एबा पेसानि आय गैया, बिसोरा एडभान्स खाजना होआ। बाकि खाजनाखौ रिटार्न फाइल खालामनायनि सिगां सेल्फ-एसेसमेन्ट खाजना (self-assessment tax) बादि हो।",
        "75 बोसोर एबा बांसिन थाग्रा जायनि आया पेन्सन आरो पेन्सन होनाय बेंकनि सुदल', बिसोरा बै बेंकआव Form 125 (गोजाम Form 12BBA) होयो आरो "
        "बेंकआ खाजना खावो। बेब्ला रिटार्न फाइल खालामनो नांगौ नङा; रिफान्डनि थाखाय एबा गुबुन आय दंब्ला फाइल खालाम।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS नि सुद लोगो", "60 to 79": "60 निफ्राय 79", "80 or older": "80 एबा बांसिन",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "नोंथांनि सोमोन्दै", "60 to 79, or 80 and over": "60 निफ्राय 79, एबा 80 आरो बांसिन",
    "Only residents get the higher old-regime limit and 80TTB": "गोजाम बेबस्थानि गोजौ सिमा आरो 80TTB थाग्राफोरल' मोनो",
    "Your income for the year": "बोसोरनि नोंथांनि आय",
    "Pension from a former employer": "गोजाम हाबा होग्रानिफ्राय पेन्सन",
    "Taxed as salary; the standard deduction comes off": "दरमाहा बादि खाजना गोनां; स्टेन्डार्ड डिडाकसन खमो",
    "Interest on bank, co-operative bank and post office deposits": "बेंक, समबाय बेंक आरो पस्ट अफिस जमायाव सुद",
    "Savings, fixed and recurring deposits": "सेभिंस एकाउन्ट, फिक्स्ड (FD) आरो रिकारिं (RD) जमा",
    "Senior Citizens Savings Scheme interest": "सिनियर सिटिजेन सेभिंस आसार (SCSS) नि सुद",
    "Taxable; counts for 80TTB with your deposit interest": "खाजना गोनां; नोंथांनि जमानि सुदजों 80TTB आव सान खालामो",
    "Annuity and other income": "एनुइटि (annuity) आरो गुबुन आय",
    "Annuity from an insurer, dividends and the like": "बिमा कम्पानिनिफ्राय एनुइटि, डिभिडेन्ड (dividend) बादि",
    "Rent received a year": "बोसोराव मोननाय भारा", "30% comes off automatically": "30% गावनाथाय खमो",
    "Deductions and other facts": "डिडाकसन आरो गुबुन खौथा", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB बादि",
    "I have business or professional income": "आंनि बेपार एबा पेसानि आय दं",
    "No advance tax exemption then": "बेब्ला एडभान्स खाजनानिफ्राय रेहाइ मोनाखै",
    "My pension and interest are all with the one bank that pays my pension": "आंनि पेन्सन आरो गासै सुद आंनि पेन्सन होनाय मोनसे बेंकआवल' दं",
    "For the 75-and-over no-return rule": "75 आरो बांसिन बैसोयाव रिटार्न फाइल खालामनो नाङै आइननि थाखाय",
    "Can you file Form 15H?": "नोंथां Form 15H होनो हायोमा?",
    "Senior Citizens Savings Scheme": "सिनियर सिटिजेन सेभिंस आसार (SCSS)",
    "Health insurance deduction (80D)": "देहा गाहाम बिमानि डिडाकसन (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "बोसोरनि नोंथांनि पेन्सन, सुद एबा भारा लिर।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 मार्स 2027 आव नोंथांनि बैसो लिर। गोजाम बेबस्थानि गोजौ खाजना-गैयि सिमाया 60 आव जागायो आरो 80 आव फिन बांगोन।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "बे कैलकुलेटरआ बोसोरनि जेबो समाव 60 एबा बांसिन बैसोनि मानसिफोरनि थाखाय। खम बैसोनि खाजना होग्राफोरा आय खाजना कैलकुलेटर बाहाय।",
    "Check the age: it should be your age in years.": "बैसो नायसं: बेयो बोसोराव नोंथांनि बैसो जानांगौ।",
    "Both regimes give the same tax.": "मोननै बेबस्थायावबो खाजना समान।",
    "Non-resident.": "थाग्रा नङा।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "थाग्रा नङै मानसिनि थाखाय गोजौ खाजना-गैयि सिमा गैया, 80TTB गैया, रिबेट (rebate) गैया, बेनिखायनो गोजाम बेबस्थायाव खाजनाया ₹2.5 लाखनिख्रुइ बांसिन आयआव जागायो।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "बोसोरनि नोंथांनि खाजना लाथि, बेनिखायनो सुदआव TDS हाबथानो नोंथां बेंक फ्रोमबोआव Form 121 घोसना (गोजाम Form 15H) होनो हायो।",
    "No advance tax.": "एडभान्स खाजना गैया।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "नोंथां 60 एबा बांसिन बैसोनि थाग्रा आरो नोंथांनि बेपारनि आय गैया, बेनिखायनो बाकि खाजनाखौ रिटार्न फाइल खालामनायनि सिगां खेबसेयाव होनो हायो।",
    "Advance tax applies.": "एडभान्स खाजना लागो।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "बेपार एबा पेसानि आय दंब्ला सिनियर सिटिजेननि रेहाइ मोनाखै, बेनिखायनो TDS नि उनाव बाकि खाजना ₹10,000 एबा बांसिन जायोब्ला किस्तियाव खाजना हो।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "थाग्रा नङै जानायनि थाखाय, TDS नि उनाव बाकि खाजना ₹10,000 एबा बांसिन जायोब्ला किस्तियाव खाजना हो।",
    "You may not need to file a return.": "नोंथांहा रिटार्न फाइल खालामनो नांगौ नङा जानो हायो।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 एबा बांसिन बैसोयाव, पेन्सन आरो सुदल' दंब्ला आरो गासैबो नोंथांनि पेन्सन होनाय मोनसे बेंकआवल' दंब्ला, नोंथां बै बेंकआव Form 125 (बेयो Form 12BBA नि सलाव फैदों) "
        "होनो हायो आरो बेंकआ नोंथांनि खाजना खावो। बांसिन खावनाय खाजनानि रिफान्ड नांगौब्ला एबा गुबुन आय दंब्ला, जेरैबादिबो रिटार्न फाइल खालामनांगोन।",
    "The no-return rule for age 75 and over does not apply yet.": "75 आरो बांसिन बैसोयाव रिटार्न फाइल खालामनो नाङै आइनआ दासिम लागा।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "बेनि थाखाय पेन्सन आरो सुदल' थानांगौ, सुदआ पेन्सन होनाय बेंकनिफ्रायल', आरो भारा, SCSS एबा एनुइटि बादि गुबुन आय थानो नाङा।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "बेनि थाखाय पेन्सन आरो सुदल' थानांगौ, सुदआ पेन्सन होनाय बेंकनिफ्रायल', आरो भारा, SCSS एबा एनुइटि बादि गुबुन आय थानो नाङा। "
        "नोंथांनि पेन्सन आरो सुद मोनसे बेंकआवल' दंब्ला बाकसोआव चिन हो।",
    "Taxed as salary": "दरमाहा बादि खाजना गोनां", "Standard deduction on it": "बेयाव स्टेन्डार्ड डिडाकसन",
    "Bank, co-operative and post office deposit interest": "बेंक, समबाय बेंक आरो पस्ट अफिस जमानि सुद",
    "SCSS interest": "SCSS नि सुद", "No standard deduction": "स्टेन्डार्ड डिडाकसन गैया",
    "Rent after the 30% deduction": "30% डिडाकसननि उनाव भारा",
    "New regime: income taxed at slab rates": "गोदान बेबस्था: स्लेबनि दरजों खाजना लागोनाय आय",
    "New regime: tax with cess": "गोदान बेबस्था: सेस (cess) लोगो खाजना",
    "Old regime: income before deductions": "गोजाम बेबस्था: डिडाकसननि सिगां आय",
    "Less 80TTB": "खमाय: 80TTB", "Less other old-regime deductions": "खमाय: गोजाम बेबस्थानि गुबुन डिडाकसनफोर",
    "80C, 80D and the like": "80C, 80D बादि",
    "Old regime: income taxed at slab rates": "गोजाम बेबस्था: स्लेबनि दरजों खाजना लागोनाय आय",
    "Old regime: tax with cess": "गोजाम बेबस्था: सेस (cess) लोगो खाजना", "The cheaper regime": "खम खाजनानि बेबस्था",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "सुदआव खाजना लागो, TDS खावबोब्लाबो एबा नङाबोब्लाबो; नोंथांनि Form 26AS आरो AIS नायसं। भाराखौ 30% डिडाकसननि उनाव दिन्थिनाय जादों, मिउनिसिपेल खाजना गैयि; "
        "न धारनि सुदनि डिडाकसनखौ गोजाम बेबस्थानि डिडाकसनफोराव दाजाब।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "नोंथांनि खाजना: $2 बेबस्थायाव <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "नोंथांनि खाजना: $2 बेबस्थायाव $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "खाजना गैया: $1 बेबस्थायाव <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "खाजना गैया: $1 बेबस्थायाव ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 बेबस्थाया $2 खम।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "बेंक, समबाय बेंक आरो पस्ट अफिस जमानि नोंथांनि सुदनिफ्राय $1 गोजाम बेबस्थायाव खमायनो हायो$2। एनुइटि आरो गुबुन आयखौ सान खालामाखै।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "जमानि नोंथांनि गासै सुद $1 मोनसे बेंकआवल' दंब्ला, बै बेंकआ बेयाव 10% TDS ($2) खावो मानोना बेयो ₹1 लाखनिख्रुइ बांसिन, नोंथां Form 121 होआखै सिम। "
     "गोबां बेंकनि सुदखौ बेंक फ्रोमबोआव गुबुनै सान खालामो।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "बेंक, पस्ट अफिस एबा समबाय बेंक फ्रोमबोआव सुदआ बोसोराव ₹1 लाख एबा खम थायो सिम, जमानि नोंथांनि $1 नि सुदआव TDS खावा।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "गोदान बेबस्थायाव $1, गोजामआव $2, पेन्सननिख्रुइ बांसिन नङा"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 सिम लाथि; रिबेट (rebate) आ $2 सिमनि आयखौ खाजना-गैयि खालामो"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "जमा आरो SCSS नि सुदनि $1 सिम"),
    (r"^Nil up to " + A + r" for your age$", "नोंथांनि बैसोनि थाखाय $1 सिम लाथि"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 बोसोर बैसोयाव नोंथां $2 नि दलआव दं: गोजाम बेबस्थायाव आयनि गिबि $3 खाजना-गैयि।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 बोसोर बैसोयाव नोंथां $2 नि दलआव दं: गोजाम बेबस्थायाव आयनि गिबि $3 थाग्राफोरनि थाखायल' खाजना-गैयि, बेनिखायनो थाग्रा नङै मानसिफोराव खाजना ₹2.5 लाखनिख्रुइ बांसिनआव जागायो।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "सिनियर सिटिजेन बादि $1 नि थाखाय आंनि खाजना: $3 बेबस्थायाव $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, एन्युइटि एबा भारा",
    "Open if you have any other income":
        "गुबुन आय थाब्ला खुलि",
})
