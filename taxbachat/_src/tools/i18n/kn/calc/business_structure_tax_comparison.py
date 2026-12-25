"""Kannada page hi/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.kn.ui import SHORT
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
    name="ಏಕಮಾಲೀಕ, ಫರ್ಮ್ ಅಥವಾ ಕಂಪನಿ: ತೆರಿಗೆ ಹೋಲಿಕೆ",
    title=f"ಏಕಮಾಲೀಕ, ಫರ್ಮ್ ಅಥವಾ ಕಂಪನಿ: ತೆರಿಗೆ ಹೋಲಿಕೆ, {Y} | {C.SITE_NAME}",
    desc=f"ಒಂದೇ ವ್ಯಾಪಾರ ಲಾಭದ ಮೇಲೆ {Y}ರ ಆದಾಯ ತೆರಿಗೆಯನ್ನು ನೋಡಿ: ಏಕಮಾಲೀಕರಾಗಿ, ಪಾಲುದಾರಿಕೆ ಫರ್ಮ್ ಅಥವಾ LLP ಆಗಿ, ಮತ್ತು ಖಾಸಗಿ ಕಂಪನಿಯಾಗಿ, ಮಾಲೀಕರು ಹಣ ತೆಗೆದುಕೊಳ್ಳುವಾಗಿನ ತೆರಿಗೆ ಸೇರಿಸಿ.",
    blurb="ಒಂದೇ ವ್ಯಾಪಾರ ಲಾಭದ ಮೇಲೆ ಏಕಮಾಲೀಕ, ಪಾಲುದಾರಿಕೆ ಫರ್ಮ್ ಅಥವಾ LLP, ಮತ್ತು ಸಣ್ಣ ಖಾಸಗಿ ಕಂಪನಿಯ ತೆರಿಗೆ, ಮಾಲೀಕರು ಹಣ ತೆಗೆದುಕೊಳ್ಳುವಾಗಿನ ತೆರಿಗೆ ಸೇರಿ.",
    h1="ಏಕಮಾಲೀಕ, ಫರ್ಮ್ ಅಥವಾ ಕಂಪನಿ: ತೆರಿಗೆ ಹೋಲಿಕೆ",
    lede=f"ಒಂದು ವರ್ಷದ ವ್ಯಾಪಾರ ಲಾಭವನ್ನು ನಮೂದಿಸಿ. ನೀವು ಇದನ್ನು ಏಕಮಾಲೀಕರಾಗಿ (sole proprietor), ಪಾಲುದಾರಿಕೆ ಫರ್ಮ್ ಅಥವಾ LLP ಆಗಿ, ಅಥವಾ ಸಣ್ಣ ಖಾಸಗಿ ಕಂಪನಿಯಾಗಿ ನಡೆಸಿದರೆ ತೆರಿಗೆ ವರ್ಷ {Y}ರ ತೆರಿಗೆ ಎಷ್ಟು ಎಂದು ನೋಡಿ, ಮಾಲೀಕರು ಹಣ ತೆಗೆದುಕೊಳ್ಳುವಾಗಿನ ತೆರಿಗೆ ಸೇರಿಸಿ. ತೆರಿಗೆಯನ್ನು ಮಾತ್ರ ಲೆಕ್ಕ ಹಾಕಲಾಗಿದೆ, ಪ್ರತಿ ರಚನೆಯ ಇತರ ಖರ್ಚುಗಳನ್ನಲ್ಲ.",
    small="ಇದು ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ; ಇದು ಆದಾಯ ತೆರಿಗೆ ಇಲಾಖೆ ಅಥವಾ ಯಾವುದೇ ಸರ್ಕಾರಿ ಸಂಸ್ಥೆ ಅಲ್ಲ. ಆದಾಯ ತೆರಿಗೆಯನ್ನು ಮಾತ್ರ ಲೆಕ್ಕ ಹಾಕಲಾಗಿದೆ: ಅನುಸರಣೆ, ಆಡಿಟ್, ಲೆಕ್ಕಪತ್ರ ಮತ್ತು ಹೊಣೆಗಾರಿಕೆ (liability) ಅಲ್ಲ. ಪ್ರತಿ ಮಾಲೀಕರೂ ನಿವಾಸಿ ವ್ಯಕ್ತಿ, ಸಮಾನ ಪಾಲು ಮತ್ತು ಒಂದೇ ರೀತಿಯ ಇತರ ಆದಾಯ ಇದೆ ಎಂದು, ಮತ್ತು ಪ್ರತಿಯೊಬ್ಬರೂ ಅಗ್ಗದ ಪದ್ಧತಿಯನ್ನು ಆರಿಸುತ್ತಾರೆ ಎಂದು ಭಾವಿಸಲಾಗಿದೆ. ವ್ಯಾಪಾರದ ರಚನೆಯನ್ನು ಆರಿಸುವ ಅಥವಾ ಬದಲಿಸುವ ಮೊದಲು ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಅವರನ್ನು ಭೇಟಿಯಾಗಿ. " + SHORT,
    secs=[("ಪ್ರತಿ ರಚನೆಯ ಲೆಕ್ಕ ಹೇಗೆ", [
        "ಏಕಮಾಲೀಕ: ಪೂರ್ತಿ ಲಾಭ ನಿಮ್ಮ ವ್ಯಾಪಾರ ಆದಾಯ, ಅಗ್ಗದ ಪದ್ಧತಿಯಲ್ಲಿ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ. ವಹಿವಾಟು ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆಯ (presumptive scheme) ಮಿತಿಯೊಳಗಿದ್ದು, ಅದರ ಲಾಭ (ವಹಿವಾಟಿನ 6% ಅಥವಾ 8%, ವೃತ್ತಿಯ ಸ್ವೀಕೃತಿಗಳ 50%) ನಿಮ್ಮ ನಿಜವಾದ ಲಾಭಕ್ಕಿಂತ ಕಡಿಮೆ ಇದ್ದರೆ, ಆ ಅಂಕಿಯನ್ನೂ ತೋರಿಸಲಾಗುತ್ತದೆ.",
        f"ಫರ್ಮ್ ಅಥವಾ LLP: ಫರ್ಮ್ ಬಂಡವಾಳದ ಮೇಲಿನ ಬಡ್ಡಿಯನ್ನು ({R['intMax']}% ವರೆಗೆ) ಮತ್ತು ಕೆಲಸ ಮಾಡುವ ಪಾಲುದಾರರ ಸಂಬಳವನ್ನು ಸೆಕ್ಷನ್ 35(e) ಮಿತಿಯವರೆಗೆ ಕಳೆಯುತ್ತದೆ: ಬುಕ್ ಪ್ರಾಫಿಟ್‌ನ ಮೊದಲ {_inr(R['slab'])} ಮೇಲೆ {_inr(R['floor'])} ಅಥವಾ {R['pct1']}%, ಯಾವುದು ಹೆಚ್ಚೋ ಅದು, ಮತ್ತು ಉಳಿದದ್ದರ {R['pct2']}%. ಉಳಿದ ಮೊತ್ತದ ಮೇಲೆ ಫರ್ಮ್ {_FIRM_R} (ಮತ್ತು ಸೆಸ್) ಕಟ್ಟುತ್ತದೆ; ಪಾಲುದಾರರು ಸಂಬಳ ಮತ್ತು ಬಡ್ಡಿಯ ಮೇಲೆ ತಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ಕಟ್ಟುತ್ತಾರೆ (ಸೆಕ್ಷನ್ 26(2)(g)); ಲಾಭದಲ್ಲಿ ಅವರ ಪಾಲು ತೆರಿಗೆ-ಮುಕ್ತ (ಅನುಸೂಚಿ III, ಕ್ರಮ 2).",
        f"ಕಂಪನಿ: ಕಂಪನಿ ನಿರ್ದೇಶಕರ ಸಂಬಳವನ್ನು ಕಳೆದು, ಉಳಿದದ್ದರ ಮೇಲೆ ಸೆಕ್ಷನ್ 200ರ ಅಡಿಯಲ್ಲಿ {_C2_R} (ಸೆಸ್ ಮತ್ತು ಸರ್‌ಚಾರ್ಜ್ ಸೇರಿ {_C2_ALL}) ಕಟ್ಟುತ್ತದೆ, ಅಥವಾ ಸಾಮಾನ್ಯ ದರ, ಅದು ಕಡಿಮೆ ಇದ್ದರೆ. ತೆರಿಗೆಯ ನಂತರ ಉಳಿದ ಹಣ ಲಾಭಾಂಶವಾಗಿ (dividend) ಹಂಚಲಾಗುತ್ತದೆ ಅಥವಾ ಕಂಪನಿಯಲ್ಲೇ ಉಳಿಯುತ್ತದೆ. ನಿರ್ದೇಶಕರು ಸಂಬಳ (ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ ನಂತರ) ಮತ್ತು ಲಾಭಾಂಶದ ಮೇಲೆ ತಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆ ಕಟ್ಟುತ್ತಾರೆ. ನೀವು ಸಂಬಳ ನಮೂದಿಸದಿದ್ದರೆ, ಸಂಬಳವೇ ಇಲ್ಲದಿರುವುದರಿಂದ ಪೂರ್ತಿ ಲಾಭದವರೆಗೆ, 1%ರ ಹಂತಗಳಲ್ಲಿ ಪ್ರತಿ ಹಂಚಿಕೆಯನ್ನೂ ಪ್ರಯತ್ನಿಸಲಾಗುತ್ತದೆ.",
        "ಹೋಲಿಕೆ: ಒಟ್ಟು ಮೊತ್ತ ಎಂದರೆ ವ್ಯಾಪಾರದ ಮೇಲಿನ ತೆರಿಗೆ ಮತ್ತು ಅದರಿಂದ ಮಾಲೀಕರ ಮೇಲೆ ಬರುವ ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ. ಕಂಪನಿಯಲ್ಲಿ ಉಳಿಸಿದ ಹಣಕ್ಕೆ ಒಮ್ಮೆ ಮಾತ್ರ ತೆರಿಗೆ ಬಿದ್ದಿದೆ, ಆದ್ದರಿಂದ ಅದನ್ನು ಬೇರೆಯಾಗಿ ತೋರಿಸಲಾಗುತ್ತದೆ: ಹಂಚಿದಾಗ ಮತ್ತೆ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ."]),
          ("ಇನ್ನೂ ಏನು ತಿಳಿಯಬೇಕು", [
        "ಇದು ಆದಾಯ ತೆರಿಗೆಯ ಹೋಲಿಕೆ ಮಾತ್ರ. ನೋಂದಣಿ, ಕಂಪನಿ ಅಥವಾ LLPಯ ವಾರ್ಷಿಕ ಫೈಲಿಂಗ್ ಮತ್ತು ಆಡಿಟ್, ಲೆಕ್ಕಪತ್ರದ ಶುಲ್ಕ, GST ಮತ್ತು LLP ಅಥವಾ ಕಂಪನಿಯಿಂದ ಸಿಗುವ ಸೀಮಿತ ಹೊಣೆಗಾರಿಕೆ ಇದರಲ್ಲಿ ಇಲ್ಲ, ಮತ್ತು ಅನೇಕ ಸಲ ಇವು ತೆರಿಗೆ ವ್ಯತ್ಯಾಸಕ್ಕಿಂತ ಹೆಚ್ಚು ಮುಖ್ಯ.",
        f"ಕಂಪನಿ ಯಾವಾಗಲೂ ಅಗ್ಗವಲ್ಲ: {_C2_ALL} ದರ ಕಂಪನಿಯಲ್ಲಿ ಉಳಿಸಿದ ಹಣಕ್ಕೆ ಮಾತ್ರ. ಲಾಭಾಂಶವಾಗಿ ಹಂಚಿದಾಗ ಷೇರುದಾರರು ಅದರ ಮೇಲೆ ಮತ್ತೆ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆ ಕಟ್ಟುತ್ತಾರೆ (ಸೆಕ್ಷನ್ 92(2)(a)).",
        "ಷೇರುದಾರ ನಿರ್ದೇಶಕರ ಸಂಬಳ ಕೆಲಸಕ್ಕೆ ತಕ್ಕಂತೆ ಸಮಂಜಸವಾಗಿರಬೇಕು. ಸಂಬಂಧಿತ ವ್ಯಕ್ತಿಗೆ ಕೊಟ್ಟ ಪಾವತಿ ತೆರಿಗೆ ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿಗೆ ಹೆಚ್ಚು ಎನಿಸಿದರೆ ಅದನ್ನು ಕಳೆಯಲಾಗುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 36(2), ಹಳೆಯ 40A(2)).",
        "ಸೆಕ್ಷನ್ 200ರ ಆಯ್ಕೆಯನ್ನು ಒಮ್ಮೆ ತೆಗೆದುಕೊಂಡರೆ ಹಿಂಪಡೆಯಲಾಗದು, ಮತ್ತು ಇದಕ್ಕಾಗಿ ಕಂಪನಿ ಹೆಚ್ಚಿನ ವಿಶೇಷ ಕಡಿತಗಳನ್ನು ಬಿಡುತ್ತದೆ. ಫರ್ಮ್ ಮತ್ತು ಕಂಪನಿಯ ದರಗಳು ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026ರಿಂದ.",
        "LLP ಮೇಲೆ ಆದಾಯ ತೆರಿಗೆ ಫರ್ಮ್‌ನಂತೆಯೇ ಬೀಳುತ್ತದೆ. ವ್ಯಾಪಾರದ ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆ LLPಗೆ ಇಲ್ಲ; ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಅದನ್ನು ಏಕಮಾಲೀಕರಿಗೆ ಮಾತ್ರ ತೋರಿಸುತ್ತದೆ.",
        "ಕೇವಲ ತೆರಿಗೆಗಾಗಿ ರಚನೆಯನ್ನು ಬದಲಿಸಬೇಡಿ: ಬದಲಾವಣೆಗೆ ತನ್ನದೇ ಖರ್ಚು ಮತ್ತು ತೆರಿಗೆ ಪರಿಣಾಮಗಳಿವೆ. ಇದನ್ನು ಮೊದಲ ನೋಟ ಎಂದು ತಿಳಿದು, ಅಂಕಿಗಳನ್ನು ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಬಳಿ ತೆಗೆದುಕೊಂಡು ಹೋಗಿ."])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Kannada)
    "Sole proprietor": "ಏಕಮಾಲೀಕ", "Sole proprietor (presumptive)": "ಏಕಮಾಲೀಕ (ಅಂದಾಜು ತೆರಿಗೆ)",
    "Firm or LLP": "ಫರ್ಮ್ ಅಥವಾ LLP", "Private company": "ಖಾಸಗಿ ಕಂಪನಿ",
    "sole proprietor": "ಏಕಮಾಲೀಕ", "sole proprietor (presumptive)": "ಏಕಮಾಲೀಕ (ಅಂದಾಜು ತೆರಿಗೆ)",
    "firm or LLP": "ಫರ್ಮ್ ಅಥವಾ LLP", "firm or llp": "ಫರ್ಮ್ ಅಥವಾ LLP", "private company": "ಖಾಸಗಿ ಕಂಪನಿ",
    "Receipts": "ಸ್ವೀಕೃತಿಗಳು",
    " with surcharge and marginal relief": " ಸರ್‌ಚಾರ್ಜ್ ಮತ್ತು ಮಾರ್ಜಿನಲ್ ರಿಲೀಫ್ ಸಹಿತ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "ವ್ಯಾಪಾರ", "Profit a year, before paying the owners": "ವರ್ಷದ ಲಾಭ, ಮಾಲೀಕರಿಗೆ ಕೊಡುವ ಮೊದಲು",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "ಸ್ವೀಕೃತಿಗಳಿಂದ ವ್ಯಾಪಾರದ ಖರ್ಚು ಕಳೆದು, ಮಾಲೀಕರಿಗೆ ಯಾವುದೇ ಸಂಬಳ, ಪಾಲುದಾರರ ವೇತನ ಅಥವಾ ಬಡ್ಡಿ ಕೊಡುವ ಮೊದಲು",
    "How many owners": "ಎಷ್ಟು ಮಾಲೀಕರು",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "ಫರ್ಮ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡುವ ಪಾಲುದಾರರು, ಅಥವಾ ಕಂಪನಿಯಲ್ಲಿ ಷೇರುಗಳನ್ನು ಹೊಂದಿರುವ ನಿರ್ದೇಶಕರು. ಏಕಮಾಲೀಕತ್ವದಲ್ಲಿ ಯಾವಾಗಲೂ ಒಬ್ಬರೇ.",
    "Each owner’s own position": "ಪ್ರತಿ ಮಾಲೀಕರ ಸ್ವಂತ ಸ್ಥಿತಿ", "Each owner’s other income": "ಪ್ರತಿ ಮಾಲೀಕರ ಇತರ ಆದಾಯ",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "ಬಡ್ಡಿ, 30% ಕಡಿತದ ನಂತರದ ಬಾಡಿಗೆ ಮತ್ತು ಉಳಿದವು. ಎಲ್ಲ ಮಾಲೀಕರಿಗೂ ಒಂದೇ ಎಂದು ಪರಿಗಣಿಸಲಾಗಿದೆ",
    "Each owner’s deductions, old regime only": "ಪ್ರತಿ ಮಾಲೀಕರ ಕಡಿತಗಳು, ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಮಾತ್ರ",
    "Presumptive tax for the sole proprietor": "ಏಕಮಾಲೀಕರ ಅಂದಾಜು ತೆರಿಗೆ",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "ಐಚ್ಛಿಕ: ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆ ನೋಡಲು (ಹಳೆಯ 44AD ಮತ್ತು 44ADA)",
    "What the business does": "ವ್ಯಾಪಾರ ಏನು ಮಾಡುತ್ತದೆ",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "ವೃತ್ತಿ: ಪಟ್ಟಿಯಲ್ಲಿರುವವು, ಉದಾಹರಣೆಗೆ ವೈದ್ಯರು, ವಕೀಲರು, ಎಂಜಿನಿಯರ್‌ಗಳು, ವಾಸ್ತುಶಿಲ್ಪಿಗಳು, ಲೆಕ್ಕಿಗರು ಮತ್ತು ತಾಂತ್ರಿಕ ಸಲಹೆಗಾರರು",
    "Turnover or gross receipts": "ವಹಿವಾಟು ಅಥವಾ ಒಟ್ಟು ಸ್ವೀಕೃತಿಗಳು", "Of which received in cash": "ಅದರಲ್ಲಿ ನಗದಾಗಿ ಬಂದದ್ದು",
    "The firm or LLP": "ಫರ್ಮ್ ಅಥವಾ LLP", "Optional: partners’ pay and interest": "ಐಚ್ಛಿಕ: ಪಾಲುದಾರರ ವೇತನ ಮತ್ತು ಬಡ್ಡಿ",
    "Pay to working partners, all of them": "ಕೆಲಸ ಮಾಡುವ ಪಾಲುದಾರರ ವೇತನ, ಎಲ್ಲರದೂ ಸೇರಿ",
    "Leave blank to use the most the firm can deduct": "ಫರ್ಮ್ ಕಳೆಯಬಹುದಾದ ಗರಿಷ್ಠ ಮೊತ್ತ ಬಳಸಲು ಖಾಲಿ ಬಿಡಿ",
    "Partners’ capital, all of them": "ಪಾಲುದಾರರ ಬಂಡವಾಳ, ಎಲ್ಲರದೂ ಸೇರಿ", "For interest on capital": "ಬಂಡವಾಳದ ಮೇಲಿನ ಬಡ್ಡಿಗಾಗಿ",
    "Interest on capital, % a year": "ಬಂಡವಾಳದ ಮೇಲಿನ ಬಡ್ಡಿ, ವರ್ಷಕ್ಕೆ %",
    "The company": "ಕಂಪನಿ", "Optional: salary, dividend or keep it in": "ಐಚ್ಛಿಕ: ಸಂಬಳ, ಲಾಭಾಂಶ ಅಥವಾ ಕಂಪನಿಯಲ್ಲೇ ಉಳಿಸುವುದು",
    "Salary to directors, all of them, a year": "ನಿರ್ದೇಶಕರಿಗೆ ಸಂಬಳ, ಎಲ್ಲರದೂ ಸೇರಿ, ವರ್ಷಕ್ಕೆ",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "ಸಂಬಳ ಮತ್ತು ಲಾಭಾಂಶದ ಪ್ರತಿ ಹಂಚಿಕೆಯನ್ನೂ ಪ್ರಯತ್ನಿಸಿ ಕಡಿಮೆ ತೆರಿಗೆಯದನ್ನು ಬಳಸಲು ಖಾಲಿ ಬಿಡಿ",
    "Profit left after the company’s tax": "ಕಂಪನಿಯ ತೆರಿಗೆಯ ನಂತರ ಉಳಿದ ಲಾಭ",
    "Paid out as dividend": "ಲಾಭಾಂಶವಾಗಿ ಹಂಚಿದ್ದು", "Kept in the company": "ಕಂಪನಿಯಲ್ಲೇ ಉಳಿಸಿದ್ದು",
    "Partner salary and interest a firm can deduct": "ಫರ್ಮ್ ಕಳೆಯಬಹುದಾದ ಪಾಲುದಾರರ ಸಂಬಳ ಮತ್ತು ಬಡ್ಡಿ",
    "Presumptive tax calculator": "ಅಂದಾಜು ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್", "Dividend tax calculator": "ಲಾಭಾಂಶ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "ಮಾಲೀಕರಿಗೆ ಕೊಡುವ ಮೊದಲು ಒಂದು ವರ್ಷದ ವ್ಯಾಪಾರ ಲಾಭವನ್ನು ನಮೂದಿಸಿ. ಇದು ಲಾಭದ ಮೇಲಿನ ತೆರಿಗೆಯನ್ನು ಹೋಲಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಸೊನ್ನೆಗಿಂತ ಹೆಚ್ಚಿನ ಅಂಕಿ ನಮೂದಿಸಿ.",
    "Sole proprietor": "ಏಕಮಾಲೀಕ", "Firm or LLP": "ಫರ್ಮ್ ಅಥವಾ LLP", "Private company": "ಖಾಸಗಿ ಕಂಪನಿ",
    "Business income": "ವ್ಯಾಪಾರ ಆದಾಯ", "Money with you": "ನಿಮ್ಮ ಕೈಯಲ್ಲಿ ಉಳಿಯುವ ಹಣ",
    "Firm’s tax": "ಫರ್ಮ್‌ನ ತೆರಿಗೆ", "Partners’ tax": "ಪಾಲುದಾರರ ತೆರಿಗೆ", "Money with partners": "ಪಾಲುದಾರರ ಕೈಯಲ್ಲಿ ಉಳಿಯುವ ಹಣ",
    "Company’s tax": "ಕಂಪನಿಯ ತೆರಿಗೆ", "Directors’ tax": "ನಿರ್ದೇಶಕರ ತೆರಿಗೆ", "Money with directors": "ನಿರ್ದೇಶಕರ ಕೈಯಲ್ಲಿ ಉಳಿಯುವ ಹಣ",
    "Profit": "ಲಾಭ", "Owners": "ಮಾಲೀಕರು",
    "Sole proprietor, on actual profit": "ಏಕಮಾಲೀಕ, ನಿಜವಾದ ಲಾಭದ ಮೇಲೆ", "Sole proprietor, presumptive": "ಏಕಮಾಲೀಕ, ಅಂದಾಜು ತೆರಿಗೆ",
    "Firm or LLP, firm and partners together": "ಫರ್ಮ್ ಅಥವಾ LLP, ಫರ್ಮ್ ಮತ್ತು ಪಾಲುದಾರರು ಸೇರಿ",
    "Private company, company and directors together": "ಖಾಸಗಿ ಕಂಪನಿ, ಕಂಪನಿ ಮತ್ತು ನಿರ್ದೇಶಕರು ಸೇರಿ",
    "Kept in the company, taxed once": "ಕಂಪನಿಯಲ್ಲಿ ಉಳಿಸಿದ್ದು, ಒಮ್ಮೆ ತೆರಿಗೆ ಬಿದ್ದದ್ದು",
    "Your turnover is less than your profit. Check the two figures.": "ನಿಮ್ಮ ವಹಿವಾಟು ನಿಮ್ಮ ಲಾಭಕ್ಕಿಂತ ಕಡಿಮೆ ಇದೆ. ಎರಡೂ ಅಂಕಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>ಒಬ್ಬರೇ ಮಾಲೀಕರಿದ್ದರೆ ಫರ್ಮ್ ಇಲ್ಲ.</b> ಪಾಲುದಾರಿಕೆಗೆ ಕನಿಷ್ಠ ಇಬ್ಬರು ಪಾಲುದಾರರು ಬೇಕು. ಅದನ್ನು ನೋಡಲು 2 ಅಥವಾ ಹೆಚ್ಚು ಮಾಲೀಕರನ್ನು ನಮೂದಿಸಿ.",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "ಆದಾಯ ತೆರಿಗೆಯನ್ನು ಮಾತ್ರ ಲೆಕ್ಕಿಸುತ್ತದೆ. ನೋಂದಣಿ, ವಾರ್ಷಿಕ ಫೈಲಿಂಗ್, ಆಡಿಟ್, ಲೆಕ್ಕಪತ್ರದ ಶುಲ್ಕ, GST ಮತ್ತು ಹೊಣೆಗಾರಿಕೆಯನ್ನು ಲೆಕ್ಕಿಸಿಲ್ಲ, ಮತ್ತು ಅನೇಕ ಸಲ ಆಯ್ಕೆಯನ್ನು ನಿರ್ಧರಿಸುವುದು ಇವೇ.",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ; ಇದು ಆದಾಯ ತೆರಿಗೆ ಇಲಾಖೆ ಅಲ್ಲ. ದರಗಳು: ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಮತ್ತು ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 200.",
    "Sole proprietor: business income": "ಏಕಮಾಲೀಕ: ವ್ಯಾಪಾರ ಆದಾಯ", "The whole profit, taxed to one owner": "ಪೂರ್ತಿ ಲಾಭ, ಒಬ್ಬ ಮಾಲೀಕರ ಮೇಲೆ ತೆರಿಗೆ",
    "Sole proprietor: tax": "ಏಕಮಾಲೀಕ: ತೆರಿಗೆ",
    "Sole proprietor, presumptive: profit taken": "ಏಕಮಾಲೀಕ, ಅಂದಾಜು: ಪರಿಗಣಿಸಿದ ಲಾಭ",
    "6% of receipts by bank or UPI, 8% of cash": "ಬ್ಯಾಂಕ್ ಅಥವಾ UPI ಮೂಲಕ ಬಂದ ಸ್ವೀಕೃತಿಗಳ 6%, ನಗದಿನ 8%",
    "50% of gross receipts": "ಒಟ್ಟು ಸ್ವೀಕೃತಿಗಳ 50%", "Sole proprietor, presumptive: tax": "ಏಕಮಾಲೀಕ, ಅಂದಾಜು: ತೆರಿಗೆ",
    "Firm: interest on capital": "ಫರ್ಮ್: ಬಂಡವಾಳದ ಮೇಲಿನ ಬಡ್ಡಿ", "Firm: book profit": "ಫರ್ಮ್: ಬುಕ್ ಪ್ರಾಫಿಟ್", "Profit less interest": "ಲಾಭದಿಂದ ಬಡ್ಡಿ ಕಳೆದು",
    "Firm: limit on partners’ pay": "ಫರ್ಮ್: ಪಾಲುದಾರರ ವೇತನದ ಮಿತಿ", "Firm: partners’ pay deducted": "ಫರ್ಮ್: ಕಳೆದ ಪಾಲುದಾರರ ವೇತನ",
    "The most it can deduct, up to the book profit": "ಕಳೆಯಬಹುದಾದ ಗರಿಷ್ಠ, ಬುಕ್ ಪ್ರಾಫಿಟ್‌ವರೆಗೆ",
    "What you entered, up to the limit": "ನೀವು ನಮೂದಿಸಿದ್ದು, ಮಿತಿಯವರೆಗೆ", "Firm: taxable profit": "ಫರ್ಮ್: ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಲಾಭ",
    "Book profit less partners’ pay": "ಬುಕ್ ಪ್ರಾಫಿಟ್‌ನಿಂದ ಪಾಲುದಾರರ ವೇತನ ಕಳೆದು", "Firm: tax": "ಫರ್ಮ್: ತೆರಿಗೆ",
    "Partners: tax on pay and interest": "ಪಾಲುದಾರರು: ವೇತನ ಮತ್ತು ಬಡ್ಡಿಯ ಮೇಲಿನ ತೆರಿಗೆ", "Partners: share of profit": "ಪಾಲುದಾರರು: ಲಾಭದಲ್ಲಿ ಪಾಲು",
    "Tax-free in their hands": "ಅವರ ಕೈಯಲ್ಲಿ ತೆರಿಗೆ-ಮುಕ್ತ",
    "Company: directors’ salary": "ಕಂಪನಿ: ನಿರ್ದೇಶಕರ ಸಂಬಳ", "The split with the least tax, of every 1% step": "1%ರ ಪ್ರತಿ ಹಂತದಲ್ಲಿ, ಕಡಿಮೆ ತೆರಿಗೆಯ ಹಂಚಿಕೆ",
    "What you entered": "ನೀವು ನಮೂದಿಸಿದ್ದು", "Company: taxable profit": "ಕಂಪನಿ: ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಲಾಭ", "Profit less salary": "ಲಾಭದಿಂದ ಸಂಬಳ ಕಳೆದು",
    "Company: tax": "ಕಂಪನಿ: ತೆರಿಗೆ", "Normal rate with cess": "ಸೆಸ್ ಸಹಿತ ಸಾಮಾನ್ಯ ದರ",
    "Company: tax at the normal rate, for comparison": "ಕಂಪನಿ: ಸಾಮಾನ್ಯ ದರದಲ್ಲಿ ತೆರಿಗೆ, ಹೋಲಿಕೆಗಾಗಿ",
    "Company: profit kept after its tax": "ಕಂಪನಿ: ತೆರಿಗೆಯ ನಂತರ ಉಳಿಸಿದ ಲಾಭ", "Not paid out this year": "ಈ ವರ್ಷ ಹಂಚಿಲ್ಲ",
    "Company: dividend paid out": "ಕಂಪನಿ: ಹಂಚಿದ ಲಾಭಾಂಶ", "All the profit left after its tax": "ತೆರಿಗೆಯ ನಂತರ ಉಳಿದ ಎಲ್ಲ ಲಾಭ",
    "Directors: tax on salary and dividend": "ನಿರ್ದೇಶಕರು: ಸಂಬಳ ಮತ್ತು ಲಾಭಾಂಶದ ಮೇಲಿನ ತೆರಿಗೆ",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 ಮಾರ್ಚ್ $1ರಂದು ವಯಸ್ಸು"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "ಪೂರ್ತಿ, ತೆರಿಗೆ ವರ್ಷ $1ಕ್ಕೆ"),
    (r"^The firm can deduct up to (\d+)% simple$", "ಫರ್ಮ್ $1% ವರೆಗೆ ಸರಳ ಬಡ್ಡಿ ಕಳೆಯಬಹುದು"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "ಕಡಿಮೆ ತೆರಿಗೆ — $1 ರೂಪದಲ್ಲಿ: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 ರೂಪದಲ್ಲಿ ತೆರಿಗೆ: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 ಲಾಭದ ಮೇಲೆ, $2 ರೂಪಕ್ಕಿಂತ ವರ್ಷಕ್ಕೆ $1 ಕಡಿಮೆ."),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>ಅಂದಾಜು ತೆರಿಗೆ ಯೋಜನೆ ಸಿಗುವುದಿಲ್ಲ.</b> $2 ಮೊತ್ತದ $1 ಯೋಜನೆಯ $3 ಮಿತಿಗಿಂತ ಹೆಚ್ಚು."),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>ಇಲ್ಲಿ ಅಂದಾಜು ತೆರಿಗೆಯಿಂದ ಲಾಭವಿಲ್ಲ.</b> ಯೋಜನೆ ನಿಮ್ಮ ಲಾಭವನ್ನು ಕನಿಷ್ಠ $1 ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ, ಇದು ನಿಮ್ಮ $2ಕ್ಕಿಂತ ಹೆಚ್ಚು. ಇದಕ್ಕಿಂತ ಕಡಿಮೆ ತೋರಿಸಲು ಲೆಕ್ಕಪುಸ್ತಕಗಳು (books of account) ಬೇಕು, ಮತ್ತು ಬಹುಶಃ ಆಡಿಟ್ ಕೂಡ."),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>ಕಂಪನಿ $1 ತನ್ನಲ್ಲೇ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ.</b> ಇಲ್ಲಿಯವರೆಗೆ ಅದರ ತೆರಿಗೆ $2, ಆದರೆ ಆ ಹಣಕ್ಕೆ ಒಮ್ಮೆ ಮಾತ್ರ ತೆರಿಗೆ ಬಿದ್ದಿದೆ: ಲಾಭಾಂಶವಾಗಿ ಹಂಚಿದಾಗ ಷೇರುದಾರರು ಅದರ ಮೇಲೆ ತಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆ ಕಟ್ಟುತ್ತಾರೆ. ಆದ್ದರಿಂದ ಇಲ್ಲಿ ಕಂಪನಿಗೆ ಶ್ರೇಣಿ ಕೊಟ್ಟಿಲ್ಲ."),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ನಿರ್ದೇಶಕರ ಸಂಬಳ ಸಮಂಜಸವಾಗಿರಬೇಕು.</b> ಪ್ರತಿಯೊಬ್ಬರ $1 ಕಳೆಯಬಹುದಾದದ್ದು ಎಂದು ಭಾವಿಸಲಾಗಿದೆ; ಸಂಬಂಧಿತ ವ್ಯಕ್ತಿಗೆ ಕೊಟ್ಟ ವೇತನ ಕೆಲಸಕ್ಕೆ ಹೋಲಿಸಿದರೆ ಹೆಚ್ಚು ಎಂದು ತೆರಿಗೆ ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿಗೆ (Assessing Officer) ಅನಿಸಿದರೆ, ಹೆಚ್ಚಿನ ಭಾಗ ಕಳೆಯಲಾಗುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 36(2))."),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "ಏಕಮಾಲೀಕತ್ವದಲ್ಲಿ ಒಬ್ಬರೇ ಮಾಲೀಕರು, ಆದ್ದರಿಂದ ಅದರ ಅಂಕಿ ಪೂರ್ತಿ ಲಾಭದ ಮೇಲೆ ಒಬ್ಬ ವ್ಯಕ್ತಿಯ ತೆರಿಗೆ. ಫರ್ಮ್ ಅಥವಾ ಕಂಪನಿಯೊಂದಿಗಿನ ವ್ಯತ್ಯಾಸದ ಒಂದು ಭಾಗ ಲಾಭ $1 ಮಾಲೀಕರಲ್ಲಿ ಹಂಚಿಕೆಯಾಗುವುದರಿಂದ ಬರುತ್ತದೆ."),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "ಬಂಡವಾಳದ ಮೇಲಿನ $1 ಬಡ್ಡಿ ಲಾಭಕ್ಕಿಂತ ಹೆಚ್ಚು; $2 ಮಾತ್ರ ಕೊಟ್ಟಿದೆ ಎಂದು ಪರಿಗಣಿಸಲಾಗಿದೆ."),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "ವರ್ಷಕ್ಕೆ $1%ಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ಬಡ್ಡಿಯನ್ನು ಫರ್ಮ್ ಕಳೆಯಲಾಗದು, ಆದ್ದರಿಂದ $2% ಬಳಸಲಾಗಿದೆ."),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "ಪಾಲುದಾರರ $1 ವೇತನ $2 ಮಿತಿಗಿಂತ ಹೆಚ್ಚು: ಫರ್ಮ್ $3 ಕಳೆಯುತ್ತದೆ, ಉಳಿದದ್ದಕ್ಕೆ ಫರ್ಮ್‌ನಲ್ಲಿ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ."),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "ಪಾಲುದಾರರ ವೇತನದ ನಂತರ ಫರ್ಮ್‌ಗೆ $1 ನಷ್ಟ: ಈ ವರ್ಷ ಅದಕ್ಕೆ ತೆರಿಗೆ ಇಲ್ಲ; ನಷ್ಟವನ್ನು ಮುಂದಿನ ವರ್ಷಗಳಿಗೆ ಒಯ್ಯಬಹುದು."),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 ಸಂಬಳ ಲಾಭಕ್ಕಿಂತ ಹೆಚ್ಚು; $2 ಬಳಸಲಾಗಿದೆ, ಆದ್ದರಿಂದ ಕಂಪನಿಗೆ ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಲಾಭ ಇಲ್ಲ."),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "ಸ್ಲ್ಯಾಬ್ ದರಗಳು, $1, ಇತರ ಆದಾಯದ ತೆರಿಗೆಯ ಮೇಲೆ"),
    (r"^Slab rates, " + _RG + r"$", "ಸ್ಲ್ಯಾಬ್ ದರಗಳು, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 ಅಥವಾ ಬುಕ್ ಪ್ರಾಫಿಟ್‌ನ $2%, ಯಾವುದು ಹೆಚ್ಚೋ ಅದು"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 ಅಥವಾ $3ರ $2%, ಯಾವುದು ಹೆಚ್ಚೋ ಅದು, ಮತ್ತು ಉಳಿದದ್ದರ $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, ಸೆಸ್ ಸಹಿತ"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (ಪ್ರತಿಯೊಬ್ಬರಿಗೆ $3 ಮೇಲೆ ತೆರಿಗೆ, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "ಸೆಕ್ಷನ್ 200: $1%, $2% ಸ್ಥಿರ ಸರ್‌ಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್ ಸಹಿತ"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 ವರೆಗಿನ ವಹಿವಾಟಿಗೆ $1%, ಸೆಸ್ ಸಹಿತ"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (ಪ್ರತಿಯೊಬ್ಬರಿಗೆ: ಸಂಬಳ $3, ಲಾಭಾಂಶ $4, $5)"),
]
