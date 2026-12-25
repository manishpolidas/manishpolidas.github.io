"""Maithili page mai/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.mai.ui import SHORT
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
    name="प्रोप्राइटर, फर्म वा कंपनी: करक तुलना",
    title=f"प्रोप्राइटर, फर्म वा कंपनी: करक तुलना, {Y} | {C.SITE_NAME}",
    desc=f"एके कारोबारी मुनाफा पर {Y} क आयकर देखू: असगर मालिक, साझेदारी फर्म वा LLP, आ निजी कंपनीक रूपमे, मालिक सभक पाइ निकालबाक कर मिला क'।",
    blurb="एके कारोबारी मुनाफा पर असगर मालिक, साझेदारी फर्म वा LLP, आ छोट निजी कंपनीक कर, मालिक सभक पाइ निकालबाक कर सहित।",
    h1="प्रोप्राइटर, फर्म वा कंपनी: करक तुलना",
    lede=f"एक सालक कारोबारी मुनाफा भरू। कर वर्ष {Y} क कर देखू: जँ अहाँ एकरा स्वयं असगर मालिक (sole proprietor) क रूपमे चलाबी, साझेदारी फर्म वा LLP क रूपमे, वा छोट निजी कंपनीक रूपमे, मालिक सभक पाइ निकालला पर लागय बला कर मिला क'। मात्र कर गनल गेल अछि, प्रत्येक ढाँचाक आन खर्च नहि।",
    small="ई जानकारी अछि, सलाह नहि; आयकर विभाग वा कोनो सरकारी संस्था नहि। मात्र आयकर गनल गेल अछि: अनुपालन, ऑडिट, हिसाब-किताब आ देनदारी (liability) नहि। प्रत्येक मालिक निवासी व्यक्ति मानल गेल छथि, बराबर भाग आ एके रंग आन आयक संग, आ प्रत्येक मालिक सस्त व्यवस्था चुनैत छथि। कारोबारक ढाँचा चुनबा वा बदलबासँ पहिने चार्टर्ड अकाउंटेंटसँ भेंट करू। " + SHORT,
    secs=[("प्रत्येक ढाँचाक हिसाब कोना लगैत अछि", [
        "असगर मालिक: पूरा मुनाफा अहाँक कारोबारी आय अछि, सस्त व्यवस्थामे अहाँक स्लैब दर पर। टर्नओवर अनुमानित कर योजना (presumptive scheme) मे अबैत हो आ ओकर मुनाफा (टर्नओवरक 6% वा 8%, पेशाक प्राप्तिक 50%) अहाँक असल मुनाफासँ कम हो, तँ ओ आँकड़ा सेहो देखाओल जाइत अछि।",
        f"फर्म वा LLP: फर्म पूँजी पर सूद ({R['intMax']}% धरि) आ काज करय बला साझेदारक दरमाहा धारा 35(e) क सीमा धरि घटबैत अछि: बुक प्रॉफिटक पहिल {_inr(R['slab'])} पर {_inr(R['floor'])} वा {R['pct1']}%, जे बेसी हो, आ बाँकीक {R['pct2']}%। फर्म बाँचल रकम पर {_FIRM_R} (आ उपकर) भरैत अछि; साझेदार दरमाहा आ सूद पर अपन स्लैब दर पर (धारा 26(2)(g)); मुनाफामे हुनकर भाग कर-मुक्त अछि (अनुसूची III, क्रम 2)।",
        f"कंपनी: कंपनी निदेशकक दरमाहा घटबैत अछि आ बाँकी पर धारा 200 क अंतर्गत {_C2_R} (उपकर आ अधिभार मिला क' {_C2_ALL}) भरैत अछि, वा सामान्य दर, जँ कम हो। ओकर करक बाद बाँचल पाइ लाभांश (dividend) क रूपमे बँटैत अछि वा कंपनीमे रहैत अछि। निदेशक दरमाहा (मानक कटौतीक बाद) आ लाभांश पर अपन स्लैब दर पर कर भरैत छथि। अहाँ दरमाहा नहि भरब तँ बिना दरमाहासँ पूरा मुनाफा धरि, 1% क डेगमे प्रत्येक बँटवारा आजमाओल जाइत अछि।",
        "तुलना: कुल रकम कारोबार पर कर आ ओकर कारणे मालिक सभ पर लागल अतिरिक्त कर अछि। कंपनीमे राखल पाइ मात्र एक बेर कर भरि चुकल अछि, तेँ ओकरा अलग देखाओल जाइत अछि: बाँटला पर आर कर लागत।"]),
          ("आर की जानी", [
        "ई मात्र आयकरक तुलना अछि। पंजीकरण, कंपनी वा LLP क सालाना फाइलिंग आ ऑडिट, हिसाब-किताबक फीस, GST आ LLP वा कंपनीसँ भेटय बला सीमित देनदारी एहिमे नहि अछि, आ अक्सर करक अंतरसँ बेसी मायने राखैत अछि।",
        f"कंपनी सदिखन सस्त नहि: {_C2_ALL} क दर मात्र कंपनीमे राखल पाइ पर अछि। लाभांशक रूपमे बाँटला पर शेयरधारक ओहि पर फेर स्लैब दरसँ कर भरैत छथि (धारा 92(2)(a))।",
        "शेयरधारक निदेशकक दरमाहा काजक हिसाबसँ उचित होबाक चाही। सम्बन्धित व्यक्ति केँ देल भुगतान कर निर्धारण अधिकारी केँ बेसी लगनि तँ ओ नहि घटैत अछि (धारा 36(2), पुरान 40A(2))।",
        "धारा 200 क विकल्प एक बेर लेलाक बाद वापस नहि होइत अछि, आ कंपनी एकरा लेल बेसीतर खास कटौती छोड़ैत अछि। फर्म आ कंपनीक दर वित्त अधिनियम, 2026 सँ अछि।",
        "LLP पर आयकर फर्मे जकाँ लगैत अछि। कारोबारक अनुमानित कर योजना LLP लेल नहि अछि; ई कैलकुलेटर ओकरा मात्र असगर मालिक लेल देखबैत अछि।",
        "मात्र करक लेल ढाँचा नहि बदलू: बदलबाक अपन खर्च आ कर-परिणाम अछि। एकरा पहिल नजरि मानू आ आँकड़ा चार्टर्ड अकाउंटेंट लग ल' जाउ।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Maithili)
    "Sole proprietor": "असगर मालिक (sole proprietor)", "Sole proprietor (presumptive)": "असगर मालिक (अनुमानित कर)",
    "Firm or LLP": "फर्म वा LLP", "Private company": "निजी कंपनी",
    "sole proprietor": "असगर मालिक", "sole proprietor (presumptive)": "असगर मालिक (अनुमानित कर)",
    "firm or LLP": "फर्म वा LLP", "firm or llp": "फर्म वा LLP", "private company": "निजी कंपनी",
    "Receipts": "प्राप्ति",
    " with surcharge and marginal relief": " अधिभार (surcharge) आ मार्जिनल राहतक संग",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "कारोबार", "Profit a year, before paying the owners": "सालक मुनाफा, मालिक सभ केँ भुगतानसँ पहिने",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "प्राप्ति घटाउ कारोबारी खर्च, मालिक सभ केँ कोनो दरमाहा, साझेदारक भुगतान वा सूदसँ पहिने",
    "How many owners": "कतेक मालिक",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "फर्ममे काज करय बला साझेदार, वा कंपनीक शेयर राखय बला निदेशक। असगर मालिकक कारोबार सदिखन एकेटाक होइत अछि।",
    "Each owner’s own position": "प्रत्येक मालिकक अपन स्थिति", "Each owner’s other income": "प्रत्येक मालिकक आन आय",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "सूद, 30% कटौतीक बाद भाड़ा आदि। प्रत्येक मालिक लेल एके रंग मानल गेल",
    "Each owner’s deductions, old regime only": "प्रत्येक मालिकक कटौती, मात्र पुरान व्यवस्थामे",
    "Presumptive tax for the sole proprietor": "असगर मालिक लेल अनुमानित कर (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "वैकल्पिक: अनुमानित कर योजना देखबाक लेल (पुरान 44AD आ 44ADA)",
    "What the business does": "कारोबार की करैत अछि",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "पेशा: सूचीबला पेशा, जेना डॉक्टर, वकील, इंजीनियर, आर्किटेक्ट, अकाउंटेंट आ तकनीकी सलाहकार",
    "Turnover or gross receipts": "टर्नओवर वा कुल प्राप्ति", "Of which received in cash": "एहिमे नगद भेटल",
    "The firm or LLP": "फर्म वा LLP", "Optional: partners’ pay and interest": "वैकल्पिक: साझेदारक भुगतान आ सूद",
    "Pay to working partners, all of them": "काज करय बला सभ साझेदारक भुगतान",
    "Leave blank to use the most the firm can deduct": "फर्म बेसीसँ बेसी जतेक घटा सकैत अछि, से लेबाक लेल खाली छोड़ू",
    "Partners’ capital, all of them": "सभ साझेदारक पूँजी", "For interest on capital": "पूँजी पर सूदक लेल",
    "Interest on capital, % a year": "पूँजी पर सूद, % सालाना",
    "The company": "कंपनी", "Optional: salary, dividend or keep it in": "वैकल्पिक: दरमाहा, लाभांश वा कंपनीयेमे राखू",
    "Salary to directors, all of them, a year": "सभ निदेशकक दरमाहा, सालाना",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "दरमाहा आ लाभांशक प्रत्येक बँटवारा आजमा क' सबसँ कम कर बला लेबाक लेल खाली छोड़ू",
    "Profit left after the company’s tax": "कंपनीक करक बाद बाँचल मुनाफा",
    "Paid out as dividend": "लाभांश (dividend) क रूपमे बाँटल", "Kept in the company": "कंपनीमे राखल",
    "Partner salary and interest a firm can deduct": "फर्म कतेक साझेदार दरमाहा आ सूद घटा सकैत अछि",
    "Presumptive tax calculator": "अनुमानित कर कैलकुलेटर", "Dividend tax calculator": "लाभांश कर कैलकुलेटर",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "मालिक सभ केँ भुगतानसँ पहिने, सालक कारोबारी मुनाफा भरू। ई मुनाफा पर करक तुलना करैत अछि, तेँ शून्यसँ बेसी रकम भरू।",
    "Sole proprietor": "असगर मालिक", "Firm or LLP": "फर्म वा LLP", "Private company": "निजी कंपनी",
    "Business income": "कारोबारक आय", "Money with you": "अहाँ लग पाइ",
    "Firm’s tax": "फर्मक कर", "Partners’ tax": "साझेदारक कर", "Money with partners": "साझेदार लग पाइ",
    "Company’s tax": "कंपनीक कर", "Directors’ tax": "निदेशकक कर", "Money with directors": "निदेशक लग पाइ",
    "Profit": "मुनाफा", "Owners": "मालिक",
    "Sole proprietor, on actual profit": "असगर मालिक, असल मुनाफा पर", "Sole proprietor, presumptive": "असगर मालिक, अनुमानित कर",
    "Firm or LLP, firm and partners together": "फर्म वा LLP, फर्म आ साझेदार मिला क'",
    "Private company, company and directors together": "निजी कंपनी, कंपनी आ निदेशक मिला क'",
    "Kept in the company, taxed once": "कंपनीमे राखल, एक बेर कर लागल",
    "Your turnover is less than your profit. Check the two figures.": "अहाँक टर्नओवर अहाँक मुनाफासँ कम अछि। दुनू आँकड़ा जाँचू।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>एक मालिकक फर्म नहि होइत अछि।</b> साझेदारीमे कमसँ कम दू साझेदार चाही। ओकरा देखबाक लेल 2 वा बेसी मालिक भरू।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "मात्र आयकर गनल गेल अछि। पंजीकरण, सालाना फाइलिंग, ऑडिट, हिसाब-किताबक फीस, GST आ देनदारी नहि गनल गेल अछि, आ अक्सर वैह निर्णय तय करैत अछि।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "ई जानकारी अछि, सलाह नहि; ई आयकर विभाग नहि अछि। दर: वित्त अधिनियम, 2026 आ आयकर अधिनियम, 2025 क धारा 200।",
    "Sole proprietor: business income": "असगर मालिक: कारोबारक आय", "The whole profit, taxed to one owner": "पूरा मुनाफा, एक मालिक पर कर",
    "Sole proprietor: tax": "असगर मालिक: कर",
    "Sole proprietor, presumptive: profit taken": "असगर मालिक, अनुमानित कर: मानल मुनाफा",
    "6% of receipts by bank or UPI, 8% of cash": "बैंक वा UPI सँ भेटल प्राप्तिक 6%, नगदक 8%",
    "50% of gross receipts": "कुल प्राप्तिक 50%", "Sole proprietor, presumptive: tax": "असगर मालिक, अनुमानित कर: कर",
    "Firm: interest on capital": "फर्म: पूँजी पर सूद", "Firm: book profit": "फर्म: बुक प्रॉफिट", "Profit less interest": "मुनाफा घटाउ सूद",
    "Firm: limit on partners’ pay": "फर्म: साझेदारक भुगतानक सीमा", "Firm: partners’ pay deducted": "फर्म: घटाओल साझेदारक भुगतान",
    "The most it can deduct, up to the book profit": "बेसीसँ बेसी जतेक घटा सकैत अछि, बुक प्रॉफिट धरि",
    "What you entered, up to the limit": "जे अहाँ भरलहुँ, सीमा धरि", "Firm: taxable profit": "फर्म: करयोग्य मुनाफा",
    "Book profit less partners’ pay": "बुक प्रॉफिट घटाउ साझेदारक भुगतान", "Firm: tax": "फर्म: कर",
    "Partners: tax on pay and interest": "साझेदार: भुगतान आ सूद पर कर", "Partners: share of profit": "साझेदार: मुनाफामे भाग",
    "Tax-free in their hands": "हुनकर हाथमे कर-मुक्त",
    "Company: directors’ salary": "कंपनी: निदेशकक दरमाहा", "The split with the least tax, of every 1% step": "1% क प्रत्येक डेगमेसँ सबसँ कम कर बला बँटवारा",
    "What you entered": "जे अहाँ भरलहुँ", "Company: taxable profit": "कंपनी: करयोग्य मुनाफा", "Profit less salary": "मुनाफा घटाउ दरमाहा",
    "Company: tax": "कंपनी: कर", "Normal rate with cess": "सामान्य दर, उपकर सहित",
    "Company: tax at the normal rate, for comparison": "कंपनी: सामान्य दर पर कर, तुलनाक लेल",
    "Company: profit kept after its tax": "कंपनी: करक बाद राखल मुनाफा", "Not paid out this year": "एहि साल नहि बाँटल",
    "Company: dividend paid out": "कंपनी: बाँटल लाभांश", "All the profit left after its tax": "कंपनीक करक बाद बाँचल सभटा मुनाफा",
    "Directors: tax on salary and dividend": "निदेशक: दरमाहा आ लाभांश पर कर",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 मार्च $1 केँ उमेर"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "पूरा, कर वर्ष $1 लेल"),
    (r"^The firm can deduct up to (\d+)% simple$", "फर्म $1% धरि साधारण सूद घटा सकैत अछि"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "सबसँ कम कर $1 क रूपमे: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 क रूपमे कर: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 क मुनाफा पर, $2 सँ सालमे $1 कम।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>अनुमानित कर योजना नहि भेटैत अछि।</b> $2 क $1 योजनाक $3 क सीमासँ बेसी अछि।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>एतय अनुमानित करसँ फायदा नहि।</b> योजना अहाँक मुनाफा कमसँ कम $1 मानैत अछि, जे अहाँक $2 सँ बेसी अछि। एहिसँ कम देखेबाक लेल हिसाब-किताबक बही (books of account) चाही, आ शाइत ऑडिट सेहो।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>कंपनी $1 अपना लग राखैत अछि।</b> एखन धरि ओकर कर $2 अछि, मुदा ओहि पाइ पर मात्र एक बेर कर लागल अछि: लाभांशक रूपमे बाँटला पर शेयरधारक ओहि पर अपन स्लैब दरसँ कर भरताह। तेँ एतय कंपनी केँ क्रममे नहि राखल गेल अछि।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>निदेशकक दरमाहा उचित होबाक चाही।</b> प्रत्येकक $1 घटबा जोग मानल गेल अछि; कर निर्धारण अधिकारी (Assessing Officer) केँ सम्बन्धित व्यक्तिक भुगतान काजक हिसाबसँ बेसी लगनि, तँ बेसी भाग नहि घटैत अछि (धारा 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "असगर मालिकक कारोबार एक व्यक्तिक होइत अछि, तेँ ओकर आँकड़ा पूरा मुनाफा पर एक व्यक्तिक कर अछि। फर्म वा कंपनीसँ अंतरक एक भाग मुनाफाक $1 मालिक सभमे बँटब अछि।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "पूँजी पर $1 क सूद मुनाफासँ बेसी अछि; मात्र $2 देल मानल गेल अछि।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "सालमे $1% सँ ऊपरक सूद फर्म नहि घटा सकैत अछि, तेँ $2% लेल गेल अछि।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "साझेदारक $1 क भुगतान $2 क सीमासँ बेसी अछि: फर्म $3 घटबैत अछि, आ बाँकी पर फर्ममे कर लगैत अछि।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "साझेदारक भुगतानक बाद फर्म केँ $1 क घाटा अछि: एहि साल ओहि पर कोनो कर नहि; घाटा आगाँ ल' जाओल जा सकैत अछि।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 क दरमाहा मुनाफासँ बेसी अछि; $2 लेल गेल अछि, तेँ कंपनीक कोनो करयोग्य मुनाफा नहि।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "स्लैब दर, $1, मात्र आन आय पर करक ऊपर"),
    (r"^Slab rates, " + _RG + r"$", "स्लैब दर, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 वा बुक प्रॉफिटक $2%, जे बेसी हो"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 वा $3 क $2%, जे बेसी हो, आ बाँकीक $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, उपकर सहित"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (प्रत्येक पर $3 क कर, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "धारा 200: $1%, $2% क एकमुश्त अधिभार आ उपकरक संग"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 धरिक टर्नओवर पर $1%, उपकर सहित"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (प्रत्येक: दरमाहा $3, लाभांश $4, $5)"),
]
