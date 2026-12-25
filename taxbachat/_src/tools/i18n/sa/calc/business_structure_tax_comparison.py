"""Sanskrit page sa/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.sa.ui import SHORT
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
    name="एकलस्वामी, फर्म, संस्था वा: करतुलना",
    title=f"एकलस्वामी, फर्म, संस्था वा: करतुलना, {Y} | {C.SITE_NAME}",
    desc=f"एकस्मिन् एव व्यापारलाभे {Y} वर्षस्य आयकरं पश्यतु: एकलस्वामिरूपेण, साझेदारी-फर्म-LLP-रूपेण, निजीसंस्थारूपेण च, स्वामिनां "
         "धननिष्कासनस्य करं मिलित्वा।",
    blurb="एकस्मिन् एव व्यापारलाभे एकलस्वामिनः, साझेदारी-फर्म-LLP इत्यस्य, लघुनिजीसंस्थायाः च करः, स्वामिनां धननिष्कासनकरसहितः।",
    h1="एकलस्वामी, फर्म, संस्था वा: करतुलना",
    lede=f"एकवर्षस्य व्यापारलाभं लिखतु। करवर्षस्य {Y} करं पश्यतु: यदि भवान् एतं स्वयम् एकलस्वामिरूपेण (sole proprietor) चालयति, "
         "साझेदारी-फर्म-LLP-रूपेण, लघुनिजीसंस्थारूपेण वा, स्वामिनां धननिष्कासने भवन्तं करं मिलित्वा। केवलं करः "
         "गणितः, प्रत्येकसंरचनायाः अन्यव्ययः न।",
    small="इयं सूचना अस्ति, परामर्शः न; आयकरविभागः काचित् सर्वकारीयसंस्था वा न। केवलम् आयकरः गणितः: अनुपालनं, लेखापरीक्षा, लेखाकर्म, "
          "दायित्वं (liability) च न। प्रत्येकः स्वामी निवासिव्यक्तिः मतः, समभागैः समानान्यायेन च सह, प्रत्येकः स्वामी न्यूनव्ययां "
          "व्यवस्थां चिनोति। व्यापारसंरचनायाः चयनात् परिवर्तनात् वा पूर्वं चार्टर्ड-लेखाकारं मिलतु। " + SHORT,
    secs=[("प्रत्येकसंरचनायाः गणना कथं भवति", [
        "एकलस्वामी: सम्पूर्णः लाभः भवतः व्यापारायः, न्यूनव्ययव्यवस्थायां भवतः स्लैब-दरैः। आवर्तः अनुमितकरयोजनायाम् "
        "(presumptive scheme) आगच्छति तस्याः लाभः (आवर्तस्य 6% 8% वा, वृत्तिप्राप्तीनां 50%) च भवतः वास्तविकलाभात् न्यूनः "
        "चेत्, सः अङ्कः अपि दर्श्यते।",
        f"फर्म LLP वा: फर्म मूलधने व्याजम् ({R['intMax']}% पर्यन्तम्) कार्यकरसाझेदाराणां वेतनं च धारा 35(e) सीमापर्यन्तं न्यूनीकरोति: "
        f"पुस्तकलाभस्य (book profit) प्रथमे {_inr(R['slab'])} इत्यस्मिन् {_inr(R['floor'])} अथवा {R['pct1']}%, यत् अधिकम्, अवशिष्टस्य च {R['pct2']}%। "
        f"फर्म अवशिष्टे धने {_FIRM_R} (उपकरं च) ददाति; साझेदाराः वेतने व्याजे च स्वस्लैब-दरैः (धारा 26(2)(g)); लाभे "
        "तेषां भागः करमुक्तः (अनुसूची III, क्रमः 2)।",
        f"संस्था: संस्था निदेशकानां वेतनं न्यूनीकरोति अवशिष्टे च धारा 200 अनुसारं {_C2_R} (उपकर-अधिभार-सहितम् {_C2_ALL}) ददाति, अथवा "
        "सामान्यदरं, यदि न्यूनः। तस्याः करानन्तरम् अवशिष्टं धनं लाभांशरूपेण (dividend) विभज्यते संस्थायां वा तिष्ठति। निदेशकाः वेतने "
        "(मानककर्तनानन्तरम्) लाभांशे च स्वस्लैब-दरैः करं ददति। भवान् वेतनं न लिखति चेत् वेतनरहितात् सम्पूर्णलाभपर्यन्तं, 1% "
        "पदैः प्रत्येकं विभाजनं परीक्ष्यते।",
        "तुलना: सकलधनं व्यापारे करः तस्मात् कारणात् स्वामिषु अतिरिक्तः करः च। संस्थायां रक्षितं धनं केवलम् एकवारं करं दत्तवत्, "
        "अतः तत् पृथक् दर्श्यते: विभाजने अधिकः करः भविष्यति।"]),
          ("अन्यत् किं ज्ञातव्यम्", [
        "इयं केवलम् आयकरतुलना। पञ्जीकरणं, संस्थायाः LLP इत्यस्य वा वार्षिकं फाइलिंग लेखापरीक्षा च, लेखाकर्मशुल्कं, GST, LLP संस्थया वा "
        "प्राप्यमाणं सीमितदायित्वं च अत्र न सन्ति, प्रायः करभेदात् अधिकमहत्त्वपूर्णानि च।",
        f"संस्था सर्वदा न्यूनव्यया न: {_C2_ALL} दरः केवलं संस्थायां रक्षिते धने। लाभांशरूपेण विभाजने अंशधारकः तस्मिन् पुनः "
        "स्लैब-दरेण करं ददाति (धारा 92(2)(a))।",
        "अंशधारकनिदेशकस्य वेतनं कार्यानुसारम् उचितं भवेत्। सम्बद्धव्यक्तये दत्तं भुगतानं करनिर्धारणाधिकारिणे अधिकं प्रतीयते चेत् "
        "तत् न न्यूनीभवति (धारा 36(2), पुरातनी 40A(2))।",
        "धारा 200 विकल्पः एकवारं गृहीतः न प्रत्याह्रियते, संस्था च अस्मै अधिकानि विशेषकर्तनानि त्यजति। फर्म-संस्थयोः "
        "दराः वित्त-अधिनियम, 2026 तः।",
        "LLP उपरि आयकरः फर्मवत् एव भवति। व्यापारस्य अनुमितकरयोजना LLP कृते नास्ति; एतत् गणकं तां केवलम् एकलस्वामिने "
        "दर्शयति।",
        "केवलं कराय संरचनां न परिवर्तयतु: परिवर्तनस्य स्वकीयाः व्ययाः करपरिणामाः च सन्ति। एतत् प्रथमदृष्टिं मन्यताम् अङ्कान् च चार्टर्ड-लेखाकारस्य "
        "समीपं नयतु।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Sanskrit)
    "Sole proprietor": "एकलस्वामी (sole proprietor)", "Sole proprietor (presumptive)": "एकलस्वामी (अनुमितकरः)",
    "Firm or LLP": "फर्म LLP वा", "Private company": "निजीसंस्था",
    "sole proprietor": "एकलस्वामी", "sole proprietor (presumptive)": "एकलस्वामी (अनुमितकरः)",
    "firm or LLP": "फर्म LLP वा", "firm or llp": "फर्म LLP वा", "private company": "निजीसंस्था",
    "Receipts": "प्राप्तयः",
    " with surcharge and marginal relief": " अधिभारेण (surcharge) सीमान्तराहत्या च सह",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "व्यापार", "Profit a year, before paying the owners": "वार्षिकः लाभः, स्वामिभ्यः भुगतानात् पूर्वम्",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "प्राप्तयः न्यूनं व्यापारव्ययः, स्वामिभ्यः कस्मात् अपि वेतनात्, साझेदारभुगतानात् व्याजात् वा पूर्वम्",
    "How many owners": "कति स्वामिनः",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "फर्म-मध्ये कार्यकराः साझेदाराः, अथवा संस्थायाः अंशधारिणः निदेशकाः। एकलस्वामिनः व्यापारः सर्वदा एकस्य भवति।",
    "Each owner’s own position": "प्रत्येकस्वामिनः स्वस्थितिः", "Each owner’s other income": "प्रत्येकस्वामिनः अन्यः आयः",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "व्याजः, 30% कर्तनानन्तरं भाटकम् इत्यादि। प्रत्येकस्वामिने समानः मतः",
    "Each owner’s deductions, old regime only": "प्रत्येकस्वामिनः कर्तनानि, केवलं पुरातनव्यवस्थायाम्",
    "Presumptive tax for the sole proprietor": "एकलस्वामिने अनुमितकरः (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "वैकल्पिकम्: अनुमितकरयोजनां द्रष्टुम् (पुरातनी 44AD 44ADA च)",
    "What the business does": "व्यापारः किं करोति",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "वृत्तिः: सूचीस्थाः वृत्तयः, यथा वैद्यः, अधिवक्ता, अभियन्ता, वास्तुकारः, लेखाकारः, तान्त्रिकपरामर्शदाता च",
    "Turnover or gross receipts": "आवर्तः सकलप्राप्तयः वा", "Of which received in cash": "अस्मिन् नगदं प्राप्तम्",
    "The firm or LLP": "फर्म LLP वा", "Optional: partners’ pay and interest": "वैकल्पिकम्: साझेदारभुगतानं व्याजः च",
    "Pay to working partners, all of them": "सर्वेषां कार्यकरसाझेदाराणां भुगतानम्",
    "Leave blank to use the most the firm can deduct": "फर्म अधिकतमं यावत् न्यूनीकर्तुं शक्नोति, तत् ग्रहीतुं रिक्तं त्यजतु",
    "Partners’ capital, all of them": "सर्वेषां साझेदाराणां मूलधनम्", "For interest on capital": "मूलधने व्याजाय",
    "Interest on capital, % a year": "मूलधने व्याजः, % वार्षिकम्",
    "The company": "संस्था", "Optional: salary, dividend or keep it in": "वैकल्पिकम्: वेतनं, लाभांशः, संस्थायाम् एव रक्षणं वा",
    "Salary to directors, all of them, a year": "सर्वेषां निदेशकानां वेतनं, वार्षिकम्",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "वेतन-लाभांशयोः प्रत्येकं विभाजनं परीक्ष्य न्यूनतमकरयुक्तं ग्रहीतुं रिक्तं त्यजतु",
    "Profit left after the company’s tax": "संस्थाकरानन्तरम् अवशिष्टः लाभः",
    "Paid out as dividend": "लाभांशरूपेण (dividend) विभक्तः", "Kept in the company": "संस्थायां रक्षितः",
    "Partner salary and interest a firm can deduct": "फर्म कियत् साझेदारवेतनं व्याजं च न्यूनीकर्तुं शक्नोति",
    "Presumptive tax calculator": "अनुमितकरगणकम्", "Dividend tax calculator": "लाभांशकरगणकम्",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "स्वामिभ्यः भुगतानात् पूर्वं वार्षिकं व्यापारलाभं लिखतु। एतत् लाभे करस्य तुलनां करोति, अतः शून्यात् अधिकं धनं लिखतु।",
    "Sole proprietor": "एकलस्वामी", "Firm or LLP": "फर्म LLP वा", "Private company": "निजीसंस्था",
    "Business income": "व्यापारायः", "Money with you": "भवतः समीपे धनम्",
    "Firm’s tax": "फर्म-करः", "Partners’ tax": "साझेदाराणां करः", "Money with partners": "साझेदाराणां समीपे धनम्",
    "Company’s tax": "संस्थाकरः", "Directors’ tax": "निदेशकानां करः", "Money with directors": "निदेशकानां समीपे धनम्",
    "Profit": "लाभः", "Owners": "स्वामिनः",
    "Sole proprietor, on actual profit": "एकलस्वामी, वास्तविकलाभे", "Sole proprietor, presumptive": "एकलस्वामी, अनुमितकरः",
    "Firm or LLP, firm and partners together": "फर्म LLP वा, फर्म साझेदाराः च मिलित्वा",
    "Private company, company and directors together": "निजीसंस्था, संस्था निदेशकाः च मिलित्वा",
    "Kept in the company, taxed once": "संस्थायां रक्षितम्, एकवारं करः जातः",
    "Your turnover is less than your profit. Check the two figures.": "भवतः आवर्तः भवतः लाभात् न्यूनः। उभौ अङ्कौ परीक्षताम्।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>एकस्वामिनः फर्म न भवति।</b> साझेदार्यां न्यूनातिन्यूनं द्वौ साझेदारौ आवश्यकौ। तां द्रष्टुं 2 तदधिकान् वा स्वामिनः लिखतु।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "केवलम् आयकरः गणितः। पञ्जीकरणं, वार्षिकं फाइलिंग, लेखापरीक्षा, लेखाकर्मशुल्कं, GST, दायित्वं च न गणितानि, प्रायः तानि एव निर्णयं निर्धारयन्ति।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "इयं सूचना अस्ति, परामर्शः न; एषः आयकरविभागः नास्ति। दराः: वित्त-अधिनियम, 2026 आयकर-अधिनियम, 2025 इत्यस्य धारा 200 च।",
    "Sole proprietor: business income": "एकलस्वामी: व्यापारायः", "The whole profit, taxed to one owner": "सम्पूर्णः लाभः, एकस्वामिनि करः",
    "Sole proprietor: tax": "एकलस्वामी: करः",
    "Sole proprietor, presumptive: profit taken": "एकलस्वामी, अनुमितकरः: मतः लाभः",
    "6% of receipts by bank or UPI, 8% of cash": "वित्तकोष-UPI-द्वारा प्राप्तप्राप्तीनां 6%, नगदस्य 8%",
    "50% of gross receipts": "सकलप्राप्तीनां 50%", "Sole proprietor, presumptive: tax": "एकलस्वामी, अनुमितकरः: करः",
    "Firm: interest on capital": "फर्म: मूलधने व्याजः", "Firm: book profit": "फर्म: पुस्तकलाभः (book profit)", "Profit less interest": "लाभः न्यूनं व्याजः",
    "Firm: limit on partners’ pay": "फर्म: साझेदारभुगतानसीमा", "Firm: partners’ pay deducted": "फर्म: न्यूनीकृतं साझेदारभुगतानम्",
    "The most it can deduct, up to the book profit": "अधिकतमं यावत् न्यूनीकर्तुं शक्नोति, पुस्तकलाभपर्यन्तम्",
    "What you entered, up to the limit": "यत् भवता लिखितं, सीमापर्यन्तम्", "Firm: taxable profit": "फर्म: करयोग्यः लाभः",
    "Book profit less partners’ pay": "पुस्तकलाभः न्यूनं साझेदारभुगतानम्", "Firm: tax": "फर्म: करः",
    "Partners: tax on pay and interest": "साझेदाराः: भुगतानं व्याजे च करः", "Partners: share of profit": "साझेदाराः: लाभे भागः",
    "Tax-free in their hands": "तेषां हस्ते करमुक्तः",
    "Company: directors’ salary": "संस्था: निदेशकानां वेतनम्", "The split with the least tax, of every 1% step": "1% प्रत्येकपदात् न्यूनतमकरयुक्तं विभाजनम्",
    "What you entered": "यत् भवता लिखितम्", "Company: taxable profit": "संस्था: करयोग्यः लाभः", "Profit less salary": "लाभः न्यूनं वेतनम्",
    "Company: tax": "संस्था: करः", "Normal rate with cess": "सामान्यदरः, उपकरसहितः",
    "Company: tax at the normal rate, for comparison": "संस्था: सामान्यदरेण करः, तुलनायै",
    "Company: profit kept after its tax": "संस्था: करानन्तरं रक्षितः लाभः", "Not paid out this year": "अस्मिन् वर्षे न विभक्तः",
    "Company: dividend paid out": "संस्था: विभक्तः लाभांशः", "All the profit left after its tax": "संस्थाकरानन्तरम् अवशिष्टः सर्वः लाभः",
    "Directors: tax on salary and dividend": "निदेशकाः: वेतने लाभांशे च करः",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 मार्च $1 दिनाङ्के वयः"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "सम्पूर्णं, करवर्षस्य $1 कृते"),
    (r"^The firm can deduct up to (\d+)% simple$", "फर्म $1% पर्यन्तं साधारणव्याजं न्यूनीकर्तुं शक्नोति"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "न्यूनतमः करः $1-रूपेण: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1-रूपेण करः: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 लाभे, $2 इत्यस्मात् वर्षे $1 न्यूनम्।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>अनुमितकरयोजना न प्राप्यते।</b> $2 इत्यस्य $1 योजनायाः $3 सीमायाः अधिकः।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>अत्र अनुमितकरात् लाभः नास्ति।</b> योजना भवतः लाभं न्यूनातिन्यूनं $1 मन्यते, यः भवतः $2 तः अधिकः। ततः न्यूनं दर्शयितुं "
     "लेखपुस्तकानि (books of account) आवश्यकानि, सम्भवतः लेखापरीक्षा अपि।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>संस्था $1 स्वसमीपे रक्षति।</b> अद्यावधि तस्याः करः $2, किन्तु तस्मिन् धने केवलम् एकवारं करः जातः: लाभांशरूपेण विभाजने अंशधारकाः "
     "तस्मिन् स्वस्लैब-दरैः करं दास्यन्ति। अतः अत्र संस्था क्रमे न स्थापिता।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>निदेशकानां वेतनम् उचितं भवेत्।</b> प्रत्येकस्य $1 न्यूनीकरणयोग्यं मतम्; करनिर्धारणाधिकारिणे (Assessing Officer) सम्बद्धव्यक्तेः "
     "भुगतानं कार्यानुसारम् अधिकं प्रतीयते चेत्, अधिकः भागः न न्यूनीभवति (धारा 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "एकलस्वामिनः व्यापारः एकव्यक्तेः भवति, अतः तस्य अङ्कः सम्पूर्णलाभे एकव्यक्तेः करः। फर्म-संस्थाभ्यां भेदस्य एकः भागः "
     "लाभस्य $1 स्वामिषु विभाजनम्।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "मूलधने $1 व्याजः लाभात् अधिकः; केवलं $2 दत्तं मतम्।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "वर्षे $1% तः अधिकं व्याजं फर्म न्यूनीकर्तुं न शक्नोति, अतः $2% गृहीतम्।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "साझेदाराणां $1 भुगतानं $2 सीमायाः अधिकम्: फर्म $3 न्यूनीकरोति, अवशिष्टे फर्म-मध्ये करः भवति।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "साझेदारभुगतानानन्तरं फर्म-इत्यस्य $1 हानिः: अस्मिन् वर्षे तस्मिन् करः नास्ति; हानिः अग्रे नेतुं शक्यते।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 वेतनं लाभात् अधिकम्; $2 गृहीतम्, अतः संस्थायाः करयोग्यः लाभः नास्ति।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "स्लैब-दराः, $1, केवलम् अन्यायकरस्य उपरि"),
    (r"^Slab rates, " + _RG + r"$", "स्लैब-दराः, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 अथवा पुस्तकलाभस्य $2%, यत् अधिकम्"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 अथवा $3 इत्यस्य $2%, यत् अधिकम्, अवशिष्टस्य च $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, उपकरसहितम्"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (प्रत्येकस्मिन् $3 करः, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "धारा 200: $1%, $2% एकमुश्त-अधिभारेण उपकरेण च सह"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 पर्यन्तम् आवर्ते $1%, उपकरसहितम्"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (प्रत्येकम्: वेतनम् $3, लाभांशः $4, $5)"),
]
