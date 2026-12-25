"""Marathi page mr/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.mr.ui import SHORT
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
    name="प्रोप्रायटर, फर्म की कंपनी: कराची तुलना",
    title=f"प्रोप्रायटर, फर्म की कंपनी: कराची तुलना, {Y} | {C.SITE_NAME}",
    desc=f"एकाच व्यावसायिक नफ्यावर {Y} चा आयकर पाहा: एकल मालक, भागीदारी फर्म किंवा LLP, आणि खासगी कंपनी म्हणून, मालकांनी "
         "पैसे काढण्यावरील करासह.",
    blurb="एकाच व्यावसायिक नफ्यावर एकल मालक, भागीदारी फर्म किंवा LLP, आणि लहान खासगी कंपनीचा कर, मालकांनी पैसे काढण्यावरील करासह.",
    h1="प्रोप्रायटर, फर्म की कंपनी: कराची तुलना",
    lede=f"एका वर्षाचा व्यावसायिक नफा भरा. कर वर्ष {Y} चा कर पाहा: जर तुम्ही हा व्यवसाय स्वतः एकल मालक (sole proprietor) म्हणून चालवला, "
         "भागीदारी फर्म किंवा LLP म्हणून, किंवा लहान खासगी कंपनी म्हणून, मालकांनी पैसे काढल्यावर लागणाऱ्या करासह. फक्त कर "
         "धरला आहे, प्रत्येक रचनेचे इतर खर्च नाहीत.",
    small="ही माहिती आहे, सल्ला नाही; आयकर विभाग किंवा कोणतीही सरकारी संस्था नाही. फक्त आयकर धरला आहे: अनुपालन, ऑडिट, हिशोब-लेखा आणि "
          "दायित्व (liability) नाही. प्रत्येक मालक रहिवासी व्यक्ती मानला आहे, समान वाटा आणि सारख्याच इतर उत्पन्नासह, आणि प्रत्येक मालक स्वस्त "
          "करप्रणाली निवडतो. व्यवसायाची रचना निवडण्यापूर्वी किंवा बदलण्यापूर्वी चार्टर्ड अकाउंटंटला भेटा. " + SHORT,
    secs=[("प्रत्येक रचनेचा हिशोब कसा होतो", [
        "एकल मालक: संपूर्ण नफा तुमचे व्यावसायिक उत्पन्न आहे, स्वस्त करप्रणालीत तुमच्या स्लॅब दराने. उलाढाल अनुमानित कर योजनेत "
        "(presumptive scheme) येत असेल आणि तिचा नफा (उलाढालीच्या 6% किंवा 8%, पेशाच्या मिळकतीच्या 50%) तुमच्या खऱ्या नफ्यापेक्षा कमी "
        "असेल, तर तो आकडाही दाखवला जातो.",
        f"फर्म किंवा LLP: फर्म भांडवलावरील व्याज ({R['intMax']}% पर्यंत) आणि काम करणाऱ्या भागीदारांचा पगार कलम 35(e) च्या मर्यादेपर्यंत वजा करते: "
        f"बुक प्रॉफिटच्या पहिल्या {_inr(R['slab'])} वर {_inr(R['floor'])} किंवा {R['pct1']}%, जे जास्त असेल ते, आणि उरलेल्याच्या {R['pct2']}%. "
        f"फर्म उरलेल्या रकमेवर {_FIRM_R} (आणि उपकर) भरते; भागीदार पगार आणि व्याजावर त्यांच्या स्लॅब दराने (कलम 26(2)(g)); नफ्यातील "
        "त्यांचा वाटा करमुक्त आहे (अनुसूची III, क्रम 2).",
        f"कंपनी: कंपनी संचालकांचा पगार वजा करते आणि उरलेल्यावर कलम 200 अंतर्गत {_C2_R} (उपकर आणि अधिभार धरून {_C2_ALL}) भरते, किंवा "
        "सामान्य दर, जर तो कमी असेल. कंपनीच्या करानंतर उरलेले पैसे लाभांश (dividend) म्हणून वाटले जातात किंवा कंपनीत राहतात. संचालक पगार "
        "(प्रमाणित वजावटीनंतर) आणि लाभांशावर त्यांच्या स्लॅब दराने कर भरतात. तुम्ही पगार भरला नाही तर शून्य पगारापासून संपूर्ण नफ्यापर्यंत, 1% च्या "
        "टप्प्यांत प्रत्येक वाटणी तपासून पाहिली जाते.",
        "तुलना: एकूण रक्कम म्हणजे व्यवसायावरील कर आणि त्यामुळे मालकांवर लागलेला जादा कर. कंपनीत ठेवलेल्या पैशांवर फक्त एकदाच कर लागला आहे, "
        "म्हणून ते वेगळे दाखवले आहेत: वाटल्यावर आणखी कर लागेल."]),
          ("आणखी काय जाणून घ्यावे", [
        "ही फक्त आयकराची तुलना आहे. नोंदणी, कंपनी किंवा LLP चे वार्षिक फायलिंग आणि ऑडिट, हिशोब-लेखनाचे शुल्क, GST आणि LLP किंवा कंपनीमुळे "
        "मिळणारे मर्यादित दायित्व यात नाहीत, आणि अनेकदा ते कराच्या फरकापेक्षा जास्त महत्त्वाचे असतात.",
        f"कंपनी नेहमी स्वस्त नसते: {_C2_ALL} चा दर फक्त कंपनीत ठेवलेल्या पैशांवर आहे. लाभांश म्हणून वाटल्यावर भागधारक त्यावर पुन्हा "
        "स्लॅब दराने कर भरतो (कलम 92(2)(a)).",
        "भागधारक संचालकाचा पगार कामाच्या प्रमाणात वाजवी असला पाहिजे. संबंधित व्यक्तीला दिलेले पैसे कर निर्धारण अधिकाऱ्याला जास्त वाटले तर "
        "ते वजा होत नाहीत (कलम 36(2), जुने 40A(2)).",
        "कलम 200 चा पर्याय एकदा घेतल्यावर मागे घेता येत नाही, आणि त्यासाठी कंपनी बहुतेक विशेष वजावटी सोडते. फर्म आणि कंपनीचे "
        "दर वित्त कायदा, 2026 मधून आहेत.",
        "LLP वर आयकर फर्मप्रमाणेच लागतो. व्यवसायाची अनुमानित कर योजना LLP साठी नाही; हा कॅल्क्युलेटर ती फक्त एकल मालकासाठी "
        "दाखवतो.",
        "फक्त करासाठी रचना बदलू नका: बदलण्याचे स्वतःचे खर्च आणि करावरील परिणाम असतात. हा पहिला अंदाज समजा आणि आकडे चार्टर्ड अकाउंटंटकडे "
        "घेऊन जा."])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Marathi)
    "Sole proprietor": "एकल मालक (sole proprietor)", "Sole proprietor (presumptive)": "एकल मालक (अनुमानित कर)",
    "Firm or LLP": "फर्म किंवा LLP", "Private company": "खासगी कंपनी",
    "sole proprietor": "एकल मालक", "sole proprietor (presumptive)": "एकल मालक (अनुमानित कर)",
    "firm or LLP": "फर्म किंवा LLP", "firm or llp": "फर्म किंवा LLP", "private company": "खासगी कंपनी",
    "Receipts": "मिळकत",
    " with surcharge and marginal relief": " अधिभार (surcharge) आणि मार्जिनल दिलाशासह",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "व्यवसाय", "Profit a year, before paying the owners": "वर्षाचा नफा, मालकांना पैसे देण्यापूर्वी",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "मिळकत वजा व्यवसायाचे खर्च, मालकांना कोणताही पगार, भागीदारांचे पैसे किंवा व्याज देण्यापूर्वी",
    "How many owners": "किती मालक",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "फर्ममध्ये काम करणारे भागीदार, किंवा कंपनीचे शेअर्स असलेले संचालक. एकल मालकाचा व्यवसाय नेहमी एकाचाच असतो.",
    "Each owner’s own position": "प्रत्येक मालकाची स्वतःची स्थिती", "Each owner’s other income": "प्रत्येक मालकाचे इतर उत्पन्न",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "व्याज, 30% वजावटीनंतरचे भाडे इत्यादी. प्रत्येक मालकासाठी सारखेच धरले आहे",
    "Each owner’s deductions, old regime only": "प्रत्येक मालकाच्या वजावटी, फक्त जुन्या करप्रणालीत",
    "Presumptive tax for the sole proprietor": "एकल मालकासाठी अनुमानित कर (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "ऐच्छिक: अनुमानित कर योजना पाहण्यासाठी (जुने 44AD आणि 44ADA)",
    "What the business does": "व्यवसाय काय करतो",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "पेशा: यादीतील पेशे, जसे डॉक्टर, वकील, इंजिनिअर, आर्किटेक्ट, अकाउंटंट आणि तांत्रिक सल्लागार",
    "Turnover or gross receipts": "उलाढाल किंवा एकूण मिळकत", "Of which received in cash": "त्यापैकी रोखीने मिळालेले",
    "The firm or LLP": "फर्म किंवा LLP", "Optional: partners’ pay and interest": "ऐच्छिक: भागीदारांचे पैसे आणि व्याज",
    "Pay to working partners, all of them": "काम करणाऱ्या सर्व भागीदारांना दिलेले पैसे",
    "Leave blank to use the most the firm can deduct": "फर्म जास्तीत जास्त जितके वजा करू शकते ते घेण्यासाठी रिकामे ठेवा",
    "Partners’ capital, all of them": "सर्व भागीदारांचे भांडवल", "For interest on capital": "भांडवलावरील व्याजासाठी",
    "Interest on capital, % a year": "भांडवलावरील व्याज, % वार्षिक",
    "The company": "कंपनी", "Optional: salary, dividend or keep it in": "ऐच्छिक: पगार, लाभांश की कंपनीतच ठेवायचे",
    "Salary to directors, all of them, a year": "सर्व संचालकांचा पगार, वार्षिक",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "पगार आणि लाभांशाची प्रत्येक वाटणी तपासून सर्वात कमी कराची घेण्यासाठी रिकामे ठेवा",
    "Profit left after the company’s tax": "कंपनीच्या करानंतर उरलेला नफा",
    "Paid out as dividend": "लाभांश (dividend) म्हणून वाटलेला", "Kept in the company": "कंपनीत ठेवलेला",
    "Partner salary and interest a firm can deduct": "फर्म भागीदारांचा किती पगार आणि व्याज वजा करू शकते",
    "Presumptive tax calculator": "अनुमानित कर कॅल्क्युलेटर", "Dividend tax calculator": "लाभांश कर कॅल्क्युलेटर",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "मालकांना पैसे देण्यापूर्वीचा वर्षाचा व्यावसायिक नफा भरा. हे नफ्यावरील कराची तुलना करते, म्हणून शून्यापेक्षा जास्त रक्कम भरा.",
    "Sole proprietor": "एकल मालक", "Firm or LLP": "फर्म किंवा LLP", "Private company": "खासगी कंपनी",
    "Business income": "व्यवसायाचे उत्पन्न", "Money with you": "तुमच्याकडे राहणारे पैसे",
    "Firm’s tax": "फर्मचा कर", "Partners’ tax": "भागीदारांचा कर", "Money with partners": "भागीदारांकडे राहणारे पैसे",
    "Company’s tax": "कंपनीचा कर", "Directors’ tax": "संचालकांचा कर", "Money with directors": "संचालकांकडे राहणारे पैसे",
    "Profit": "नफा", "Owners": "मालक",
    "Sole proprietor, on actual profit": "एकल मालक, खऱ्या नफ्यावर", "Sole proprietor, presumptive": "एकल मालक, अनुमानित कर",
    "Firm or LLP, firm and partners together": "फर्म किंवा LLP, फर्म आणि भागीदार मिळून",
    "Private company, company and directors together": "खासगी कंपनी, कंपनी आणि संचालक मिळून",
    "Kept in the company, taxed once": "कंपनीत ठेवलेले, एकदा कर लागलेले",
    "Your turnover is less than your profit. Check the two figures.": "तुमची उलाढाल तुमच्या नफ्यापेक्षा कमी आहे. दोन्ही आकडे तपासा.",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>एका मालकाची फर्म होत नाही.</b> भागीदारीत किमान दोन भागीदार लागतात. ती पाहण्यासाठी 2 किंवा जास्त मालक भरा.",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "फक्त आयकर धरला आहे. नोंदणी, वार्षिक फायलिंग, ऑडिट, हिशोब-लेखनाचे शुल्क, GST आणि दायित्व धरलेले नाहीत, आणि अनेकदा तेच निर्णय ठरवतात.",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "ही माहिती आहे, सल्ला नाही; हा आयकर विभाग नाही. दर: वित्त कायदा, 2026 आणि आयकर कायदा, 2025 चे कलम 200.",
    "Sole proprietor: business income": "एकल मालक: व्यवसायाचे उत्पन्न", "The whole profit, taxed to one owner": "संपूर्ण नफा, एका मालकावर कर",
    "Sole proprietor: tax": "एकल मालक: कर",
    "Sole proprietor, presumptive: profit taken": "एकल मालक, अनुमानित कर: मानलेला नफा",
    "6% of receipts by bank or UPI, 8% of cash": "बँक किंवा UPI ने मिळालेल्या मिळकतीच्या 6%, रोखीच्या 8%",
    "50% of gross receipts": "एकूण मिळकतीच्या 50%", "Sole proprietor, presumptive: tax": "एकल मालक, अनुमानित कर: कर",
    "Firm: interest on capital": "फर्म: भांडवलावरील व्याज", "Firm: book profit": "फर्म: बुक प्रॉफिट", "Profit less interest": "नफा वजा व्याज",
    "Firm: limit on partners’ pay": "फर्म: भागीदारांच्या पैशांची मर्यादा", "Firm: partners’ pay deducted": "फर्म: वजा केलेले भागीदारांचे पैसे",
    "The most it can deduct, up to the book profit": "जास्तीत जास्त जितके वजा करू शकते, बुक प्रॉफिटपर्यंत",
    "What you entered, up to the limit": "तुम्ही भरल्याप्रमाणे, मर्यादेपर्यंत", "Firm: taxable profit": "फर्म: करपात्र नफा",
    "Book profit less partners’ pay": "बुक प्रॉफिट वजा भागीदारांचे पैसे", "Firm: tax": "फर्म: कर",
    "Partners: tax on pay and interest": "भागीदार: पैसे आणि व्याजावरील कर", "Partners: share of profit": "भागीदार: नफ्यातील वाटा",
    "Tax-free in their hands": "त्यांच्या हातात करमुक्त",
    "Company: directors’ salary": "कंपनी: संचालकांचा पगार", "The split with the least tax, of every 1% step": "1% च्या प्रत्येक टप्प्यापैकी सर्वात कमी कराची वाटणी",
    "What you entered": "तुम्ही भरल्याप्रमाणे", "Company: taxable profit": "कंपनी: करपात्र नफा", "Profit less salary": "नफा वजा पगार",
    "Company: tax": "कंपनी: कर", "Normal rate with cess": "सामान्य दर, उपकरासह",
    "Company: tax at the normal rate, for comparison": "कंपनी: सामान्य दराने कर, तुलनेसाठी",
    "Company: profit kept after its tax": "कंपनी: करानंतर ठेवलेला नफा", "Not paid out this year": "या वर्षी वाटलेला नाही",
    "Company: dividend paid out": "कंपनी: वाटलेला लाभांश", "All the profit left after its tax": "कंपनीच्या करानंतर उरलेला संपूर्ण नफा",
    "Directors: tax on salary and dividend": "संचालक: पगार आणि लाभांशावरील कर",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 मार्च $1 रोजी वय"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "पूर्ण, कर वर्ष $1 साठी"),
    (r"^The firm can deduct up to (\d+)% simple$", "फर्म $1% पर्यंत साधे व्याज वजा करू शकते"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "$1 म्हणून सर्वात कमी कर: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 म्हणून कर: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 च्या नफ्यावर, $2 पेक्षा वर्षाला $1 कमी."),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>अनुमानित कर योजना मिळत नाही.</b> $2 ची $1 योजनेच्या $3 च्या मर्यादेपेक्षा जास्त आहे."),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>इथे अनुमानित कराचा फायदा नाही.</b> योजना तुमचा नफा किमान $1 धरते, जो तुमच्या $2 पेक्षा जास्त आहे. यापेक्षा कमी दाखवण्यासाठी "
     "हिशोबाची पुस्तके (books of account) लागतात, आणि कदाचित ऑडिटही."),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>कंपनी $1 स्वतःकडे ठेवते.</b> आतापर्यंत तिचा कर $2 आहे, पण त्या पैशांवर फक्त एकदाच कर लागला आहे: लाभांश म्हणून वाटल्यावर भागधारक "
     "त्यावर त्यांच्या स्लॅब दराने कर भरतील. म्हणून इथे कंपनीला क्रमवारीत ठेवलेले नाही."),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>संचालकांचा पगार वाजवी असला पाहिजे.</b> प्रत्येकाचे $1 वजा करण्याजोगे धरले आहेत; कर निर्धारण अधिकाऱ्याला (Assessing Officer) संबंधित व्यक्तीला "
     "दिलेले पैसे कामाच्या मानाने जास्त वाटले, तर जास्तीचा भाग वजा होत नाही (कलम 36(2))."),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "एकल मालकाचा व्यवसाय एका व्यक्तीचा असतो, म्हणून त्याचा आकडा संपूर्ण नफ्यावर एका व्यक्तीचा कर आहे. फर्म किंवा कंपनीशी असलेल्या फरकाचा एक भाग "
     "म्हणजे नफा $1 मालकांमध्ये वाटला जाणे."),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "भांडवलावरील $1 चे व्याज नफ्यापेक्षा जास्त आहे; फक्त $2 दिले असे धरले आहे."),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "वर्षाला $1% पेक्षा जास्त व्याज फर्म वजा करू शकत नाही, म्हणून $2% घेतले आहे."),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "भागीदारांना दिलेले $1 हे $2 च्या मर्यादेपेक्षा जास्त आहेत: फर्म $3 वजा करते, आणि उरलेल्यावर फर्ममध्ये कर लागतो."),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "भागीदारांचे पैसे दिल्यानंतर फर्मला $1 चा तोटा आहे: या वर्षी त्यावर कोणताही कर नाही; तोटा पुढे नेता येतो."),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 चा पगार नफ्यापेक्षा जास्त आहे; $2 घेतले आहे, म्हणून कंपनीचा कोणताही करपात्र नफा नाही."),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "स्लॅब दर, $1, फक्त इतर उत्पन्नावरील कराच्या वर"),
    (r"^Slab rates, " + _RG + r"$", "स्लॅब दर, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 किंवा बुक प्रॉफिटच्या $2%, जे जास्त असेल ते"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 किंवा $3 च्या $2%, जे जास्त असेल ते, आणि उरलेल्याच्या $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, उपकरासह"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (प्रत्येकी $3 वर कर, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "कलम 200: $1%, $2% च्या सरसकट अधिभार आणि उपकरासह"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 पर्यंतच्या उलाढालीवर $1%, उपकरासह"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (प्रत्येकी: पगार $3, लाभांश $4, $5)"),
]
