"""Hindi page hi/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.hi.ui import SHORT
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
    name="प्रोप्राइटर, फ़र्म या कंपनी: कर की तुलना",
    title=f"प्रोप्राइटर, फ़र्म या कंपनी: कर की तुलना, {Y} | {C.SITE_NAME}",
    desc=f"एक ही कारोबारी मुनाफ़े पर {Y} का आयकर देखें: अकेले मालिक, साझेदारी फ़र्म या LLP, और निजी कंपनी के रूप में, मालिकों के "
         "पैसा निकालने का कर मिलाकर।",
    blurb="एक ही कारोबारी मुनाफ़े पर अकेले मालिक, साझेदारी फ़र्म या LLP, और छोटी निजी कंपनी का कर, मालिकों के पैसा निकालने के कर समेत।",
    h1="प्रोप्राइटर, फ़र्म या कंपनी: कर की तुलना",
    lede=f"एक साल का कारोबारी मुनाफ़ा डालें। कर वर्ष {Y} का कर देखें: अगर आप इसे ख़ुद अकेले मालिक (sole proprietor) के रूप में चलाएँ, "
         "साझेदारी फ़र्म या LLP के रूप में, या छोटी निजी कंपनी के रूप में, मालिकों के पैसा निकालने पर लगने वाला कर मिलाकर। सिर्फ़ कर "
         "गिना गया है, हर ढाँचे के दूसरे ख़र्च नहीं।",
    small="यह जानकारी है, सलाह नहीं; आयकर विभाग या कोई सरकारी संस्था नहीं। सिर्फ़ आयकर गिना गया है: अनुपालन, ऑडिट, हिसाब-किताब और "
          "देनदारी (liability) नहीं। हर मालिक निवासी व्यक्ति माना गया है, बराबर हिस्से और एक जैसी दूसरी आय के साथ, और हर मालिक सस्ती "
          "व्यवस्था चुनता है। कारोबार का ढाँचा चुनने या बदलने से पहले चार्टर्ड अकाउंटेंट से मिलें। " + SHORT,
    secs=[("हर ढाँचे का हिसाब कैसे लगता है", [
        "अकेला मालिक: पूरा मुनाफ़ा आपकी कारोबारी आय है, सस्ती व्यवस्था में आपकी स्लैब दरों पर। टर्नओवर अनुमानित कर योजना "
        "(presumptive scheme) में आता हो और उसका मुनाफ़ा (टर्नओवर का 6% या 8%, पेशे की प्राप्तियों का 50%) आपके असली मुनाफ़े से कम "
        "हो, तो वह आँकड़ा भी दिखाया जाता है।",
        f"फ़र्म या LLP: फ़र्म पूँजी पर ब्याज ({R['intMax']}% तक) और काम करने वाले साझेदारों का वेतन धारा 35(e) की सीमा तक घटाती है: "
        f"बुक प्रॉफ़िट के पहले {_inr(R['slab'])} पर {_inr(R['floor'])} या {R['pct1']}%, जो ज़्यादा हो, और बाक़ी का {R['pct2']}%। "
        f"फ़र्म बची रकम पर {_FIRM_R} (और उपकर) भरती है; साझेदार वेतन और ब्याज पर अपनी स्लैब दरों पर (धारा 26(2)(g)); मुनाफ़े में "
        "उनका हिस्सा कर-मुक्त है (अनुसूची III, क्रम 2)।",
        f"कंपनी: कंपनी निदेशकों का वेतन घटाती है और बाक़ी पर धारा 200 के तहत {_C2_R} (उपकर और अधिभार मिलाकर {_C2_ALL}) भरती है, या "
        "सामान्य दर, अगर कम हो। उसके कर के बाद बचा पैसा लाभांश (dividend) के रूप में बँटता है या कंपनी में रहता है। निदेशक वेतन "
        "(मानक कटौती के बाद) और लाभांश पर अपनी स्लैब दरों पर कर भरते हैं। आप वेतन न डालें तो बिना वेतन से पूरे मुनाफ़े तक, 1% के "
        "क़दमों में हर बँटवारा आज़माया जाता है।",
        "तुलना: कुल रकम कारोबार पर कर और उसकी वजह से मालिकों पर लगा अतिरिक्त कर है। कंपनी में रखा पैसा सिर्फ़ एक बार कर चुका है, "
        "इसलिए उसे अलग दिखाया जाता है: बाँटने पर और कर लगेगा।"]),
          ("और क्या जानें", [
        "यह सिर्फ़ आयकर की तुलना है। पंजीकरण, कंपनी या LLP की सालाना फ़ाइलिंग और ऑडिट, हिसाब-किताब की फ़ीस, GST और LLP या कंपनी से "
        "मिलने वाली सीमित देनदारी इसमें नहीं हैं, और अक्सर कर के फ़र्क़ से ज़्यादा मायने रखती हैं।",
        f"कंपनी हमेशा सस्ती नहीं: {_C2_ALL} की दर सिर्फ़ कंपनी में रखे पैसे पर है। लाभांश के रूप में बाँटने पर शेयरधारक उस पर फिर "
        "स्लैब दर से कर भरता है (धारा 92(2)(a))।",
        "शेयरधारक निदेशक का वेतन काम के हिसाब से उचित होना चाहिए। संबंधित व्यक्ति को दिया भुगतान कर निर्धारण अधिकारी को ज़्यादा लगे तो "
        "वह नहीं घटता (धारा 36(2), पुरानी 40A(2))।",
        "धारा 200 का विकल्प एक बार लेने के बाद वापस नहीं होता, और कंपनी इसके लिए ज़्यादातर ख़ास कटौतियाँ छोड़ती है। फ़र्म और कंपनी "
        "की दरें वित्त अधिनियम, 2026 से हैं।",
        "LLP पर आयकर फ़र्म की तरह ही लगता है। कारोबार की अनुमानित कर योजना LLP के लिए नहीं है; यह कैलकुलेटर उसे सिर्फ़ अकेले मालिक "
        "के लिए दिखाता है।",
        "सिर्फ़ कर के लिए ढाँचा न बदलें: बदलने के अपने ख़र्च और कर-परिणाम हैं। इसे पहली नज़र मानें और आँकड़े चार्टर्ड अकाउंटेंट के "
        "पास ले जाएँ।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Hindi)
    "Sole proprietor": "अकेले मालिक (sole proprietor)", "Sole proprietor (presumptive)": "अकेले मालिक (अनुमानित कर)",
    "Firm or LLP": "फ़र्म या LLP", "Private company": "निजी कंपनी",
    "sole proprietor": "अकेले मालिक", "sole proprietor (presumptive)": "अकेले मालिक (अनुमानित कर)",
    "firm or LLP": "फ़र्म या LLP", "firm or llp": "फ़र्म या LLP", "private company": "निजी कंपनी",
    "Receipts": "प्राप्तियाँ",
    " with surcharge and marginal relief": " अधिभार (surcharge) और मार्जिनल राहत के साथ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "कारोबार", "Profit a year, before paying the owners": "साल का मुनाफ़ा, मालिकों को भुगतान से पहले",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "प्राप्तियाँ घटा कारोबारी ख़र्च, मालिकों को किसी वेतन, साझेदारों के भुगतान या ब्याज से पहले",
    "How many owners": "कितने मालिक",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "फ़र्म में काम करने वाले साझेदार, या कंपनी के शेयर रखने वाले निदेशक। अकेले मालिक का कारोबार हमेशा एक का होता है।",
    "Each owner’s own position": "हर मालिक की अपनी स्थिति", "Each owner’s other income": "हर मालिक की दूसरी आय",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "ब्याज, 30% कटौती के बाद किराया वग़ैरह। हर मालिक के लिए एक जैसी मानी गई",
    "Each owner’s deductions, old regime only": "हर मालिक की कटौतियाँ, सिर्फ़ पुरानी व्यवस्था में",
    "Presumptive tax for the sole proprietor": "अकेले मालिक के लिए अनुमानित कर (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "वैकल्पिक: अनुमानित कर योजना देखने के लिए (पुरानी 44AD और 44ADA)",
    "What the business does": "कारोबार क्या करता है",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "पेशा: सूची वाले पेशे, जैसे डॉक्टर, वकील, इंजीनियर, आर्किटेक्ट, अकाउंटेंट और तकनीकी सलाहकार",
    "Turnover or gross receipts": "टर्नओवर या कुल प्राप्तियाँ", "Of which received in cash": "इसमें नक़द मिला",
    "The firm or LLP": "फ़र्म या LLP", "Optional: partners’ pay and interest": "वैकल्पिक: साझेदारों का भुगतान और ब्याज",
    "Pay to working partners, all of them": "काम करने वाले सभी साझेदारों का भुगतान",
    "Leave blank to use the most the firm can deduct": "फ़र्म जितना ज़्यादा से ज़्यादा घटा सकती है, वह लेने के लिए खाली छोड़ें",
    "Partners’ capital, all of them": "सभी साझेदारों की पूँजी", "For interest on capital": "पूँजी पर ब्याज के लिए",
    "Interest on capital, % a year": "पूँजी पर ब्याज, % सालाना",
    "The company": "कंपनी", "Optional: salary, dividend or keep it in": "वैकल्पिक: वेतन, लाभांश या कंपनी में ही रखें",
    "Salary to directors, all of them, a year": "सभी निदेशकों का वेतन, सालाना",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "वेतन और लाभांश का हर बँटवारा आज़माकर सबसे कम कर वाला लेने के लिए खाली छोड़ें",
    "Profit left after the company’s tax": "कंपनी के कर के बाद बचा मुनाफ़ा",
    "Paid out as dividend": "लाभांश (dividend) के रूप में बाँटा", "Kept in the company": "कंपनी में रखा",
    "Partner salary and interest a firm can deduct": "फ़र्म कितना साझेदार वेतन और ब्याज घटा सकती है",
    "Presumptive tax calculator": "अनुमानित कर कैलकुलेटर", "Dividend tax calculator": "लाभांश कर कैलकुलेटर",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "मालिकों को भुगतान से पहले, साल का कारोबारी मुनाफ़ा डालें। यह मुनाफ़े पर कर की तुलना करता है, इसलिए शून्य से ज़्यादा रकम डालें।",
    "Sole proprietor": "अकेला मालिक", "Firm or LLP": "फ़र्म या LLP", "Private company": "निजी कंपनी",
    "Business income": "कारोबार की आय", "Money with you": "आपके पास पैसा",
    "Firm’s tax": "फ़र्म का कर", "Partners’ tax": "साझेदारों का कर", "Money with partners": "साझेदारों के पास पैसा",
    "Company’s tax": "कंपनी का कर", "Directors’ tax": "निदेशकों का कर", "Money with directors": "निदेशकों के पास पैसा",
    "Profit": "मुनाफ़ा", "Owners": "मालिक",
    "Sole proprietor, on actual profit": "अकेला मालिक, असली मुनाफ़े पर", "Sole proprietor, presumptive": "अकेला मालिक, अनुमानित कर",
    "Firm or LLP, firm and partners together": "फ़र्म या LLP, फ़र्म और साझेदार मिलाकर",
    "Private company, company and directors together": "निजी कंपनी, कंपनी और निदेशक मिलाकर",
    "Kept in the company, taxed once": "कंपनी में रखा, एक बार कर लगा",
    "Your turnover is less than your profit. Check the two figures.": "आपका टर्नओवर आपके मुनाफ़े से कम है। दोनों आँकड़े जाँचें।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>एक मालिक की फ़र्म नहीं होती।</b> साझेदारी में कम से कम दो साझेदार चाहिए। उसे देखने के लिए 2 या ज़्यादा मालिक डालें।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "सिर्फ़ आयकर गिना गया है। पंजीकरण, सालाना फ़ाइलिंग, ऑडिट, हिसाब-किताब की फ़ीस, GST और देनदारी नहीं गिने गए, और अक्सर वही फ़ैसला तय करते हैं।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "यह जानकारी है, सलाह नहीं; यह आयकर विभाग नहीं है। दरें: वित्त अधिनियम, 2026 और आयकर अधिनियम, 2025 की धारा 200।",
    "Sole proprietor: business income": "अकेला मालिक: कारोबार की आय", "The whole profit, taxed to one owner": "पूरा मुनाफ़ा, एक मालिक पर कर",
    "Sole proprietor: tax": "अकेला मालिक: कर",
    "Sole proprietor, presumptive: profit taken": "अकेला मालिक, अनुमानित कर: माना गया मुनाफ़ा",
    "6% of receipts by bank or UPI, 8% of cash": "बैंक या UPI से मिली प्राप्तियों का 6%, नक़द का 8%",
    "50% of gross receipts": "कुल प्राप्तियों का 50%", "Sole proprietor, presumptive: tax": "अकेला मालिक, अनुमानित कर: कर",
    "Firm: interest on capital": "फ़र्म: पूँजी पर ब्याज", "Firm: book profit": "फ़र्म: बुक प्रॉफ़िट", "Profit less interest": "मुनाफ़ा घटा ब्याज",
    "Firm: limit on partners’ pay": "फ़र्म: साझेदारों के भुगतान की सीमा", "Firm: partners’ pay deducted": "फ़र्म: घटाया गया साझेदारों का भुगतान",
    "The most it can deduct, up to the book profit": "ज़्यादा से ज़्यादा जितना घटा सकती है, बुक प्रॉफ़िट तक",
    "What you entered, up to the limit": "जो आपने डाला, सीमा तक", "Firm: taxable profit": "फ़र्म: कर योग्य मुनाफ़ा",
    "Book profit less partners’ pay": "बुक प्रॉफ़िट घटा साझेदारों का भुगतान", "Firm: tax": "फ़र्म: कर",
    "Partners: tax on pay and interest": "साझेदार: भुगतान और ब्याज पर कर", "Partners: share of profit": "साझेदार: मुनाफ़े में हिस्सा",
    "Tax-free in their hands": "उनके हाथ में कर-मुक्त",
    "Company: directors’ salary": "कंपनी: निदेशकों का वेतन", "The split with the least tax, of every 1% step": "1% के हर क़दम में से सबसे कम कर वाला बँटवारा",
    "What you entered": "जो आपने डाला", "Company: taxable profit": "कंपनी: कर योग्य मुनाफ़ा", "Profit less salary": "मुनाफ़ा घटा वेतन",
    "Company: tax": "कंपनी: कर", "Normal rate with cess": "सामान्य दर, उपकर समेत",
    "Company: tax at the normal rate, for comparison": "कंपनी: सामान्य दर पर कर, तुलना के लिए",
    "Company: profit kept after its tax": "कंपनी: कर के बाद रखा मुनाफ़ा", "Not paid out this year": "इस साल नहीं बाँटा",
    "Company: dividend paid out": "कंपनी: बाँटा गया लाभांश", "All the profit left after its tax": "कंपनी के कर के बाद बचा सारा मुनाफ़ा",
    "Directors: tax on salary and dividend": "निदेशक: वेतन और लाभांश पर कर",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 मार्च $1 को उम्र"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "पूरा, कर वर्ष $1 के लिए"),
    (r"^The firm can deduct up to (\d+)% simple$", "फ़र्म $1% तक साधारण ब्याज घटा सकती है"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "सबसे कम कर $1 के रूप में: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 के रूप में कर: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 के मुनाफ़े पर, $2 से साल में $1 कम।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>अनुमानित कर योजना नहीं मिलती।</b> $2 का $1 योजना की $3 की सीमा से ज़्यादा है।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>यहाँ अनुमानित कर से फ़ायदा नहीं।</b> योजना आपका मुनाफ़ा कम से कम $1 मानती है, जो आपके $2 से ज़्यादा है। इससे कम दिखाने के लिए "
     "हिसाब-किताब की किताबें (books of account) चाहिए, और शायद ऑडिट भी।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>कंपनी $1 अपने पास रखती है।</b> अब तक उसका कर $2 है, पर उस पैसे पर सिर्फ़ एक बार कर लगा है: लाभांश के रूप में बाँटने पर शेयरधारक "
     "उस पर अपनी स्लैब दरों से कर भरेंगे। इसलिए यहाँ कंपनी को क्रम में नहीं रखा गया।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>निदेशकों का वेतन उचित होना चाहिए।</b> हर एक का $1 घटने योग्य माना गया है; कर निर्धारण अधिकारी (Assessing Officer) को संबंधित व्यक्ति "
     "का भुगतान काम के हिसाब से ज़्यादा लगे, तो ज़्यादा हिस्सा नहीं घटता (धारा 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "अकेले मालिक का कारोबार एक व्यक्ति का होता है, इसलिए उसका आँकड़ा पूरे मुनाफ़े पर एक व्यक्ति का कर है। फ़र्म या कंपनी से फ़र्क़ का एक हिस्सा "
     "मुनाफ़े का $1 मालिकों में बँटना है।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "पूँजी पर $1 का ब्याज मुनाफ़े से ज़्यादा है; सिर्फ़ $2 दिया हुआ माना गया है।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "साल में $1% से ऊपर का ब्याज फ़र्म नहीं घटा सकती, इसलिए $2% लिया गया है।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "साझेदारों का $1 का भुगतान $2 की सीमा से ज़्यादा है: फ़र्म $3 घटाती है, और बाक़ी पर फ़र्म में कर लगता है।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "साझेदारों के भुगतान के बाद फ़र्म को $1 का घाटा है: इस साल उस पर कोई कर नहीं; घाटा आगे ले जाया जा सकता है।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 का वेतन मुनाफ़े से ज़्यादा है; $2 लिया गया है, इसलिए कंपनी का कोई कर योग्य मुनाफ़ा नहीं।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "स्लैब दरें, $1, सिर्फ़ दूसरी आय पर कर के ऊपर"),
    (r"^Slab rates, " + _RG + r"$", "स्लैब दरें, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 या बुक प्रॉफ़िट का $2%, जो ज़्यादा हो"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 या $3 का $2%, जो ज़्यादा हो, और बाक़ी का $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, उपकर समेत"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (हर एक पर $3 का कर, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "धारा 200: $1%, $2% के एकमुश्त अधिभार और उपकर के साथ"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 तक के टर्नओवर पर $1%, उपकर समेत"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (हर एक: वेतन $3, लाभांश $4, $5)"),
]
