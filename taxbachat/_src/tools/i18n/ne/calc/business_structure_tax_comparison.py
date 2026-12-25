"""Nepali page hi/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.ne.ui import SHORT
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
    name="प्रोप्राइटर, फर्म वा कम्पनी: करको तुलना",
    title=f"प्रोप्राइटर, फर्म वा कम्पनी: करको तुलना, {Y} | {C.SITE_NAME}",
    desc=f"एउटै व्यवसायको नाफामा {Y} को आयकर हेर्नुहोस्: एकल मालिक, साझेदारी फर्म वा LLP, र निजी कम्पनीका रूपमा, मालिकहरूले "
         "पैसा निकाल्दा लाग्ने कर मिलाएर।",
    blurb="एउटै व्यवसायको नाफामा एकल मालिक, साझेदारी फर्म वा LLP, र सानो निजी कम्पनीको कर, मालिकहरूले पैसा निकाल्दा लाग्ने करसमेत।",
    h1="प्रोप्राइटर, फर्म वा कम्पनी: करको तुलना",
    lede=f"एक वर्षको व्यवसायको नाफा हाल्नुहोस्। कर वर्ष {Y} को कर हेर्नुहोस्: यदि तपाईं यसलाई आफैँ एकल मालिक (sole proprietor) का रूपमा चलाउनुहुन्छ, "
         "साझेदारी फर्म वा LLP का रूपमा, वा सानो निजी कम्पनीका रूपमा, मालिकहरूले पैसा निकाल्दा लाग्ने कर मिलाएर। कर मात्र "
         "गनिएको छ, हरेक ढाँचाका अन्य खर्च होइन।",
    small="यो जानकारी हो, सल्लाह होइन; आयकर विभाग वा कुनै सरकारी निकाय होइन। आयकर मात्र गनिएको छ: अनुपालन, अडिट, हिसाबकिताब र "
          "दायित्व (liability) होइन। हरेक मालिक बासिन्दा व्यक्ति मानिएको छ, बराबर भाग र एकै किसिमको अन्य आयसहित, र हरेक मालिकले सस्तो "
          "व्यवस्था छान्छ। व्यवसायको ढाँचा छान्नु वा बदल्नुअघि चार्टर्ड एकाउन्टेन्टलाई भेट्नुहोस्। " + SHORT,
    secs=[("हरेक ढाँचाको हिसाब कसरी निकालिन्छ", [
        "एकल मालिक: पूरै नाफा तपाईंको व्यवसायको आय हो, सस्तो व्यवस्थामा तपाईंको स्ल्याब दरमा। कारोबार (turnover) अनुमानित कर योजना "
        "(presumptive scheme) मा पर्छ र त्यसको नाफा (कारोबारको 6% वा 8%, पेसाको प्राप्तिको 50%) तपाईंको वास्तविक नाफाभन्दा कम "
        "छ भने, त्यो अङ्क पनि देखाइन्छ।",
        f"फर्म वा LLP: फर्मले पुँजीमा ब्याज ({R['intMax']}% सम्म) र काम गर्ने साझेदारको तलब धारा 35(e) को सीमासम्म घटाउँछ: "
        f"बुक प्रोफिटको पहिलो {_inr(R['slab'])} मा {_inr(R['floor'])} वा {R['pct1']}%, जुन बढी हुन्छ, र बाँकीको {R['pct2']}%। "
        f"फर्मले बाँकी रकममा {_FIRM_R} (र उपकर) तिर्छ; साझेदारले तलब र ब्याजमा आफ्नो स्ल्याब दरमा (धारा 26(2)(g)); नाफामा "
        "उनीहरूको भाग करमुक्त हुन्छ (अनुसूची III, क्रम 2)।",
        f"कम्पनी: कम्पनीले निर्देशकहरूको तलब घटाउँछ र बाँकीमा धारा 200 अन्तर्गत {_C2_R} (उपकर र अधिभार मिलाएर {_C2_ALL}) तिर्छ, वा "
        "सामान्य दर, यदि त्यो कम छ भने। त्यसको करपछि बाँकी पैसा लाभांश (dividend) का रूपमा बाँडिन्छ वा कम्पनीमै रहन्छ। निर्देशकहरूले तलब "
        "(मानक कटौतीपछि) र लाभांशमा आफ्नो स्ल्याब दरमा कर तिर्छन्। तपाईंले तलब नहाले बिना तलबदेखि पूरै नाफासम्म, 1% का "
        "चरणमा हरेक बाँडफाँड चलाएर हेरिन्छ।",
        "तुलना: कुल रकम भनेको व्यवसायमा लाग्ने कर र त्यसकै कारण मालिकहरूमा लाग्ने थप कर हो। कम्पनीमा राखेको पैसामा एक पटक मात्र कर लागेको हुन्छ, "
        "त्यसैले त्यसलाई छुट्टै देखाइन्छ: बाँड्दा थप कर लाग्छ।"]),
          ("थप के जान्ने", [
        "यो आयकरको मात्र तुलना हो। दर्ता, कम्पनी वा LLP को वार्षिक फाइलिङ र अडिट, हिसाबकिताबको शुल्क, GST र LLP वा कम्पनीबाट "
        "पाइने सीमित दायित्व यसमा छैनन्, र प्रायः करको फरकभन्दा बढी महत्त्व राख्छन्।",
        f"कम्पनी सधैँ सस्तो हुँदैन: {_C2_ALL} को दर कम्पनीमा राखेको पैसामा मात्र हो। लाभांशका रूपमा बाँड्दा सेयरधनीले त्यसमा फेरि "
        "स्ल्याब दरमा कर तिर्छ (धारा 92(2)(a))।",
        "सेयरधनी निर्देशकको तलब कामअनुसार उचित हुनुपर्छ। सम्बन्धित व्यक्तिलाई दिएको भुक्तानी कर निर्धारण अधिकारीलाई बढी लागे "
        "त्यो घट्दैन (धारा 36(2), पुरानो 40A(2))।",
        "धारा 200 को विकल्प एक पटक लिएपछि फिर्ता हुँदैन, र यसका लागि कम्पनीले धेरैजसो विशेष कटौती छोड्छ। फर्म र कम्पनी "
        "का दरहरू वित्त ऐन, 2026 बाट हुन्।",
        "LLP मा आयकर फर्मजस्तै लाग्छ। व्यवसायको अनुमानित कर योजना LLP का लागि होइन; यो क्याल्कुलेटरले त्यसलाई एकल मालिकका लागि "
        "मात्र देखाउँछ।",
        "कर बचाउन मात्र ढाँचा नबदल्नुहोस्: बदल्नुका आफ्नै खर्च र कर-परिणाम हुन्छन्। यसलाई पहिलो नजर मान्नुहोस् र अङ्कहरू चार्टर्ड एकाउन्टेन्टकहाँ "
        "लैजानुहोस्।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Nepali)
    "Sole proprietor": "एकल मालिक (sole proprietor)", "Sole proprietor (presumptive)": "एकल मालिक (अनुमानित कर)",
    "Firm or LLP": "फर्म वा LLP", "Private company": "निजी कम्पनी",
    "sole proprietor": "एकल मालिक", "sole proprietor (presumptive)": "एकल मालिक (अनुमानित कर)",
    "firm or LLP": "फर्म वा LLP", "firm or llp": "फर्म वा LLP", "private company": "निजी कम्पनी",
    "Receipts": "प्राप्ति",
    " with surcharge and marginal relief": " अधिभार (surcharge) र मार्जिनल राहतसहित",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "व्यवसाय", "Profit a year, before paying the owners": "वर्षको नाफा, मालिकहरूलाई भुक्तानी गर्नुअघि",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "प्राप्ति घटाउ व्यवसायको खर्च, मालिकहरूलाई कुनै तलब, साझेदारको भुक्तानी वा ब्याज दिनुअघि",
    "How many owners": "कति जना मालिक",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "फर्ममा काम गर्ने साझेदार, वा कम्पनीको सेयर भएका निर्देशक। एकल मालिकको व्यवसाय सधैँ एक जनाको हुन्छ।",
    "Each owner’s own position": "हरेक मालिकको आफ्नै अवस्था", "Each owner’s other income": "हरेक मालिकको अन्य आय",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "ब्याज, 30% कटौतीपछिको भाडा आदि। हरेक मालिकका लागि एउटै मानिएको",
    "Each owner’s deductions, old regime only": "हरेक मालिकका कटौती, पुरानो व्यवस्थामा मात्र",
    "Presumptive tax for the sole proprietor": "एकल मालिकका लागि अनुमानित कर (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "ऐच्छिक: अनुमानित कर योजना हेर्न (पुरानो 44AD र 44ADA)",
    "What the business does": "व्यवसायले के गर्छ",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "पेसा: सूचीमा परेका पेसा, जस्तै डाक्टर, वकिल, इन्जिनियर, आर्किटेक्ट, एकाउन्टेन्ट र प्राविधिक सल्लाहकार",
    "Turnover or gross receipts": "कारोबार (turnover) वा कुल प्राप्ति", "Of which received in cash": "यसमध्ये नगदमा पाएको",
    "The firm or LLP": "फर्म वा LLP", "Optional: partners’ pay and interest": "ऐच्छिक: साझेदारको भुक्तानी र ब्याज",
    "Pay to working partners, all of them": "काम गर्ने सबै साझेदारको भुक्तानी",
    "Leave blank to use the most the firm can deduct": "फर्मले बढीमा जति घटाउन सक्छ त्यति लिन खाली छोड्नुहोस्",
    "Partners’ capital, all of them": "सबै साझेदारको पुँजी", "For interest on capital": "पुँजीमा ब्याजका लागि",
    "Interest on capital, % a year": "पुँजीमा ब्याज, % वार्षिक",
    "The company": "कम्पनी", "Optional: salary, dividend or keep it in": "ऐच्छिक: तलब, लाभांश वा कम्पनीमै राख्ने",
    "Salary to directors, all of them, a year": "सबै निर्देशकको तलब, वार्षिक",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "तलब र लाभांशको हरेक बाँडफाँड चलाएर सबैभन्दा कम कर हुने लिन खाली छोड्नुहोस्",
    "Profit left after the company’s tax": "कम्पनीको करपछि बाँकी नाफा",
    "Paid out as dividend": "लाभांश (dividend) का रूपमा बाँडिएको", "Kept in the company": "कम्पनीमा राखिएको",
    "Partner salary and interest a firm can deduct": "फर्मले कति साझेदार तलब र ब्याज घटाउन सक्छ",
    "Presumptive tax calculator": "अनुमानित कर क्याल्कुलेटर", "Dividend tax calculator": "लाभांश कर क्याल्कुलेटर",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "मालिकहरूलाई भुक्तानी गर्नुअघिको वर्षको व्यवसायको नाफा हाल्नुहोस्। यसले नाफामा करको तुलना गर्छ, त्यसैले शून्यभन्दा बढी रकम हाल्नुहोस्।",
    "Sole proprietor": "एकल मालिक", "Firm or LLP": "फर्म वा LLP", "Private company": "निजी कम्पनी",
    "Business income": "व्यवसायको आय", "Money with you": "तपाईंसँग रहने पैसा",
    "Firm’s tax": "फर्मको कर", "Partners’ tax": "साझेदारहरूको कर", "Money with partners": "साझेदारहरूसँग रहने पैसा",
    "Company’s tax": "कम्पनीको कर", "Directors’ tax": "निर्देशकहरूको कर", "Money with directors": "निर्देशकहरूसँग रहने पैसा",
    "Profit": "नाफा", "Owners": "मालिक",
    "Sole proprietor, on actual profit": "एकल मालिक, वास्तविक नाफामा", "Sole proprietor, presumptive": "एकल मालिक, अनुमानित कर",
    "Firm or LLP, firm and partners together": "फर्म वा LLP, फर्म र साझेदार मिलाएर",
    "Private company, company and directors together": "निजी कम्पनी, कम्पनी र निर्देशक मिलाएर",
    "Kept in the company, taxed once": "कम्पनीमा राखिएको, एक पटक कर लागेको",
    "Your turnover is less than your profit. Check the two figures.": "तपाईंको कारोबार (turnover) तपाईंको नाफाभन्दा कम छ। दुवै अङ्क जाँच्नुहोस्।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>एक मालिकको फर्म हुँदैन।</b> साझेदारीमा कम्तीमा दुई साझेदार चाहिन्छ। त्यो हेर्न 2 वा बढी मालिक हाल्नुहोस्।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "आयकर मात्र गनिएको छ। दर्ता, वार्षिक फाइलिङ, अडिट, हिसाबकिताबको शुल्क, GST र दायित्व गनिएका छैनन्, र प्रायः तिनैले निर्णय तय गर्छन्।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "यो जानकारी हो, सल्लाह होइन; यो आयकर विभाग होइन। दरहरू: वित्त ऐन, 2026 र आयकर ऐन, 2025 को धारा 200।",
    "Sole proprietor: business income": "एकल मालिक: व्यवसायको आय", "The whole profit, taxed to one owner": "पूरै नाफा, एक मालिकमा कर",
    "Sole proprietor: tax": "एकल मालिक: कर",
    "Sole proprietor, presumptive: profit taken": "एकल मालिक, अनुमानित कर: मानिएको नाफा",
    "6% of receipts by bank or UPI, 8% of cash": "बैंक वा UPI बाट पाएको प्राप्तिको 6%, नगदको 8%",
    "50% of gross receipts": "कुल प्राप्तिको 50%", "Sole proprietor, presumptive: tax": "एकल मालिक, अनुमानित कर: कर",
    "Firm: interest on capital": "फर्म: पुँजीमा ब्याज", "Firm: book profit": "फर्म: बुक प्रोफिट", "Profit less interest": "नाफा घटाउ ब्याज",
    "Firm: limit on partners’ pay": "फर्म: साझेदारको भुक्तानीको सीमा", "Firm: partners’ pay deducted": "फर्म: घटाइएको साझेदारको भुक्तानी",
    "The most it can deduct, up to the book profit": "बढीमा जति घटाउन सक्छ, बुक प्रोफिटसम्म",
    "What you entered, up to the limit": "तपाईंले हालेको, सीमासम्म", "Firm: taxable profit": "फर्म: करयोग्य नाफा",
    "Book profit less partners’ pay": "बुक प्रोफिट घटाउ साझेदारको भुक्तानी", "Firm: tax": "फर्म: कर",
    "Partners: tax on pay and interest": "साझेदार: भुक्तानी र ब्याजमा कर", "Partners: share of profit": "साझेदार: नाफामा भाग",
    "Tax-free in their hands": "उनीहरूको हातमा करमुक्त",
    "Company: directors’ salary": "कम्पनी: निर्देशकहरूको तलब", "The split with the least tax, of every 1% step": "1% का हरेक चरणमध्ये सबैभन्दा कम कर हुने बाँडफाँड",
    "What you entered": "तपाईंले हालेको", "Company: taxable profit": "कम्पनी: करयोग्य नाफा", "Profit less salary": "नाफा घटाउ तलब",
    "Company: tax": "कम्पनी: कर", "Normal rate with cess": "सामान्य दर, उपकरसहित",
    "Company: tax at the normal rate, for comparison": "कम्पनी: सामान्य दरमा कर, तुलनाका लागि",
    "Company: profit kept after its tax": "कम्पनी: करपछि राखेको नाफा", "Not paid out this year": "यस वर्ष बाँडिएन",
    "Company: dividend paid out": "कम्पनी: बाँडिएको लाभांश", "All the profit left after its tax": "कम्पनीको करपछि बाँकी सबै नाफा",
    "Directors: tax on salary and dividend": "निर्देशक: तलब र लाभांशमा कर",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 मार्च $1 मा उमेर"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "पूरा, कर वर्ष $1 का लागि"),
    (r"^The firm can deduct up to (\d+)% simple$", "फर्मले $1% सम्म साधारण ब्याज घटाउन सक्छ"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "सबैभन्दा कम कर $1 का रूपमा: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 का रूपमा कर: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 को नाफामा, $2 भन्दा वर्षमा $1 कम।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>अनुमानित कर योजना पाइँदैन।</b> $2 को $1 योजनाको $3 को सीमाभन्दा बढी छ।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>यहाँ अनुमानित करबाट फाइदा छैन।</b> योजनाले तपाईंको नाफा कम्तीमा $1 मान्छ, जुन तपाईंको $2 भन्दा बढी हो। योभन्दा कम देखाउन "
     "हिसाबका किताब (books of account) चाहिन्छ, र सायद अडिट पनि।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>कम्पनीले $1 आफूसँग राख्छ।</b> अहिलेसम्म यसको कर $2 छ, तर त्यो पैसामा एक पटक मात्र कर लागेको छ: लाभांशका रूपमा बाँड्दा सेयरधनीहरूले "
     "त्यसमा आफ्नो स्ल्याब दरमा कर तिर्नेछन्। त्यसैले यहाँ कम्पनीलाई क्रममा राखिएको छैन।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>निर्देशकहरूको तलब उचित हुनुपर्छ।</b> हरेकको $1 घटाउन मिल्ने मानिएको छ; कर निर्धारण अधिकारी (Assessing Officer) लाई सम्बन्धित व्यक्तिको "
     "भुक्तानी कामअनुसार बढी लागे, बढी भाग घट्दैन (धारा 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "एकल मालिकको व्यवसाय एक व्यक्तिको हुन्छ, त्यसैले त्यसको अङ्क पूरै नाफामा एक व्यक्तिको कर हो। फर्म वा कम्पनीसँगको फरकको एउटा भाग "
     "नाफा $1 मालिकमा बाँडिनु हो।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "पुँजीमा $1 को ब्याज नाफाभन्दा बढी छ; $2 मात्र दिएको मानिएको छ।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "वर्षमा $1% भन्दा माथिको ब्याज फर्मले घटाउन सक्दैन, त्यसैले $2% लिइएको छ।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "साझेदारहरूको $1 को भुक्तानी $2 को सीमाभन्दा बढी छ: फर्मले $3 घटाउँछ, र बाँकीमा फर्ममा कर लाग्छ।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "साझेदारहरूको भुक्तानीपछि फर्मलाई $1 को घाटा छ: यस वर्ष त्यसमा कुनै कर छैन; घाटा अगाडि लैजान सकिन्छ।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 को तलब नाफाभन्दा बढी छ; $2 लिइएको छ, त्यसैले कम्पनीको कुनै करयोग्य नाफा छैन।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "स्ल्याब दर, $1, अन्य आयमा लाग्ने करमाथि मात्र"),
    (r"^Slab rates, " + _RG + r"$", "स्ल्याब दर, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 वा बुक प्रोफिटको $2%, जुन बढी हुन्छ"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 वा $3 को $2%, जुन बढी हुन्छ, र बाँकीको $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, उपकरसहित"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (हरेकमा $3 को कर, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "धारा 200: $1%, $2% को एकमुष्ट अधिभार र उपकरसहित"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 सम्मको कारोबारमा $1%, उपकरसहित"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (हरेक: तलब $3, लाभांश $4, $5)"),
]
