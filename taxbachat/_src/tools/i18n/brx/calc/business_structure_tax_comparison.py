"""Bodo page brx/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.brx.ui import SHORT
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
    name="प्रप्राइटार, फार्म एबा कम्पानि: खाजनानि रुजुनाय",
    title=f"प्रप्राइटार, फार्म एबा कम्पानि: खाजनानि रुजुनाय, {Y} | {C.SITE_NAME}",
    desc=f"मोनसेल' बेपारनि मुनाफायाव {Y} नि आय खाजना नाय: हारसिङा गिरि, पार्टनारसिप फार्म एबा LLP, आरो प्राइभेट कम्पानि बादि, गिरिफोरा "
         "रां बोखावनायनि खाजना लोगो।",
    blurb="मोनसेल' बेपारनि मुनाफायाव हारसिङा गिरि, पार्टनारसिप फार्म एबा LLP, आरो फिसा प्राइभेट कम्पानिनि खाजना, गिरिफोरा रां बोखावनायनि खाजना लोगो।",
    h1="प्रप्राइटार, फार्म एबा कम्पानि: खाजनानि रुजुनाय",
    lede=f"मोनसे बोसोरनि बेपारनि मुनाफा लिर। खाजना बोसोर {Y} नि खाजना नाय: नोंथां बेखौ गावनो हारसिङा गिरि (sole proprietor) बादि चालायोब्ला, "
         "पार्टनारसिप फार्म एबा LLP बादि, एबा फिसा प्राइभेट कम्पानि बादि, गिरिफोरा रां बोखावब्ला लागोनाय खाजना लोगो। खाजनाल' "
         "सान खालामनाय जादों, महर फ्रोमबोनि गुबुन खरच नङा।",
    small="बेयो फोरमायथि, बुद्धि नङा; आय खाजना बिभाग एबा सरकारि अनस्था नङा। आय खाजनाल' सान खालामनाय जादों: आइन मानिनाय, अडिट, हिसाब-निकास आरो "
          "दायित्व (liability) नङा। गिरि फ्रोमबोखौ थाग्रा मानसि होनना गनायनाय जादों, समान बाहागो आरो मोनफान गुबुन आय लोगो, आरो गिरि फ्रोमबोआ खम खाजनानि "
          "बेबस्था सायखो। बेपारनि महर सायखनाय एबा सोलायनायनि सिगां चार्टार्ड एकाउन्टेन्टजों लोगो जा। " + SHORT,
    secs=[("महर फ्रोमबोनि हिसाब माबोरै जायो", [
        "हारसिङा गिरि: गासै मुनाफाया नोंथांनि बेपारनि आय, खम खाजनानि बेबस्थायाव नोंथांनि स्लेबनि दरजों। टार्नअभारआ प्रेजाम्पटिभ खाजना आसार "
        "(presumptive scheme) आव फैयोब्ला आरो बेनि मुनाफा (टार्नअभारनि 6% एबा 8%, पेसानि मोननाय रांनि 50%) नोंथांनि सैथो मुनाफानिख्रुइ खम "
        "जायोब्ला, बै अनजिमाखौबो दिन्थियो।",
        f"फार्म एबा LLP: फार्मआ केपिटेलआव सुद ({R['intMax']}% सिम) आरो हाबा मावग्रा पार्टनारफोरनि दरमाहा दफा 35(e) नि सिमा सिम खमायो: "
        f"बुक प्रफिटनि गिबि {_inr(R['slab'])} आव {_inr(R['floor'])} एबा {R['pct1']}%, जेबे बांसिन, आरो बाकिनि {R['pct2']}%। "
        f"फार्मआ थानाय रांआव {_FIRM_R} (आरो सेस) होयो; पार्टनारफोरा दरमाहा आरो सुदआव गावनि स्लेबनि दरजों (दफा 26(2)(g)); मुनाफायाव "
        "बिसोरनि बाहागोआ खाजना-गैयि (अनुसूचि III, सारि 2)।",
        f"कम्पानि: कम्पानिया डाइरेक्टारफोरनि दरमाहा खमायो आरो बाकियाव दफा 200 नि सिङाव {_C2_R} (सेस आरो सारचार्ज लोगो {_C2_ALL}) होयो, एबा "
        "सादारन दर, खम जायोब्ला। बेनि खाजनानि उनाव थानाय रांआ डिभिडेन्ड (dividend) बादि रानजायो एबा कम्पानियाव थायो। डाइरेक्टारफोरा दरमाहा "
        "(स्टेन्डार्ड डिडाकसननि उनाव) आरो डिभिडेन्डआव गावनि स्लेबनि दरजों खाजना होयो। नोंथां दरमाहा लिराब्ला दरमाहा गैयिनिफ्राय गासै मुनाफा सिम, 1% नि "
        "आगानाव रानसारनाय फ्रोमबोखौ नायसंनाय जायो।",
        "रुजुनाय: गासै रांआ बेपारआव खाजना आरो बेनि थाखाय गिरिफोराव लागोनाय गुबुन खाजना। कम्पानियाव दोननाय रांआ खेबसेल' खाजना होखांदों, "
        "बेनिखायनो बेखौ गुबुनै दिन्थियो: रानब्ला गुबुन खाजना लागोन।"]),
          ("आरो मा मिथिनांगौ", [
        "बेयो आय खाजनानि रुजुनायल'। रेजिस्ट्रेसन, कम्पानि एबा LLP नि बोसोरनि फाइलिं आरो अडिट, हिसाब-निकासनि फि, GST आरो LLP एबा कम्पानिनिफ्राय "
        "मोननाय सिमा थानाय दायित्व बेयाव गैया, आरो सोरखोन्दो खाजनानि फारागोनिख्रुइ बांसिन गोनां।",
        f"कम्पानिया जेब्लाबो खम खाजनानि नङा: {_C2_ALL} नि दरआ कम्पानियाव दोननाय रांआवल'। डिभिडेन्ड बादि रानब्ला शेयार गिरिया बेयाव फिन "
        "स्लेबनि दरजों खाजना होयो (दफा 92(2)(a))।",
        "शेयार गिरि डाइरेक्टारनि दरमाहाया हाबानि हिसाबै थार जानांगौ। सोमोन्दो दंनाय मानसिनो होनाय रांआ एसेसिं अफिसारनो बांसिन मोनब्ला "
        "बेयो खमा (दफा 36(2), गोजाम 40A(2))।",
        "दफा 200 नि राहाखौ खेबसे लाब्ला फिन होखारनो हाया, आरो कम्पानिया बेनि थाखाय गोबां गुबुन डिडाकसन नागारो। फार्म आरो कम्पानिनि "
        "दरफोरा बित्त आइन, 2026 निफ्राय।",
        "LLP आव आय खाजना फार्म बादिल' लागो। बेपारनि प्रेजाम्पटिभ खाजना आसारआ LLP नि थाखाय नङा; बे कैलकुलेटरआ बेखौ हारसिङा गिरि "
        "नि थाखायल' दिन्थियो।",
        "खाजनानि थाखाय ल' महर सोलायनो नाङा: सोलायनायनि गावनि खरच आरो खाजना फिथाइ दं। बेखौ गिबि नायनाय होनना गनाय आरो अनजिमाफोरखौ चार्टार्ड एकाउन्टेन्टनि "
        "खाथियाव लाबो।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Bodo)
    "Sole proprietor": "हारसिङा गिरि (sole proprietor)", "Sole proprietor (presumptive)": "हारसिङा गिरि (प्रेजाम्पटिभ खाजना)",
    "Firm or LLP": "फार्म एबा LLP", "Private company": "प्राइभेट कम्पानि",
    "sole proprietor": "हारसिङा गिरि", "sole proprietor (presumptive)": "हारसिङा गिरि (प्रेजाम्पटिभ खाजना)",
    "firm or LLP": "फार्म एबा LLP", "firm or llp": "फार्म एबा LLP", "private company": "प्राइभेट कम्पानि",
    "Receipts": "मोननाय रां",
    " with surcharge and marginal relief": " सारचार्ज (surcharge) आरो मार्जिनेल रिलिफ लोगो",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "बेपार", "Profit a year, before paying the owners": "बोसोरनि मुनाफा, गिरिफोरनो होनायनि सिगां",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "मोननाय रां बिखावनानै बेपारनि खरच, गिरिफोरनो जेबो दरमाहा, पार्टनारफोरनो होनाय एबा सुदनि सिगां",
    "How many owners": "बेसेबां गिरि",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "फार्मआव हाबा मावग्रा पार्टनार, एबा कम्पानिनि शेयार दंनाय डाइरेक्टार। हारसिङा गिरिनि बेपारआ जेब्लाबो सासेनि।",
    "Each owner’s own position": "गिरि फ्रोमबोनि गावनि थाखो", "Each owner’s other income": "गिरि फ्रोमबोनि गुबुन आय",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "सुद, 30% डिडाकसननि उनाव भारा बादि। गिरि फ्रोमबोनि थाखाय मोनफानल' होनना गनायनाय",
    "Each owner’s deductions, old regime only": "गिरि फ्रोमबोनि डिडाकसन, गोजाम बेबस्थायावल'",
    "Presumptive tax for the sole proprietor": "हारसिङा गिरिनि थाखाय प्रेजाम्पटिभ खाजना (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "नांगौ नङा: प्रेजाम्पटिभ खाजना आसार नायनो (गोजाम 44AD आरो 44ADA)",
    "What the business does": "बेपारआ मा मावो",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "पेसा: फारियाव दंनाय पेसा, जेरै डाक्टर, उकिल, इन्जिनियार, आर्किटेक्ट, एकाउन्टेन्ट आरो टेकनिकेल बुद्धि होग्रा",
    "Turnover or gross receipts": "टार्नअभार एबा गासै मोननाय रां", "Of which received in cash": "बेयाव नगद मोननाय",
    "The firm or LLP": "फार्म एबा LLP", "Optional: partners’ pay and interest": "नांगौ नङा: पार्टनारफोरनो होनाय आरो सुद",
    "Pay to working partners, all of them": "हाबा मावग्रा गासै पार्टनारनो होनाय",
    "Leave blank to use the most the firm can deduct": "फार्मआ गासैनिख्रुइ बांसिन जेसेबां खमायनो हायो, बेखौ लानो लांदां दोन",
    "Partners’ capital, all of them": "गासै पार्टनारनि केपिटेल", "For interest on capital": "केपिटेलआव सुदनि थाखाय",
    "Interest on capital, % a year": "केपिटेलआव सुद, % बोसोरनि",
    "The company": "कम्पानि", "Optional: salary, dividend or keep it in": "नांगौ नङा: दरमाहा, डिभिडेन्ड एबा कम्पानियावल' दोन",
    "Salary to directors, all of them, a year": "गासै डाइरेक्टारनि दरमाहा, बोसोरनि",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "दरमाहा आरो डिभिडेन्डनि रानसारनाय फ्रोमबोखौ नायसंनानै गासैनिख्रुइ खम खाजनानिखौ लानो लांदां दोन",
    "Profit left after the company’s tax": "कम्पानिनि खाजनानि उनाव थानाय मुनाफा",
    "Paid out as dividend": "डिभिडेन्ड (dividend) बादि राननाय", "Kept in the company": "कम्पानियाव दोननाय",
    "Partner salary and interest a firm can deduct": "फार्मआ बेसेबां पार्टनार दरमाहा आरो सुद खमायनो हायो",
    "Presumptive tax calculator": "प्रेजाम्पटिभ खाजना कैलकुलेटर", "Dividend tax calculator": "डिभिडेन्ड खाजना कैलकुलेटर",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "गिरिफोरनो होनायनि सिगां, बोसोरनि बेपारनि मुनाफा लिर। बेयो मुनाफायाव खाजना रुजुयो, बेनिखायनो लाथिनिख्रुइ बांसिन रां लिर।",
    "Sole proprietor": "हारसिङा गिरि", "Firm or LLP": "फार्म एबा LLP", "Private company": "प्राइभेट कम्पानि",
    "Business income": "बेपारनि आय", "Money with you": "नोंथांनि खाथियाव रां",
    "Firm’s tax": "फार्मनि खाजना", "Partners’ tax": "पार्टनारफोरनि खाजना", "Money with partners": "पार्टनारफोरनि खाथियाव रां",
    "Company’s tax": "कम्पानिनि खाजना", "Directors’ tax": "डाइरेक्टारफोरनि खाजना", "Money with directors": "डाइरेक्टारफोरनि खाथियाव रां",
    "Profit": "मुनाफा", "Owners": "गिरि",
    "Sole proprietor, on actual profit": "हारसिङा गिरि, सैथो मुनाफायाव", "Sole proprietor, presumptive": "हारसिङा गिरि, प्रेजाम्पटिभ खाजना",
    "Firm or LLP, firm and partners together": "फार्म एबा LLP, फार्म आरो पार्टनार लोगो",
    "Private company, company and directors together": "प्राइभेट कम्पानि, कम्पानि आरो डाइरेक्टार लोगो",
    "Kept in the company, taxed once": "कम्पानियाव दोननाय, खेबसे खाजना लागोनाय",
    "Your turnover is less than your profit. Check the two figures.": "नोंथांनि टार्नअभारआ नोंथांनि मुनाफानिख्रुइ खम। मोननै अनजिमाखौबो नायसं।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>सासे गिरिनि फार्म जाया।</b> पार्टनारसिपआव खमैबो सानै पार्टनार नांगौ। बेखौ नायनो 2 एबा बांसिन गिरि लिर।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "आय खाजनाल' सान खालामनाय जादों। रेजिस्ट्रेसन, बोसोरनि फाइलिं, अडिट, हिसाब-निकासनि फि, GST आरो दायित्व सान खालामाखै, आरो सोरखोन्दो बेफोरानो थागायनाय थिक खालामो।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "बेयो फोरमायथि, बुद्धि नङा; बेयो आय खाजना बिभाग नङा। दर: बित्त आइन, 2026 आरो आय खाजना आइन, 2025 नि दफा 200।",
    "Sole proprietor: business income": "हारसिङा गिरि: बेपारनि आय", "The whole profit, taxed to one owner": "गासै मुनाफा, सासे गिरियाव खाजना",
    "Sole proprietor: tax": "हारसिङा गिरि: खाजना",
    "Sole proprietor, presumptive: profit taken": "हारसिङा गिरि, प्रेजाम्पटिभ खाजना: गनायनाय मुनाफा",
    "6% of receipts by bank or UPI, 8% of cash": "बेंक एबा UPI जों मोननाय रांनि 6%, नगदनि 8%",
    "50% of gross receipts": "गासै मोननाय रांनि 50%", "Sole proprietor, presumptive: tax": "हारसिङा गिरि, प्रेजाम्पटिभ खाजना: खाजना",
    "Firm: interest on capital": "फार्म: केपिटेलआव सुद", "Firm: book profit": "फार्म: बुक प्रफिट", "Profit less interest": "मुनाफा बिखावनानै सुद",
    "Firm: limit on partners’ pay": "फार्म: पार्टनारफोरनो होनायनि सिमा", "Firm: partners’ pay deducted": "फार्म: खमायनाय पार्टनारफोरनो होनाय",
    "The most it can deduct, up to the book profit": "गासैनिख्रुइ बांसिन जेसेबां खमायनो हायो, बुक प्रफिट सिम",
    "What you entered, up to the limit": "नोंथांनि लिरनाय, सिमा सिम", "Firm: taxable profit": "फार्म: खाजना गोनां मुनाफा",
    "Book profit less partners’ pay": "बुक प्रफिट बिखावनानै पार्टनारफोरनो होनाय", "Firm: tax": "फार्म: खाजना",
    "Partners: tax on pay and interest": "पार्टनार: होनाय आरो सुदआव खाजना", "Partners: share of profit": "पार्टनार: मुनाफायाव बाहागो",
    "Tax-free in their hands": "बिसोरनि खाथियाव खाजना-गैयि",
    "Company: directors’ salary": "कम्पानि: डाइरेक्टारफोरनि दरमाहा", "The split with the least tax, of every 1% step": "1% नि आगान फ्रोमबोनि गेजेराव गासैनिख्रुइ खम खाजनानि रानसारनाय",
    "What you entered": "नोंथांनि लिरनाय", "Company: taxable profit": "कम्पानि: खाजना गोनां मुनाफा", "Profit less salary": "मुनाफा बिखावनानै दरमाहा",
    "Company: tax": "कम्पानि: खाजना", "Normal rate with cess": "सादारन दर, सेस लोगो",
    "Company: tax at the normal rate, for comparison": "कम्पानि: सादारन दरजों खाजना, रुजुनो",
    "Company: profit kept after its tax": "कम्पानि: खाजनानि उनाव दोननाय मुनाफा", "Not paid out this year": "बे बोसोराव रानाखै",
    "Company: dividend paid out": "कम्पानि: राननाय डिभिडेन्ड", "All the profit left after its tax": "कम्पानिनि खाजनानि उनाव थानाय गासै मुनाफा",
    "Directors: tax on salary and dividend": "डाइरेक्टार: दरमाहा आरो डिभिडेन्डआव खाजना",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 मार्स $1 आव बैसो"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "गासैबो, खाजना बोसोर $1 नि थाखाय"),
    (r"^The firm can deduct up to (\d+)% simple$", "फार्मआ $1% सिम सादारन सुद खमायनो हायो"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "$1 बादि गासैनिख्रुइ खम खाजना: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 बादि खाजना: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 नि मुनाफायाव, $2 निख्रुइ बोसोराव $1 खम।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>प्रेजाम्पटिभ खाजना आसार मोनाखै।</b> $2 नि $1 आ आसारनि $3 नि सिमानिख्रुइ बांसिन।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>बेयाव प्रेजाम्पटिभ खाजनानिफ्राय फायदा गैया।</b> आसारआ नोंथांनि मुनाफाखौ खमैबो $1 होनना गनायो, जाय नोंथांनि $2 निख्रुइ बांसिन। बेनिख्रुइ खम दिन्थिनो "
     "हिसाब बहि (books of account) नांगौ, आरो अडिटबो नांगौ जानो हायो।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>कम्पानिया $1 गावआव दोनो।</b> दासिम बेनि खाजना $2, नाथाय बै रांआव खेबसेल' खाजना लागोदों: डिभिडेन्ड बादि रानब्ला शेयार गिरिफोरा "
     "बेयाव गावनि स्लेबनि दरजों खाजना होगोन। बेनिखायनो बेयाव कम्पानिखौ सारियाव दोनाखै।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>डाइरेक्टारफोरनि दरमाहा थार जानांगौ।</b> सासे सासेनि $1 खमायनो हानाय होनना गनायनाय जादों; एसेसिं अफिसार (Assessing Officer) नो सोमोन्दो दंनाय मानसि "
     "नो होनाय रांआ हाबानि हिसाबै बांसिन मोनब्ला, बांसिन बाहागोआ खमा (दफा 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "हारसिङा गिरिनि बेपारआ सासे मानसिनि, बेनिखायनो बेनि अनजिमाया गासै मुनाफायाव सासे मानसिनि खाजना। फार्म एबा कम्पानिजों फारागोनि मोनसे बाहागो "
     "मुनाफानि $1 गिरिफोरनि गेजेराव रानजानाय।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "केपिटेलआव $1 नि सुदआ मुनाफानिख्रुइ बांसिन; $2 ल' होनाय होनना गनायनाय जादों।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "बोसोराव $1% निख्रुइ बांसिन सुद फार्मआ खमायनो हाया, बेनिखायनो $2% लानाय जादों।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "पार्टनारफोरनो होनाय $1 आ $2 नि सिमानिख्रुइ बांसिन: फार्मआ $3 खमायो, आरो बाकियाव फार्मआव खाजना लागो।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "पार्टनारफोरनो होनायनि उनाव फार्मआव $1 नि लोकसान: बे बोसोराव बेयाव खाजना गैया; लोकसानखौ सिगांथिं लाबोनो हायो।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 नि दरमाहाया मुनाफानिख्रुइ बांसिन; $2 लानाय जादों, बेनिखायनो कम्पानिनि खाजना गोनां मुनाफा गैया।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "स्लेबनि दर, $1, गुबुन आयनि खाजनानि सायावल'"),
    (r"^Slab rates, " + _RG + r"$", "स्लेबनि दर, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 एबा बुक प्रफिटनि $2%, जेबे बांसिन"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 एबा $3 नि $2%, जेबे बांसिन, आरो बाकिनि $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, सेस लोगो"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (सासे सासेयाव $3 नि खाजना, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "दफा 200: $1%, $2% नि फ्लेट सारचार्ज आरो सेस लोगो"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 सिमनि टार्नअभारआव $1%, सेस लोगो"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (सासे सासे: दरमाहा $3, डिभिडेन्ड $4, $5)"),
]
