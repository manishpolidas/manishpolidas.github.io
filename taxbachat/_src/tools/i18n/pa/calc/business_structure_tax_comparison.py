"""Punjabi page pa/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.pa.ui import SHORT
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
    name="ਪ੍ਰੋਪ੍ਰਾਈਟਰ, ਫ਼ਰਮ ਜਾਂ ਕੰਪਨੀ: ਟੈਕਸ ਦੀ ਤੁਲਨਾ",
    title=f"ਪ੍ਰੋਪ੍ਰਾਈਟਰ, ਫ਼ਰਮ ਜਾਂ ਕੰਪਨੀ: ਟੈਕਸ ਦੀ ਤੁਲਨਾ, {Y} | {C.SITE_NAME}",
    desc=f"ਇੱਕੋ ਕਾਰੋਬਾਰੀ ਮੁਨਾਫ਼ੇ 'ਤੇ {Y} ਦਾ ਇਨਕਮ ਟੈਕਸ ਵੇਖੋ: ਇਕੱਲੇ ਮਾਲਕ, ਭਾਈਵਾਲੀ ਫ਼ਰਮ ਜਾਂ LLP, ਅਤੇ ਨਿੱਜੀ ਕੰਪਨੀ ਵਜੋਂ, ਮਾਲਕਾਂ ਦੇ "
         "ਪੈਸਾ ਕੱਢਣ ਦਾ ਟੈਕਸ ਮਿਲਾ ਕੇ।",
    blurb="ਇੱਕੋ ਕਾਰੋਬਾਰੀ ਮੁਨਾਫ਼ੇ 'ਤੇ ਇਕੱਲੇ ਮਾਲਕ, ਭਾਈਵਾਲੀ ਫ਼ਰਮ ਜਾਂ LLP, ਅਤੇ ਛੋਟੀ ਨਿੱਜੀ ਕੰਪਨੀ ਦਾ ਟੈਕਸ, ਮਾਲਕਾਂ ਦੇ ਪੈਸਾ ਕੱਢਣ ਦੇ ਟੈਕਸ ਸਮੇਤ।",
    h1="ਪ੍ਰੋਪ੍ਰਾਈਟਰ, ਫ਼ਰਮ ਜਾਂ ਕੰਪਨੀ: ਟੈਕਸ ਦੀ ਤੁਲਨਾ",
    lede=f"ਇੱਕ ਸਾਲ ਦਾ ਕਾਰੋਬਾਰੀ ਮੁਨਾਫ਼ਾ ਭਰੋ। ਟੈਕਸ ਸਾਲ {Y} ਦਾ ਟੈਕਸ ਵੇਖੋ: ਜੇ ਤੁਸੀਂ ਇਸ ਨੂੰ ਖ਼ੁਦ ਇਕੱਲੇ ਮਾਲਕ (sole proprietor) ਵਜੋਂ ਚਲਾਓ, "
         "ਭਾਈਵਾਲੀ ਫ਼ਰਮ ਜਾਂ LLP ਵਜੋਂ, ਜਾਂ ਛੋਟੀ ਨਿੱਜੀ ਕੰਪਨੀ ਵਜੋਂ, ਮਾਲਕਾਂ ਦੇ ਪੈਸਾ ਕੱਢਣ 'ਤੇ ਲੱਗਣ ਵਾਲਾ ਟੈਕਸ ਮਿਲਾ ਕੇ। ਸਿਰਫ਼ ਟੈਕਸ "
         "ਗਿਣਿਆ ਗਿਆ ਹੈ, ਹਰ ਢਾਂਚੇ ਦੇ ਹੋਰ ਖ਼ਰਚੇ ਨਹੀਂ।",
    small="ਇਹ ਜਾਣਕਾਰੀ ਹੈ, ਸਲਾਹ ਨਹੀਂ; ਇਨਕਮ ਟੈਕਸ ਵਿਭਾਗ ਜਾਂ ਕੋਈ ਸਰਕਾਰੀ ਸੰਸਥਾ ਨਹੀਂ। ਸਿਰਫ਼ ਇਨਕਮ ਟੈਕਸ ਗਿਣਿਆ ਗਿਆ ਹੈ: ਪਾਲਣਾ, ਆਡਿਟ, ਹਿਸਾਬ-ਕਿਤਾਬ ਅਤੇ "
          "ਦੇਣਦਾਰੀ (liability) ਨਹੀਂ। ਹਰ ਮਾਲਕ ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਮੰਨਿਆ ਗਿਆ ਹੈ, ਬਰਾਬਰ ਹਿੱਸੇ ਅਤੇ ਇੱਕੋ ਜਿਹੀ ਹੋਰ ਆਮਦਨ ਨਾਲ, ਅਤੇ ਹਰ ਮਾਲਕ ਸਸਤੀ "
          "ਪ੍ਰਣਾਲੀ ਚੁਣਦਾ ਹੈ। ਕਾਰੋਬਾਰ ਦਾ ਢਾਂਚਾ ਚੁਣਨ ਜਾਂ ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਨੂੰ ਮਿਲੋ। " + SHORT,
    secs=[("ਹਰ ਢਾਂਚੇ ਦਾ ਹਿਸਾਬ ਕਿਵੇਂ ਲੱਗਦਾ ਹੈ", [
        "ਇਕੱਲਾ ਮਾਲਕ: ਪੂਰਾ ਮੁਨਾਫ਼ਾ ਤੁਹਾਡੀ ਕਾਰੋਬਾਰੀ ਆਮਦਨ ਹੈ, ਸਸਤੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਤੁਹਾਡੀਆਂ ਸਲੈਬ ਦਰਾਂ 'ਤੇ। ਟਰਨਓਵਰ ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ "
        "(presumptive scheme) ਵਿੱਚ ਆਉਂਦਾ ਹੋਵੇ ਅਤੇ ਉਸ ਦਾ ਮੁਨਾਫ਼ਾ (ਟਰਨਓਵਰ ਦਾ 6% ਜਾਂ 8%, ਪੇਸ਼ੇ ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਦਾ 50%) ਤੁਹਾਡੇ ਅਸਲ ਮੁਨਾਫ਼ੇ ਤੋਂ ਘੱਟ "
        "ਹੋਵੇ, ਤਾਂ ਉਹ ਅੰਕੜਾ ਵੀ ਵਿਖਾਇਆ ਜਾਂਦਾ ਹੈ।",
        f"ਫ਼ਰਮ ਜਾਂ LLP: ਫ਼ਰਮ ਪੂੰਜੀ 'ਤੇ ਵਿਆਜ ({R['intMax']}% ਤੱਕ) ਅਤੇ ਕੰਮ ਕਰਨ ਵਾਲੇ ਭਾਈਵਾਲਾਂ ਦੀ ਤਨਖਾਹ ਧਾਰਾ 35(e) ਦੀ ਹੱਦ ਤੱਕ ਘਟਾਉਂਦੀ ਹੈ: "
        f"ਬੁੱਕ ਪ੍ਰਾਫ਼ਿਟ ਦੇ ਪਹਿਲੇ {_inr(R['slab'])} 'ਤੇ {_inr(R['floor'])} ਜਾਂ {R['pct1']}%, ਜੋ ਵੱਧ ਹੋਵੇ, ਅਤੇ ਬਾਕੀ ਦਾ {R['pct2']}%। "
        f"ਫ਼ਰਮ ਬਚੀ ਰਕਮ 'ਤੇ {_FIRM_R} (ਅਤੇ ਸੈੱਸ) ਭਰਦੀ ਹੈ; ਭਾਈਵਾਲ ਤਨਖਾਹ ਅਤੇ ਵਿਆਜ 'ਤੇ ਆਪਣੀਆਂ ਸਲੈਬ ਦਰਾਂ 'ਤੇ (ਧਾਰਾ 26(2)(g)); ਮੁਨਾਫ਼ੇ ਵਿੱਚ "
        "ਉਨ੍ਹਾਂ ਦਾ ਹਿੱਸਾ ਟੈਕਸ-ਮੁਕਤ ਹੈ (ਅਨੁਸੂਚੀ III, ਲੜੀ 2)।",
        f"ਕੰਪਨੀ: ਕੰਪਨੀ ਡਾਇਰੈਕਟਰਾਂ ਦੀ ਤਨਖਾਹ ਘਟਾਉਂਦੀ ਹੈ ਅਤੇ ਬਾਕੀ 'ਤੇ ਧਾਰਾ 200 ਤਹਿਤ {_C2_R} (ਸੈੱਸ ਅਤੇ ਸਰਚਾਰਜ ਮਿਲਾ ਕੇ {_C2_ALL}) ਭਰਦੀ ਹੈ, ਜਾਂ "
        "ਆਮ ਦਰ, ਜੇ ਘੱਟ ਹੋਵੇ। ਉਸ ਦੇ ਟੈਕਸ ਤੋਂ ਬਾਅਦ ਬਚਿਆ ਪੈਸਾ ਲਾਭਅੰਸ਼ (dividend) ਵਜੋਂ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ ਜਾਂ ਕੰਪਨੀ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ। ਡਾਇਰੈਕਟਰ ਤਨਖਾਹ "
        "(ਮਿਆਰੀ ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ) ਅਤੇ ਲਾਭਅੰਸ਼ 'ਤੇ ਆਪਣੀਆਂ ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਟੈਕਸ ਭਰਦੇ ਹਨ। ਤੁਸੀਂ ਤਨਖਾਹ ਨਾ ਭਰੋ ਤਾਂ ਬਿਨਾਂ ਤਨਖਾਹ ਤੋਂ ਪੂਰੇ ਮੁਨਾਫ਼ੇ ਤੱਕ, 1% ਦੇ "
        "ਕਦਮਾਂ ਵਿੱਚ ਹਰ ਵੰਡ ਅਜ਼ਮਾਈ ਜਾਂਦੀ ਹੈ।",
        "ਤੁਲਨਾ: ਕੁੱਲ ਰਕਮ ਕਾਰੋਬਾਰ 'ਤੇ ਟੈਕਸ ਅਤੇ ਉਸ ਕਾਰਨ ਮਾਲਕਾਂ 'ਤੇ ਲੱਗਿਆ ਵਾਧੂ ਟੈਕਸ ਹੈ। ਕੰਪਨੀ ਵਿੱਚ ਰੱਖਿਆ ਪੈਸਾ ਸਿਰਫ਼ ਇੱਕ ਵਾਰ ਟੈਕਸ ਭਰ ਚੁੱਕਾ ਹੈ, "
        "ਇਸ ਲਈ ਉਸ ਨੂੰ ਵੱਖਰਾ ਵਿਖਾਇਆ ਜਾਂਦਾ ਹੈ: ਵੰਡਣ 'ਤੇ ਹੋਰ ਟੈਕਸ ਲੱਗੇਗਾ।"]),
          ("ਹੋਰ ਕੀ ਜਾਣੀਏ", [
        "ਇਹ ਸਿਰਫ਼ ਇਨਕਮ ਟੈਕਸ ਦੀ ਤੁਲਨਾ ਹੈ। ਰਜਿਸਟ੍ਰੇਸ਼ਨ, ਕੰਪਨੀ ਜਾਂ LLP ਦੀ ਸਾਲਾਨਾ ਫ਼ਾਈਲਿੰਗ ਅਤੇ ਆਡਿਟ, ਹਿਸਾਬ-ਕਿਤਾਬ ਦੀ ਫ਼ੀਸ, GST ਅਤੇ LLP ਜਾਂ ਕੰਪਨੀ ਤੋਂ "
        "ਮਿਲਣ ਵਾਲੀ ਸੀਮਤ ਦੇਣਦਾਰੀ ਇਸ ਵਿੱਚ ਨਹੀਂ ਹਨ, ਅਤੇ ਅਕਸਰ ਟੈਕਸ ਦੇ ਫ਼ਰਕ ਤੋਂ ਵੱਧ ਮਾਇਨੇ ਰੱਖਦੀਆਂ ਹਨ।",
        f"ਕੰਪਨੀ ਹਮੇਸ਼ਾ ਸਸਤੀ ਨਹੀਂ: {_C2_ALL} ਦੀ ਦਰ ਸਿਰਫ਼ ਕੰਪਨੀ ਵਿੱਚ ਰੱਖੇ ਪੈਸੇ 'ਤੇ ਹੈ। ਲਾਭਅੰਸ਼ ਵਜੋਂ ਵੰਡਣ 'ਤੇ ਸ਼ੇਅਰਧਾਰਕ ਉਸ 'ਤੇ ਫਿਰ "
        "ਸਲੈਬ ਦਰ ਨਾਲ ਟੈਕਸ ਭਰਦਾ ਹੈ (ਧਾਰਾ 92(2)(a))।",
        "ਸ਼ੇਅਰਧਾਰਕ ਡਾਇਰੈਕਟਰ ਦੀ ਤਨਖਾਹ ਕੰਮ ਦੇ ਹਿਸਾਬ ਨਾਲ ਵਾਜਬ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਸਬੰਧਿਤ ਵਿਅਕਤੀ ਨੂੰ ਦਿੱਤਾ ਭੁਗਤਾਨ ਟੈਕਸ ਅਧਿਕਾਰੀ ਨੂੰ ਵੱਧ ਲੱਗੇ ਤਾਂ "
        "ਉਹ ਨਹੀਂ ਘਟਦਾ (ਧਾਰਾ 36(2), ਪੁਰਾਣੀ 40A(2))।",
        "ਧਾਰਾ 200 ਦੀ ਚੋਣ ਇੱਕ ਵਾਰ ਲੈਣ ਤੋਂ ਬਾਅਦ ਵਾਪਸ ਨਹੀਂ ਹੁੰਦੀ, ਅਤੇ ਕੰਪਨੀ ਇਸ ਲਈ ਬਹੁਤੀਆਂ ਖ਼ਾਸ ਕਟੌਤੀਆਂ ਛੱਡਦੀ ਹੈ। ਫ਼ਰਮ ਅਤੇ ਕੰਪਨੀ "
        "ਦੀਆਂ ਦਰਾਂ ਵਿੱਤ ਐਕਟ, 2026 ਤੋਂ ਹਨ।",
        "LLP 'ਤੇ ਇਨਕਮ ਟੈਕਸ ਫ਼ਰਮ ਵਾਂਗ ਹੀ ਲੱਗਦਾ ਹੈ। ਕਾਰੋਬਾਰ ਦੀ ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ LLP ਲਈ ਨਹੀਂ ਹੈ; ਇਹ ਕੈਲਕੁਲੇਟਰ ਉਸ ਨੂੰ ਸਿਰਫ਼ ਇਕੱਲੇ ਮਾਲਕ "
        "ਲਈ ਵਿਖਾਉਂਦਾ ਹੈ।",
        "ਸਿਰਫ਼ ਟੈਕਸ ਲਈ ਢਾਂਚਾ ਨਾ ਬਦਲੋ: ਬਦਲਣ ਦੇ ਆਪਣੇ ਖ਼ਰਚੇ ਅਤੇ ਟੈਕਸ-ਨਤੀਜੇ ਹਨ। ਇਸ ਨੂੰ ਪਹਿਲੀ ਨਜ਼ਰ ਮੰਨੋ ਅਤੇ ਅੰਕੜੇ ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਦੇ "
        "ਕੋਲ ਲੈ ਜਾਓ।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Punjabi)
    "Sole proprietor": "ਇਕੱਲਾ ਮਾਲਕ (sole proprietor)", "Sole proprietor (presumptive)": "ਇਕੱਲਾ ਮਾਲਕ (ਅਨੁਮਾਨਿਤ ਟੈਕਸ)",
    "Firm or LLP": "ਫ਼ਰਮ ਜਾਂ LLP", "Private company": "ਨਿੱਜੀ ਕੰਪਨੀ",
    "sole proprietor": "ਇਕੱਲਾ ਮਾਲਕ", "sole proprietor (presumptive)": "ਇਕੱਲਾ ਮਾਲਕ (ਅਨੁਮਾਨਿਤ ਟੈਕਸ)",
    "firm or LLP": "ਫ਼ਰਮ ਜਾਂ LLP", "firm or llp": "ਫ਼ਰਮ ਜਾਂ LLP", "private company": "ਨਿੱਜੀ ਕੰਪਨੀ",
    "Receipts": "ਪ੍ਰਾਪਤੀਆਂ",
    " with surcharge and marginal relief": " ਸਰਚਾਰਜ (surcharge) ਅਤੇ ਮਾਰਜਿਨਲ ਰਾਹਤ ਸਮੇਤ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "ਕਾਰੋਬਾਰ", "Profit a year, before paying the owners": "ਸਾਲ ਦਾ ਮੁਨਾਫ਼ਾ, ਮਾਲਕਾਂ ਨੂੰ ਭੁਗਤਾਨ ਤੋਂ ਪਹਿਲਾਂ",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "ਪ੍ਰਾਪਤੀਆਂ ਘਟਾਓ ਕਾਰੋਬਾਰੀ ਖ਼ਰਚੇ, ਮਾਲਕਾਂ ਨੂੰ ਕਿਸੇ ਤਨਖਾਹ, ਭਾਈਵਾਲਾਂ ਦੇ ਭੁਗਤਾਨ ਜਾਂ ਵਿਆਜ ਤੋਂ ਪਹਿਲਾਂ",
    "How many owners": "ਕਿੰਨੇ ਮਾਲਕ",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "ਫ਼ਰਮ ਵਿੱਚ ਕੰਮ ਕਰਨ ਵਾਲੇ ਭਾਈਵਾਲ, ਜਾਂ ਕੰਪਨੀ ਦੇ ਸ਼ੇਅਰ ਰੱਖਣ ਵਾਲੇ ਡਾਇਰੈਕਟਰ। ਇਕੱਲੇ ਮਾਲਕ ਦਾ ਕਾਰੋਬਾਰ ਹਮੇਸ਼ਾ ਇੱਕ ਦਾ ਹੁੰਦਾ ਹੈ।",
    "Each owner’s own position": "ਹਰ ਮਾਲਕ ਦੀ ਆਪਣੀ ਸਥਿਤੀ", "Each owner’s other income": "ਹਰ ਮਾਲਕ ਦੀ ਹੋਰ ਆਮਦਨ",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "ਵਿਆਜ, 30% ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ ਕਿਰਾਇਆ ਵਗੈਰਾ। ਹਰ ਮਾਲਕ ਲਈ ਇੱਕੋ ਜਿਹੀ ਮੰਨੀ ਗਈ",
    "Each owner’s deductions, old regime only": "ਹਰ ਮਾਲਕ ਦੀਆਂ ਕਟੌਤੀਆਂ, ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ",
    "Presumptive tax for the sole proprietor": "ਇਕੱਲੇ ਮਾਲਕ ਲਈ ਅਨੁਮਾਨਿਤ ਟੈਕਸ (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "ਚੋਣਵਾਂ: ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ ਵੇਖਣ ਲਈ (ਪੁਰਾਣੀ 44AD ਅਤੇ 44ADA)",
    "What the business does": "ਕਾਰੋਬਾਰ ਕੀ ਕਰਦਾ ਹੈ",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "ਪੇਸ਼ਾ: ਸੂਚੀ ਵਾਲੇ ਪੇਸ਼ੇ, ਜਿਵੇਂ ਡਾਕਟਰ, ਵਕੀਲ, ਇੰਜੀਨੀਅਰ, ਆਰਕੀਟੈਕਟ, ਅਕਾਊਂਟੈਂਟ ਅਤੇ ਤਕਨੀਕੀ ਸਲਾਹਕਾਰ",
    "Turnover or gross receipts": "ਟਰਨਓਵਰ ਜਾਂ ਕੁੱਲ ਪ੍ਰਾਪਤੀਆਂ", "Of which received in cash": "ਇਸ ਵਿੱਚ ਨਕਦ ਮਿਲਿਆ",
    "The firm or LLP": "ਫ਼ਰਮ ਜਾਂ LLP", "Optional: partners’ pay and interest": "ਚੋਣਵਾਂ: ਭਾਈਵਾਲਾਂ ਦਾ ਭੁਗਤਾਨ ਅਤੇ ਵਿਆਜ",
    "Pay to working partners, all of them": "ਕੰਮ ਕਰਨ ਵਾਲੇ ਸਾਰੇ ਭਾਈਵਾਲਾਂ ਦਾ ਭੁਗਤਾਨ",
    "Leave blank to use the most the firm can deduct": "ਫ਼ਰਮ ਜਿੰਨਾ ਵੱਧ ਤੋਂ ਵੱਧ ਘਟਾ ਸਕਦੀ ਹੈ, ਉਹ ਲੈਣ ਲਈ ਖਾਲੀ ਛੱਡੋ",
    "Partners’ capital, all of them": "ਸਾਰੇ ਭਾਈਵਾਲਾਂ ਦੀ ਪੂੰਜੀ", "For interest on capital": "ਪੂੰਜੀ 'ਤੇ ਵਿਆਜ ਲਈ",
    "Interest on capital, % a year": "ਪੂੰਜੀ 'ਤੇ ਵਿਆਜ, % ਸਾਲਾਨਾ",
    "The company": "ਕੰਪਨੀ", "Optional: salary, dividend or keep it in": "ਚੋਣਵਾਂ: ਤਨਖਾਹ, ਲਾਭਅੰਸ਼ ਜਾਂ ਕੰਪਨੀ ਵਿੱਚ ਹੀ ਰੱਖੋ",
    "Salary to directors, all of them, a year": "ਸਾਰੇ ਡਾਇਰੈਕਟਰਾਂ ਦੀ ਤਨਖਾਹ, ਸਾਲਾਨਾ",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "ਤਨਖਾਹ ਅਤੇ ਲਾਭਅੰਸ਼ ਦੀ ਹਰ ਵੰਡ ਅਜ਼ਮਾ ਕੇ ਸਭ ਤੋਂ ਘੱਟ ਟੈਕਸ ਵਾਲੀ ਲੈਣ ਲਈ ਖਾਲੀ ਛੱਡੋ",
    "Profit left after the company’s tax": "ਕੰਪਨੀ ਦੇ ਟੈਕਸ ਤੋਂ ਬਾਅਦ ਬਚਿਆ ਮੁਨਾਫ਼ਾ",
    "Paid out as dividend": "ਲਾਭਅੰਸ਼ (dividend) ਵਜੋਂ ਵੰਡਿਆ", "Kept in the company": "ਕੰਪਨੀ ਵਿੱਚ ਰੱਖਿਆ",
    "Partner salary and interest a firm can deduct": "ਫ਼ਰਮ ਕਿੰਨੀ ਭਾਈਵਾਲ ਤਨਖਾਹ ਅਤੇ ਵਿਆਜ ਘਟਾ ਸਕਦੀ ਹੈ",
    "Presumptive tax calculator": "ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ", "Dividend tax calculator": "ਲਾਭਅੰਸ਼ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "ਮਾਲਕਾਂ ਨੂੰ ਭੁਗਤਾਨ ਤੋਂ ਪਹਿਲਾਂ, ਸਾਲ ਦਾ ਕਾਰੋਬਾਰੀ ਮੁਨਾਫ਼ਾ ਭਰੋ। ਇਹ ਮੁਨਾਫ਼ੇ 'ਤੇ ਟੈਕਸ ਦੀ ਤੁਲਨਾ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਸਿਫ਼ਰ ਤੋਂ ਵੱਧ ਰਕਮ ਭਰੋ।",
    "Sole proprietor": "ਇਕੱਲਾ ਮਾਲਕ", "Firm or LLP": "ਫ਼ਰਮ ਜਾਂ LLP", "Private company": "ਨਿੱਜੀ ਕੰਪਨੀ",
    "Business income": "ਕਾਰੋਬਾਰ ਦੀ ਆਮਦਨ", "Money with you": "ਤੁਹਾਡੇ ਕੋਲ ਪੈਸਾ",
    "Firm’s tax": "ਫ਼ਰਮ ਦਾ ਟੈਕਸ", "Partners’ tax": "ਭਾਈਵਾਲਾਂ ਦਾ ਟੈਕਸ", "Money with partners": "ਭਾਈਵਾਲਾਂ ਕੋਲ ਪੈਸਾ",
    "Company’s tax": "ਕੰਪਨੀ ਦਾ ਟੈਕਸ", "Directors’ tax": "ਡਾਇਰੈਕਟਰਾਂ ਦਾ ਟੈਕਸ", "Money with directors": "ਡਾਇਰੈਕਟਰਾਂ ਕੋਲ ਪੈਸਾ",
    "Profit": "ਮੁਨਾਫ਼ਾ", "Owners": "ਮਾਲਕ",
    "Sole proprietor, on actual profit": "ਇਕੱਲਾ ਮਾਲਕ, ਅਸਲ ਮੁਨਾਫ਼ੇ 'ਤੇ", "Sole proprietor, presumptive": "ਇਕੱਲਾ ਮਾਲਕ, ਅਨੁਮਾਨਿਤ ਟੈਕਸ",
    "Firm or LLP, firm and partners together": "ਫ਼ਰਮ ਜਾਂ LLP, ਫ਼ਰਮ ਅਤੇ ਭਾਈਵਾਲ ਮਿਲਾ ਕੇ",
    "Private company, company and directors together": "ਨਿੱਜੀ ਕੰਪਨੀ, ਕੰਪਨੀ ਅਤੇ ਡਾਇਰੈਕਟਰ ਮਿਲਾ ਕੇ",
    "Kept in the company, taxed once": "ਕੰਪਨੀ ਵਿੱਚ ਰੱਖਿਆ, ਇੱਕ ਵਾਰ ਟੈਕਸ ਲੱਗਿਆ",
    "Your turnover is less than your profit. Check the two figures.": "ਤੁਹਾਡਾ ਟਰਨਓਵਰ ਤੁਹਾਡੇ ਮੁਨਾਫ਼ੇ ਤੋਂ ਘੱਟ ਹੈ। ਦੋਵੇਂ ਅੰਕੜੇ ਜਾਂਚੋ।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>ਇੱਕ ਮਾਲਕ ਦੀ ਫ਼ਰਮ ਨਹੀਂ ਹੁੰਦੀ।</b> ਭਾਈਵਾਲੀ ਵਿੱਚ ਘੱਟੋ-ਘੱਟ ਦੋ ਭਾਈਵਾਲ ਚਾਹੀਦੇ ਹਨ। ਉਸ ਨੂੰ ਵੇਖਣ ਲਈ 2 ਜਾਂ ਵੱਧ ਮਾਲਕ ਭਰੋ।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "ਸਿਰਫ਼ ਇਨਕਮ ਟੈਕਸ ਗਿਣਿਆ ਗਿਆ ਹੈ। ਰਜਿਸਟ੍ਰੇਸ਼ਨ, ਸਾਲਾਨਾ ਫ਼ਾਈਲਿੰਗ, ਆਡਿਟ, ਹਿਸਾਬ-ਕਿਤਾਬ ਦੀ ਫ਼ੀਸ, GST ਅਤੇ ਦੇਣਦਾਰੀ ਨਹੀਂ ਗਿਣੇ ਗਏ, ਅਤੇ ਅਕਸਰ ਉਹੀ ਫ਼ੈਸਲਾ ਤੈਅ ਕਰਦੇ ਹਨ।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "ਇਹ ਜਾਣਕਾਰੀ ਹੈ, ਸਲਾਹ ਨਹੀਂ; ਇਹ ਇਨਕਮ ਟੈਕਸ ਵਿਭਾਗ ਨਹੀਂ ਹੈ। ਦਰਾਂ: ਵਿੱਤ ਐਕਟ, 2026 ਅਤੇ ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 200।",
    "Sole proprietor: business income": "ਇਕੱਲਾ ਮਾਲਕ: ਕਾਰੋਬਾਰ ਦੀ ਆਮਦਨ", "The whole profit, taxed to one owner": "ਪੂਰਾ ਮੁਨਾਫ਼ਾ, ਇੱਕ ਮਾਲਕ 'ਤੇ ਟੈਕਸ",
    "Sole proprietor: tax": "ਇਕੱਲਾ ਮਾਲਕ: ਟੈਕਸ",
    "Sole proprietor, presumptive: profit taken": "ਇਕੱਲਾ ਮਾਲਕ, ਅਨੁਮਾਨਿਤ ਟੈਕਸ: ਮੰਨਿਆ ਗਿਆ ਮੁਨਾਫ਼ਾ",
    "6% of receipts by bank or UPI, 8% of cash": "ਬੈਂਕ ਜਾਂ UPI ਨਾਲ ਮਿਲੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਦਾ 6%, ਨਕਦ ਦਾ 8%",
    "50% of gross receipts": "ਕੁੱਲ ਪ੍ਰਾਪਤੀਆਂ ਦਾ 50%", "Sole proprietor, presumptive: tax": "ਇਕੱਲਾ ਮਾਲਕ, ਅਨੁਮਾਨਿਤ ਟੈਕਸ: ਟੈਕਸ",
    "Firm: interest on capital": "ਫ਼ਰਮ: ਪੂੰਜੀ 'ਤੇ ਵਿਆਜ", "Firm: book profit": "ਫ਼ਰਮ: ਬੁੱਕ ਪ੍ਰਾਫ਼ਿਟ", "Profit less interest": "ਮੁਨਾਫ਼ਾ ਘਟਾਓ ਵਿਆਜ",
    "Firm: limit on partners’ pay": "ਫ਼ਰਮ: ਭਾਈਵਾਲਾਂ ਦੇ ਭੁਗਤਾਨ ਦੀ ਹੱਦ", "Firm: partners’ pay deducted": "ਫ਼ਰਮ: ਘਟਾਇਆ ਗਿਆ ਭਾਈਵਾਲਾਂ ਦਾ ਭੁਗਤਾਨ",
    "The most it can deduct, up to the book profit": "ਵੱਧ ਤੋਂ ਵੱਧ ਜਿੰਨਾ ਘਟਾ ਸਕਦੀ ਹੈ, ਬੁੱਕ ਪ੍ਰਾਫ਼ਿਟ ਤੱਕ",
    "What you entered, up to the limit": "ਜੋ ਤੁਸੀਂ ਭਰਿਆ, ਹੱਦ ਤੱਕ", "Firm: taxable profit": "ਫ਼ਰਮ: ਟੈਕਸਯੋਗ ਮੁਨਾਫ਼ਾ",
    "Book profit less partners’ pay": "ਬੁੱਕ ਪ੍ਰਾਫ਼ਿਟ ਘਟਾਓ ਭਾਈਵਾਲਾਂ ਦਾ ਭੁਗਤਾਨ", "Firm: tax": "ਫ਼ਰਮ: ਟੈਕਸ",
    "Partners: tax on pay and interest": "ਭਾਈਵਾਲ: ਭੁਗਤਾਨ ਅਤੇ ਵਿਆਜ 'ਤੇ ਟੈਕਸ", "Partners: share of profit": "ਭਾਈਵਾਲ: ਮੁਨਾਫ਼ੇ ਵਿੱਚ ਹਿੱਸਾ",
    "Tax-free in their hands": "ਉਨ੍ਹਾਂ ਦੇ ਹੱਥ ਵਿੱਚ ਟੈਕਸ-ਮੁਕਤ",
    "Company: directors’ salary": "ਕੰਪਨੀ: ਡਾਇਰੈਕਟਰਾਂ ਦੀ ਤਨਖਾਹ", "The split with the least tax, of every 1% step": "1% ਦੇ ਹਰ ਕਦਮ ਵਿੱਚੋਂ ਸਭ ਤੋਂ ਘੱਟ ਟੈਕਸ ਵਾਲੀ ਵੰਡ",
    "What you entered": "ਜੋ ਤੁਸੀਂ ਭਰਿਆ", "Company: taxable profit": "ਕੰਪਨੀ: ਟੈਕਸਯੋਗ ਮੁਨਾਫ਼ਾ", "Profit less salary": "ਮੁਨਾਫ਼ਾ ਘਟਾਓ ਤਨਖਾਹ",
    "Company: tax": "ਕੰਪਨੀ: ਟੈਕਸ", "Normal rate with cess": "ਆਮ ਦਰ, ਸੈੱਸ ਸਮੇਤ",
    "Company: tax at the normal rate, for comparison": "ਕੰਪਨੀ: ਆਮ ਦਰ 'ਤੇ ਟੈਕਸ, ਤੁਲਨਾ ਲਈ",
    "Company: profit kept after its tax": "ਕੰਪਨੀ: ਟੈਕਸ ਤੋਂ ਬਾਅਦ ਰੱਖਿਆ ਮੁਨਾਫ਼ਾ", "Not paid out this year": "ਇਸ ਸਾਲ ਨਹੀਂ ਵੰਡਿਆ",
    "Company: dividend paid out": "ਕੰਪਨੀ: ਵੰਡਿਆ ਗਿਆ ਲਾਭਅੰਸ਼", "All the profit left after its tax": "ਕੰਪਨੀ ਦੇ ਟੈਕਸ ਤੋਂ ਬਾਅਦ ਬਚਿਆ ਸਾਰਾ ਮੁਨਾਫ਼ਾ",
    "Directors: tax on salary and dividend": "ਡਾਇਰੈਕਟਰ: ਤਨਖਾਹ ਅਤੇ ਲਾਭਅੰਸ਼ 'ਤੇ ਟੈਕਸ",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 ਮਾਰਚ $1 ਨੂੰ ਉਮਰ"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "ਪੂਰਾ, ਟੈਕਸ ਸਾਲ $1 ਲਈ"),
    (r"^The firm can deduct up to (\d+)% simple$", "ਫ਼ਰਮ $1% ਤੱਕ ਸਧਾਰਨ ਵਿਆਜ ਘਟਾ ਸਕਦੀ ਹੈ"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "ਸਭ ਤੋਂ ਘੱਟ ਟੈਕਸ $1 ਵਜੋਂ: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 ਵਜੋਂ ਟੈਕਸ: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 ਦੇ ਮੁਨਾਫ਼ੇ 'ਤੇ, $2 ਨਾਲੋਂ ਸਾਲ ਵਿੱਚ $1 ਘੱਟ।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਸਕੀਮ ਨਹੀਂ ਮਿਲਦੀ।</b> $2 ਦਾ $1 ਸਕੀਮ ਦੀ $3 ਦੀ ਹੱਦ ਤੋਂ ਵੱਧ ਹੈ।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>ਇੱਥੇ ਅਨੁਮਾਨਿਤ ਟੈਕਸ ਨਾਲ ਫ਼ਾਇਦਾ ਨਹੀਂ।</b> ਸਕੀਮ ਤੁਹਾਡਾ ਮੁਨਾਫ਼ਾ ਘੱਟੋ-ਘੱਟ $1 ਮੰਨਦੀ ਹੈ, ਜੋ ਤੁਹਾਡੇ $2 ਤੋਂ ਵੱਧ ਹੈ। ਇਸ ਤੋਂ ਘੱਟ ਵਿਖਾਉਣ ਲਈ "
     "ਹਿਸਾਬ-ਕਿਤਾਬ ਦੀਆਂ ਕਿਤਾਬਾਂ (books of account) ਚਾਹੀਦੀਆਂ ਹਨ, ਅਤੇ ਸ਼ਾਇਦ ਆਡਿਟ ਵੀ।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>ਕੰਪਨੀ $1 ਆਪਣੇ ਕੋਲ ਰੱਖਦੀ ਹੈ।</b> ਹੁਣ ਤੱਕ ਉਸ ਦਾ ਟੈਕਸ $2 ਹੈ, ਪਰ ਉਸ ਪੈਸੇ 'ਤੇ ਸਿਰਫ਼ ਇੱਕ ਵਾਰ ਟੈਕਸ ਲੱਗਿਆ ਹੈ: ਲਾਭਅੰਸ਼ ਵਜੋਂ ਵੰਡਣ 'ਤੇ ਸ਼ੇਅਰਧਾਰਕ "
     "ਉਸ 'ਤੇ ਆਪਣੀਆਂ ਸਲੈਬ ਦਰਾਂ ਨਾਲ ਟੈਕਸ ਭਰਨਗੇ। ਇਸ ਲਈ ਇੱਥੇ ਕੰਪਨੀ ਨੂੰ ਦਰਜੇ ਵਿੱਚ ਨਹੀਂ ਰੱਖਿਆ ਗਿਆ।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ਡਾਇਰੈਕਟਰਾਂ ਦੀ ਤਨਖਾਹ ਵਾਜਬ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।</b> ਹਰ ਇੱਕ ਦਾ $1 ਘਟਣਯੋਗ ਮੰਨਿਆ ਗਿਆ ਹੈ; ਟੈਕਸ ਅਧਿਕਾਰੀ (Assessing Officer) ਨੂੰ ਸਬੰਧਿਤ ਵਿਅਕਤੀ "
     "ਦਾ ਭੁਗਤਾਨ ਕੰਮ ਦੇ ਹਿਸਾਬ ਨਾਲ ਵੱਧ ਲੱਗੇ, ਤਾਂ ਵਾਧੂ ਹਿੱਸਾ ਨਹੀਂ ਘਟਦਾ (ਧਾਰਾ 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "ਇਕੱਲੇ ਮਾਲਕ ਦਾ ਕਾਰੋਬਾਰ ਇੱਕ ਵਿਅਕਤੀ ਦਾ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਉਸ ਦਾ ਅੰਕੜਾ ਪੂਰੇ ਮੁਨਾਫ਼ੇ 'ਤੇ ਇੱਕ ਵਿਅਕਤੀ ਦਾ ਟੈਕਸ ਹੈ। ਫ਼ਰਮ ਜਾਂ ਕੰਪਨੀ ਨਾਲ ਫ਼ਰਕ ਦਾ ਇੱਕ ਹਿੱਸਾ "
     "ਮੁਨਾਫ਼ੇ ਦਾ $1 ਮਾਲਕਾਂ ਵਿੱਚ ਵੰਡਿਆ ਜਾਣਾ ਹੈ।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "ਪੂੰਜੀ 'ਤੇ $1 ਦਾ ਵਿਆਜ ਮੁਨਾਫ਼ੇ ਤੋਂ ਵੱਧ ਹੈ; ਸਿਰਫ਼ $2 ਦਿੱਤਾ ਹੋਇਆ ਮੰਨਿਆ ਗਿਆ ਹੈ।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "ਸਾਲ ਵਿੱਚ $1% ਤੋਂ ਉੱਪਰ ਦਾ ਵਿਆਜ ਫ਼ਰਮ ਨਹੀਂ ਘਟਾ ਸਕਦੀ, ਇਸ ਲਈ $2% ਲਿਆ ਗਿਆ ਹੈ।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "ਭਾਈਵਾਲਾਂ ਦਾ $1 ਦਾ ਭੁਗਤਾਨ $2 ਦੀ ਹੱਦ ਤੋਂ ਵੱਧ ਹੈ: ਫ਼ਰਮ $3 ਘਟਾਉਂਦੀ ਹੈ, ਅਤੇ ਬਾਕੀ 'ਤੇ ਫ਼ਰਮ ਵਿੱਚ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "ਭਾਈਵਾਲਾਂ ਦੇ ਭੁਗਤਾਨ ਤੋਂ ਬਾਅਦ ਫ਼ਰਮ ਨੂੰ $1 ਦਾ ਘਾਟਾ ਹੈ: ਇਸ ਸਾਲ ਉਸ 'ਤੇ ਕੋਈ ਟੈਕਸ ਨਹੀਂ; ਘਾਟਾ ਅੱਗੇ ਲਿਜਾਇਆ ਜਾ ਸਕਦਾ ਹੈ।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 ਦੀ ਤਨਖਾਹ ਮੁਨਾਫ਼ੇ ਤੋਂ ਵੱਧ ਹੈ; $2 ਲਿਆ ਗਿਆ ਹੈ, ਇਸ ਲਈ ਕੰਪਨੀ ਦਾ ਕੋਈ ਟੈਕਸਯੋਗ ਮੁਨਾਫ਼ਾ ਨਹੀਂ।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "ਸਲੈਬ ਦਰਾਂ, $1, ਸਿਰਫ਼ ਹੋਰ ਆਮਦਨ 'ਤੇ ਟੈਕਸ ਤੋਂ ਉੱਪਰ"),
    (r"^Slab rates, " + _RG + r"$", "ਸਲੈਬ ਦਰਾਂ, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 ਜਾਂ ਬੁੱਕ ਪ੍ਰਾਫ਼ਿਟ ਦਾ $2%, ਜੋ ਵੱਧ ਹੋਵੇ"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 ਜਾਂ $3 ਦਾ $2%, ਜੋ ਵੱਧ ਹੋਵੇ, ਅਤੇ ਬਾਕੀ ਦਾ $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, ਸੈੱਸ ਸਮੇਤ"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (ਹਰ ਇੱਕ 'ਤੇ $3 ਦਾ ਟੈਕਸ, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "ਧਾਰਾ 200: $1%, $2% ਦੇ ਇੱਕਮੁਸ਼ਤ ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ ਸਮੇਤ"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 ਤੱਕ ਦੇ ਟਰਨਓਵਰ 'ਤੇ $1%, ਸੈੱਸ ਸਮੇਤ"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (ਹਰ ਇੱਕ: ਤਨਖਾਹ $3, ਲਾਭਅੰਸ਼ $4, $5)"),
]
