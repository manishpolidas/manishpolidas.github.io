"""Kannada page hi/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "ಲಕ್ಷ")   # ₹1.25 ಲಕ್ಷ
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"SWP ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್: ಫಂಡ್‌ನಿಂದ ಪ್ರತಿ ತಿಂಗಳ ಹಿಂಪಡೆಯುವಿಕೆಯ ಮೇಲೆ ತೆರಿಗೆ | {C.SITE_NAME}",
    desc="ಮ್ಯೂಚುವಲ್ ಫಂಡ್‌ನಿಂದ ಪ್ರತಿ ತಿಂಗಳ ಹಿಂಪಡೆಯುವಿಕೆಯಲ್ಲಿ (SWP) ಲಾಭದ ಮೇಲೆ ಮಾತ್ರ ತೆರಿಗೆ. ಪ್ರತಿ ವರ್ಷದ ಲಾಭ, ತೆರಿಗೆ ಮತ್ತು ಕೈಯಲ್ಲಿ ಉಳಿಯುವ ಹಣವನ್ನು FD ಜೊತೆ ಹೋಲಿಕೆಯೊಂದಿಗೆ ನೋಡಿ.",
    blurb="SWPಯ ಪ್ರತಿ ಹಿಂಪಡೆಯುವಿಕೆಯಲ್ಲಿ ಲಾಭ, ಅಲ್ಪಾವಧಿ ಅಥವಾ ದೀರ್ಘಾವಧಿ, ತೆರಿಗೆ ಮತ್ತು ಪ್ರತಿ ವರ್ಷ ಕೈಯಲ್ಲಿ ಉಳಿಯುವ ಹಣ, FD ಜೊತೆ ಹೋಲಿಕೆಯೊಂದಿಗೆ.",
    h1="SWP ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ಸಿಸ್ಟಮ್ಯಾಟಿಕ್ ವಿತ್‌ಡ್ರಾವಲ್ ಪ್ಲಾನ್ (SWP) ನಲ್ಲಿ ಪೂರ್ತಿ ಹಿಂಪಡೆಯುವಿಕೆಯ ಮೇಲೆ ಅಲ್ಲ, ಅದರೊಳಗಿನ ಲಾಭದ ಮೇಲೆ ಮಾತ್ರ ತೆರಿಗೆ. ಹೂಡಿದ ಮೊತ್ತ, ಪ್ರತಿ ತಿಂಗಳ ಹಿಂಪಡೆಯುವಿಕೆ ಮತ್ತು ಅಂದಾಜು ರಿಟರ್ನ್ ನಮೂದಿಸಿ, ಪ್ಲಾನ್ ಮುಗಿಯುವವರೆಗೆ ಅಥವಾ ಹಣ ಖಾಲಿಯಾಗುವವರೆಗೆ ವರ್ಷದಿಂದ ವರ್ಷಕ್ಕೆ ಲಾಭ, ತೆರಿಗೆ ಮತ್ತು ಕೈಗೆ ಬಂದ ಹಣವನ್ನು ನೋಡಿ.",
    small=f"ರಿಟರ್ನ್ ನಿಮ್ಮ ಅಂದಾಜು. ನಿಜವಾದ ಫಂಡ್‌ನ NAV ಪ್ರತಿ ದಿನ ಬದಲಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಪ್ರತಿ ಹಿಂಪಡೆಯುವಿಕೆಯ ಲಾಭ ಮತ್ತು ತೆರಿಗೆ ಬೇರೆಯಾಗಿರುತ್ತದೆ. {Y}ರ ನಂತರದ ವರ್ಷಗಳನ್ನು {Y}ರ ದರಗಳಲ್ಲಿ ಎಣಿಸಲಾಗಿದೆ, ಮತ್ತು ನಿಮ್ಮ ಇತರ ಆದಾಯ ಪ್ರತಿ ವರ್ಷ ಒಂದೇ ಎಂದು ಭಾವಿಸಲಾಗಿದೆ. ಎಕ್ಸಿಟ್ ಲೋಡ್ ಮತ್ತು STT ಸೇರಿಲ್ಲ. " + SHORT,
    secs=[("SWP ಮೇಲೆ ತೆರಿಗೆ ಹೇಗೆ ಬೀಳುತ್ತದೆ", [
        "ಪ್ರತಿ ಹಿಂಪಡೆಯುವಿಕೆ ಒಂದು ಮಾರಾಟ (redemption): ನಿಮಗೆ ಹಣ ಕೊಡಲು ಫಂಡ್ ಆ ದಿನದ NAVಯಲ್ಲಿ ಬೇಕಾದಷ್ಟು ಯೂನಿಟ್‌ಗಳನ್ನು ಮಾರುತ್ತದೆ. ಯೂನಿಟ್‌ಗಳು × NAV = ನಿಮಗೆ ಸಿಕ್ಕ ಮೊತ್ತ.",
        "ಅತಿ ಹಳೆಯ ಯೂನಿಟ್‌ಗಳು ಮೊದಲು ಮಾರಾಟವಾಗುತ್ತವೆ, ಅಂದರೆ ಮೊದಲು ಖರೀದಿಸಿದ್ದು ಮೊದಲು ಮಾರಾಟ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 67(7)(c)). SIPಯಲ್ಲಿ ಪ್ರತಿ ಕಂತು ಬೇರೆ ಖರೀದಿ.",
        "ಪ್ರತಿ ಹಿಂಪಡೆಯುವಿಕೆಯಲ್ಲಿ ಮಾರಿದ ಯೂನಿಟ್‌ಗಳ ವೆಚ್ಚ ನಿಮ್ಮದೇ ಹಣ ಮರಳಿ ಬರುತ್ತಿರುವುದು; ಅದಕ್ಕೆ ತೆರಿಗೆ ಇಲ್ಲ. ಉಳಿದ ಭಾಗ ಮಾತ್ರ ಬಂಡವಾಳ ಲಾಭ (capital gain).",
        "ಈಕ್ವಿಟಿ-ಆಧಾರಿತ ಫಂಡ್‌ಗಳು: 12 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟ ಯೂನಿಟ್‌ಗಳು ದೀರ್ಘಾವಧಿ. ಇತರ ಹೈಬ್ರಿಡ್ ಫಂಡ್‌ಗಳು: 24 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು. 1 ಏಪ್ರಿಲ್ 2023ರಿಂದ ಖರೀದಿಸಿದ ಡೆಟ್ ಫಂಡ್ ಯೂನಿಟ್‌ಗಳು: ಎಷ್ಟು ಕಾಲ ಇಟ್ಟರೂ ಅಲ್ಪಾವಧಿ (ಸೆಕ್ಷನ್ 76).",
        f"ವರ್ಷದ ಎಲ್ಲ ಲಾಭಗಳನ್ನು ಕೂಡಿಸಿ ನಿಮ್ಮ ಇತರ ಆದಾಯದ ಮೇಲೆ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ: ಈಕ್ವಿಟಿ ಫಂಡ್‌ಗಳ ಅಲ್ಪಾವಧಿ ಲಾಭಕ್ಕೆ {_ST}, ದೀರ್ಘಾವಧಿ ಲಾಭಕ್ಕೆ ವರ್ಷಕ್ಕೆ {_EX}ಕ್ಕಿಂತ ಮೇಲೆ {_LT}; ಇತರ ಹೈಬ್ರಿಡ್ ಫಂಡ್‌ಗಳಿಗೆ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರ ಅಥವಾ {_LT}; ಡೆಟ್ ಫಂಡ್‌ಗಳಿಗೆ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರ."]),
          ("SWP ಮೇಲೆ ತೆರಿಗೆ ಏಕೆ ಕಡಿಮೆ ಇರಬಹುದು", [
        "ಮೊದಲ ಹಿಂಪಡೆಯುವಿಕೆಗಳಲ್ಲಿ ಹೆಚ್ಚಿನದು ನಿಮ್ಮದೇ ಹಣ: ಯೂನಿಟ್‌ಗಳು ಹೆಚ್ಚು ಬೆಳೆದಿಲ್ಲದಿದ್ದರೆ ಪ್ರತಿ ಹಿಂಪಡೆಯುವಿಕೆಯ ದೊಡ್ಡ ಭಾಗ ಮಾರಿದ ಯೂನಿಟ್‌ಗಳ ವೆಚ್ಚ, ಅದಕ್ಕೆ ತೆರಿಗೆ ಇಲ್ಲ.",
        f"{_EX} ಮಿತಿ ಇಡೀ ವರ್ಷಕ್ಕೆ: ಈಕ್ವಿಟಿ ಫಂಡ್‌ಗಳು ಮತ್ತು ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು, ಎಲ್ಲ ಸೇರಿ, ವರ್ಷಕ್ಕೆ {_EX}ವರೆಗೆ ತೆರಿಗೆ-ಮುಕ್ತ. 12 ಹಿಂಪಡೆಯುವಿಕೆಗಳಲ್ಲಿ ಹಂಚಿದ ಸಣ್ಣ SWP ಇದರೊಳಗೇ ಉಳಿಯಬಹುದು.",
        "FDಯ ಪೂರ್ತಿ ಬಡ್ಡಿ ಪ್ರತಿ ವರ್ಷ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ, ನೀವು ತೆಗೆದರೂ ತೆಗೆಯದಿದ್ದರೂ. SWPಯಲ್ಲಿ ತೆಗೆದ ಮೊತ್ತದ ಲಾಭಕ್ಕೆ ಮಾತ್ರ ತೆರಿಗೆ.",
        f"ಈಕ್ವಿಟಿ ಫಂಡ್‌ನ ಮೊದಲ 12 ತಿಂಗಳು ದುಬಾರಿ: 12 ತಿಂಗಳು ಅಥವಾ ಕಡಿಮೆ ಇಟ್ಟ ಯೂನಿಟ್‌ಗಳ ಲಾಭಕ್ಕೆ {_ST} ತೆರಿಗೆ. ಹೂಡಿಕೆಯ 12 ತಿಂಗಳ ನಂತರ SWP ಶುರು ಮಾಡಿದರೆ ಇದು ತಪ್ಪುತ್ತದೆ."]),
          ("ಇದರಲ್ಲಿ ಏನು ಸೇರಿಲ್ಲ", [
        "ನಿಜವಾದ NAV ಪ್ರತಿ ದಿನ ಬದಲಾಗುತ್ತದೆ; ಇಲ್ಲಿ ರಿಟರ್ನ್ ನಿಮ್ಮ ಅಂದಾಜು ಮತ್ತು ಪ್ರತಿ ವರ್ಷ ಒಂದೇ.",
        f"{Y}ರ ನಂತರದ ತೆರಿಗೆ ನಿಯಮಗಳು ಇನ್ನೂ ಗೊತ್ತಿಲ್ಲ; ನಂತರದ ವರ್ಷಗಳನ್ನು {Y}ರ ಸ್ಲ್ಯಾಬ್ ಮತ್ತು ದರಗಳಲ್ಲಿ ಎಣಿಸಲಾಗಿದೆ.",
        "ಎಕ್ಸಿಟ್ ಲೋಡ್, STT ಮತ್ತು ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ, ಮತ್ತು ಹಿಂದಿನ ವರ್ಷಗಳಿಂದ ತಂದ ನಷ್ಟ.",
        "1 ಫೆಬ್ರವರಿ 2018ಕ್ಕೆ ಮೊದಲು ಖರೀದಿಸಿದ ಯೂನಿಟ್‌ಗಳು (31 ಜನವರಿ 2018ರ ಮೌಲ್ಯದ ನಿಯಮ), ಮತ್ತು 1 ಏಪ್ರಿಲ್ 2023ಕ್ಕೆ ಮೊದಲು ಖರೀದಿಸಿ ದೀರ್ಘಾವಧಿ ಇಟ್ಟ ಡೆಟ್ ಯೂನಿಟ್‌ಗಳು: ಇವುಗಳಿಗೆ ಇಂಗ್ಲಿಷ್ ಪುಟದ ಮ್ಯೂಚುವಲ್ ಫಂಡ್ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ನೋಡಿ.",
        "TDS: ನಿವಾಸಿಯ ಮಾರಾಟದ ಮೇಲೆ ಫಂಡ್ ಹೌಸ್ ತೆರಿಗೆ ಕಡಿತ ಮಾಡುವುದಿಲ್ಲ; ಅನಿವಾಸಿಯ (non-resident) ಮಾರಾಟದ ಮೇಲೆ ಮೂಲದಲ್ಲೇ ತೆರಿಗೆ ಕಡಿತವಾಗುತ್ತದೆ."])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: ನೀವು ನಮೂದಿಸಿದ ದರದಲ್ಲಿ ಬಡ್ಡಿ ಪ್ರತಿ ತಿಂಗಳು ಸೇರುತ್ತದೆ ಮತ್ತು ಪ್ರತಿ ವರ್ಷ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆ; TDS ಸೇರಿಸಿಲ್ಲ.",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "ನಿಮ್ಮ ಹೂಡಿಕೆ", "Amount you invested": "ನೀವು ಹೂಡಿದ ಮೊತ್ತ",
    "The total you put in, in rupees": "ನೀವು ಹಾಕಿದ ಒಟ್ಟು ಮೊತ್ತ, ರೂಪಾಯಿಗಳಲ್ಲಿ",
    "How you put it in": "ನೀವು ಹೇಗೆ ಹೂಡಿದಿರಿ", "All at once": "ಒಂದೇ ಸಲ", "Monthly SIP": "ಮಾಸಿಕ SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP ಮೊತ್ತವನ್ನು ಸಮಾನ ಮಾಸಿಕ ಕಂತುಗಳಾಗಿ ಹಂಚುತ್ತದೆ",
    "Invested on": "ಹೂಡಿದ ದಿನ", "For a SIP, the date of the first instalment": "SIPಗೆ, ಮೊದಲ ಕಂತಿನ ದಿನಾಂಕ",
    "SIP instalments": "SIP ಕಂತುಗಳು", "Only for a SIP: how many months it ran (1 to 120)": "SIPಗೆ ಮಾತ್ರ: ಅದು ಎಷ್ಟು ತಿಂಗಳು ನಡೆಯಿತು (1ರಿಂದ 120)",
    "Type of fund": "ಫಂಡ್‌ನ ಬಗೆ",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "ಫಂಡ್‌ನ ಫ್ಯಾಕ್ಟ್‌ಶೀಟ್ ನೋಡಿ: ಕಾನೂನು ಅದು ಏನನ್ನು ಹೊಂದಿದೆ ಎಂಬುದನ್ನು ನೋಡುತ್ತದೆ, ಹೆಸರನ್ನಲ್ಲ",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ಈಕ್ವಿಟಿ-ಆಧಾರಿತ ಫಂಡ್: ಭಾರತೀಯ ಷೇರುಗಳಲ್ಲಿ 65% ಅಥವಾ ಹೆಚ್ಚು (ಈಕ್ವಿಟಿ, ಇಂಡೆಕ್ಸ್, ಅಗ್ರೆಸಿವ್ ಹೈಬ್ರಿಡ್)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ಡೆಟ್ ಫಂಡ್: ಸಾಲಪತ್ರ ಮತ್ತು ಮನಿ ಮಾರ್ಕೆಟ್‌ನಲ್ಲಿ 65%ಕ್ಕಿಂತ ಹೆಚ್ಚು (ನಿರ್ದಿಷ್ಟ ಮ್ಯೂಚುವಲ್ ಫಂಡ್)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "ಇತರ ಹೈಬ್ರಿಡ್: ಭಾರತೀಯ ಷೇರುಗಳಲ್ಲಿ 65%ಕ್ಕಿಂತ ಕಡಿಮೆ ಮತ್ತು ಸಾಲಪತ್ರಗಳಲ್ಲಿ 65%ಕ್ಕಿಂತ ಹೆಚ್ಚಿಲ್ಲ",
    "The withdrawals": "ಹಿಂಪಡೆಯುವಿಕೆಗಳು", "First withdrawal on": "ಮೊದಲ ಹಿಂಪಡೆಯುವಿಕೆ ದಿನ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "ನಂತರ ಹಿಂಪಡೆಯುವಿಕೆಗಳು ಪ್ರತಿ ತಿಂಗಳು ಅದೇ ದಿನ ಬರುತ್ತವೆ. ಖಾಲಿ: ಮುಂದಿನ ತಿಂಗಳ 1ನೇ ತಾರೀಖು.",
    "Monthly withdrawal": "ಮಾಸಿಕ ಹಿಂಪಡೆಯುವಿಕೆ", "₹ taken out each month": "ಪ್ರತಿ ತಿಂಗಳು ತೆಗೆಯುವ ₹",
    "For how many years": "ಎಷ್ಟು ವರ್ಷಗಳಿಗೆ", "Up to 40": "40ರವರೆಗೆ",
    "Assumed return a year, %": "ಅಂದಾಜು ವಾರ್ಷಿಕ ರಿಟರ್ನ್, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "ಇದು ಊಹೆ, ಮುನ್ಸೂಚನೆ ಅಲ್ಲ: ಫಂಡ್ ಮೌಲ್ಯಗಳು ಏರುತ್ತವೆ ಮತ್ತು ಇಳಿಯುತ್ತವೆ. 0 ಅನುಮತಿಸಲಾಗಿದೆ; 50ಕ್ಕಿಂತ ಹೆಚ್ಚನ್ನು ಮಿತಿಗೊಳಿಸಲಾಗುತ್ತದೆ.",
    "Compare with a fixed deposit": "ನಿಶ್ಚಿತ ಠೇವಣಿಯೊಂದಿಗೆ ಹೋಲಿಸಿ", "FD interest rate, % a year": "FD ಬಡ್ಡಿ ದರ, ವರ್ಷಕ್ಕೆ %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "ಮೊದಲ ಹಿಂಪಡೆಯುವಿಕೆಯ ದಿನದ ಫಂಡ್ ಮೌಲ್ಯವನ್ನು FDಯಲ್ಲಿಟ್ಟು, ಅದೇ ಮಾಸಿಕ ಹಿಂಪಡೆಯುವಿಕೆಯೊಂದಿಗೆ",
    "Your SWP, year by year": "ನಿಮ್ಮ SWP, ವರ್ಷದಿಂದ ವರ್ಷಕ್ಕೆ",
    "Tax on a one-off redemption": "ಒಂದೇ ಸಲದ ರಿಡೆಂಪ್ಷನ್ ಮೇಲೆ ತೆರಿಗೆ",
    "FD, debt fund or arbitrage fund after tax": "ತೆರಿಗೆ ನಂತರ FD, ಡೆಟ್ ಫಂಡ್ ಅಥವಾ ಆರ್ಬಿಟ್ರೇಜ್ ಫಂಡ್",
    "Advance tax on the gains": "ಲಾಭದ ಮೇಲೆ ಮುಂಗಡ ತೆರಿಗೆ",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "ನೀವು ಹೂಡಿದ ಮೊತ್ತವನ್ನು ನಮೂದಿಸಿ.",
    "Add the date you invested (for a SIP, the first instalment).": "ನೀವು ಹೂಡಿದ ದಿನಾಂಕ ಸೇರಿಸಿ (SIPಗೆ, ಮೊದಲ ಕಂತು).",
    "Enter the monthly withdrawal.": "ಮಾಸಿಕ ಹಿಂಪಡೆಯುವಿಕೆಯನ್ನು ನಮೂದಿಸಿ.",
    "Enter for how many years you will withdraw.": "ಎಷ್ಟು ವರ್ಷ ಹಿಂಪಡೆಯುತ್ತೀರಿ ಎಂದು ನಮೂದಿಸಿ.",
    "Enter how many monthly SIP instalments you made.": "ನೀವು ಎಷ್ಟು ಮಾಸಿಕ SIP ಕಂತುಗಳನ್ನು ಕಟ್ಟಿದ್ದೀರಿ ಎಂದು ನಮೂದಿಸಿ.",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 ಫೆಬ್ರವರಿ 2018ಕ್ಕೆ ಮೊದಲಿನ ಖರೀದಿಗಳು ಇಲ್ಲಿ ಸೇರಿಲ್ಲ: ಅವುಗಳಿಗೆ 31 ಜನವರಿ 2018ರ ಮೌಲ್ಯದ ನಿಯಮ ಅನ್ವಯಿಸುತ್ತದೆ. ಆ ಯೂನಿಟ್‌ಗಳಿಗೆ ಮ್ಯೂಚುವಲ್ ಫಂಡ್ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಬಳಸಿ.",
    "The first withdrawal must come after the date you invested.": "ಮೊದಲ ಹಿಂಪಡೆಯುವಿಕೆ ನೀವು ಹೂಡಿದ ದಿನಾಂಕದ ನಂತರ ಇರಬೇಕು.",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "ಮೊದಲ ಹಿಂಪಡೆಯುವಿಕೆ, ಇಂದಿನ ಬಂಡವಾಳ ಲಾಭ ದರಗಳು ಶುರುವಾದ 23 ಜುಲೈ 2024ಕ್ಕಿಂತ ಮೊದಲಿನದು. ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಆ ದಿನಾಂಕದಿಂದಿನ ಹಿಂಪಡೆಯುವಿಕೆಗಳಿಗಾಗಿ.",
    "<em>No tax</em> on these withdrawals": "ಈ ಹಿಂಪಡೆಯುವಿಕೆಗಳ ಮೇಲೆ <em>ತೆರಿಗೆ ಇಲ್ಲ</em>",
    "No tax on these withdrawals": "ಈ ಹಿಂಪಡೆಯುವಿಕೆಗಳ ಮೇಲೆ ತೆರಿಗೆ ಇಲ್ಲ",
    "SWP from the fund: tax": "ಫಂಡ್‌ನಿಂದ SWP: ತೆರಿಗೆ", "Taken out": "ತೆಗೆದದ್ದು", "Left at the end": "ಕೊನೆಯಲ್ಲಿ ಉಳಿದದ್ದು",
    "Tax on interest": "ಬಡ್ಡಿಯ ಮೇಲೆ ತೆರಿಗೆ",
    "Withdrawals made": "ಮಾಡಿದ ಹಿಂಪಡೆಯುವಿಕೆಗಳು", "Total withdrawn": "ಒಟ್ಟು ತೆಗೆದದ್ದು", "Of which your money back": "ಅದರಲ್ಲಿ ನಿಮ್ಮ ಹಣ ಮರಳಿ",
    "Of which gain": "ಅದರಲ್ಲಿ ಲಾಭ", "Short-term gains, all years": "ಅಲ್ಪಾವಧಿ ಲಾಭಗಳು, ಎಲ್ಲ ವರ್ಷಗಳು", "Long-term gains, all years": "ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು, ಎಲ್ಲ ವರ್ಷಗಳು",
    "Tax, all years": "ತೆರಿಗೆ, ಎಲ್ಲ ವರ್ಷಗಳು", "In hand after tax": "ತೆರಿಗೆ ನಂತರ ಕೈಯಲ್ಲಿ", "Left in the fund at the end": "ಕೊನೆಯಲ್ಲಿ ಫಂಡ್‌ನಲ್ಲಿ ಉಳಿದದ್ದು",
    "Withdrawn": "ತೆಗೆದದ್ದು", "Your money back": "ನಿಮ್ಮ ಹಣ ಮರಳಿ", "Short-term gain": "ಅಲ್ಪಾವಧಿ ಲಾಭ", "Long-term gain": "ದೀರ್ಘಾವಧಿ ಲಾಭ",
    "FD: tax on interest": "FD: ಬಡ್ಡಿಯ ಮೇಲೆ ತೆರಿಗೆ",
    "NAV path": "NAV ಹಾದಿ", "Units bought": "ಖರೀದಿಸಿದ ಯೂನಿಟ್‌ಗಳು", "Value on the first withdrawal date": "ಮೊದಲ ಹಿಂಪಡೆಯುವಿಕೆ ದಿನದ ಮೌಲ್ಯ",
    "Withdrawals": "ಹಿಂಪಡೆಯುವಿಕೆಗಳು", "Less your money back": "ನಿಮ್ಮ ಹಣ ಮರಳಿ ಕಳೆಯಿರಿ", "What the units sold cost": "ಮಾರಿದ ಯೂನಿಟ್‌ಗಳ ವೆಚ್ಚ",
    "Gains": "ಲಾಭಗಳು",
    "Extra tax on these gains on top of your other income, cess included": "ನಿಮ್ಮ ಇತರ ಆದಾಯದ ಮೇಲೆ ಈ ಲಾಭಗಳ ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಸೆಸ್ ಸೇರಿ",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% ರಿಟರ್ನ್‌ನಲ್ಲಿ ಲಾಭವಿಲ್ಲ: ಪ್ರತಿ ಹಿಂಪಡೆಯುವಿಕೆ ನಿಮ್ಮದೇ ಹಣ ಮರಳಿ, ಆದ್ದರಿಂದ ತೆರಿಗೆ ಇಲ್ಲ.",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 ಏಪ್ರಿಲ್ 2023ರಿಂದ ಖರೀದಿಸಿದ ಡೆಟ್ ಫಂಡ್ ಯೂನಿಟ್‌ಗಳಿಗೆ</b> ಎಷ್ಟು ಕಾಲ ಇಟ್ಟರೂ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 76).",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat ನಿಂದ: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "ನಿಮ್ಮ ಹಿಂಪಡೆಯುವಿಕೆಗಳ ಮೇಲೆ ತೆರಿಗೆ: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "ನೀವು $2 ಬಾರಿ ಒಟ್ಟು $1 ತೆಗೆಯುತ್ತೀರಿ; ಇದರಲ್ಲಿ $3 ನಿಮ್ಮದೇ ಹಣ ಮರಳಿ ಮತ್ತು $4 ಲಾಭ."),
    (r"^The tax is " + RATE + r" of what you take out\.$", "ತೆರಿಗೆ ನೀವು ತೆಗೆದ ಮೊತ್ತದ $1."),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1ರ ಹಿಂಪಡೆಯುವಿಕೆಯೊಂದಿಗೆ ಹಣ ಖಾಲಿಯಾಗುತ್ತದೆ."),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1ರ ಕೊನೆಯ ಹಿಂಪಡೆಯುವಿಕೆಯ ನಂತರ ಫಂಡ್‌ನಲ್ಲಿ ಸುಮಾರು $2 ಉಳಿಯುತ್ತದೆ."),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 ತಿಂಗಳು)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 ತಿಂಗಳು)"),
    (r"^FD at " + RATE + r": tax$", "$1 ದರದ FD: ತೆರಿಗೆ"),
    (r"^(\d+) \(money runs out\)$", "$1 (ಹಣ ಖಾಲಿ)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 ಹಿಂಪಡೆಯುವಿಕೆಯಲ್ಲಿ 12 ತಿಂಗಳು ಅಥವಾ ಕಡಿಮೆ ಇಟ್ಟ ಯೂನಿಟ್‌ಗಳು ಮಾರಾಟವಾಗುತ್ತವೆ</b>, ಅವುಗಳಿಗೆ $2 ತೆರಿಗೆ. 12 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟ ಯೂನಿಟ್‌ಗಳು ದೀರ್ಘಾವಧಿ."),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 ಹಿಂಪಡೆಯುವಿಕೆಯಲ್ಲಿ 24 ತಿಂಗಳು ಅಥವಾ ಕಡಿಮೆ ಇಟ್ಟ ಯೂನಿಟ್‌ಗಳು ಮಾರಾಟವಾಗುತ್ತವೆ</b>, ಅವುಗಳಿಗೆ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆ. ಹೆಚ್ಚು ಕಾಲ ಇಟ್ಟರೆ ಲಾಭಕ್ಕೆ $2 ತೆರಿಗೆ."),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ಈಕ್ವಿಟಿ ಫಂಡ್‌ಗಳು ಮತ್ತು ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು, ಎಲ್ಲ ಸೇರಿ, ವರ್ಷಕ್ಕೆ $1 ವರೆಗೆ ತೆರಿಗೆ-ಮುಕ್ತ. ಅದೇ ವರ್ಷ ಮಾರಿದ ಷೇರುಗಳು ಅಥವಾ ಇತರ ಫಂಡ್‌ಗಳ ಲಾಭಗಳೂ ಇದೇ ಮಿತಿಯಲ್ಲಿ ಎಣಿಕೆಯಾಗುತ್ತವೆ."),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>ಇಲ್ಲಿ FD ಮೇಲೆ ತೆರಿಗೆ ಕಡಿಮೆ.</b> FD ಬಡ್ಡಿ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ, ಅಲ್ಲಿ ಮೂಲ ವಿನಾಯಿತಿ ಮತ್ತು ರಿಬೇಟ್ (rebate; ಸೆಕ್ಷನ್ 156, ಹಿಂದೆ 87A) ಅದನ್ನು ಅಳಿಸಬಹುದು; ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ರಿಬೇಟ್ ಸ್ಲ್ಯಾಬ್ ದರಗಳ ತೆರಿಗೆಗೆ ಮಾತ್ರ (ಸೆಕ್ಷನ್ 156(3)), ಆದ್ದರಿಂದ ಅದು $1 ಮತ್ತು $2 ದರದ ಲಾಭಗಳ ತೆರಿಗೆಗೆ ಅನ್ವಯಿಸುವುದಿಲ್ಲ."),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "ಹಿಂಪಡೆಯುವಿಕೆಗಳನ್ನು $1 ವರ್ಷಗಳವರೆಗೆ ಲೆಕ್ಕ ಹಾಕಲಾಗಿದೆ, ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ನ ಗರಿಷ್ಠ ಮಿತಿ."),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "ವರ್ಷಕ್ಕೆ $1%ಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ರಿಟರ್ನ್ ವಾಸ್ತವಿಕವಲ್ಲ; $2% ಬಳಸಲಾಗಿದೆ."),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 ಕಂತುಗಳವರೆಗಿನ SIP ಎಣಿಕೆಯಾಗುತ್ತದೆ; $2 ಬಳಸಲಾಗಿದೆ."),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "ಮೊದಲ ಹಿಂಪಡೆಯುವಿಕೆಯ ದಿನಾಂಕ ಕೊಟ್ಟಿಲ್ಲ: $1 ಬಳಸಲಾಗಿದೆ."),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "ಮೊದಲ ಹಿಂಪಡೆಯುವಿಕೆ SIPಯ ಕೊನೆಯ ಕಂತಿನ ($1) ನಂತರ ಇರಬೇಕು."),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2ರಂದು ಪ್ರತಿ ಯೂನಿಟ್‌ಗೆ $1ರಿಂದ ಶುರು, ಪ್ರತಿ ದಿನದ ಲೆಕ್ಕದಲ್ಲಿ ವರ್ಷಕ್ಕೆ $3 ಬೆಳೆಯುತ್ತದೆ"),
    (r"^All on " + _SD + r"$", "ಎಲ್ಲವೂ $1ರಂದು"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2ರ $1 ಕಂತುಗಳು, $3ರಿಂದ ಪ್ರತಿ ತಿಂಗಳು ಒಂದು"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 ಹಿಂಪಡೆಯುವಿಕೆಗಳು, ಪ್ರತಿಯೊಂದೂ $2ವರೆಗೆ, ಅತಿ ಹಳೆಯ ಯೂನಿಟ್‌ಗಳು ಮೊದಲು ಮಾರಾಟ"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "ಅಲ್ಪಾವಧಿ $1, ದೀರ್ಘಾವಧಿ $2"),
    (r"^Tax for " + _Y2 + r"$", "$1ರ ತೆರಿಗೆ"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1ರ ಸ್ಲ್ಯಾಬ್ ಮತ್ತು ದರಗಳಿಂದ. ನಿಮ್ಮ ಇತರ ಆದಾಯದ ಮೇಲೆ ಈ ಲಾಭಗಳ ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಸೆಸ್ (cess) ಸೇರಿ"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "ರಿಟರ್ನ್ ನಿಮ್ಮ ಅಂದಾಜು: ನಿಜವಾದ ಫಂಡ್‌ನ NAV ಪ್ರತಿ ದಿನ ಬದಲಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಲಾಭ ಮತ್ತು ತೆರಿಗೆ ಬೇರೆಯಾಗಿರುತ್ತದೆ. $1ರ ನಂತರದ ವರ್ಷಗಳನ್ನು $2ರ ಸ್ಲ್ಯಾಬ್ ಮತ್ತು ದರಗಳಲ್ಲಿ ಎಣಿಸಲಾಗಿದೆ, ಮತ್ತು ನಿಮ್ಮ ಇತರ ಆದಾಯ ಪ್ರತಿ ವರ್ಷ ಒಂದೇ ಎಂದು ಭಾವಿಸಲಾಗಿದೆ.$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "ನನ್ನ SWP: $1 ತೆಗೆದಿದ್ದೇನೆ, 1 ತೆರಿಗೆ ವರ್ಷದಲ್ಲಿ $2 ತೆರಿಗೆ."),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "ನನ್ನ SWP: $1 ತೆಗೆದಿದ್ದೇನೆ, $3 ತೆರಿಗೆ ವರ್ಷಗಳಲ್ಲಿ $2 ತೆರಿಗೆ."),
]
