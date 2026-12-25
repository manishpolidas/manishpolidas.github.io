"""Dogri page doi/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RS
from tools.partner_pay import RULE as R

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def _inr(n):
    s = str(int(n))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        g = []
        while len(h) > 2:
            g.insert(0, h[-2:])
            h = h[:-2]
        if h:
            g.insert(0, h)
        s = ",".join(g) + "," + t
    return "₹" + s


_d = entity()
_E, _CESS = _d["E"], _d["cess"]
_F, _C, _C2 = _E["firm"], _E["company"], _E["company200"]
_FIRM_R, _C2_R = _pc(_F["rate"]), _pc(_C2["rate"])
_C2_ALL = _pc(round(_C2["rate"] * (1 + _C2["sur"][0][1]) * (1 + _CESS), 6))

PAGE = dict(
    name="प्रोप्राइटर, फर्म जां कंपनी: टैक्स दी तुलना",
    title=f"प्रोप्राइटर, फर्म जां कंपनी: टैक्स दी तुलना, {Y} | {C.SITE_NAME}",
    desc=f"इक गै कारोबारी मुनाफे पर {Y} दा इन्कम टैक्स दिक्खो: अकेले मालिक, साझेदारी फर्म जां LLP, ते निजी कंपनी दे रूपै च, मालिकें दे "
         "पैसा कड्ढने दा टैक्स मलाइयै।",
    blurb="इक गै कारोबारी मुनाफे पर अकेले मालिक, साझेदारी फर्म जां LLP, ते निक्की निजी कंपनी दा टैक्स, मालिकें दे पैसा कड्ढने दे टैक्स समेत।",
    h1="प्रोप्राइटर, फर्म जां कंपनी: टैक्स दी तुलना",
    lede=f"इक साल दा कारोबारी मुनाफा पाओ। टैक्स साल {Y} दा टैक्स दिक्खो: जेकर तुस इसगी आपूं अकेले मालिक (sole proprietor) दे रूपै च चलाओ, "
         "साझेदारी फर्म जां LLP दे रूपै च, जां निक्की निजी कंपनी दे रूपै च, मालिकें दे पैसा कड्ढने पर लग्गने आह्ला टैक्स मलाइयै। सिर्फ टैक्स "
         "गिनेआ गेआ ऐ, हर ढांचे दे दूए खर्च नेईं।",
    small="एह् जानकारी ऐ, सलाह् नेईं; इन्कम टैक्स विभाग जां कोई सरकारी संस्था नेईं। सिर्फ इन्कम टैक्स गिनेआ गेआ ऐ: अनुपालन, ऑडिट, हिसाब-किताब ते "
          "देनदारी (liability) नेईं। हर मालिक निवासी व्यक्ति मन्नेआ गेआ ऐ, बराबर हिस्से ते इक जनेही दूई आमदनी कन्नै, ते हर मालिक सस्ती "
          "व्यवस्था चुनदा ऐ। कारोबार दा ढांचा चुनने जां बदलने शा पैह्लें चार्टर्ड अकाउंटेंट थमां मिलन। " + SHORT,
    secs=[("हर ढांचे दा हिसाब कियां लगदा ऐ", [
        "अकेला मालिक: पूरा मुनाफा तुंदी कारोबारी आमदनी ऐ, सस्ती व्यवस्था च तुंदी स्लैब दरें पर। टर्नओवर अनुमानित टैक्स योजना "
        "(presumptive scheme) च औंदा होऐ ते उसदा मुनाफा (टर्नओवर दा 6% जां 8%, पेशे दी प्राप्तियें दा 50%) तुंदे असली मुनाफे शा घट्ट "
        "होऐ, तां ओह् आंकड़ा बी दस्सेआ जंदा ऐ।",
        f"फर्म जां LLP: फर्म पूंजी पर ब्याज ({R['intMax']}% तगर) ते कम्म करने आह्ले साझेदारें दी तनखाह धारा 35(e) दी सीमा तगर घटांदी ऐ: "
        f"बुक प्रॉफिट दे पैह्लें {_inr(R['slab'])} पर {_inr(R['floor'])} जां {R['pct1']}%, जेह्ड़ा मता होऐ, ते बाकी दा {R['pct2']}%। "
        f"फर्म बची रकम पर {_FIRM_R} (ते उपकर) भरदी ऐ; साझेदार तनखाह ते ब्याज पर अपनी स्लैब दरें पर (धारा 26(2)(g)); मुनाफे च "
        "उंदा हिस्सा टैक्स-मुक्त ऐ (अनुसूची III, क्रम 2)।",
        f"कंपनी: कंपनी निदेशकें दी तनखाह घटांदी ऐ ते बाकी पर धारा 200 दे तहत {_C2_R} (उपकर ते अधिभार मलाइयै {_C2_ALL}) भरदी ऐ, जां "
        "सामान्य दर, जेकर घट्ट होऐ। उसदे टैक्स दे बाद बचेआ पैसा लाभांश (dividend) दे रूपै च बंडदा ऐ जां कंपनी च रौंह्दा ऐ। निदेशक तनखाह "
        "(मानक कटौती दे बाद) ते लाभांश पर अपनी स्लैब दरें पर टैक्स भरदे न। तुस तनखाह नेईं पाओ तां बिना तनखाह थमां पूरे मुनाफे तगर, 1% दे "
        "कदमें च हर बंटवारा आजमाया जंदा ऐ।",
        "तुलना: कुल रकम कारोबार पर टैक्स ते उसदी वजह थमां मालिकें पर लग्गा अतिरिक्त टैक्स ऐ। कंपनी च रक्खेआ पैसा सिर्फ इक बारी करी चुका ऐ, "
        "इस करी उसगी बक्खरा दस्सेआ जंदा ऐ: बांटने पर ते टैक्स लग्गग।"]),
          ("ते केह् जानो", [
        "एह् सिर्फ इन्कम टैक्स दी तुलना ऐ। पंजीकरण, कंपनी जां LLP दी सालाना फाइलिंग ते ऑडिट, हिसाब-किताब दी फीस, GST ते LLP जां कंपनी थमां "
        "मिलने आह्ली सीमित देनदारी इस च नेईं न, ते अक्सर टैक्स दे फर्क शा मता मायने रखदी न।",
        f"कंपनी हमेशां सस्ती नेईं: {_C2_ALL} दी दर सिर्फ कंपनी च रक्खे पैसे पर ऐ। लाभांश दे रूपै च बांटने पर शेयरधारक उस पर फ्ही "
        "स्लैब दर थमां टैक्स भरदा ऐ (धारा 92(2)(a))।",
        "शेयरधारक निदेशक दी तनखाह कम्म दे हिसाब थमां उचित होना चाहिदा। संबंधित व्यक्ति गी दित्ता भुगतान टैक्स निर्धारण अधिकारी गी मता लग्गे तां "
        "ओह् नेईं घटदा (धारा 36(2), परानी 40A(2))।",
        "धारा 200 दा विकल्प इक बारी लैने दे बाद वापस नेईं होंदा, ते कंपनी इसदे आस्तै मते सारे खास कटौतियां छोड़दी ऐ। फर्म ते कंपनी "
        "दी दरां वित्त अधिनियम, 2026 थमां न।",
        "LLP पर इन्कम टैक्स फर्म आंह्गर गै लगदा ऐ। कारोबार दी अनुमानित टैक्स योजना LLP आस्तै नेईं ऐ; एह् कैलकुलेटर उसगी सिर्फ अकेले मालिक "
        "आस्तै दसदा ऐ।",
        "सिर्फ टैक्स आस्तै ढांचा नेईं बदलो: बदलने दे अपने खर्च ते टैक्स-परिणाम न। इसगी पैह्ली नजर मन्नो ते आंकड़े चार्टर्ड अकाउंटेंट दे "
        "कोल लेई जाओ।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Dogri)
    "Sole proprietor": "अकेले मालिक (sole proprietor)", "Sole proprietor (presumptive)": "अकेले मालिक (अनुमानित टैक्स)",
    "Firm or LLP": "फर्म जां LLP", "Private company": "निजी कंपनी",
    "sole proprietor": "अकेले मालिक", "sole proprietor (presumptive)": "अकेले मालिक (अनुमानित टैक्स)",
    "firm or LLP": "फर्म जां LLP", "firm or llp": "फर्म जां LLP", "private company": "निजी कंपनी",
    "Receipts": "प्राप्तियां",
    " with surcharge and marginal relief": " अधिभार (surcharge) ते मार्जिनल राहत कन्नै",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "कारोबार", "Profit a year, before paying the owners": "साल दा मुनाफा, मालिकें गी भुगतान शा पैह्लें",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "प्राप्तियां घटा कारोबारी खर्च, मालिकें गी कुसै तनखाह, साझेदारें दे भुगतान जां ब्याज शा पैह्लें",
    "How many owners": "किन्ने मालिक",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "फर्म च कम्म करने आह्ले साझेदार, जां कंपनी दे शेयर रक्खने आह्ले निदेशक। अकेले मालिक दा कारोबार हमेशां इक दा होंदा ऐ।",
    "Each owner’s own position": "हर मालिक दी अपनी स्थिति", "Each owner’s other income": "हर मालिक दी दूई आमदनी",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "ब्याज, 30% कटौती दे बाद कराया वगैरह। हर मालिक आस्तै इक जनेही मन्नी गेई",
    "Each owner’s deductions, old regime only": "हर मालिक दी कटौतियां, सिर्फ परानी व्यवस्था च",
    "Presumptive tax for the sole proprietor": "अकेले मालिक आस्तै अनुमानित टैक्स (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "वैकल्पिक: अनुमानित टैक्स योजना दिक्खने आस्तै (परानी 44AD ते 44ADA)",
    "What the business does": "कारोबार केह् करदा ऐ",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "पेशा: सूची आह्ले पेशे, जियां डॉक्टर, वकील, इंजीनियर, आर्किटेक्ट, अकाउंटेंट ते तकनीकी सलाहकार",
    "Turnover or gross receipts": "टर्नओवर जां कुल प्राप्तियां", "Of which received in cash": "इस च नकद मिलेआ",
    "The firm or LLP": "फर्म जां LLP", "Optional: partners’ pay and interest": "वैकल्पिक: साझेदारें दा भुगतान ते ब्याज",
    "Pay to working partners, all of them": "कम्म करने आह्ले सारे साझेदारें दा भुगतान",
    "Leave blank to use the most the firm can deduct": "फर्म जिन्ना मते शा मता घटाई सकदी ऐ, ओह् लैने आस्तै खाल्ली छोड़ो",
    "Partners’ capital, all of them": "सारे साझेदारें दी पूंजी", "For interest on capital": "पूंजी पर ब्याज आस्तै",
    "Interest on capital, % a year": "पूंजी पर ब्याज, % सालाना",
    "The company": "कंपनी", "Optional: salary, dividend or keep it in": "वैकल्पिक: तनखाह, लाभांश जां कंपनी च गै रक्खो",
    "Salary to directors, all of them, a year": "सारे निदेशकें दी तनखाह, सालाना",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "तनखाह ते लाभांश दा हर बंटवारा अजमाइयै सारें शा घट्ट टैक्स आह्ला लैने आस्तै खाल्ली छोड़ो",
    "Profit left after the company’s tax": "कंपनी दे टैक्स दे बाद बचेआ मुनाफा",
    "Paid out as dividend": "लाभांश (dividend) दे रूपै च बंडेआ", "Kept in the company": "कंपनी च रक्खेआ",
    "Partner salary and interest a firm can deduct": "फर्म किन्ना साझेदार तनखाह ते ब्याज घटाई सकदी ऐ",
    "Presumptive tax calculator": "अनुमानित टैक्स कैलकुलेटर", "Dividend tax calculator": "लाभांश टैक्स कैलकुलेटर",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "मालिकें गी भुगतान शा पैह्लें, साल दा कारोबारी मुनाफा पाओ। एह् मुनाफे पर टैक्स दी तुलना करदा ऐ, इस करी शून्य शा मता रकम पाओ।",
    "Sole proprietor": "अकेला मालिक", "Firm or LLP": "फर्म जां LLP", "Private company": "निजी कंपनी",
    "Business income": "कारोबार दी आमदनी", "Money with you": "तुंदे कोल पैसा",
    "Firm’s tax": "फर्म दा टैक्स", "Partners’ tax": "साझेदारें दा टैक्स", "Money with partners": "साझेदारें कोल पैसा",
    "Company’s tax": "कंपनी दा टैक्स", "Directors’ tax": "निदेशकें दा टैक्स", "Money with directors": "निदेशकें कोल पैसा",
    "Profit": "मुनाफा", "Owners": "मालिक",
    "Sole proprietor, on actual profit": "अकेला मालिक, असली मुनाफे पर", "Sole proprietor, presumptive": "अकेला मालिक, अनुमानित टैक्स",
    "Firm or LLP, firm and partners together": "फर्म जां LLP, फर्म ते साझेदार मलाइयै",
    "Private company, company and directors together": "निजी कंपनी, कंपनी ते निदेशक मलाइयै",
    "Kept in the company, taxed once": "कंपनी च रक्खेआ, इक बारी टैक्स लग्गा",
    "Your turnover is less than your profit. Check the two figures.": "तुंदा टर्नओवर तुंदे मुनाफे शा घट्ट ऐ। दौनें आंकड़े जांचो।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>इक मालिक दी फर्म नेईं होंदी।</b> साझेदारी च घट्टोघट्ट दो साझेदार चाहिदा। उसगी दिक्खने आस्तै 2 जां मता मालिक पाओ।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "सिर्फ इन्कम टैक्स गिनेआ गेआ ऐ। पंजीकरण, सालाना फाइलिंग, ऑडिट, हिसाब-किताब दी फीस, GST ते देनदारी नेईं गिने गे, ते अक्सर उऐ फैसला तय करदे न।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "एह् जानकारी ऐ, सलाह् नेईं; एह् इन्कम टैक्स विभाग नेईं ऐ। दरां: वित्त अधिनियम, 2026 ते इन्कम टैक्स अधिनियम, 2025 दी धारा 200।",
    "Sole proprietor: business income": "अकेला मालिक: कारोबार दी आमदनी", "The whole profit, taxed to one owner": "पूरा मुनाफा, इक मालिक पर टैक्स",
    "Sole proprietor: tax": "अकेला मालिक: टैक्स",
    "Sole proprietor, presumptive: profit taken": "अकेला मालिक, अनुमानित टैक्स: मन्नेआ गेआ मुनाफा",
    "6% of receipts by bank or UPI, 8% of cash": "बैंक जां UPI थमां मिली प्राप्तियें दा 6%, नकद दा 8%",
    "50% of gross receipts": "कुल प्राप्तियें दा 50%", "Sole proprietor, presumptive: tax": "अकेला मालिक, अनुमानित टैक्स: टैक्स",
    "Firm: interest on capital": "फर्म: पूंजी पर ब्याज", "Firm: book profit": "फर्म: बुक प्रॉफिट", "Profit less interest": "मुनाफा घटा ब्याज",
    "Firm: limit on partners’ pay": "फर्म: साझेदारें दे भुगतान दी सीमा", "Firm: partners’ pay deducted": "फर्म: घटाया गेआ साझेदारें दा भुगतान",
    "The most it can deduct, up to the book profit": "मते शा मता जिन्ना घटाई सकदी ऐ, बुक प्रॉफिट तगर",
    "What you entered, up to the limit": "जेह्ड़ा तुसें पाया, सीमा तगर", "Firm: taxable profit": "फर्म: टैक्स जोग मुनाफा",
    "Book profit less partners’ pay": "बुक प्रॉफिट घटा साझेदारें दा भुगतान", "Firm: tax": "फर्म: टैक्स",
    "Partners: tax on pay and interest": "साझेदार: भुगतान ते ब्याज पर टैक्स", "Partners: share of profit": "साझेदार: मुनाफे च हिस्सा",
    "Tax-free in their hands": "उंदे हत्थ च टैक्स-मुक्त",
    "Company: directors’ salary": "कंपनी: निदेशकें दी तनखाह", "The split with the least tax, of every 1% step": "1% दे हर कदम च थमां सारें शा घट्ट टैक्स आह्ला बंटवारा",
    "What you entered": "जेह्ड़ा तुसें पाया", "Company: taxable profit": "कंपनी: टैक्स जोग मुनाफा", "Profit less salary": "मुनाफा घटा तनखाह",
    "Company: tax": "कंपनी: टैक्स", "Normal rate with cess": "सामान्य दर, उपकर समेत",
    "Company: tax at the normal rate, for comparison": "कंपनी: सामान्य दर पर टैक्स, तुलना आस्तै",
    "Company: profit kept after its tax": "कंपनी: टैक्स दे बाद रक्खेआ मुनाफा", "Not paid out this year": "इस साल नेईं बंडेआ",
    "Company: dividend paid out": "कंपनी: बंडेआ गेआ लाभांश", "All the profit left after its tax": "कंपनी दे टैक्स दे बाद बचेआ सारा मुनाफा",
    "Directors: tax on salary and dividend": "निदेशक: तनखाह ते लाभांश पर टैक्स",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 मार्च $1 गी उमर"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "पूरा, टैक्स साल $1 आस्तै"),
    (r"^The firm can deduct up to (\d+)% simple$", "फर्म $1% तगर साधारण ब्याज घटाई सकदी ऐ"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "सारें शा घट्ट टैक्स $1 दे रूपै च: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 दे रूपै च टैक्स: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 दे मुनाफे पर, $2 थमां साल च $1 घट्ट।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>अनुमानित टैक्स योजना नेईं मिलदी।</b> $2 दा $1 योजना दी $3 दी सीमा शा मता ऐ।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>इत्थें अनुमानित टैक्स थमां फायदा नेईं।</b> योजना तुंदा मुनाफा घट्टोघट्ट $1 मनदी ऐ, जेह्ड़ा तुंदे $2 शा मता ऐ। इस कन्नै घट्ट दस्सने आस्तै "
     "हिसाब-किताब दी कताबां (books of account) चाहिदा, ते शायद ऑडिट बी।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>कंपनी $1 अपने कोल रखदी ऐ।</b> हून तगर उसदा टैक्स $2 ऐ, पर उस पैसे पर सिर्फ इक बारी टैक्स लग्गा ऐ: लाभांश दे रूपै च बांटने पर शेयरधारक "
     "उस पर अपनी स्लैब दरें थमां टैक्स भरगे। इस करी इत्थें कंपनी गी क्रम च नेईं रक्खेआ गेआ।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>निदेशकें दी तनखाह उचित होना चाहिदा।</b> हर इक दा $1 घटने जोग मन्नेआ गेआ ऐ; टैक्स निर्धारण अधिकारी (Assessing Officer) गी संबंधित व्यक्ति "
     "दा भुगतान कम्म दे हिसाब शा मता लग्गे, तां मता हिस्सा नेईं घटदा (धारा 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "अकेले मालिक दा कारोबार इक व्यक्ति दा होंदा ऐ, इस करी उसदा आंकड़ा पूरे मुनाफे पर इक व्यक्ति दा टैक्स ऐ। फर्म जां कंपनी थमां फर्क दा इक हिस्सा "
     "मुनाफे दा $1 मालिकें च बंटना ऐ।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "पूंजी पर $1 दा ब्याज मुनाफे शा मता ऐ; सिर्फ $2 दित्ता होआ मन्नेआ गेआ ऐ।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "साल च $1% शा उप्पर दा ब्याज फर्म नेईं घटाई सकदी, इस करी $2% लैता गेआ ऐ।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "साझेदारें दा $1 दा भुगतान $2 दी सीमा शा मता ऐ: फर्म $3 घटांदी ऐ, ते बाकी पर फर्म च टैक्स लगदा ऐ।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "साझेदारें दे भुगतान दे बाद फर्म गी $1 दा घाटा ऐ: इस साल उस पर कोई टैक्स नेईं; घाटा अग्गें लैता जाई सकदा ऐ।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 दी तनखाह मुनाफे शा मता ऐ; $2 लैता गेआ ऐ, इस करी कंपनी दा कोई टैक्स जोग मुनाफा नेईं।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "स्लैब दरां, $1, सिर्फ दूई आमदनी पर टैक्स दे उप्पर"),
    (r"^Slab rates, " + _RG + r"$", "स्लैब दरां, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 जां बुक प्रॉफिट दा $2%, जेह्ड़ा मता होऐ"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 जां $3 दा $2%, जेह्ड़ा मता होऐ, ते बाकी दा $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, उपकर समेत"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (हर इक पर $3 दा टैक्स, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "धारा 200: $1%, $2% दे एकमुश्त अधिभार ते उपकर कन्नै"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 तगर दे टर्नओवर पर $1%, उपकर समेत"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (हर इक: तनखाह $3, लाभांश $4, $5)"),
]
