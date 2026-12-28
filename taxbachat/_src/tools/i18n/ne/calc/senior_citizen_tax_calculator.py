"""Nepali page hi/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ज्येष्ठ नागरिक कर क्याल्कुलेटर",
    title=f"ज्येष्ठ नागरिक कर क्याल्कुलेटर नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="60 वर्ष वा माथिकाका लागि: पेन्सन, ब्याज, SCSS र भाडामा दुवै व्यवस्थामा कर, 80TTB, TDS, अग्रिम कर र 75 वर्षमा रिटर्न नभर्ने नियम।",
    blurb="60 वर्ष र माथि: पेन्सन, ब्याज र भाडामा दुवै व्यवस्थामा कर, 80TTB सहित।",
    h1="ज्येष्ठ नागरिक कर क्याल्कुलेटर",
    lede="आफ्नो पेन्सन, ब्याज, SCSS र भाडा हाल्नुहोस्। दुवै व्यवस्थामा आफ्नो कर हेर्नुहोस्, पुरानोमा 80TTB ले के बचाउँछ, TDS कहिले कट्छ, "
         "र 75 वर्षमा तपाईंले रिटर्न भर्नु नपर्ने हो कि।",
    small=f"यो मानिएको छ कि {Y} मा कुनै पनि बेला तपाईंको उमेर 60 वर्ष वा बढी छ। भाडा 30% को कटौतीपछि देखाइएको छ, नगरपालिका करबिना। "
          "SCSS को ब्याज करयोग्य हुन्छ र 80TTB मा तपाईंका अन्य निक्षेपको ब्याजसँगै, त्यही ₹50,000 को एउटै सीमामा गनिन्छ। " + SHORT,
    secs=[("यो कसरी काम गर्छ", [
        "पुरानो रोजगारदाताबाट पाएको पेन्सन तलबजस्तै करयोग्य हुन्छ, त्यसैले त्यसमा मानक कटौती पाइन्छ: नयाँ व्यवस्थामा ₹75,000, पुरानोमा ₹50,000, "
        "पेन्सनभन्दा बढी होइन। वार्षिकी (annuity) र पारिवारिक पेन्सन तलब होइनन्।",
        "निक्षेपको ब्याज, SCSS को ब्याज र भाडा (30% घटाएर) स्ल्याब दरमा जोडिन्छन्।",
        "नयाँ व्यवस्था: जुनसुकै उमेरमा ₹4 लाखसम्म शून्य, र छुट (rebate) ले ₹12 लाखसम्मको आयलाई करमुक्त बनाउँछ। पुरानो व्यवस्था: बासिन्दाका लागि "
        "60 देखि ₹3 लाख र 80 देखि ₹5 लाखसम्म शून्य, निक्षेपको ब्याजको ₹50,000 सम्म 80TTB, र तपाईंका अन्य कटौती।",
        "व्यवसायको आय छैन भने तपाईं हरेक वर्ष रिटर्न भर्दा व्यवस्था छान्नुहुन्छ।"]),
          ("TDS, अग्रिम कर र रिटर्न", [
        "बैंक, सहकारी बैंक वा हुलाकले ज्येष्ठ नागरिकको ब्याजमा TDS तब मात्र काट्छ जब त्यो बैंकमा ब्याज वर्षमा ₹1 लाखभन्दा माथि पुग्छ। वर्षको कर शून्य छ भने "
        "हरेक बैंकलाई Form 121 दिनुहोस् (यसले Form 15G र 15H को ठाउँ लिएको छ)।",
        "व्यवसाय वा पेसाको आय नभएका 60 वर्ष वा माथिका बासिन्दाले अग्रिम कर तिर्दैनन्। बाँकी कर रिटर्न भर्नुअघि स्व-निर्धारण कर (self-assessment tax) का रूपमा तिर्नुहोस्।",
        "पेन्सन र पेन्सन दिने बैंककै ब्याज मात्र आय भएका 75 वर्ष वा माथिका बासिन्दाले त्यो बैंकलाई Form 125 (पुरानो Form 12BBA) दिन्छन् र "
        "बैंकले कर काटिदिन्छ। त्यसपछि रिटर्न भर्नु अनिवार्य छैन; रिफन्डका लागि वा अन्य आय भए भर्नुहोस्।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS को ब्याजसमेत", "60 to 79": "60 देखि 79", "80 or older": "80 वा बढी",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "तपाईंको बारेमा", "60 to 79, or 80 and over": "60 देखि 79, वा 80 र माथि",
    "Only residents get the higher old-regime limit and 80TTB": "पुरानो व्यवस्थाको माथिल्लो सीमा र 80TTB बासिन्दाले मात्र पाउँछन्",
    "Your income for the year": "वर्षको तपाईंको आय",
    "Pension from a former employer": "पुरानो रोजगारदाताबाट पेन्सन",
    "Taxed as salary; the standard deduction comes off": "तलबजस्तै करयोग्य; मानक कटौती घट्छ",
    "Interest on bank, co-operative bank and post office deposits": "बैंक, सहकारी बैंक र हुलाक निक्षेपमा ब्याज",
    "Savings, fixed and recurring deposits": "बचत खाता, मुद्दती (FD) र आवर्ती (RD) निक्षेप",
    "Senior Citizens Savings Scheme interest": "ज्येष्ठ नागरिक बचत योजना (SCSS) को ब्याज",
    "Taxable; counts for 80TTB with your deposit interest": "करयोग्य; तपाईंका निक्षेपको ब्याजसँगै 80TTB मा गनिन्छ",
    "Annuity and other income": "वार्षिकी (annuity) र अन्य आय",
    "Annuity from an insurer, dividends and the like": "बीमा कम्पनीबाट वार्षिकी, लाभांश (dividend) आदि",
    "Rent received a year": "वर्षमा पाएको भाडा", "30% comes off automatically": "30% आफैँ घट्छ",
    "Deductions and other facts": "कटौती र अन्य कुरा", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB आदि",
    "I have business or professional income": "मेरो व्यवसाय वा पेसाको आय छ",
    "No advance tax exemption then": "त्यसो भए अग्रिम करबाट छुट पाइँदैन",
    "My pension and interest are all with the one bank that pays my pension": "मेरो पेन्सन र सबै ब्याज मेरो पेन्सन दिने एउटै बैंकमा छ",
    "For the 75-and-over no-return rule": "75 र माथिको उमेरमा रिटर्न नभर्ने नियमका लागि",
    "Can you file Form 15H?": "के तपाईं Form 15H दिन सक्नुहुन्छ?",
    "Senior Citizens Savings Scheme": "ज्येष्ठ नागरिक बचत योजना (SCSS)",
    "Health insurance deduction (80D)": "स्वास्थ्य बीमा कटौती (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "वर्षको आफ्नो पेन्सन, ब्याज वा भाडा हाल्नुहोस्।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 मार्च 2027 मा आफ्नो उमेर हाल्नुहोस्। पुरानो व्यवस्थाको माथिल्लो करमुक्त सीमा 60 मा सुरु हुन्छ र 80 मा फेरि बढ्छ।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "यो क्याल्कुलेटर वर्षमा कुनै पनि बेला 60 वा बढी उमेरकाका लागि हो। कम उमेरका करदाताले आयकर क्याल्कुलेटर प्रयोग गर्नुहोस्।",
    "Check the age: it should be your age in years.": "उमेर जाँच्नुहोस्: यो वर्षमा तपाईंको उमेर हुनुपर्छ।",
    "Both regimes give the same tax.": "दुवै व्यवस्थामा कर बराबर छ।",
    "Non-resident.": "गैर-बासिन्दा।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "गैर-बासिन्दाका लागि न माथिल्लो करमुक्त सीमा छ, न 80TTB, न छुट (rebate), त्यसैले पुरानो व्यवस्थामा कर ₹2.5 लाखभन्दा माथिको आयमा सुरु हुन्छ।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "वर्षको तपाईंको कर शून्य छ, त्यसैले ब्याजमा TDS रोक्न तपाईं हरेक बैंकलाई Form 121 घोषणा (पुरानो Form 15H) दिन सक्नुहुन्छ।",
    "No advance tax.": "अग्रिम कर छैन।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "तपाईं 60 वा बढी उमेरका बासिन्दा हुनुहुन्छ र तपाईंको व्यवसायको आय छैन, त्यसैले बाँकी कर रिटर्न भर्नुअघि एकै पटक तिर्न सक्नुहुन्छ।",
    "Advance tax applies.": "अग्रिम कर लागू हुन्छ।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "व्यवसाय वा पेसाको आय हुँदा ज्येष्ठ नागरिकको छुट पाइँदैन, त्यसैले TDS पछि बाँकी कर ₹10,000 वा बढी भए किस्तामा कर तिर्नुहोस्।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "गैर-बासिन्दा भएकाले, TDS पछि बाँकी कर ₹10,000 वा बढी भए किस्तामा कर तिर्नुहोस्।",
    "You may not need to file a return.": "सायद तपाईंले रिटर्न भर्नु पर्दैन।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 वा बढी उमेरमा, पेन्सन र ब्याज मात्र छ र सबै तपाईंको पेन्सन दिने एउटै बैंकमा छ भने, तपाईं त्यो बैंकलाई Form 125 (यसले Form 12BBA को ठाउँ लिएको छ) "
        "दिन सक्नुहुन्छ र बैंकले तपाईंको कर काटिदिन्छ। बढी काटिएको करको रिफन्ड चाहिन्छ वा अन्य आय छ भने, तैपनि रिटर्न भर्नुपर्छ।",
    "The no-return rule for age 75 and over does not apply yet.": "75 र माथिको उमेरमा रिटर्न नभर्ने नियम अहिले लागू हुँदैन।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "यसका लागि पेन्सन र ब्याज मात्र हुनुपर्छ, ब्याज पेन्सन दिने बैंककै, र भाडा, SCSS वा वार्षिकी जस्ता अन्य आय नहुनुपर्छ।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "यसका लागि पेन्सन र ब्याज मात्र हुनुपर्छ, ब्याज पेन्सन दिने बैंककै, र भाडा, SCSS वा वार्षिकी जस्ता अन्य आय नहुनुपर्छ। "
        "तपाईंको पेन्सन र ब्याज एउटै बैंकमा छन् भने बक्समा चिन्ह लगाउनुहोस्।",
    "Taxed as salary": "तलबजस्तै करयोग्य", "Standard deduction on it": "त्यसमा मानक कटौती",
    "Bank, co-operative and post office deposit interest": "बैंक, सहकारी बैंक र हुलाक निक्षेपको ब्याज",
    "SCSS interest": "SCSS को ब्याज", "No standard deduction": "कुनै मानक कटौती छैन",
    "Rent after the 30% deduction": "30% कटौतीपछिको भाडा",
    "New regime: income taxed at slab rates": "नयाँ व्यवस्था: स्ल्याब दरमा कर लाग्ने आय",
    "New regime: tax with cess": "नयाँ व्यवस्था: उपकर (cess) सहित कर",
    "Old regime: income before deductions": "पुरानो व्यवस्था: कटौतीअघिको आय",
    "Less 80TTB": "घटाउ: 80TTB", "Less other old-regime deductions": "घटाउ: पुरानो व्यवस्थाका अन्य कटौती",
    "80C, 80D and the like": "80C, 80D आदि",
    "Old regime: income taxed at slab rates": "पुरानो व्यवस्था: स्ल्याब दरमा कर लाग्ने आय",
    "Old regime: tax with cess": "पुरानो व्यवस्था: उपकर (cess) सहित कर", "The cheaper regime": "सस्तो व्यवस्था",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "TDS काटियोस् वा नकाटियोस्, ब्याजमा कर लाग्छ; आफ्नो Form 26AS र AIS जाँच्नुहोस्। भाडा 30% कटौतीपछि देखाइएको छ, नगरपालिका करबिना; "
        "घर ऋणको ब्याजको कटौती पुरानो व्यवस्थाका कटौतीमा जोड्नुहोस्।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "तपाईंको कर: $2 व्यवस्थामा <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "तपाईंको कर: $2 व्यवस्थामा $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "कुनै कर छैन: $1 व्यवस्थामा <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "कुनै कर छैन: $1 व्यवस्थामा ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 व्यवस्था $2 सस्तो छ।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "बैंक, सहकारी बैंक र हुलाक निक्षेपको तपाईंको ब्याजमध्ये $1 पुरानो व्यवस्थामा घटाउन सकिन्छ$2। वार्षिकी र अन्य आय गनिँदैनन्।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "निक्षेपको तपाईंको पूरै ब्याज $1 एउटै बैंकमा छ भने, त्यो बैंकले त्यसमा 10% TDS ($2) काट्छ किनकि यो ₹1 लाखभन्दा बढी छ, जबसम्म तपाईं Form 121 दिनुहुन्न। "
     "धेरै बैंकको ब्याज हरेक बैंकमा छुट्टै गनिन्छ।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "हरेक बैंक, हुलाक वा सहकारी बैंकमा ब्याज वर्षमा ₹1 लाख वा कम रहुन्जेल, निक्षेपको तपाईंको $1 को ब्याजमा TDS कट्दैन।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "नयाँ व्यवस्थामा $1, पुरानोमा $2, पेन्सनभन्दा बढी होइन"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 सम्म शून्य; छुट (rebate) ले $2 सम्मको आयलाई करमुक्त बनाउँछ"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "निक्षेप र SCSS को ब्याजको $1 सम्म"),
    (r"^Nil up to " + A + r" for your age$", "तपाईंको उमेरका लागि $1 सम्म शून्य"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 वर्षको उमेरमा तपाईं $2 समूहमा हुनुहुन्छ: पुरानो व्यवस्थामा आयको पहिलो $3 करमुक्त हुन्छ।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 वर्षको उमेरमा तपाईं $2 समूहमा हुनुहुन्छ: पुरानो व्यवस्थामा आयको पहिलो $3 बासिन्दाका लागि मात्र करमुक्त हुन्छ, त्यसैले गैर-बासिन्दामा कर ₹2.5 लाखभन्दा माथि सुरु हुन्छ।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "ज्येष्ठ नागरिकका रूपमा $1 का लागि मेरो कर: $3 व्यवस्थामा $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, एन्युइटी वा भाडा",
    "Open if you have any other income":
        "अन्य कुनै आय भए खोल्नुहोस्",
})
