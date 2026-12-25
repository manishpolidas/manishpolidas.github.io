"""Konkani page kok/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.kok.ui import SHORT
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
    name="मालक, फर्म वा कंपनी: कराची तुळा",
    title=f"मालक, फर्म वा कंपनी: कराची तुळा, {Y} | {C.SITE_NAME}",
    desc=f"एकाच धंद्याच्या नफ्याचेर {Y} चो आयकर पळयात: एकलो मालक, भागीदारी फर्म वा LLP, आनी खाजगी कंपनी म्हूण, मालकांनी "
         "पयशे काडटना लागपी कर धरून.",
    blurb="एकाच धंद्याच्या नफ्याचेर एकलो मालक, भागीदारी फर्म वा LLP, आनी ल्हान खाजगी कंपनी हांचो कर, मालकांनी पयशे काडटना लागपी कर धरून.",
    h1="मालक, फर्म वा कंपनी: कराची तुळा",
    lede=f"एका वर्साचो धंद्याचो नफो घालात. कर वर्स {Y} चो कर पळयात: तुमी हो धंदो एकलो मालक (sole proprietor) म्हूण चलयल्यार, "
         "भागीदारी फर्म वा LLP म्हूण, वा ल्हान खाजगी कंपनी म्हूण, मालकांनी पयशे काडटना लागपी कर धरून. फकत कर "
         "मेजला, दर एका रचनेचो हेर खर्च न्हय.",
    small="ही म्हायती, सल्लो न्हय; हें आयकर खातें वा खंयचीय सरकारी संस्था न्हय. फकत आयकर मेजला: नेमांचें पालन, ऑडिट, हिशोब आनी देणें (liability) न्हय. दर एक मालक निवासी व्यक्त अशें मानलां, सारको वांटो आनी सारकें हेर उत्पन्न आशिल्लो, आनी दर एक मालक स्वस्त पद्दत वेंचता. धंद्याची रचना वेंचचे आदीं वा बदलचे आदीं चार्टर्ड अकाउंटंटाक मेळात." + SHORT,
    secs=[("दर एका रचनेचो हिशोब कसो जाता", [
        "एकलो मालक: सगळो नफो तुमचें धंद्याचें उत्पन्न, स्वस्त पद्दतींत तुमच्या स्लॅब दरांनी. टर्नओव्हर अनुमानीत कर येवजणेंत (presumptive scheme) येता आनी ताचो नफो (टर्नओव्हराचे 6% वा 8%, वेवसायाच्या येण्याचे 50%) तुमच्या खऱ्या नफ्या परस उणो आसल्यार तो आंकडोय दाखयतात.",
        f"फर्म वा LLP: फर्म भांडवलाचेर व्याज ({R['intMax']}% मेरेन) आनी काम करपी भागीदारांचो पगार कलम 35(e) च्या मर्यादे मेरेन वजा करता: "
        f"बुक प्रॉफिटाच्या पयल्या {_inr(R['slab'])} चेर {_inr(R['floor'])} वा {R['pct1']}%, जें चड आसा तें, आनी उरिल्ल्याचे {R['pct2']}%. "
        f"फर्म उरिल्ल्या रकमेचेर {_FIRM_R} (आनी उपकर) भरता; भागीदार पगार आनी व्याजाचेर आपल्या स्लॅब दरांनी (कलम 26(2)(g)); नफ्यांतलो "
        "तांचो वांटो करमुक्त (अनुसूची III, क्रमांक 2).",
        f"कंपनी: कंपनी संचालकांचो पगार वजा करता आनी उरिल्ल्याचेर कलम 200 खाला {_C2_R} (उपकर आनी अधिभार धरून {_C2_ALL}) भरता, वा "
        "सादो दर, तो उणो आसल्यार. ताच्या करा उपरांत उरिल्ले पयशे लाभांश (dividend) म्हूण वांटतात वा कंपनींतच उरतात. संचालक पगार "
        "(प्रमाणीत वजावटी उपरांत) आनी लाभांशाचेर आपल्या स्लॅब दरांनी कर भरतात. तुमी पगार घालूंक नात जाल्यार पगार नाशिल्ल्या थावन सगळ्या नफ्या मेरेन, 1% च्या "
        "पावलांनी दर एक वांटणी पळयतात.",
        "तुळा: एकूण रकम म्हळ्यार धंद्याचेर कर आनी ताका लागून मालकांचेर लागिल्लो चड कर. कंपनींत दवरिल्ल्या पयशांचेर एकूच फावट कर लागला, देखून तो वेगळो दाखयला: वांटल्यार आनीक कर लागतलो."]),
          ("आनीक कितें जाणून घेवचें", [
        "ही फकत आयकराची तुळा. नोंदणी, कंपनी वा LLP चें वर्सुकी फायलिंग आनी ऑडिट, हिशोबाची फी, GST आनी LLP वा कंपनी कडल्यान मेळपी मर्यादीत देणें हातूंत ना, आनी तीं जायतेदां कराच्या फरका परस चड म्हत्वाचीं आसतात.",
        f"कंपनी सदांच स्वस्त न्हय: {_C2_ALL} चो दर फकत कंपनींत दवरिल्ल्या पयशांचेर. लाभांश म्हूण वांटल्यार शेअरधारक ताचेर परत "
        "स्लॅब दरान कर भरता (कलम 92(2)(a)).",
        "शेअरधारक संचालकाचो पगार कामा प्रमाण योग्य आसपाक जाय. संबंधीत व्यक्तीक दिल्लें पेमेंट कर मूल्यांकन अधिकाऱ्याक चड दिसलें जाल्यार तें वजा जायना (कलम 36(2), पोरनें 40A(2)).",
        "कलम 200 चो पर्याय एकदां घेतलो जाल्यार परत काडूंक मेळना, आनी ताचे खातीर कंपनी चडशो खाशेलो वजावटी सोडटा. फर्म आनी कंपनीचे दर वित्त कायदो, 2026 प्रमाण आसात.",
        "LLP चेर आयकर फर्मा भशेनूच लागता. धंद्याची अनुमानीत कर येवजण LLP खातीर ना; हो कॅल्क्युलेटर ती फकत एकल्या मालका खातीर दाखयता.",
        "फकत करा खातीर रचना बदलूं नाकात: बदलपाचो स्वताचो खर्च आनी कराचे परिणाम आसतात. हें पयली नदर म्हूण घेयात आनी आंकडे चार्टर्ड अकाउंटंटा कडेन व्हरात."])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Konkani)
    "Sole proprietor": "एकलो मालक (sole proprietor)", "Sole proprietor (presumptive)": "एकलो मालक (अनुमानीत कर)",
    "Firm or LLP": "फर्म वा LLP", "Private company": "खाजगी कंपनी",
    "sole proprietor": "एकलो मालक", "sole proprietor (presumptive)": "एकलो मालक (अनुमानीत कर)",
    "firm or LLP": "फर्म वा LLP", "firm or llp": "फर्म वा LLP", "private company": "खाजगी कंपनी",
    "Receipts": "येणें (receipts)",
    " with surcharge and marginal relief": " अधिभार (surcharge) आनी मार्जिनल सवलत धरून",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "धंदो", "Profit a year, before paying the owners": "वर्साचो नफो, मालकांक दिवचे आदीं",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "येणें वजा धंद्याचो खर्च, मालकांक खंयचोय पगार, भागीदारांचो पगार वा व्याज दिवचे आदीं",
    "How many owners": "मालक कितले",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "फर्मांत काम करपी भागीदार, वा कंपनीचे शेअर आशिल्ले संचालक. एकल्या मालकाच्या धंद्याक सदांच एकूच मालक आसता.",
    "Each owner’s own position": "दर एका मालकाची स्वताची स्थिती", "Each owner’s other income": "दर एका मालकाचें हेर उत्पन्न",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "व्याज, 30% वजावटी उपरांतचें भाडें आनी हेर. दर एका मालकाक सारकें अशें मानलां",
    "Each owner’s deductions, old regime only": "दर एका मालकाच्यो वजावटी, फकत पोरणे पद्दतींत",
    "Presumptive tax for the sole proprietor": "एकल्या मालका खातीर अनुमानीत कर (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "पर्यायी: अनुमानीत कर येवजण पळोवंक (पोरनें 44AD आनी 44ADA)",
    "What the business does": "धंदो कितें करता",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "वेवसाय: वळेरेंतले वेवसाय, जशे दोतोर, वकील, इंजिनियर, आर्किटॅक्ट, अकाउंटंट आनी तांत्रीक सल्लागार",
    "Turnover or gross receipts": "टर्नओव्हर वा एकूण येणें", "Of which received in cash": "हातूंतलें रोख मेळिल्लें",
    "The firm or LLP": "फर्म वा LLP", "Optional: partners’ pay and interest": "पर्यायी: भागीदारांचो पगार आनी व्याज",
    "Pay to working partners, all of them": "काम करपी सगळ्या भागीदारांचो पगार",
    "Leave blank to use the most the firm can deduct": "फर्म चडांत चड जितलें वजा करूं शकता तितलें घेवंक रितें दवरात",
    "Partners’ capital, all of them": "सगळ्या भागीदारांचें भांडवल", "For interest on capital": "भांडवलाचेर व्याजा खातीर",
    "Interest on capital, % a year": "भांडवलाचेर व्याज, वर्साक %",
    "The company": "कंपनी", "Optional: salary, dividend or keep it in": "पर्यायी: पगार, लाभांश वा कंपनींतच दवरात",
    "Salary to directors, all of them, a year": "सगळ्या संचालकांचो पगार, वर्साक",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "पगार आनी लाभांशाची दर एक वांटणी पळोवन सगळ्यांत उणो कर आशिल्ली घेवंक रितें दवरात",
    "Profit left after the company’s tax": "कंपनीच्या करा उपरांत उरिल्लो नफो",
    "Paid out as dividend": "लाभांश (dividend) म्हूण वांटलो", "Kept in the company": "कंपनींत दवरलो",
    "Partner salary and interest a firm can deduct": "फर्म भागीदारांचो पगार आनी व्याज कितलें वजा करूं शकता",
    "Presumptive tax calculator": "अनुमानीत कर कॅल्क्युलेटर", "Dividend tax calculator": "लाभांश कर कॅल्क्युलेटर",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "मालकांक दिवचे आदीं, वर्साचो धंद्याचो नफो घालात. हो नफ्याचेर कराची तुळा करता, देखून शून्या परस चड रकम घालात.",
    "Sole proprietor": "एकलो मालक", "Firm or LLP": "फर्म वा LLP", "Private company": "खाजगी कंपनी",
    "Business income": "धंद्याचें उत्पन्न", "Money with you": "तुमचे कडेन पयशे",
    "Firm’s tax": "फर्माचो कर", "Partners’ tax": "भागीदारांचो कर", "Money with partners": "भागीदारां कडेन पयशे",
    "Company’s tax": "कंपनीचो कर", "Directors’ tax": "संचालकांचो कर", "Money with directors": "संचालकां कडेन पयशे",
    "Profit": "नफो", "Owners": "मालक",
    "Sole proprietor, on actual profit": "एकलो मालक, खऱ्या नफ्याचेर", "Sole proprietor, presumptive": "एकलो मालक, अनुमानीत कर",
    "Firm or LLP, firm and partners together": "फर्म वा LLP, फर्म आनी भागीदार मेळून",
    "Private company, company and directors together": "खाजगी कंपनी, कंपनी आनी संचालक मेळून",
    "Kept in the company, taxed once": "कंपनींत दवरलो, एकदां कर लागलो",
    "Your turnover is less than your profit. Check the two figures.": "तुमचो टर्नओव्हर तुमच्या नफ्या परस उणो आसा. दोनूय आंकडे तपासात.",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>एकाच मालकाची फर्म आसना.</b> भागीदारींत उण्यांत उणे दोन भागीदार जाय. ती पळोवंक 2 वा चड मालक घालात.",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "फकत आयकर मेजला. नोंदणी, वर्सुकी फायलिंग, ऑडिट, हिशोबाची फी, GST आनी देणें मेजूंक नात, आनी जायतेदां तेच निर्णय थारायतात.",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "ही म्हायती, सल्लो न्हय; हें आयकर खातें न्हय. दर: वित्त कायदो, 2026 आनी आयकर कायदो, 2025 चें कलम 200.",
    "Sole proprietor: business income": "एकलो मालक: धंद्याचें उत्पन्न", "The whole profit, taxed to one owner": "सगळो नफो, एकाच मालकाचेर कर",
    "Sole proprietor: tax": "एकलो मालक: कर",
    "Sole proprietor, presumptive: profit taken": "एकलो मालक, अनुमानीत कर: मानिल्लो नफो",
    "6% of receipts by bank or UPI, 8% of cash": "बँक वा UPI वरवीं मेळिल्ल्या येण्याचे 6%, रोखीचे 8%",
    "50% of gross receipts": "एकूण येण्याचे 50%", "Sole proprietor, presumptive: tax": "एकलो मालक, अनुमानीत कर: कर",
    "Firm: interest on capital": "फर्म: भांडवलाचेर व्याज", "Firm: book profit": "फर्म: बुक प्रॉफिट", "Profit less interest": "नफो वजा व्याज",
    "Firm: limit on partners’ pay": "फर्म: भागीदारांच्या पगाराची मर्यादा", "Firm: partners’ pay deducted": "फर्म: वजा केल्लो भागीदारांचो पगार",
    "The most it can deduct, up to the book profit": "चडांत चड जितलो वजा करूं शकता, बुक प्रॉफिटा मेरेन",
    "What you entered, up to the limit": "तुमी घाल्लें, मर्यादे मेरेन", "Firm: taxable profit": "फर्म: कर लागपी नफो",
    "Book profit less partners’ pay": "बुक प्रॉफिट वजा भागीदारांचो पगार", "Firm: tax": "फर्म: कर",
    "Partners: tax on pay and interest": "भागीदार: पगार आनी व्याजाचेर कर", "Partners: share of profit": "भागीदार: नफ्यांतलो वांटो",
    "Tax-free in their hands": "तांच्या हातांत करमुक्त",
    "Company: directors’ salary": "कंपनी: संचालकांचो पगार", "The split with the least tax, of every 1% step": "1% च्या दर एका पावलांतली सगळ्यांत उणो कर आशिल्ली वांटणी",
    "What you entered": "तुमी घाल्लें", "Company: taxable profit": "कंपनी: कर लागपी नफो", "Profit less salary": "नफो वजा पगार",
    "Company: tax": "कंपनी: कर", "Normal rate with cess": "सादो दर, उपकर धरून",
    "Company: tax at the normal rate, for comparison": "कंपनी: सादे दरान कर, तुळे खातीर",
    "Company: profit kept after its tax": "कंपनी: करा उपरांत दवरिल्लो नफो", "Not paid out this year": "ह्या वर्सा वांटूंक ना",
    "Company: dividend paid out": "कंपनी: वांटिल्लो लाभांश", "All the profit left after its tax": "कंपनीच्या करा उपरांत उरिल्लो सगळो नफो",
    "Directors: tax on salary and dividend": "संचालक: पगार आनी लाभांशाचेर कर",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 मार्च $1 दिसा पिराय"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "सगळें, कर वर्स $1 खातीर"),
    (r"^The firm can deduct up to (\d+)% simple$", "फर्म $1% मेरेन सादें व्याज वजा करूं शकता"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "सगळ्यांत उणो कर $1 म्हूण: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 म्हूण कर: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 च्या नफ्याचेर, $2 परस वर्साक $1 उणो."),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>अनुमानीत कर येवजण मेळना.</b> $2 चो $1 येवजणेच्या $3 च्या मर्यादे परस चड आसा."),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>हांगा अनुमानीत करान फायदो ना.</b> येवजण तुमचो नफो उण्यांत उणो $1 मानता, जो तुमच्या $2 परस चड आसा. हाचे परस उणो दाखोवंक हिशोबाचीं बुकां (books of account) जाय, आनी कदाचित ऑडिटूय."),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>कंपनी $1 आपले कडेन दवरता.</b> आतां मेरेन ताचो कर $2 आसा, पूण त्या पयशांचेर एकूच फावट कर लागला: लाभांश म्हूण वांटल्यार शेअरधारक ताचेर आपल्या स्लॅब दरांनी कर भरतले. देखून हांगा कंपनीक क्रमांत दवरूंक ना."),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>संचालकांचो पगार योग्य आसूंक जाय.</b> दर एकल्याचो $1 वजा जावपा सारको मानला; कर मूल्यांकन अधिकाऱ्याक (Assessing Officer) संबंधीत व्यक्तीक दिल्लो पगार कामा परस चड दिसलो जाल्यार चड आशिल्लो भाग वजा जायना (कलम 36(2))."),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "एकल्या मालकाचो धंदो एकाच मनशाचो आसता, देखून ताचो आंकडो म्हळ्यार सगळ्या नफ्याचेर एकाच मनशाचो कर. फर्म वा कंपनी कडल्या फरकाचो एक भाग म्हळ्यार नफो $1 मालकां मदीं वांटता."),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "भांडवलाचेर $1 चें व्याज नफ्या परस चड आसा; फकत $2 दिल्लें अशें मानलां."),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "वर्साक $1% परस चड व्याज फर्म वजा करूंक शकना, देखून $2% घेतला."),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "भागीदारांचो $1 चो पगार $2 च्या मर्यादे परस चड आसा: फर्म $3 वजा करता, आनी उरिल्ल्याचेर फर्मांत कर लागता."),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "भागीदारांच्या पगारा उपरांत फर्माक $1 चें लुकसाण आसा: ह्या वर्सा ताचेर कर ना; लुकसाण फुडें व्हरूं येता."),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 चो पगार नफ्या परस चड आसा; $2 घेतला, देखून कंपनीक कर लागपी नफो ना."),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "स्लॅब दर, $1, फकत हेर उत्पन्नाचेर कराच्या वयर"),
    (r"^Slab rates, " + _RG + r"$", "स्लॅब दर, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 वा बुक प्रॉफिटाचे $2%, जें चड आसा तें"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 वा $3 चे $2%, जें चड आसा तें, आनी उरिल्ल्याचे $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, उपकर धरून"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (दर एकल्याचेर $3 कर, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "कलम 200: $1%, $2% च्या एकाच दराच्या अधिभार आनी उपकरा सयत"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 मेरेनच्या टर्नओव्हराचेर $1%, उपकर धरून"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (दर एकलो: पगार $3, लाभांश $4, $5)"),
]
