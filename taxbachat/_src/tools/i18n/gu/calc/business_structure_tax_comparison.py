"""Gujarati page gu/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.gu.ui import SHORT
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
    name="પ્રોપ્રાઇટર, ફર્મ કે કંપની: ટેક્સની સરખામણી",
    title=f"પ્રોપ્રાઇટર, ફર્મ કે કંપની: ટેક્સની સરખામણી, {Y} | {C.SITE_NAME}",
    desc=f"એક જ ધંધાકીય નફા પર {Y}નો ઇન્કમ ટેક્સ જુઓ: એકલા માલિક, ભાગીદારી ફર્મ કે LLP, અને પ્રાઇવેટ કંપની તરીકે, માલિકોના "
         "પૈસા ઉપાડવાના ટેક્સ સહિત.",
    blurb="એક જ ધંધાકીય નફા પર એકલા માલિક, ભાગીદારી ફર્મ કે LLP, અને નાની પ્રાઇવેટ કંપનીનો ટેક્સ, માલિકોના પૈસા ઉપાડવાના ટેક્સ સહિત.",
    h1="પ્રોપ્રાઇટર, ફર્મ કે કંપની: ટેક્સની સરખામણી",
    lede=f"એક વર્ષનો ધંધાકીય નફો નાખો. ટેક્સ વર્ષ {Y}નો ટેક્સ જુઓ: જો તમે તેને જાતે એકલા માલિક (sole proprietor) તરીકે ચલાવો, "
         "ભાગીદારી ફર્મ કે LLP તરીકે, કે નાની પ્રાઇવેટ કંપની તરીકે, માલિકો પૈસા ઉપાડે ત્યારે લાગતા ટેક્સ સહિત. ફક્ત ટેક્સ "
         "ગણ્યો છે, દરેક માળખાના બીજા ખર્ચ નહીં.",
    small="આ માહિતી છે, સલાહ નથી; આવકવેરા વિભાગ કે કોઈ સરકારી સંસ્થા નથી. ફક્ત ઇન્કમ ટેક્સ ગણ્યો છે: પાલન, ઑડિટ, હિસાબ અને "
          "જવાબદારી (liability) નહીં. દરેક માલિક નિવાસી વ્યક્તિ ગણ્યા છે, સરખા હિસ્સા અને સરખી બીજી આવક સાથે, અને દરેક માલિક સસ્તી "
          "વ્યવસ્થા પસંદ કરે છે. ધંધાનું માળખું પસંદ કરતાં કે બદલતાં પહેલાં ચાર્ટર્ડ એકાઉન્ટન્ટને મળો. " + SHORT,
    secs=[("દરેક માળખાનો હિસાબ કેવી રીતે થાય છે", [
        "એકલા માલિક: આખો નફો તમારી ધંધાની આવક છે, સસ્તી વ્યવસ્થામાં તમારા સ્લેબના દરે. ટર્નઓવર અંદાજિત ટેક્સ યોજના "
        "(presumptive scheme)માં આવતું હોય અને તેનો નફો (ટર્નઓવરના 6% કે 8%, વ્યવસાયની આવકના 50%) તમારા ખરેખરના નફાથી ઓછો "
        "હોય, તો એ આંકડો પણ બતાવાય છે.",
        f"ફર્મ કે LLP: ફર્મ મૂડી પર વ્યાજ ({R['intMax']}% સુધી) અને કામ કરતા ભાગીદારોનો પગાર કલમ 35(e)ની મર્યાદા સુધી બાદ કરે છે: "
        f"બુક પ્રોફિટના પહેલા {_inr(R['slab'])} પર {_inr(R['floor'])} કે {R['pct1']}%, જે વધુ હોય, અને બાકીના {R['pct2']}%. "
        f"ફર્મ બાકીની રકમ પર {_FIRM_R} (અને સેસ) ભરે છે; ભાગીદારો પગાર અને વ્યાજ પર પોતાના સ્લેબ દરે (કલમ 26(2)(g)); નફામાં "
        "તેમનો હિસ્સો ટેક્સ-ફ્રી છે (અનુસૂચિ III, ક્રમ 2).",
        f"કંપની: કંપની ડિરેક્ટરોનો પગાર બાદ કરે છે અને બાકી પર કલમ 200 હેઠળ {_C2_R} (સેસ અને સરચાર્જ મળીને {_C2_ALL}) ભરે છે, અથવા "
        "સામાન્ય દર, જો ઓછો હોય. તેના ટેક્સ પછી બચેલા પૈસા ડિવિડન્ડ (dividend) તરીકે વહેંચાય છે કે કંપનીમાં રહે છે. ડિરેક્ટરો પગાર "
        "(સ્ટાન્ડર્ડ ડિડક્શન પછી) અને ડિવિડન્ડ પર પોતાના સ્લેબ દરે ટેક્સ ભરે છે. તમે પગાર ન નાખો તો પગાર વિનાથી આખા નફા સુધી, 1%નાં "
        "પગલાંમાં દરેક વહેંચણી અજમાવાય છે.",
        "સરખામણી: કુલ રકમ એટલે ધંધા પરનો ટેક્સ અને તેના કારણે માલિકો પર લાગેલો વધારાનો ટેક્સ. કંપનીમાં રાખેલા પૈસા પર ફક્ત એક વાર ટેક્સ લાગ્યો છે, "
        "એટલે તે અલગ બતાવાય છે: વહેંચો ત્યારે વધુ ટેક્સ લાગશે."]),
          ("બીજું શું જાણવું", [
        "આ ફક્ત ઇન્કમ ટેક્સની સરખામણી છે. રજિસ્ટ્રેશન, કંપની કે LLPની વાર્ષિક ફાઇલિંગ અને ઑડિટ, હિસાબની ફી, GST અને LLP કે કંપનીથી "
        "મળતી મર્યાદિત જવાબદારી આમાં નથી, અને ઘણી વાર ટેક્સના ફરક કરતાં વધુ મહત્ત્વની હોય છે.",
        f"કંપની હંમેશાં સસ્તી નથી: {_C2_ALL}નો દર ફક્ત કંપનીમાં રાખેલા પૈસા પર છે. ડિવિડન્ડ તરીકે વહેંચો ત્યારે શેરધારક તેના પર ફરી "
        "સ્લેબ દરે ટેક્સ ભરે છે (કલમ 92(2)(a)).",
        "શેરધારક ડિરેક્ટરનો પગાર કામના હિસાબે વાજબી હોવો જોઈએ. સંબંધિત વ્યક્તિને આપેલી ચુકવણી આકારણી અધિકારીને વધુ લાગે તો "
        "એ બાદ મળતી નથી (કલમ 36(2), જૂની 40A(2)).",
        "કલમ 200નો વિકલ્પ એક વાર લીધા પછી પાછો ખેંચાતો નથી, અને કંપની એના માટે મોટા ભાગની ખાસ કપાતો છોડે છે. ફર્મ અને કંપનીના "
        "દર નાણાં અધિનિયમ, 2026 પરથી છે.",
        "LLP પર ઇન્કમ ટેક્સ ફર્મની જેમ જ લાગે છે. ધંધાની અંદાજિત ટેક્સ યોજના LLP માટે નથી; આ કેલ્ક્યુલેટર એને ફક્ત એકલા માલિક "
        "માટે બતાવે છે.",
        "ફક્ત ટેક્સ માટે માળખું ન બદલો: બદલવાના પોતાના ખર્ચ અને ટેક્સ પરિણામ છે. આને પહેલી નજર ગણો અને આંકડા ચાર્ટર્ડ એકાઉન્ટન્ટ "
        "પાસે લઈ જાઓ."])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Hindi)
    "Sole proprietor": "એકલા માલિક (sole proprietor)", "Sole proprietor (presumptive)": "એકલા માલિક (અંદાજિત ટેક્સ)",
    "Firm or LLP": "ફર્મ કે LLP", "Private company": "પ્રાઇવેટ કંપની",
    "sole proprietor": "એકલા માલિક", "sole proprietor (presumptive)": "એકલા માલિક (અંદાજિત ટેક્સ)",
    "firm or LLP": "ફર્મ કે LLP", "firm or llp": "ફર્મ કે LLP", "private company": "પ્રાઇવેટ કંપની",
    "Receipts": "આવક",
    " with surcharge and marginal relief": " સરચાર્જ (surcharge) અને માર્જિનલ રાહત સાથે",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "ધંધો", "Profit a year, before paying the owners": "વર્ષનો નફો, માલિકોને ચૂકવતાં પહેલાં",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "આવક બાદ ધંધાના ખર્ચ, માલિકોને કોઈ પગાર, ભાગીદારોની ચુકવણી કે વ્યાજ પહેલાં",
    "How many owners": "કેટલા માલિક",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "ફર્મમાં કામ કરતા ભાગીદારો, કે કંપનીમાં શેરના માલિક ડિરેક્ટરો. એકલા માલિકીના ધંધામાં હંમેશાં એક.",
    "Each owner’s own position": "દરેક માલિકની પોતાની સ્થિતિ", "Each owner’s other income": "દરેક માલિકની બીજી આવક",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "વ્યાજ, 30% કપાત પછીનું ભાડું અને બાકીનું. દરેક માલિક માટે સરખું ગણ્યું છે",
    "Each owner’s deductions, old regime only": "દરેક માલિકની કપાતો, ફક્ત જૂની વ્યવસ્થા",
    "Presumptive tax for the sole proprietor": "એકલા માલિક માટે અંદાજિત ટેક્સ",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "વૈકલ્પિક: અંદાજિત ટેક્સ યોજના જોવા માટે (જૂની 44AD અને 44ADA)",
    "What the business does": "ધંધો શું કરે છે",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "વ્યવસાય: નક્કી કરેલા, જેમ કે ડૉક્ટર, વકીલ, એન્જિનિયર, આર્કિટેક્ટ, એકાઉન્ટન્ટ અને ટેકનિકલ કન્સલ્ટન્ટ",
    "Turnover or gross receipts": "ટર્નઓવર કે કુલ આવક", "Of which received in cash": "એમાંથી રોકડમાં મળેલું",
    "The firm or LLP": "ફર્મ કે LLP", "Optional: partners’ pay and interest": "વૈકલ્પિક: ભાગીદારોનો પગાર અને વ્યાજ",
    "Pay to working partners, all of them": "કામ કરતા ભાગીદારોનો પગાર, બધાનો",
    "Leave blank to use the most the firm can deduct": "ફર્મ વધુમાં વધુ જેટલું બાદ કરી શકે તે વાપરવા ખાલી રાખો",
    "Partners’ capital, all of them": "ભાગીદારોની મૂડી, બધાની", "For interest on capital": "મૂડી પર વ્યાજ માટે",
    "Interest on capital, % a year": "મૂડી પર વ્યાજ, વર્ષે %",
    "The company": "કંપની", "Optional: salary, dividend or keep it in": "વૈકલ્પિક: પગાર, ડિવિડન્ડ કે કંપનીમાં રાખવું",
    "Salary to directors, all of them, a year": "ડિરેક્ટરોનો પગાર, બધાનો, વર્ષે",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "પગાર અને ડિવિડન્ડની દરેક વહેંચણી અજમાવી સૌથી ઓછા ટેક્સવાળી વાપરવા ખાલી રાખો",
    "Profit left after the company’s tax": "કંપનીના ટેક્સ પછી બચેલો નફો",
    "Paid out as dividend": "ડિવિડન્ડ તરીકે વહેંચાયેલો", "Kept in the company": "કંપનીમાં રાખેલો",
    "Partner salary and interest a firm can deduct": "ફર્મ બાદ કરી શકે તે ભાગીદારોનો પગાર અને વ્યાજ",
    "Presumptive tax calculator": "અંદાજિત ટેક્સ કેલ્ક્યુલેટર", "Dividend tax calculator": "ડિવિડન્ડ ટેક્સ કેલ્ક્યુલેટર",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "માલિકોને ચૂકવતાં પહેલાંનો વર્ષનો ધંધાકીય નફો નાખો. આ નફા પરના ટેક્સની સરખામણી છે, એટલે શૂન્યથી વધુ આંકડો નાખો.",
    "Sole proprietor": "એકલા માલિક", "Firm or LLP": "ફર્મ કે LLP", "Private company": "પ્રાઇવેટ કંપની",
    "Business income": "ધંધાની આવક", "Money with you": "તમારી પાસે પૈસા",
    "Firm’s tax": "ફર્મનો ટેક્સ", "Partners’ tax": "ભાગીદારોનો ટેક્સ", "Money with partners": "ભાગીદારો પાસે પૈસા",
    "Company’s tax": "કંપનીનો ટેક્સ", "Directors’ tax": "ડિરેક્ટરોનો ટેક્સ", "Money with directors": "ડિરેક્ટરો પાસે પૈસા",
    "Profit": "નફો", "Owners": "માલિકો",
    "Sole proprietor, on actual profit": "એકલા માલિક, ખરેખરના નફા પર", "Sole proprietor, presumptive": "એકલા માલિક, અંદાજિત",
    "Firm or LLP, firm and partners together": "ફર્મ કે LLP, ફર્મ અને ભાગીદારો મળીને",
    "Private company, company and directors together": "પ્રાઇવેટ કંપની, કંપની અને ડિરેક્ટરો મળીને",
    "Kept in the company, taxed once": "કંપનીમાં રાખેલું, એક વાર ટેક્સ લાગેલું",
    "Your turnover is less than your profit. Check the two figures.": "તમારું ટર્નઓવર તમારા નફા કરતાં ઓછું છે. બંને આંકડા ચકાસો.",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>એક માલિકવાળી ફર્મ નહીં.</b> ભાગીદારીમાં ઓછામાં ઓછા બે ભાગીદાર જોઈએ. એ જોવા 2 કે વધુ માલિક નાખો.",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "ફક્ત ઇન્કમ ટેક્સ ગણે છે. રજિસ્ટ્રેશન, વાર્ષિક ફાઇલિંગ, ઑડિટ, હિસાબની ફી, GST અને જવાબદારી ગણ્યાં નથી, અને ઘણી વાર એ જ પસંદગી નક્કી કરે છે.",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "આ માહિતી છે, સલાહ નથી; આવકવેરા વિભાગ નથી. દર: નાણાં અધિનિયમ, 2026 અને આવકવેરા અધિનિયમ, 2025ની કલમ 200.",
    "Sole proprietor: business income": "એકલા માલિક: ધંધાની આવક", "The whole profit, taxed to one owner": "આખો નફો, એક માલિક પર ટેક્સ",
    "Sole proprietor: tax": "એકલા માલિક: ટેક્સ",
    "Sole proprietor, presumptive: profit taken": "એકલા માલિક, અંદાજિત: ગણેલો નફો",
    "6% of receipts by bank or UPI, 8% of cash": "બેંક કે UPIથી આવકના 6%, રોકડના 8%",
    "50% of gross receipts": "કુલ આવકના 50%", "Sole proprietor, presumptive: tax": "એકલા માલિક, અંદાજિત: ટેક્સ",
    "Firm: interest on capital": "ફર્મ: મૂડી પર વ્યાજ", "Firm: book profit": "ફર્મ: બુક પ્રોફિટ", "Profit less interest": "નફો બાદ વ્યાજ",
    "Firm: limit on partners’ pay": "ફર્મ: ભાગીદારોના પગારની મર્યાદા", "Firm: partners’ pay deducted": "ફર્મ: બાદ કરેલો ભાગીદારોનો પગાર",
    "The most it can deduct, up to the book profit": "વધુમાં વધુ બાદ થઈ શકે તેટલું, બુક પ્રોફિટ સુધી",
    "What you entered, up to the limit": "તમે નાખ્યું તે, મર્યાદા સુધી", "Firm: taxable profit": "ફર્મ: કરપાત્ર નફો",
    "Book profit less partners’ pay": "બુક પ્રોફિટ બાદ ભાગીદારોનો પગાર", "Firm: tax": "ફર્મ: ટેક્સ",
    "Partners: tax on pay and interest": "ભાગીદારો: પગાર અને વ્યાજ પર ટેક્સ", "Partners: share of profit": "ભાગીદારો: નફામાં હિસ્સો",
    "Tax-free in their hands": "તેમના હાથમાં ટેક્સ-ફ્રી",
    "Company: directors’ salary": "કંપની: ડિરેક્ટરોનો પગાર", "The split with the least tax, of every 1% step": "1%નાં દરેક પગલામાંથી સૌથી ઓછા ટેક્સવાળી વહેંચણી",
    "What you entered": "તમે નાખ્યું તે", "Company: taxable profit": "કંપની: કરપાત્ર નફો", "Profit less salary": "નફો બાદ પગાર",
    "Company: tax": "કંપની: ટેક્સ", "Normal rate with cess": "સેસ સાથે સામાન્ય દર",
    "Company: tax at the normal rate, for comparison": "કંપની: સરખામણી માટે સામાન્ય દરે ટેક્સ",
    "Company: profit kept after its tax": "કંપની: ટેક્સ પછી રાખેલો નફો", "Not paid out this year": "આ વર્ષે વહેંચ્યો નથી",
    "Company: dividend paid out": "કંપની: વહેંચાયેલું ડિવિડન્ડ", "All the profit left after its tax": "કંપનીના ટેક્સ પછી બચેલો આખો નફો",
    "Directors: tax on salary and dividend": "ડિરેક્ટરો: પગાર અને ડિવિડન્ડ પર ટેક્સ",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 માર્ચ $1ના રોજ ઉંમર"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "આખું, ટેક્સ વર્ષ $1 માટે"),
    (r"^The firm can deduct up to (\d+)% simple$", "ફર્મ $1% સુધી સાદું વ્યાજ બાદ કરી શકે"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "સૌથી ઓછો ટેક્સ $1 તરીકે: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 તરીકે ટેક્સ: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3ના નફા પર, $2 કરતાં વર્ષે $1 ઓછો."),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>અંદાજિત ટેક્સ યોજના મળતી નથી.</b> $2નું $1 યોજનાની $3ની મર્યાદાથી વધુ છે."),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>અહીં અંદાજિત ટેક્સથી ફાયદો નથી.</b> યોજના તમારો નફો ઓછામાં ઓછો $1 માને છે, જે તમારા $2 કરતાં વધુ છે. એનાથી ઓછો બતાવવા "
     "હિસાબી ચોપડા (books of account) જોઈએ, અને કદાચ ઑડિટ પણ."),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>કંપની $1 પોતાની પાસે રાખે છે.</b> અત્યાર સુધી તેનો ટેક્સ $2 છે, પણ એ પૈસા પર ફક્ત એક વાર ટેક્સ લાગ્યો છે: ડિવિડન્ડ તરીકે વહેંચો ત્યારે શેરધારકો "
     "તેના પર પોતાના સ્લેબ દરે ટેક્સ ભરશે. એટલે અહીં કંપનીને ક્રમમાં મૂકી નથી."),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ડિરેક્ટરોનો પગાર વાજબી હોવો જોઈએ.</b> દરેકના $1 બાદ મળવાપાત્ર ગણ્યા છે; આકારણી અધિકારી (Assessing Officer)ને સંબંધિત વ્યક્તિની "
     "ચુકવણી કામના હિસાબે વધુ લાગે, તો વધારાનો ભાગ બાદ મળતો નથી (કલમ 36(2))."),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "એકલા માલિકનો ધંધો એક વ્યક્તિનો હોય છે, એટલે તેનો આંકડો આખા નફા પર એક વ્યક્તિનો ટેક્સ છે. ફર્મ કે કંપની સાથેના ફરકનો એક ભાગ "
     "નફાનું $1 માલિકોમાં વહેંચાવું છે."),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "મૂડી પર $1નું વ્યાજ નફા કરતાં વધુ છે; ફક્ત $2 ચૂકવેલું ગણ્યું છે."),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "વર્ષે $1%થી વધુ વ્યાજ ફર્મ બાદ કરી શકતી નથી, એટલે $2% લીધું છે."),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "ભાગીદારોની $1ની ચુકવણી $2ની મર્યાદાથી વધુ છે: ફર્મ $3 બાદ કરે છે, અને બાકી પર ફર્મમાં ટેક્સ લાગે છે."),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "ભાગીદારોની ચુકવણી પછી ફર્મને $1નું નુકસાન છે: આ વર્ષે તેના પર કોઈ ટેક્સ નથી; નુકસાન આગળ લઈ જઈ શકાય."),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1નો પગાર નફા કરતાં વધુ છે; $2 લીધો છે, એટલે કંપનીનો કોઈ કરપાત્ર નફો નથી."),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "સ્લેબ દર, $1, ફક્ત બીજી આવક પરના ટેક્સ ઉપર"),
    (r"^Slab rates, " + _RG + r"$", "સ્લેબ દર, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 કે બુક પ્રોફિટના $2%, જે વધુ હોય"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 કે $3ના $2%, જે વધુ હોય, અને બાકીના $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, સેસ સહિત"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (દરેક પર $3નો ટેક્સ, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "કલમ 200: $1%, $2%ના સપાટ સરચાર્જ અને સેસ સાથે"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 સુધીના ટર્નઓવર પર $1%, સેસ સહિત"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (દરેક: પગાર $3, ડિવિડન્ડ $4, $5)"),
]
