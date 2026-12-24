"""Malayalam page ml/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.ml.ui import SHORT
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
    name="പ്രൊപ്രൈറ്റർ, ഫേം അല്ലെങ്കിൽ കമ്പനി: നികുതി താരതമ്യം",
    title=f"പ്രൊപ്രൈറ്റർ, ഫേം അല്ലെങ്കിൽ കമ്പനി: നികുതി താരതമ്യം, {Y} | {C.SITE_NAME}",
    desc=f"ഒരേ ബിസിനസ് ലാഭത്തിന് {Y}-ലെ ആദായനികുതി കാണുക: ഏക ഉടമ, പങ്കാളിത്ത ഫേം അല്ലെങ്കിൽ LLP, സ്വകാര്യ കമ്പനി എന്നീ നിലകളിൽ, ഉടമകൾ " "പണം എടുക്കുമ്പോഴുള്ള നികുതി ഉൾപ്പെടെ.",
    blurb="ഒരേ ബിസിനസ് ലാഭത്തിന് ഏക ഉടമ, പങ്കാളിത്ത ഫേം അല്ലെങ്കിൽ LLP, ചെറിയ സ്വകാര്യ കമ്പനി എന്നിവയുടെ നികുതി, ഉടമകൾ പണം എടുക്കുമ്പോഴുള്ള നികുതി ഉൾപ്പെടെ.",
    h1="പ്രൊപ്രൈറ്റർ, ഫേം അല്ലെങ്കിൽ കമ്പനി: നികുതി താരതമ്യം",
    lede=f"ഒരു വർഷത്തെ ബിസിനസ് ലാഭം നൽകുക. നികുതി വർഷം {Y}-ലെ നികുതി കാണുക: നിങ്ങൾ സ്വയം ഏക ഉടമയായി (sole proprietor) നടത്തിയാൽ, " "പങ്കാളിത്ത ഫേം അല്ലെങ്കിൽ LLP ആയി, അല്ലെങ്കിൽ ചെറിയ സ്വകാര്യ കമ്പനിയായി, ഉടമകൾ പണം എടുക്കുമ്പോഴുള്ള നികുതി ഉൾപ്പെടെ. നികുതി മാത്രമേ " "കണക്കാക്കിയിട്ടുള്ളൂ, ഓരോ ഘടനയുടെയും മറ്റ് ചെലവുകളല്ല.",
    small="ഇത് വിവരം മാത്രമാണ്, ഉപദേശമല്ല; ആദായനികുതി വകുപ്പോ സർക്കാർ സ്ഥാപനമോ അല്ല. ആദായനികുതി മാത്രമേ കണക്കാക്കിയിട്ടുള്ളൂ: നിയമപാലനം, ഓഡിറ്റ്, കണക്കെഴുത്ത്, ബാധ്യത (liability) എന്നിവയല്ല. ഓരോ ഉടമയും തുല്യ വിഹിതവും ഒരേ മറ്റ് വരുമാനവുമുള്ള റസിഡന്റ് വ്യക്തിയാണെന്നും, ഓരോരുത്തരും ചെലവ് കുറഞ്ഞ രീതി തിരഞ്ഞെടുക്കുന്നുവെന്നും കണക്കാക്കുന്നു. ബിസിനസ് ഘടന തിരഞ്ഞെടുക്കുന്നതിനോ മാറ്റുന്നതിനോ മുമ്പ് ഒരു ചാർട്ടേഡ് അക്കൗണ്ടന്റിനെ കാണുക. " + SHORT,
    secs=[("ഓരോ ഘടനയും എങ്ങനെ കണക്കാക്കുന്നു", [
        "ഏക ഉടമ: മുഴുവൻ ലാഭവും നിങ്ങളുടെ ബിസിനസ് വരുമാനമാണ്, ചെലവ് കുറഞ്ഞ രീതിയിൽ നിങ്ങളുടെ സ്ലാബ് നിരക്കുകളിൽ. വിറ്റുവരവ് അനുമാനിത നികുതി പദ്ധതിയിൽ (presumptive scheme) വരികയും അതിന്റെ ലാഭം (വിറ്റുവരവിന്റെ 6% അല്ലെങ്കിൽ 8%, പ്രൊഫഷണൽ വരവിന്റെ 50%) നിങ്ങളുടെ യഥാർത്ഥ ലാഭത്തേക്കാൾ കുറവാകുകയും ചെയ്താൽ, ആ തുകയും കാണിക്കും.",
        f"ഫേം അല്ലെങ്കിൽ LLP: മൂലധനത്തിന്മേലുള്ള പലിശയും ({R['intMax']}% വരെ) പ്രവർത്തന പങ്കാളികളുടെ ശമ്പളവും സെക്ഷൻ 35(e) പരിധി വരെ ഫേം കുറയ്ക്കുന്നു: " f"ബുക്ക് പ്രോഫിറ്റിന്റെ ആദ്യ {_inr(R['slab'])}-ന് {_inr(R['floor'])} അല്ലെങ്കിൽ {R['pct1']}%, ഏതാണോ കൂടുതൽ, ബാക്കിയുടെ {R['pct2']}%. " f"ഫേം ബാക്കി തുകയ്ക്ക് {_FIRM_R} (സെസും) അടയ്ക്കുന്നു; പങ്കാളികൾ ശമ്പളത്തിനും പലിശയ്ക്കും സ്വന്തം സ്ലാബ് നിരക്കിൽ (സെക്ഷൻ 26(2)(g)); ലാഭത്തിലെ " "അവരുടെ വിഹിതം നികുതിയില്ലാത്തതാണ് (ഷെഡ്യൂൾ III, ക്രമം 2).",
        f"കമ്പനി: കമ്പനി ഡയറക്ടർമാരുടെ ശമ്പളം കുറയ്ക്കുന്നു, ബാക്കിക്ക് സെക്ഷൻ 200 പ്രകാരം {_C2_R} (സെസും സർചാർജും ചേർത്ത് {_C2_ALL}) അടയ്ക്കുന്നു, അല്ലെങ്കിൽ " "സാധാരണ നിരക്ക്, അത് കുറവാണെങ്കിൽ. നികുതിക്ക് ശേഷം ബാക്കിയുള്ള പണം ലാഭവിഹിതമായി (dividend) വിതരണം ചെയ്യുകയോ കമ്പനിയിൽ നിലനിർത്തുകയോ ചെയ്യും. ഡയറക്ടർമാർ ശമ്പളത്തിനും " "(സ്റ്റാൻഡേർഡ് ഡിഡക്ഷന് ശേഷം) ലാഭവിഹിതത്തിനും സ്വന്തം സ്ലാബ് നിരക്കിൽ നികുതി അടയ്ക്കുന്നു. നിങ്ങൾ ശമ്പളം നൽകിയില്ലെങ്കിൽ, ശമ്പളമില്ലാത്തത് മുതൽ മുഴുവൻ ലാഭം വരെ, 1% " "ഘട്ടങ്ങളായി ഓരോ വിഭജനവും പരീക്ഷിക്കും.",
        "താരതമ്യം: ആകെ തുക ബിസിനസിന്മേലുള്ള നികുതിയും അത് കാരണം ഉടമകൾക്ക് വരുന്ന അധിക നികുതിയുമാണ്. കമ്പനിയിൽ നിലനിർത്തിയ പണത്തിന് ഒരിക്കൽ മാത്രമേ നികുതി ചുമത്തിയിട്ടുള്ളൂ, അതിനാൽ അത് വേറെ കാണിക്കുന്നു: വിതരണം ചെയ്യുമ്പോൾ കൂടുതൽ നികുതി വരും."]),
          ("കൂടുതൽ അറിയേണ്ടത്", [
        "ഇത് ആദായനികുതിയുടെ മാത്രം താരതമ്യമാണ്. രജിസ്ട്രേഷൻ, കമ്പനിയുടെയോ LLP-യുടെയോ വാർഷിക ഫയലിംഗും ഓഡിറ്റും, കണക്കെഴുത്ത് ഫീസ്, GST, LLP-യിൽ നിന്നോ കമ്പനിയിൽ നിന്നോ ലഭിക്കുന്ന പരിമിത ബാധ്യത എന്നിവ ഇതിലില്ല; പലപ്പോഴും നികുതി വ്യത്യാസത്തേക്കാൾ പ്രധാനം അവയാണ്.",
        f"കമ്പനി എപ്പോഴും ചെലവ് കുറഞ്ഞതല്ല: {_C2_ALL} നിരക്ക് കമ്പനിയിൽ നിലനിർത്തുന്ന പണത്തിന് മാത്രമാണ്. ലാഭവിഹിതമായി വിതരണം ചെയ്യുമ്പോൾ ഓഹരിയുടമ അതിന് വീണ്ടും " "സ്ലാബ് നിരക്കിൽ നികുതി അടയ്ക്കുന്നു (സെക്ഷൻ 92(2)(a)).",
        "ഓഹരിയുടമയായ ഡയറക്ടറുടെ ശമ്പളം ജോലിക്ക് അനുസരിച്ച് ന്യായമായിരിക്കണം. ബന്ധപ്പെട്ട വ്യക്തിക്ക് നൽകിയ പണം അമിതമാണെന്ന് അസസ്സിംഗ് ഓഫീസർക്ക് തോന്നിയാൽ അത് കുറയ്ക്കില്ല (സെക്ഷൻ 36(2), പഴയ 40A(2)).",
        "സെക്ഷൻ 200 തിരഞ്ഞെടുപ്പ് ഒരിക്കൽ എടുത്താൽ പിൻവലിക്കാനാവില്ല, അതിനായി കമ്പനി മിക്ക പ്രത്യേക കിഴിവുകളും ഉപേക്ഷിക്കുന്നു. ഫേമിന്റെയും കമ്പനിയുടെയും നിരക്കുകൾ ധനകാര്യ നിയമം, 2026-ൽ നിന്നാണ്.",
        "LLP-ക്ക് ആദായനികുതി ഫേമിനെപ്പോലെ തന്നെയാണ്. ബിസിനസിനുള്ള അനുമാനിത നികുതി പദ്ധതി LLP-ക്ക് ബാധകമല്ല; ഈ കാൽക്കുലേറ്റർ അത് ഏക ഉടമയ്ക്ക് മാത്രം കാണിക്കുന്നു.",
        "നികുതിക്കുവേണ്ടി മാത്രം ഘടന മാറ്റരുത്: മാറ്റത്തിന് സ്വന്തം ചെലവുകളും നികുതി ഫലങ്ങളുമുണ്ട്. ഇത് ഒരു പ്രാഥമിക കാഴ്ചയായി കണ്ട് കണക്കുകൾ ചാർട്ടേഡ് അക്കൗണ്ടന്റിന്റെ അടുത്ത് കൊണ്ടുപോകുക."])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Malayalam)
    "Sole proprietor": "ഏക ഉടമ", "Sole proprietor (presumptive)": "ഏക ഉടമ (അനുമാനിത)",
    "Firm or LLP": "ഫേം അല്ലെങ്കിൽ LLP", "Private company": "സ്വകാര്യ കമ്പനി",
    "sole proprietor": "ഏക ഉടമ", "sole proprietor (presumptive)": "ഏക ഉടമ (അനുമാനിത)",
    "firm or LLP": "ഫേം അല്ലെങ്കിൽ LLP", "firm or llp": "ഫേം അല്ലെങ്കിൽ LLP", "private company": "സ്വകാര്യ കമ്പനി",
    "Receipts": "വരവ്",
    " with surcharge and marginal relief": " സർചാർജും മാർജിനൽ റിലീഫും ഉൾപ്പെടെ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "ബിസിനസ്", "Profit a year, before paying the owners": "വർഷത്തെ ലാഭം, ഉടമകൾക്ക് നൽകുന്നതിന് മുമ്പ്",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "വരവിൽ നിന്ന് ബിസിനസ് ചെലവുകൾ കുറച്ചത്, ഉടമകൾക്കുള്ള ശമ്പളം, പങ്കാളികളുടെ വേതനം, പലിശ എന്നിവയ്ക്ക് മുമ്പ്",
    "How many owners": "എത്ര ഉടമകൾ",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "ഫേമിലെ പ്രവർത്തന പങ്കാളികൾ, അല്ലെങ്കിൽ കമ്പനിയിൽ ഓഹരികൾ കൈവശമുള്ള ഡയറക്ടർമാർ. ഏക ഉടമസ്ഥതയിൽ എപ്പോഴും ഒരാൾ.",
    "Each owner’s own position": "ഓരോ ഉടമയുടെയും സ്വന്തം സ്ഥിതി", "Each owner’s other income": "ഓരോ ഉടമയുടെയും മറ്റ് വരുമാനം",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "പലിശ, 30% കിഴിവിന് ശേഷമുള്ള വാടക തുടങ്ങിയവ. എല്ലാ ഉടമകൾക്കും ഒരുപോലെ കണക്കാക്കും",
    "Each owner’s deductions, old regime only": "ഓരോ ഉടമയുടെയും കിഴിവുകൾ, പഴയ രീതിയിൽ മാത്രം",
    "Presumptive tax for the sole proprietor": "ഏക ഉടമയ്ക്കുള്ള അനുമാനിത നികുതി",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "നിർബന്ധമില്ല: അനുമാനിത പദ്ധതി കാണാൻ (പഴയ 44AD, 44ADA)",
    "What the business does": "ബിസിനസ് എന്ത് ചെയ്യുന്നു",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "പ്രൊഫഷൻ: ഡോക്ടർമാർ, അഭിഭാഷകർ, എഞ്ചിനീയർമാർ, ആർക്കിടെക്റ്റുകൾ, അക്കൗണ്ടന്റുമാർ, ടെക്നിക്കൽ കൺസൾട്ടന്റുമാർ തുടങ്ങിയ നിർദ്ദിഷ്ടവ",
    "Turnover or gross receipts": "വിറ്റുവരവ് അല്ലെങ്കിൽ മൊത്ത വരവ്", "Of which received in cash": "അതിൽ പണമായി ലഭിച്ചത്",
    "The firm or LLP": "ഫേം അല്ലെങ്കിൽ LLP", "Optional: partners’ pay and interest": "നിർബന്ധമില്ല: പങ്കാളികളുടെ വേതനവും പലിശയും",
    "Pay to working partners, all of them": "പ്രവർത്തന പങ്കാളികൾക്കുള്ള വേതനം, എല്ലാവർക്കും",
    "Leave blank to use the most the firm can deduct": "ഫേമിന് കുറയ്ക്കാവുന്ന പരമാവധി ഉപയോഗിക്കാൻ ശൂന്യമായി വിടുക",
    "Partners’ capital, all of them": "പങ്കാളികളുടെ മൂലധനം, എല്ലാവരുടെയും", "For interest on capital": "മൂലധനത്തിന്മേലുള്ള പലിശയ്ക്ക്",
    "Interest on capital, % a year": "മൂലധനത്തിന്മേലുള്ള പലിശ, വർഷം %",
    "The company": "കമ്പനി", "Optional: salary, dividend or keep it in": "നിർബന്ധമില്ല: ശമ്പളം, ലാഭവിഹിതം അല്ലെങ്കിൽ നിലനിർത്തൽ",
    "Salary to directors, all of them, a year": "ഡയറക്ടർമാർക്കുള്ള ശമ്പളം, എല്ലാവർക്കും, വർഷം",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "ശമ്പളത്തിന്റെയും ലാഭവിഹിതത്തിന്റെയും എല്ലാ വിഭജനവും പരീക്ഷിച്ച് ഏറ്റവും കുറഞ്ഞ നികുതിയുള്ളത് ഉപയോഗിക്കാൻ ശൂന്യമായി വിടുക",
    "Profit left after the company’s tax": "കമ്പനിയുടെ നികുതിക്ക് ശേഷം ബാക്കിയുള്ള ലാഭം",
    "Paid out as dividend": "ലാഭവിഹിതമായി നൽകി", "Kept in the company": "കമ്പനിയിൽ നിലനിർത്തി",
    "Partner salary and interest a firm can deduct": "ഫേമിന് കുറയ്ക്കാവുന്ന പങ്കാളി ശമ്പളവും പലിശയും",
    "Presumptive tax calculator": "അനുമാനിത നികുതി കാൽക്കുലേറ്റർ", "Dividend tax calculator": "ലാഭവിഹിത നികുതി കാൽക്കുലേറ്റർ",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "ഉടമകൾക്ക് നൽകുന്നതിന് മുമ്പുള്ള ഒരു വർഷത്തെ ബിസിനസ് ലാഭം നൽകുക. ഇത് ലാഭത്തിന്മേലുള്ള നികുതി താരതമ്യം ചെയ്യുന്നു, അതിനാൽ പൂജ്യത്തിന് മുകളിലുള്ള തുക നൽകുക.",
    "Sole proprietor": "ഏക ഉടമ", "Firm or LLP": "ഫേം അല്ലെങ്കിൽ LLP", "Private company": "സ്വകാര്യ കമ്പനി",
    "Business income": "ബിസിനസ് വരുമാനം", "Money with you": "നിങ്ങളുടെ കൈയിലുള്ള പണം",
    "Firm’s tax": "ഫേമിന്റെ നികുതി", "Partners’ tax": "പങ്കാളികളുടെ നികുതി", "Money with partners": "പങ്കാളികളുടെ കൈയിലുള്ള പണം",
    "Company’s tax": "കമ്പനിയുടെ നികുതി", "Directors’ tax": "ഡയറക്ടർമാരുടെ നികുതി", "Money with directors": "ഡയറക്ടർമാരുടെ കൈയിലുള്ള പണം",
    "Profit": "ലാഭം", "Owners": "ഉടമകൾ",
    "Sole proprietor, on actual profit": "ഏക ഉടമ, യഥാർത്ഥ ലാഭത്തിൽ", "Sole proprietor, presumptive": "ഏക ഉടമ, അനുമാനിത",
    "Firm or LLP, firm and partners together": "ഫേം അല്ലെങ്കിൽ LLP, ഫേമും പങ്കാളികളും ചേർന്ന്",
    "Private company, company and directors together": "സ്വകാര്യ കമ്പനി, കമ്പനിയും ഡയറക്ടർമാരും ചേർന്ന്",
    "Kept in the company, taxed once": "കമ്പനിയിൽ നിലനിർത്തിയത്, ഒരിക്കൽ നികുതി ചുമത്തിയത്",
    "Your turnover is less than your profit. Check the two figures.": "നിങ്ങളുടെ വിറ്റുവരവ് ലാഭത്തേക്കാൾ കുറവാണ്. രണ്ട് കണക്കുകളും പരിശോധിക്കുക.",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>ഒരു ഉടമ മാത്രമുള്ള ഫേം ഇല്ല.</b> പങ്കാളിത്തത്തിന് കുറഞ്ഞത് രണ്ട് പങ്കാളികൾ വേണം. അത് കാണാൻ 2-ഓ അതിൽ കൂടുതലോ ഉടമകളെ നൽകുക.",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "ആദായനികുതി മാത്രം കണക്കാക്കുന്നു. രജിസ്ട്രേഷൻ, വാർഷിക ഫയലിംഗ്, ഓഡിറ്റ്, കണക്കെഴുത്ത് ഫീസ്, GST, ബാധ്യത എന്നിവ കണക്കാക്കുന്നില്ല; പലപ്പോഴും തീരുമാനം നിശ്ചയിക്കുന്നത് അവയാണ്.",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "വിവരം മാത്രം, ഉപദേശമല്ല; ആദായനികുതി വകുപ്പല്ല. നിരക്കുകൾ: ധനകാര്യ നിയമം, 2026, ആദായനികുതി നിയമം, 2025-ലെ സെക്ഷൻ 200.",
    "Sole proprietor: business income": "ഏക ഉടമ: ബിസിനസ് വരുമാനം", "The whole profit, taxed to one owner": "മുഴുവൻ ലാഭവും, ഒരു ഉടമയ്ക്ക് നികുതി",
    "Sole proprietor: tax": "ഏക ഉടമ: നികുതി",
    "Sole proprietor, presumptive: profit taken": "ഏക ഉടമ, അനുമാനിത: കണക്കാക്കിയ ലാഭം",
    "6% of receipts by bank or UPI, 8% of cash": "ബാങ്ക് അല്ലെങ്കിൽ UPI വഴിയുള്ള വരവിന്റെ 6%, പണത്തിന്റെ 8%",
    "50% of gross receipts": "മൊത്ത വരവിന്റെ 50%", "Sole proprietor, presumptive: tax": "ഏക ഉടമ, അനുമാനിത: നികുതി",
    "Firm: interest on capital": "ഫേം: മൂലധനത്തിന്മേലുള്ള പലിശ", "Firm: book profit": "ഫേം: ബുക്ക് പ്രോഫിറ്റ്", "Profit less interest": "ലാഭത്തിൽ നിന്ന് പലിശ കുറച്ചത്",
    "Firm: limit on partners’ pay": "ഫേം: പങ്കാളികളുടെ വേതനത്തിനുള്ള പരിധി", "Firm: partners’ pay deducted": "ഫേം: കുറച്ച പങ്കാളി വേതനം",
    "The most it can deduct, up to the book profit": "കുറയ്ക്കാവുന്ന പരമാവധി, ബുക്ക് പ്രോഫിറ്റ് വരെ",
    "What you entered, up to the limit": "നിങ്ങൾ നൽകിയത്, പരിധി വരെ", "Firm: taxable profit": "ഫേം: നികുതി ബാധകമായ ലാഭം",
    "Book profit less partners’ pay": "ബുക്ക് പ്രോഫിറ്റിൽ നിന്ന് പങ്കാളി വേതനം കുറച്ചത്", "Firm: tax": "ഫേം: നികുതി",
    "Partners: tax on pay and interest": "പങ്കാളികൾ: വേതനത്തിനും പലിശയ്ക്കുമുള്ള നികുതി", "Partners: share of profit": "പങ്കാളികൾ: ലാഭത്തിലെ വിഹിതം",
    "Tax-free in their hands": "അവരുടെ കൈയിൽ നികുതിയില്ലാത്തത്",
    "Company: directors’ salary": "കമ്പനി: ഡയറക്ടർമാരുടെ ശമ്പളം", "The split with the least tax, of every 1% step": "ഓരോ 1% ഘട്ടത്തിലും, ഏറ്റവും കുറഞ്ഞ നികുതിയുള്ള വിഭജനം",
    "What you entered": "നിങ്ങൾ നൽകിയത്", "Company: taxable profit": "കമ്പനി: നികുതി ബാധകമായ ലാഭം", "Profit less salary": "ലാഭത്തിൽ നിന്ന് ശമ്പളം കുറച്ചത്",
    "Company: tax": "കമ്പനി: നികുതി", "Normal rate with cess": "സെസോടെ സാധാരണ നിരക്ക്",
    "Company: tax at the normal rate, for comparison": "കമ്പനി: സാധാരണ നിരക്കിലുള്ള നികുതി, താരതമ്യത്തിന്",
    "Company: profit kept after its tax": "കമ്പനി: നികുതിക്ക് ശേഷം നിലനിർത്തിയ ലാഭം", "Not paid out this year": "ഈ വർഷം വിതരണം ചെയ്തിട്ടില്ല",
    "Company: dividend paid out": "കമ്പനി: നൽകിയ ലാഭവിഹിതം", "All the profit left after its tax": "നികുതിക്ക് ശേഷം ബാക്കിയുള്ള മുഴുവൻ ലാഭവും",
    "Directors: tax on salary and dividend": "ഡയറക്ടർമാർ: ശമ്പളത്തിനും ലാഭവിഹിതത്തിനുമുള്ള നികുതി",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 മാർച്ച് $1-ന് പ്രായം"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "മുഴുവനും, നികുതി വർഷം $1-ലേക്ക്"),
    (r"^The firm can deduct up to (\d+)% simple$", "ഫേമിന് $1% വരെ സാധാരണ പലിശ കുറയ്ക്കാം"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "$1 ആണ് ഏറ്റവും കുറഞ്ഞ നികുതി അടയ്ക്കുന്നത്: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 എന്ന നിലയിൽ നികുതി: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 ലാഭത്തിൽ, $2 എന്നതിനേക്കാൾ വർഷം $1 കുറവ്."),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>അനുമാനിത നികുതി ലഭ്യമല്ല.</b> $2 എന്ന $1, പദ്ധതിയുടെ $3 പരിധിക്ക് മുകളിലാണ്."),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>അനുമാനിത നികുതി ഇവിടെ സഹായിക്കില്ല.</b> പദ്ധതി നിങ്ങളുടെ ലാഭം കുറഞ്ഞത് $1 ആയി എടുക്കുന്നു, നിങ്ങളുടെ $2-നേക്കാൾ കൂടുതൽ. കുറവ് പ്രഖ്യാപിക്കാൻ കണക്കുപുസ്തകങ്ങളും ഒരുപക്ഷേ ഓഡിറ്റും വേണം."),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>കമ്പനി $1 നിലനിർത്തുന്നു.</b> ഇതുവരെയുള്ള അതിന്റെ നികുതി $2 ആണ്, പക്ഷേ ആ പണത്തിന് ഒരിക്കൽ മാത്രമേ നികുതി ചുമത്തിയിട്ടുള്ളൂ: ലാഭവിഹിതമായി നൽകുമ്പോൾ ഓഹരിയുടമകൾ അതിന് സ്വന്തം സ്ലാബ് നിരക്കിൽ നികുതി അടയ്ക്കും. അതിനാൽ കമ്പനിയെ ഇവിടെ റാങ്ക് ചെയ്യുന്നില്ല."),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ഡയറക്ടർമാരുടെ ശമ്പളം ന്യായമായിരിക്കണം.</b> ഓരോരുത്തർക്കും $1 കുറയ്ക്കാവുന്നതാണെന്ന് കണക്കാക്കുന്നു; ബന്ധപ്പെട്ട വ്യക്തിക്കുള്ള വേതനം ചെയ്ത ജോലിക്ക് അമിതമാണെന്ന് അസസ്സിംഗ് ഓഫീസർ കണ്ടെത്തിയാൽ അധികഭാഗം അനുവദിക്കില്ല (സെക്ഷൻ 36(2))."),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "ഏക ഉടമസ്ഥതയ്ക്ക് ഒരു ഉടമയാണ്, അതിനാൽ അതിന്റെ കണക്ക് മുഴുവൻ ലാഭവും ഒരാൾക്ക് നികുതി ചുമത്തുന്നതാണ്. ഫേമിൽ നിന്നോ കമ്പനിയിൽ നിന്നോ ഉള്ള വ്യത്യാസത്തിന്റെ ഒരു ഭാഗം ലാഭം $1 ഉടമകൾക്കിടയിൽ വിഭജിക്കുന്നതാണ്."),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "മൂലധനത്തിന്മേലുള്ള $1 പലിശ ലാഭത്തേക്കാൾ കൂടുതലാണ്; $2 മാത്രം നൽകിയതായി കണക്കാക്കുന്നു."),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "വർഷം $1%-ന് മുകളിലുള്ള പലിശ ഫേമിന് കുറയ്ക്കാനാവില്ല, അതിനാൽ $2% ഉപയോഗിക്കുന്നു."),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "പങ്കാളികളുടെ $1 വേതനം $2 പരിധിക്ക് മുകളിലാണ്: ഫേം $3 കുറയ്ക്കുന്നു, ബാക്കിക്ക് ഫേമിൽ നികുതി."),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "പങ്കാളി വേതനത്തിന് ശേഷം ഫേമിന് $1 നഷ്ടം: ഈ വർഷം അതിന് നികുതിയില്ല; നഷ്ടം മുന്നോട്ട് കൊണ്ടുപോകാം."),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 ശമ്പളം ലാഭത്തേക്കാൾ കൂടുതലാണ്; $2 ഉപയോഗിക്കുന്നു, അതിനാൽ കമ്പനിക്ക് നികുതി ബാധകമായ ലാഭമില്ല."),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "സ്ലാബ് നിരക്കുകൾ, $1, മറ്റ് വരുമാനത്തിന് മാത്രമുള്ള നികുതിക്ക് മുകളിൽ"),
    (r"^Slab rates, " + _RG + r"$", "സ്ലാബ് നിരക്കുകൾ, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 അല്ലെങ്കിൽ ബുക്ക് പ്രോഫിറ്റിന്റെ $2%, ഏതാണോ കൂടുതൽ"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 അല്ലെങ്കിൽ $3-ന്റെ $2%, ഏതാണോ കൂടുതൽ, കൂടാതെ ബാക്കിയുടെ $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, സെസോടെ"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (ഓരോരുത്തർക്കും $3-ന് നികുതി, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "സെക്ഷൻ 200: $1%, ഒറ്റ നിരക്കിൽ $2% സർചാർജും സെസും"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 വരെ വിറ്റുവരവിന് $1%, സെസോടെ"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (ഓരോരുത്തർക്കും $3 ശമ്പളം, $4 ലാഭവിഹിതം, $5)"),
]
