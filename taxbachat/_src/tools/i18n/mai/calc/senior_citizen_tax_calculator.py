"""Maithili page mai/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="वरिष्ठ नागरिक कर कैलकुलेटर",
    title=f"वरिष्ठ नागरिक कर कैलकुलेटर मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="60 साल वा ऊपरक लोकक लेल: पेंशन, सूद, SCSS आ भाड़ा पर दुनू व्यवस्थामे कर, 80TTB, TDS, अग्रिम कर आ 75 साल पर रिटर्न नहि भरबाक नियम।",
    blurb="60 साल आ ऊपर: पेंशन, सूद आ भाड़ा पर दुनू व्यवस्थामे कर, 80TTB क संग।",
    h1="वरिष्ठ नागरिक कर कैलकुलेटर",
    lede="अपन पेंशन, सूद, SCSS आ भाड़ा भरू। दुनू व्यवस्थामे अपन कर देखू, पुरानमे 80TTB सँ की बचैत अछि, TDS कहिया कटैत अछि, आ की 75 साल पर अहाँकेँ रिटर्न भरबाक जरूरति नहि।",
    small=f"मानि क' चलल गेल अछि जे {Y} मे कोनो समय अहाँक उमेर 60 साल वा बेसी अछि। भाड़ा 30% क कटौतीक बाद देखाओल गेल अछि, नगरपालिका करक बिना। SCSS क सूद करयोग्य अछि आ 80TTB मे अहाँक आन जमाक सूदक संग, ओही ₹50,000 क एक सीमामे गनल जाइत अछि। " + SHORT,
    secs=[("ई कोना काज करैत अछि", [
        "पुरान नियोक्तासँ भेटल पेंशन दरमाहा जकाँ करयोग्य अछि, तेँ ओहि पर मानक कटौती भेटैत अछि: नव व्यवस्थामे ₹75,000, पुरानमे ₹50,000, पेंशनसँ बेसी नहि। वार्षिकी (annuity) आ पारिवारिक पेंशन दरमाहा नहि अछि।",
        "जमाक सूद, SCSS क सूद आ भाड़ा (30% घटा क') स्लैब दर पर जुड़ैत अछि।",
        "नव व्यवस्था: कोनो उमेरमे ₹4 लाख धरि शून्य, आ छूट (rebate) ₹12 लाख धरिक आय केँ कर-मुक्त क' दैत अछि। पुरान व्यवस्था: निवासी लेल 60 सँ ₹3 लाख आ 80 सँ ₹5 लाख धरि शून्य, जमाक सूदक ₹50,000 धरि 80TTB, आ अहाँक आन कटौती।",
        "कारोबारक आय नहि हो तँ अहाँ सभ साल रिटर्न भरैत काल व्यवस्था चुनैत छी।"]),
          ("TDS, अग्रिम कर आ रिटर्न", [
        "बैंक, सहकारी बैंक वा डाकघर वरिष्ठ नागरिकक सूद पर TDS तखने कटैत अछि जखन ओहि बैंकमे सूद सालमे ₹1 लाखसँ ऊपर जाय। सालक कर शून्य हो तँ प्रत्येक बैंक केँ Form 121 दिअ (ई Form 15G आ 15H क जगह लेलक अछि)।",
        "60 साल वा ऊपरक निवासी जिनकर कोनो कारोबार वा पेशाक आय नहि छनि, अग्रिम कर नहि भरैत छथि। बाँकी कर रिटर्न भरबासँ पहिने स्व-निर्धारण कर (self-assessment tax) क रूपमे भरू।",
        "75 साल वा ऊपरक निवासी जिनकर आय मात्र पेंशन आ ओही बैंकक सूद छनि जे पेंशन दैत अछि, ओहि बैंक केँ Form 125 (पुरान Form 12BBA) दैत छथि आ बैंक कर काटि लैत अछि। तखन रिटर्न भरब जरूरी नहि; रिफंडक लेल वा आन आय हो तँ भरू।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS क सूद सहित", "60 to 79": "60 सँ 79", "80 or older": "80 वा बेसी",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "अहाँक बारेमे", "60 to 79, or 80 and over": "60 सँ 79, वा 80 आ ऊपर",
    "Only residents get the higher old-regime limit and 80TTB": "पुरान व्यवस्थाक ऊँच सीमा आ 80TTB मात्र निवासी केँ भेटैत अछि",
    "Your income for the year": "सालक अहाँक आय",
    "Pension from a former employer": "पुरान नियोक्तासँ पेंशन",
    "Taxed as salary; the standard deduction comes off": "दरमाहा जकाँ करयोग्य; मानक कटौती घटैत अछि",
    "Interest on bank, co-operative bank and post office deposits": "बैंक, सहकारी बैंक आ डाकघर जमा पर सूद",
    "Savings, fixed and recurring deposits": "बचत खाता, सावधि (FD) आ आवर्ती (RD) जमा",
    "Senior Citizens Savings Scheme interest": "वरिष्ठ नागरिक बचत योजना (SCSS) क सूद",
    "Taxable; counts for 80TTB with your deposit interest": "करयोग्य; अहाँक जमाक सूदक संग 80TTB मे गनल जाइत अछि",
    "Annuity and other income": "वार्षिकी (annuity) आ आन आय",
    "Annuity from an insurer, dividends and the like": "बीमा कंपनीसँ वार्षिकी, लाभांश (dividend) आदि",
    "Rent received a year": "सालमे भेटल भाड़ा", "30% comes off automatically": "30% अपनहि घटि जाइत अछि",
    "Deductions and other facts": "कटौती आ आन बात", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB आदि",
    "I have business or professional income": "हमर कारोबार वा पेशाक आय अछि",
    "No advance tax exemption then": "तखन अग्रिम करसँ छूट नहि भेटैत अछि",
    "My pension and interest are all with the one bank that pays my pension": "हमर पेंशन आ सभटा सूद ओही एक बैंकमे अछि जे हमर पेंशन दैत अछि",
    "For the 75-and-over no-return rule": "75 आ ऊपरक उमेरमे रिटर्न नहि भरबाक नियमक लेल",
    "Can you file Form 15H?": "की अहाँ Form 15H द' सकैत छी?",
    "Senior Citizens Savings Scheme": "वरिष्ठ नागरिक बचत योजना (SCSS)",
    "Health insurance deduction (80D)": "स्वास्थ्य बीमा कटौती (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "सालक अपन पेंशन, सूद वा भाड़ा भरू।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 मार्च 2027 केँ अपन उमेर भरू। पुरान व्यवस्थाक ऊँच कर-मुक्त सीमा 60 पर शुरू होइत अछि आ 80 पर फेर बढ़ैत अछि।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "ई कैलकुलेटर हुनका लेल अछि जे सालमे कोनो समय 60 वा बेसी उमेरक छथि। कम उमेरक करदाता आयकर कैलकुलेटर उपयोग करथि।",
    "Check the age: it should be your age in years.": "उमेर जाँचू: ई सालमे अहाँक उमेर होबाक चाही।",
    "Both regimes give the same tax.": "दुनू व्यवस्थामे कर बराबर अछि।",
    "Non-resident.": "अनिवासी।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "अनिवासी लेल ने ऊँच कर-मुक्त सीमा अछि, ने 80TTB, ने छूट (rebate), तेँ पुरान व्यवस्थामे कर ₹2.5 लाखसँ ऊपरक आय पर शुरू होइत अछि।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "सालक अहाँक कर शून्य अछि, तेँ सूद पर TDS रोकबाक लेल अहाँ प्रत्येक बैंक केँ Form 121 घोषणा (पुरान Form 15H) द' सकैत छी।",
    "No advance tax.": "अग्रिम कर नहि।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "अहाँ 60 वा बेसी उमेरक निवासी छी आ अहाँक कोनो कारोबारी आय नहि अछि, तेँ बकाया कर रिटर्न भरबासँ पहिने एके बेरमे भरि सकैत छी।",
    "Advance tax applies.": "अग्रिम कर लागू अछि।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "कारोबार वा पेशाक आय भेला पर वरिष्ठ नागरिक बला छूट नहि भेटैत अछि, तेँ TDS क बाद बाँचल कर ₹10,000 वा बेसी हो तँ किस्तमे कर भरू।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "अनिवासी होबाक कारणे, TDS क बाद बाँचल कर ₹10,000 वा बेसी हो तँ किस्तमे कर भरू।",
    "You may not need to file a return.": "शाइत अहाँकेँ रिटर्न भरबाक जरूरति नहि।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 वा बेसी उमेरमे, जँ मात्र पेंशन आ सूद अछि आ सभ ओही एक बैंकमे अछि जे अहाँक पेंशन दैत अछि, तँ अहाँ ओहि बैंक केँ Form 125 (ई Form 12BBA क जगह लेलक अछि) द' सकैत छी आ बैंक अहाँक कर काटि लैत अछि। बेसी कटल करक रिफंड चाही वा आन आय अछि, तँ तैयो रिटर्न भरय पड़त।",
    "The no-return rule for age 75 and over does not apply yet.": "75 आ ऊपरक उमेरमे रिटर्न नहि भरबाक नियम एखन लागू नहि होइत अछि।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "एकरा लेल मात्र पेंशन आ सूद होबाक चाही, सूद ओही बैंकसँ जे अहाँक पेंशन दैत अछि, आ भाड़ा, SCSS वा वार्षिकी सन कोनो आन आय नहि।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "एकरा लेल मात्र पेंशन आ सूद होबाक चाही, सूद ओही बैंकसँ जे अहाँक पेंशन दैत अछि, आ भाड़ा, SCSS वा वार्षिकी सन कोनो आन आय नहि। जँ अहाँक पेंशन आ सूद एके बैंकमे अछि तँ बॉक्स पर निशान लगाउ।",
    "Taxed as salary": "दरमाहा जकाँ करयोग्य", "Standard deduction on it": "ओहि पर मानक कटौती",
    "Bank, co-operative and post office deposit interest": "बैंक, सहकारी बैंक आ डाकघर जमाक सूद",
    "SCSS interest": "SCSS क सूद", "No standard deduction": "कोनो मानक कटौती नहि",
    "Rent after the 30% deduction": "30% कटौतीक बाद भाड़ा",
    "New regime: income taxed at slab rates": "नव व्यवस्था: स्लैब दर पर कर लागय बला आय",
    "New regime: tax with cess": "नव व्यवस्था: उपकर (cess) सहित कर",
    "Old regime: income before deductions": "पुरान व्यवस्था: कटौतीसँ पहिने आय",
    "Less 80TTB": "घटाउ: 80TTB", "Less other old-regime deductions": "घटाउ: पुरान व्यवस्थाक आन कटौती",
    "80C, 80D and the like": "80C, 80D आदि",
    "Old regime: income taxed at slab rates": "पुरान व्यवस्था: स्लैब दर पर कर लागय बला आय",
    "Old regime: tax with cess": "पुरान व्यवस्था: उपकर (cess) सहित कर", "The cheaper regime": "सस्त व्यवस्था",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "सूद पर कर लगैत अछि, चाहे TDS कटल हो वा नहि; अपन Form 26AS आ AIS जाँचू। भाड़ा 30% कटौतीक बाद देखाओल गेल अछि, नगरपालिका करक बिना; गृह ऋणक सूदक कटौती पुरान व्यवस्थाक कटौतीमे जोड़ू।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "अहाँक कर: $2 व्यवस्थामे <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "अहाँक कर: $2 व्यवस्थामे $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "कोनो कर नहि: $1 व्यवस्थामे <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "कोनो कर नहि: $1 व्यवस्थामे ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 व्यवस्था $2 सस्त अछि।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "बैंक, सहकारी बैंक आ डाकघर जमाक अहाँक सूदमेसँ $1 पुरान व्यवस्थामे घटाओल जा सकैत अछि$2। वार्षिकी आ आन आय नहि गनल जाइत अछि।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "जँ जमाक अहाँक पूरा सूद $1 एके बैंकमे अछि, तँ ओ बैंक ओहि पर 10% TDS ($2) कटैत अछि किएक तँ ई ₹1 लाखसँ बेसी अछि, जा धरि अहाँ Form 121 नहि दी। कतेक बैंकक सूद प्रत्येक बैंकमे अलग गनल जाइत अछि।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "जा धरि प्रत्येक बैंक, डाकघर वा सहकारी बैंकमे सूद सालमे ₹1 लाख वा कम रहय, जमाक अहाँक $1 क सूद पर TDS नहि कटैत अछि।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "नव व्यवस्थामे $1, पुरानमे $2, पेंशनसँ बेसी नहि"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 धरि शून्य; छूट (rebate) $2 धरिक आय केँ कर-मुक्त करैत अछि"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "जमा आ SCSS क सूदक $1 धरि"),
    (r"^Nil up to " + A + r" for your age$", "अहाँक उमेरक लेल $1 धरि शून्य"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 सालक उमेरमे अहाँ $2 बला समूहमे छी: पुरान व्यवस्थामे आयक पहिल $3 कर-मुक्त अछि।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 सालक उमेरमे अहाँ $2 बला समूहमे छी: पुरान व्यवस्थामे आयक पहिल $3 मात्र निवासी लेल कर-मुक्त अछि, तेँ अनिवासी पर कर ₹2.5 लाखसँ ऊपर शुरू होइत अछि।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "वरिष्ठ नागरिकक रूपमे $1 लेल हमर कर: $3 व्यवस्थामे $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, एन्युटी वा भाड़ा",
    "Open if you have any other income":
        "कोनो आन आय हो तँ खोलू",
})
