"""Punjabi page pa/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "ਲੱਖ")   # ₹1.25 ਲੱਖ
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    title=f"SWP ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ: ਫ਼ੰਡ ਤੋਂ ਹਰ ਮਹੀਨੇ ਦੀ ਕਢਵਾਈ 'ਤੇ ਟੈਕਸ | {C.SITE_NAME}",
    desc="ਮਿਊਚੁਅਲ ਫ਼ੰਡ ਤੋਂ ਹਰ ਮਹੀਨੇ ਦੀ ਕਢਵਾਈ (SWP) ਵਿੱਚ ਸਿਰਫ਼ ਲਾਭ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ। ਹਰ ਸਾਲ ਦਾ ਲਾਭ, ਟੈਕਸ ਅਤੇ ਹੱਥ ਵਿੱਚ ਬਚਿਆ ਪੈਸਾ "
         "ਵੇਖੋ, FD ਨਾਲ ਤੁਲਨਾ ਸਮੇਤ।",
    blurb="SWP ਦੀ ਹਰ ਕਢਵਾਈ ਵਿੱਚ ਲਾਭ, ਥੋੜ੍ਹੇ ਜਾਂ ਲੰਮੇ ਸਮੇਂ ਦਾ, ਟੈਕਸ ਅਤੇ ਹਰ ਸਾਲ ਹੱਥ ਵਿੱਚ ਬਚਿਆ ਪੈਸਾ, FD ਨਾਲ ਤੁਲਨਾ ਸਮੇਤ।",
    h1="SWP ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ",
    lede="ਸਿਸਟਮੈਟਿਕ ਵਿਦਡ੍ਰਾਲ ਪਲਾਨ (SWP) ਵਿੱਚ ਪੂਰੀ ਕਢਵਾਈ 'ਤੇ ਨਹੀਂ, ਸਿਰਫ਼ ਉਸ ਦੇ ਅੰਦਰ ਦੇ ਲਾਭ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ। ਲਾਈ ਰਕਮ, ਹਰ ਮਹੀਨੇ ਦੀ "
         "ਕਢਵਾਈ ਅਤੇ ਇੱਕ ਅਨੁਮਾਨਿਤ ਰਿਟਰਨ ਭਰੋ, ਅਤੇ ਸਾਲ-ਦਰ-ਸਾਲ ਲਾਭ, ਟੈਕਸ ਅਤੇ ਹੱਥ ਵਿੱਚ ਆਇਆ ਪੈਸਾ ਵੇਖੋ, ਪਲਾਨ ਖ਼ਤਮ ਹੋਣ ਜਾਂ ਪੈਸਾ ਖ਼ਤਮ "
         "ਹੋਣ ਤੱਕ।",
    small=f"ਰਿਟਰਨ ਤੁਹਾਡਾ ਅੰਦਾਜ਼ਾ ਹੈ। ਅਸਲ ਫ਼ੰਡ ਦਾ NAV ਹਰ ਦਿਨ ਬਦਲਦਾ ਹੈ, ਇਸ ਲਈ ਹਰ ਕਢਵਾਈ ਦਾ ਲਾਭ ਅਤੇ ਟੈਕਸ ਵੱਖਰਾ ਹੋਵੇਗਾ। {Y} ਤੋਂ ਬਾਅਦ ਦੇ ਸਾਲ "
          f"{Y} ਦੀਆਂ ਦਰਾਂ 'ਤੇ ਗਿਣੇ ਗਏ ਹਨ, ਅਤੇ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਹਰ ਸਾਲ ਇੱਕੋ ਜਿਹੀ ਮੰਨੀ ਗਈ ਹੈ। ਐਗਜ਼ਿਟ ਲੋਡ ਅਤੇ STT ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ। " + SHORT,
    secs=[("SWP 'ਤੇ ਟੈਕਸ ਕਿਵੇਂ ਲੱਗਦਾ ਹੈ", [
        "ਹਰ ਕਢਵਾਈ ਇੱਕ ਵਿਕਰੀ (redemption) ਹੈ: ਤੁਹਾਨੂੰ ਪੈਸਾ ਦੇਣ ਲਈ ਫ਼ੰਡ ਉਸ ਦਿਨ ਦੇ NAV 'ਤੇ ਲੋੜੀਂਦੀਆਂ ਯੂਨਿਟਾਂ ਵੇਚਦਾ ਹੈ। ਯੂਨਿਟਾਂ × NAV "
        "= ਤੁਹਾਨੂੰ ਮਿਲੀ ਰਕਮ।",
        "ਸਭ ਤੋਂ ਪੁਰਾਣੀਆਂ ਯੂਨਿਟਾਂ ਪਹਿਲਾਂ ਵਿਕਦੀਆਂ ਹਨ, ਯਾਨੀ ਜੋ ਪਹਿਲਾਂ ਖ਼ਰੀਦੀ, ਉਹ ਪਹਿਲਾਂ ਵਿਕੀ (ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 67(7)(c))। SIP ਵਿੱਚ ਹਰ "
        "ਕਿਸ਼ਤ ਇੱਕ ਵੱਖਰੀ ਖੇਪ ਹੈ।",
        "ਹਰ ਕਢਵਾਈ ਵਿੱਚ ਵਿਕੀਆਂ ਯੂਨਿਟਾਂ ਦੀ ਲਾਗਤ ਤੁਹਾਡਾ ਆਪਣਾ ਪੈਸਾ ਹੈ ਜੋ ਵਾਪਸ ਆ ਰਿਹਾ ਹੈ; ਉਸ 'ਤੇ ਟੈਕਸ ਨਹੀਂ। ਸਿਰਫ਼ ਬਾਕੀ ਹਿੱਸਾ ਪੂੰਜੀ ਲਾਭ "
        "(capital gain) ਹੈ।",
        "ਇਕੁਇਟੀ ਵਾਲੇ ਫ਼ੰਡ: 12 ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਰੱਖੀਆਂ ਯੂਨਿਟਾਂ ਲੰਮੇ ਸਮੇਂ ਦੀਆਂ। ਹੋਰ ਹਾਈਬ੍ਰਿਡ ਫ਼ੰਡ: 24 ਮਹੀਨੇ ਤੋਂ ਵੱਧ। 1 ਅਪ੍ਰੈਲ 2023 "
        "ਤੋਂ ਖ਼ਰੀਦੀਆਂ ਡੈੱਟ ਫ਼ੰਡ ਯੂਨਿਟਾਂ: ਜਿੰਨਾ ਵੀ ਸਮਾਂ ਰੱਖੋ, ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੀਆਂ (ਧਾਰਾ 76)।",
        f"ਸਾਲ ਦੇ ਸਾਰੇ ਲਾਭ ਜੋੜ ਕੇ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਦੇ ਉੱਪਰ ਟੈਕਸ ਲੱਗਦਾ ਹੈ: ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ 'ਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ {_ST}, ਲੰਮੇ ਸਮੇਂ ਦਾ ਲਾਭ ਸਾਲ ਵਿੱਚ "
        f"{_EX} ਤੋਂ ਉੱਪਰ {_LT}; ਹੋਰ ਹਾਈਬ੍ਰਿਡ ਫ਼ੰਡਾਂ 'ਤੇ ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ ਜਾਂ {_LT}; ਡੈੱਟ ਫ਼ੰਡਾਂ 'ਤੇ ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ।"]),
          ("SWP 'ਤੇ ਟੈਕਸ ਘੱਟ ਕਿਉਂ ਲੱਗ ਸਕਦਾ ਹੈ", [
        "ਸ਼ੁਰੂ ਦੀਆਂ ਕਢਵਾਈਆਂ ਵਿੱਚ ਬਹੁਤਾ ਤੁਹਾਡਾ ਆਪਣਾ ਪੈਸਾ ਹੁੰਦਾ ਹੈ: ਯੂਨਿਟਾਂ ਘੱਟ ਵਧੀਆਂ ਹੋਣ ਤਾਂ ਹਰ ਕਢਵਾਈ ਦਾ ਵੱਡਾ ਹਿੱਸਾ ਵਿਕੀਆਂ ਯੂਨਿਟਾਂ ਦੀ "
        "ਲਾਗਤ ਹੈ, ਜਿਸ 'ਤੇ ਟੈਕਸ ਨਹੀਂ।",
        f"{_EX} ਦੀ ਹੱਦ ਸਾਲ ਭਰ ਦੀ ਹੈ: ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਅਤੇ ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ 'ਤੇ ਲੰਮੇ ਸਮੇਂ ਦਾ ਲਾਭ, ਮਿਲਾ ਕੇ, ਸਾਲ ਵਿੱਚ {_EX} ਤੱਕ ਟੈਕਸ-ਮੁਕਤ ਹੈ। "
        "12 ਕਢਵਾਈਆਂ ਵਿੱਚ ਵੰਡ ਕੇ ਇੱਕ ਛੋਟਾ SWP ਇਸ ਦੇ ਅੰਦਰ ਰਹਿ ਸਕਦਾ ਹੈ।",
        "FD ਦਾ ਪੂਰਾ ਵਿਆਜ ਹਰ ਸਾਲ ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ 'ਤੇ ਟੈਕਸਯੋਗ ਹੈ, ਤੁਸੀਂ ਕੱਢੋ ਜਾਂ ਨਾ। SWP ਵਿੱਚ ਸਿਰਫ਼ ਕੱਢੀ ਰਕਮ ਦੇ ਲਾਭ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।",
        f"ਇਕੁਇਟੀ ਫ਼ੰਡ ਦੇ ਪਹਿਲੇ 12 ਮਹੀਨੇ ਮਹਿੰਗੇ ਹਨ: 12 ਮਹੀਨੇ ਜਾਂ ਘੱਟ ਰੱਖੀਆਂ ਯੂਨਿਟਾਂ ਦੇ ਲਾਭ 'ਤੇ {_ST} ਟੈਕਸ। ਨਿਵੇਸ਼ ਦੇ 12 ਮਹੀਨੇ ਬਾਅਦ SWP ਸ਼ੁਰੂ ਕਰਨ "
        "ਨਾਲ ਇਹ ਬਚਦਾ ਹੈ।"]),
          ("ਇਸ ਵਿੱਚ ਕੀ ਸ਼ਾਮਲ ਨਹੀਂ", [
        "ਅਸਲ NAV ਹਰ ਦਿਨ ਬਦਲਦਾ ਹੈ; ਇੱਥੇ ਰਿਟਰਨ ਤੁਹਾਡਾ ਅੰਦਾਜ਼ਾ ਹੈ ਅਤੇ ਹਰ ਸਾਲ ਇੱਕੋ ਜਿਹਾ।",
        f"{Y} ਤੋਂ ਬਾਅਦ ਦੇ ਟੈਕਸ ਨਿਯਮ ਹਾਲੇ ਪਤਾ ਨਹੀਂ; ਬਾਅਦ ਦੇ ਸਾਲ {Y} ਦੇ ਸਲੈਬ ਅਤੇ ਦਰਾਂ 'ਤੇ ਗਿਣੇ ਗਏ ਹਨ।",
        "ਐਗਜ਼ਿਟ ਲੋਡ, STT ਅਤੇ ਸਟੈਂਪ ਡਿਊਟੀ, ਅਤੇ ਪਿਛਲੇ ਸਾਲਾਂ ਤੋਂ ਅੱਗੇ ਲਿਆਂਦਾ ਘਾਟਾ।",
        "1 ਫ਼ਰਵਰੀ 2018 ਤੋਂ ਪਹਿਲਾਂ ਖ਼ਰੀਦੀਆਂ ਯੂਨਿਟਾਂ (31 ਜਨਵਰੀ 2018 ਦੇ ਮੁੱਲ ਦਾ ਨਿਯਮ), ਅਤੇ 1 ਅਪ੍ਰੈਲ 2023 ਤੋਂ ਪਹਿਲਾਂ ਖ਼ਰੀਦੀਆਂ, ਲੰਮੇ ਸਮੇਂ ਤੱਕ ਰੱਖੀਆਂ "
        "ਡੈੱਟ ਯੂਨਿਟਾਂ: ਇਨ੍ਹਾਂ ਲਈ ਅੰਗਰੇਜ਼ੀ ਪੰਨੇ ਦਾ ਮਿਊਚੁਅਲ ਫ਼ੰਡ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ ਵੇਖੋ।",
        "TDS: ਨਿਵਾਸੀ ਦੀ ਵਿਕਰੀ 'ਤੇ ਫ਼ੰਡ ਹਾਊਸ ਟੈਕਸ ਨਹੀਂ ਕੱਟਦਾ; ਗ਼ੈਰ-ਨਿਵਾਸੀ (non-resident) ਦੀ ਵਿਕਰੀ 'ਤੇ ਸਰੋਤ 'ਤੇ ਟੈਕਸ ਕੱਟਿਆ ਜਾਂਦਾ ਹੈ।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: ਵਿਆਜ ਹਰ ਮਹੀਨੇ ਤੁਹਾਡੀ ਭਰੀ ਦਰ 'ਤੇ ਜੁੜਦਾ ਹੈ ਅਤੇ ਹਰ ਸਾਲ ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ 'ਤੇ ਟੈਕਸਯੋਗ ਹੈ; TDS ਸ਼ਾਮਲ ਨਹੀਂ।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "ਤੁਹਾਡਾ ਨਿਵੇਸ਼", "Amount you invested": "ਤੁਸੀਂ ਕਿੰਨਾ ਲਾਇਆ",
    "The total you put in, in rupees": "ਤੁਹਾਡੀ ਲਾਈ ਕੁੱਲ ਰਕਮ, ਰੁਪਿਆਂ ਵਿੱਚ",
    "How you put it in": "ਕਿਵੇਂ ਲਾਇਆ", "All at once": "ਇੱਕੋ ਵਾਰ", "Monthly SIP": "ਹਰ ਮਹੀਨੇ SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP ਵਿੱਚ ਰਕਮ ਹਰ ਮਹੀਨੇ ਦੀਆਂ ਬਰਾਬਰ ਕਿਸ਼ਤਾਂ ਵਿੱਚ ਵੰਡੀ ਜਾਂਦੀ ਹੈ",
    "Invested on": "ਨਿਵੇਸ਼ ਦੀ ਤਾਰੀਖ਼", "For a SIP, the date of the first instalment": "SIP ਲਈ, ਪਹਿਲੀ ਕਿਸ਼ਤ ਦੀ ਤਾਰੀਖ਼",
    "SIP instalments": "SIP ਦੀਆਂ ਕਿਸ਼ਤਾਂ", "Only for a SIP: how many months it ran (1 to 120)": "ਸਿਰਫ਼ SIP ਲਈ: ਕਿੰਨੇ ਮਹੀਨੇ ਚੱਲੀ (1 ਤੋਂ 120)",
    "Type of fund": "ਫ਼ੰਡ ਦੀ ਕਿਸਮ",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "ਫ਼ੰਡ ਦੀ ਫ਼ੈਕਟਸ਼ੀਟ ਵੇਖੋ: ਕਾਨੂੰਨ ਫ਼ੰਡ ਦੇ ਨਾਂ ਨਾਲ ਨਹੀਂ, ਉਸ ਵਿੱਚ ਰੱਖੀਆਂ ਚੀਜ਼ਾਂ ਨਾਲ ਚੱਲਦਾ ਹੈ",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ਇਕੁਇਟੀ ਵਾਲੇ ਫ਼ੰਡ: 65% ਜਾਂ ਵੱਧ ਭਾਰਤੀ ਸ਼ੇਅਰਾਂ ਵਿੱਚ (ਇਕੁਇਟੀ, ਇੰਡੈਕਸ, ਐਗਰੈਸਿਵ ਹਾਈਬ੍ਰਿਡ)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ਡੈੱਟ ਫ਼ੰਡ: 65% ਤੋਂ ਵੱਧ ਡੈੱਟ ਅਤੇ ਮਨੀ ਮਾਰਕੀਟ ਵਿੱਚ (ਨਿਰਧਾਰਿਤ ਮਿਊਚੁਅਲ ਫ਼ੰਡ, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "ਹੋਰ ਹਾਈਬ੍ਰਿਡ: 65% ਤੋਂ ਘੱਟ ਭਾਰਤੀ ਸ਼ੇਅਰਾਂ ਵਿੱਚ ਅਤੇ 65% ਤੋਂ ਵੱਧ ਡੈੱਟ ਵਿੱਚ ਨਹੀਂ",
    "The withdrawals": "ਕਢਵਾਈ", "First withdrawal on": "ਪਹਿਲੀ ਕਢਵਾਈ ਦੀ ਤਾਰੀਖ਼",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "ਉਸ ਤੋਂ ਬਾਅਦ ਹਰ ਮਹੀਨੇ ਉਸੇ ਦਿਨ ਕਢਵਾਈ ਹੁੰਦੀ ਹੈ। ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਅਗਲੇ ਮਹੀਨੇ ਦੀ 1 ਤਾਰੀਖ਼।",
    "Monthly withdrawal": "ਹਰ ਮਹੀਨੇ ਦੀ ਕਢਵਾਈ", "₹ taken out each month": "ਹਰ ਮਹੀਨੇ ਕੱਢੇ ਗਏ ₹",
    "For how many years": "ਕਿੰਨੇ ਸਾਲਾਂ ਤੱਕ", "Up to 40": "40 ਤੱਕ",
    "Assumed return a year, %": "ਅਨੁਮਾਨਿਤ ਸਾਲਾਨਾ ਰਿਟਰਨ, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "ਇਹ ਅੰਦਾਜ਼ਾ ਹੈ, ਭਵਿੱਖਬਾਣੀ ਨਹੀਂ: ਫ਼ੰਡ ਦਾ ਮੁੱਲ ਘਟਦਾ-ਵਧਦਾ ਹੈ। 0 ਚੱਲ ਸਕਦਾ ਹੈ; 50 ਤੋਂ ਉੱਪਰ 50 ਹੀ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ।",
    "Compare with a fixed deposit": "ਫ਼ਿਕਸਡ ਡਿਪਾਜ਼ਿਟ (FD) ਨਾਲ ਤੁਲਨਾ ਕਰੋ", "FD interest rate, % a year": "FD ਦੀ ਵਿਆਜ ਦਰ, % ਸਾਲਾਨਾ",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "ਪਹਿਲੀ ਕਢਵਾਈ ਦੀ ਤਾਰੀਖ਼ 'ਤੇ ਫ਼ੰਡ ਦਾ ਮੁੱਲ FD ਵਿੱਚ, ਹਰ ਮਹੀਨੇ ਓਨੀ ਹੀ ਕਢਵਾਈ ਨਾਲ",
    "Your SWP, year by year": "ਤੁਹਾਡਾ SWP, ਸਾਲ-ਦਰ-ਸਾਲ",
    "Tax on a one-off redemption": "ਇੱਕ ਵਾਰ ਦੀ ਵਿਕਰੀ (redemption) 'ਤੇ ਟੈਕਸ",
    "FD, debt fund or arbitrage fund after tax": "ਟੈਕਸ ਤੋਂ ਬਾਅਦ FD, ਡੈੱਟ ਫ਼ੰਡ ਜਾਂ ਆਰਬਿਟਰਾਜ ਫ਼ੰਡ",
    "Advance tax on the gains": "ਲਾਭ 'ਤੇ ਅਗਾਊਂ ਟੈਕਸ",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "ਲਾਈ ਗਈ ਰਕਮ ਭਰੋ।",
    "Add the date you invested (for a SIP, the first instalment).": "ਨਿਵੇਸ਼ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ (SIP ਲਈ, ਪਹਿਲੀ ਕਿਸ਼ਤ ਦੀ)।",
    "Enter the monthly withdrawal.": "ਹਰ ਮਹੀਨੇ ਦੀ ਕਢਵਾਈ ਭਰੋ।",
    "Enter for how many years you will withdraw.": "ਕਿੰਨੇ ਸਾਲਾਂ ਤੱਕ ਕਢਵਾਈ ਕਰੋਗੇ, ਇਹ ਭਰੋ।",
    "Enter how many monthly SIP instalments you made.": "SIP ਦੀਆਂ ਕਿੰਨੀਆਂ ਮਹੀਨਾਵਾਰ ਕਿਸ਼ਤਾਂ ਭਰੀਆਂ, ਇਹ ਭਰੋ।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 ਫ਼ਰਵਰੀ 2018 ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਖ਼ਰੀਦ ਇੱਥੇ ਸ਼ਾਮਲ ਨਹੀਂ: ਉਨ੍ਹਾਂ 'ਤੇ 31 ਜਨਵਰੀ 2018 ਦੇ ਮੁੱਲ ਦਾ ਨਿਯਮ ਲੱਗਦਾ ਹੈ। ਉਨ੍ਹਾਂ ਯੂਨਿਟਾਂ ਲਈ ਮਿਊਚੁਅਲ ਫ਼ੰਡ "
        "ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ ਵਰਤੋ।",
    "The first withdrawal must come after the date you invested.": "ਪਹਿਲੀ ਕਢਵਾਈ ਨਿਵੇਸ਼ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਬਾਅਦ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "ਪਹਿਲੀ ਕਢਵਾਈ 23 ਜੁਲਾਈ 2024 ਤੋਂ ਪਹਿਲਾਂ ਹੈ, ਜਦੋਂ ਪੂੰਜੀ ਲਾਭ ਦੀਆਂ ਅੱਜ ਦੀਆਂ ਦਰਾਂ ਸ਼ੁਰੂ ਹੋਈਆਂ। ਇਹ ਕੈਲਕੁਲੇਟਰ ਉਸ ਤਾਰੀਖ਼ ਤੋਂ ਕੀਤੀ ਕਢਵਾਈ ਲਈ ਹੈ।",
    "<em>No tax</em> on these withdrawals": "ਇਨ੍ਹਾਂ ਕਢਵਾਈਆਂ 'ਤੇ <em>ਕੋਈ ਟੈਕਸ ਨਹੀਂ</em>",
    "No tax on these withdrawals": "ਇਨ੍ਹਾਂ ਕਢਵਾਈਆਂ 'ਤੇ ਕੋਈ ਟੈਕਸ ਨਹੀਂ",
    "SWP from the fund: tax": "ਫ਼ੰਡ ਤੋਂ SWP: ਟੈਕਸ", "Taken out": "ਕੱਢਿਆ", "Left at the end": "ਆਖ਼ਰ ਵਿੱਚ ਬਚਿਆ",
    "Tax on interest": "ਵਿਆਜ 'ਤੇ ਟੈਕਸ",
    "Withdrawals made": "ਕਿੰਨੀ ਵਾਰ ਕਢਵਾਈ ਹੋਈ", "Total withdrawn": "ਕੁੱਲ ਕਢਵਾਈ", "Of which your money back": "ਇਸ ਵਿੱਚ ਤੁਹਾਡਾ ਆਪਣਾ ਪੈਸਾ ਵਾਪਸ",
    "Of which gain": "ਇਸ ਵਿੱਚ ਲਾਭ", "Short-term gains, all years": "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ, ਸਾਰੇ ਸਾਲ", "Long-term gains, all years": "ਲੰਮੇ ਸਮੇਂ ਦਾ ਲਾਭ, ਸਾਰੇ ਸਾਲ",
    "Tax, all years": "ਟੈਕਸ, ਸਾਰੇ ਸਾਲ", "In hand after tax": "ਟੈਕਸ ਤੋਂ ਬਾਅਦ ਹੱਥ ਵਿੱਚ", "Left in the fund at the end": "ਆਖ਼ਰ ਵਿੱਚ ਫ਼ੰਡ ਵਿੱਚ ਬਚਿਆ",
    "Withdrawn": "ਕੱਢਿਆ", "Your money back": "ਤੁਹਾਡਾ ਪੈਸਾ ਵਾਪਸ", "Short-term gain": "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ", "Long-term gain": "ਲੰਮੇ ਸਮੇਂ ਦਾ ਲਾਭ",
    "FD: tax on interest": "FD: ਵਿਆਜ 'ਤੇ ਟੈਕਸ",
    "NAV path": "NAV ਦੀ ਚਾਲ", "Units bought": "ਖ਼ਰੀਦੀਆਂ ਯੂਨਿਟਾਂ", "Value on the first withdrawal date": "ਪਹਿਲੀ ਕਢਵਾਈ ਦੀ ਤਾਰੀਖ਼ 'ਤੇ ਮੁੱਲ",
    "Withdrawals": "ਕਢਵਾਈ", "Less your money back": "ਘਟਾਓ: ਤੁਹਾਡਾ ਪੈਸਾ ਵਾਪਸ", "What the units sold cost": "ਵਿਕੀਆਂ ਯੂਨਿਟਾਂ ਦੀ ਲਾਗਤ",
    "Gains": "ਲਾਭ",
    "Extra tax on these gains on top of your other income, cess included": "ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਦੇ ਉੱਪਰ ਇਨ੍ਹਾਂ ਲਾਭਾਂ 'ਤੇ ਵਾਧੂ ਟੈਕਸ, ਸੈੱਸ (cess) ਸਮੇਤ",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% ਰਿਟਰਨ 'ਤੇ ਕੋਈ ਲਾਭ ਨਹੀਂ: ਹਰ ਕਢਵਾਈ ਤੁਹਾਡਾ ਆਪਣਾ ਪੈਸਾ ਹੈ ਜੋ ਵਾਪਸ ਆ ਰਿਹਾ ਹੈ, ਇਸ ਲਈ ਕੋਈ ਟੈਕਸ ਨਹੀਂ।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 ਅਪ੍ਰੈਲ 2023 ਤੋਂ ਖ਼ਰੀਦੀਆਂ ਡੈੱਟ ਫ਼ੰਡ ਯੂਨਿਟਾਂ</b> 'ਤੇ, ਜਿੰਨਾ ਵੀ ਸਮਾਂ ਰੱਖੋ, ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ ਨਾਲ ਟੈਕਸ ਲੱਗਦਾ ਹੈ (ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat ਤੋਂ: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "ਤੁਹਾਡੀ ਕਢਵਾਈ 'ਤੇ ਟੈਕਸ: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "ਤੁਸੀਂ $2 ਵਾਰ ਵਿੱਚ ਕੁੱਲ $1 ਕੱਢਦੇ ਹੋ; ਇਸ ਵਿੱਚ $3 ਤੁਹਾਡਾ ਆਪਣਾ ਪੈਸਾ ਵਾਪਸ ਹੈ ਅਤੇ $4 ਲਾਭ ਹੈ।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "ਟੈਕਸ ਤੁਹਾਡੀ ਕੱਢੀ ਰਕਮ ਦਾ $1 ਹੈ।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 ਦੀ ਕਢਵਾਈ ਨਾਲ ਪੈਸਾ ਖ਼ਤਮ ਹੋ ਜਾਂਦਾ ਹੈ।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 ਦੀ ਆਖ਼ਰੀ ਕਢਵਾਈ ਤੋਂ ਬਾਅਦ ਫ਼ੰਡ ਵਿੱਚ ਲਗਭਗ $2 ਬਚਦਾ ਹੈ।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 ਮਹੀਨਾ)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 ਮਹੀਨੇ)"),
    (r"^FD at " + RATE + r": tax$", "$1 'ਤੇ FD: ਟੈਕਸ"),
    (r"^(\d+) \(money runs out\)$", "$1 (ਪੈਸਾ ਖ਼ਤਮ)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 ਵਾਰ ਦੀ ਕਢਵਾਈ ਵਿੱਚ 12 ਮਹੀਨੇ ਜਾਂ ਘੱਟ ਰੱਖੀਆਂ ਯੂਨਿਟਾਂ ਵਿਕਦੀਆਂ ਹਨ</b>, ਜਿਨ੍ਹਾਂ 'ਤੇ $2 ਟੈਕਸ ਲੱਗਦਾ ਹੈ। 12 ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਰੱਖੀਆਂ ਯੂਨਿਟਾਂ ਲੰਮੇ ਸਮੇਂ ਦੀਆਂ ਹਨ।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 ਵਾਰ ਦੀ ਕਢਵਾਈ ਵਿੱਚ 24 ਮਹੀਨੇ ਜਾਂ ਘੱਟ ਰੱਖੀਆਂ ਯੂਨਿਟਾਂ ਵਿਕਦੀਆਂ ਹਨ</b>, ਜਿਨ੍ਹਾਂ 'ਤੇ ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ ਨਾਲ ਟੈਕਸ ਲੱਗਦਾ ਹੈ। ਵੱਧ ਸਮਾਂ ਰੱਖੋ ਤਾਂ ਲਾਭ 'ਤੇ $2 ਟੈਕਸ।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਅਤੇ ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ 'ਤੇ ਲੰਮੇ ਸਮੇਂ ਦਾ ਲਾਭ, ਮਿਲਾ ਕੇ, ਸਾਲ ਵਿੱਚ $1 ਤੱਕ ਟੈਕਸ-ਮੁਕਤ ਹੈ। ਉਸੇ ਸਾਲ ਵੇਚੇ ਗਏ ਸ਼ੇਅਰਾਂ ਜਾਂ ਹੋਰ ਫ਼ੰਡਾਂ ਦੇ ਲਾਭ ਵੀ ਇਸੇ ਹੱਦ ਵਿੱਚ ਗਿਣੇ ਜਾਂਦੇ ਹਨ।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>ਇੱਥੇ FD 'ਤੇ ਟੈਕਸ ਘੱਟ ਹੈ।</b> FD ਦਾ ਵਿਆਜ ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਟੈਕਸਯੋਗ ਹੈ, ਜਿੱਥੇ ਮੂਲ ਛੋਟ ਅਤੇ ਛੋਟ (rebate; ਧਾਰਾ 156, ਪਹਿਲਾਂ 87A) ਉਸ ਨੂੰ ਖ਼ਤਮ ਕਰ ਸਕਦੀਆਂ ਹਨ; "
     "ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਛੋਟ ਸਿਰਫ਼ ਸਲੈਬ ਦਰਾਂ ਵਾਲੇ ਟੈਕਸ ਤੱਕ ਹੈ (ਧਾਰਾ 156(3)), ਇਸ ਲਈ ਇਹ $1 ਅਤੇ $2 ਵਾਲੇ ਲਾਭ ਦੇ ਟੈਕਸ 'ਤੇ ਨਹੀਂ ਲੱਗਦੀ।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "ਕਢਵਾਈ $1 ਸਾਲ ਤੱਕ ਗਿਣੀ ਗਈ ਹੈ, ਜਿੰਨਾ ਇਹ ਕੈਲਕੁਲੇਟਰ ਗਿਣਦਾ ਹੈ।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "ਸਾਲ ਵਿੱਚ $1% ਤੋਂ ਵੱਧ ਰਿਟਰਨ ਹਕੀਕੀ ਨਹੀਂ; $2% ਲਿਆ ਗਿਆ ਹੈ।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 ਕਿਸ਼ਤਾਂ ਤੱਕ ਦੀ SIP ਗਿਣੀ ਜਾਂਦੀ ਹੈ; $2 ਲਈਆਂ ਗਈਆਂ ਹਨ।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "ਪਹਿਲੀ ਕਢਵਾਈ ਦੀ ਤਾਰੀਖ਼ ਨਹੀਂ ਦਿੱਤੀ: $1 ਲਈ ਗਈ ਹੈ।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "ਪਹਿਲੀ ਕਢਵਾਈ SIP ਦੀ ਆਖ਼ਰੀ ਕਿਸ਼ਤ ($1) ਤੋਂ ਬਾਅਦ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 ਨੂੰ $1 ਪ੍ਰਤੀ ਯੂਨਿਟ ਤੋਂ ਸ਼ੁਰੂ, ਹਰ ਦਿਨ ਦੇ ਹਿਸਾਬ ਨਾਲ ਸਾਲ ਵਿੱਚ $3 ਵਧਦਾ ਹੈ"),
    (r"^All on " + _SD + r"$", "ਸਭ $1 ਨੂੰ"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 ਦੀਆਂ $1 ਕਿਸ਼ਤਾਂ, $3 ਤੋਂ ਹਰ ਮਹੀਨੇ ਇੱਕ"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 ਕਢਵਾਈਆਂ, ਹਰ ਇੱਕ $2 ਤੱਕ, ਸਭ ਤੋਂ ਪੁਰਾਣੀਆਂ ਯੂਨਿਟਾਂ ਪਹਿਲਾਂ ਵਿਕੀਆਂ"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ $1, ਲੰਮੇ ਸਮੇਂ ਦਾ $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 ਦਾ ਟੈਕਸ"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 ਦੇ ਸਲੈਬ ਅਤੇ ਦਰਾਂ ਨਾਲ। ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਦੇ ਉੱਪਰ ਇਨ੍ਹਾਂ ਲਾਭਾਂ 'ਤੇ ਵਾਧੂ ਟੈਕਸ, ਸੈੱਸ (cess) ਸਮੇਤ"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "ਰਿਟਰਨ ਤੁਹਾਡਾ ਅੰਦਾਜ਼ਾ ਹੈ: ਅਸਲ ਫ਼ੰਡ ਦਾ NAV ਹਰ ਦਿਨ ਬਦਲਦਾ ਹੈ, ਇਸ ਲਈ ਲਾਭ ਅਤੇ ਟੈਕਸ ਵੱਖਰੇ ਹੋਣਗੇ। $1 ਤੋਂ ਬਾਅਦ ਦੇ ਸਾਲ $2 ਦੇ ਸਲੈਬ ਅਤੇ ਦਰਾਂ 'ਤੇ ਗਿਣੇ ਗਏ ਹਨ, "
     "ਅਤੇ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਹਰ ਸਾਲ ਇੱਕੋ ਜਿਹੀ ਮੰਨੀ ਗਈ ਹੈ।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "ਮੇਰਾ SWP: $1 ਕੱਢਿਆ, 1 ਟੈਕਸ ਸਾਲ ਵਿੱਚ $2 ਟੈਕਸ।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "ਮੇਰਾ SWP: $1 ਕੱਢਿਆ, $3 ਟੈਕਸ ਸਾਲਾਂ ਵਿੱਚ $2 ਟੈਕਸ।"),
]
