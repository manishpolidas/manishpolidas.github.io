"""Punjabi page pa/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="ਟੈਕਸ ਡਿਮਾਂਡ 'ਤੇ ਵਿਆਜ",
    title="ਟੈਕਸ ਡਿਮਾਂਡ ਵਿਆਜ ਕੈਲਕੁਲੇਟਰ (ਧਾਰਾ 411), ਪੰਜਾਬੀ ਵਿੱਚ" + " | " + C.SITE_NAME,
    desc=f"ਡਿਮਾਂਡ ਨੋਟਿਸ ਮਿਲਿਆ? ਭਰਨ ਦੀ {_N} ਦਿਨਾਂ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼, ਫਿਰ ਮਹੀਨੇ ਦਾ {_R} ਵਿਆਜ, ਅਤੇ ਕਿਸ਼ਤਾਂ ਜਾਂ ਵਿਆਜ ਮੁਆਫ਼ੀ ਕਦੋਂ ਮੰਗਣੀ ਹੈ, ਵੇਖੋ।",
    blurb=f"ਡਿਮਾਂਡ ਨੋਟਿਸ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼, ਫਿਰ ਮਹੀਨੇ ਦਾ {_R} ਵਿਆਜ, ਅਤੇ ਕਿਸ਼ਤਾਂ ਤੇ ਮੁਆਫ਼ੀ ਦੇ ਰਾਹ।",
    h1="ਟੈਕਸ ਡਿਮਾਂਡ ਵਿਆਜ ਕੈਲਕੁਲੇਟਰ",
    lede="ਆਮਦਨ ਕਰ ਵਿਭਾਗ ਤੋਂ ਡਿਮਾਂਡ ਨੋਟਿਸ (notice of demand) ਮਿਲਿਆ ਹੋਵੇ ਤਾਂ। ਰਕਮ, ਨੋਟਿਸ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਜੋ ਭਰਿਆ ਹੈ ਉਹ ਭਰੋ। ਭਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼, ਫਿਰ ਹਰ ਮਹੀਨੇ ਦਾ ਵਿਆਜ, ਅਤੇ ਕਿਸ਼ਤਾਂ, ਵੱਧ ਸਮਾਂ ਜਾਂ ਵਿਆਜ ਮੁਆਫ਼ੀ ਕਦੋਂ ਮੰਗ ਸਕਦੇ ਹੋ, ਵੇਖੋ।",
    small="1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਮਿਲੇ ਡਿਮਾਂਡ ਨੋਟਿਸ ਲਈ, ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਤਹਿਤ। ਹਰ ਭੁਗਤਾਨ ਨੋਟਿਸ ਦੀ ਰਕਮ ਵਿੱਚੋਂ ਘਟਦਾ ਹੈ, ਪਹਿਲਾਂ ਵਾਲਾ ਪਹਿਲਾਂ। ਇਹ ਇੱਕ ਵਰਕਸ਼ੀਟ (worksheet) ਹੈ: ਭਰਨ ਵਾਲੀ ਰਕਮ ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ 'ਤੇ ਦਿਸਦੀ ਡਿਮਾਂਡ ਹੈ।" + " " + SHORT,
    secs=[("ਐਕਟ ਕੀ ਕਹਿੰਦਾ ਹੈ", [
        f"ਨੋਟਿਸ ਮਿਲਣ ਦੇ ਦਿਨ ਤੋਂ {_N} ਦਿਨਾਂ ਵਿੱਚ ਭਰੋ, ਜਾਂ ਨੋਟਿਸ ਵਿੱਚ ਲਿਖੀ ਘੱਟ ਮਿਆਦ ਵਿੱਚ (ਧਾਰਾ 411(1), ਪੁਰਾਣੀ 220(1))।",
        f"ਫਿਰ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਦੇ ਅਗਲੇ ਦਿਨ ਤੋਂ ਭਰਨ ਦੇ ਦਿਨ ਤੱਕ, ਹਰ ਮਹੀਨੇ ਜਾਂ ਮਹੀਨੇ ਦੇ ਹਿੱਸੇ ਦਾ {_R} ਸਧਾਰਨ ਵਿਆਜ (ਧਾਰਾ 411(3), ਪੁਰਾਣੀ 220(2))। ਮਹੀਨੇ ਦਾ ਹਿੱਸਾ ਪੂਰਾ ਮਹੀਨਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ (ਨਿਯਮ 269(b)), ਅਤੇ ਰਕਮ {_RS} ਦੇ ਗੁਣਜ ਤੱਕ ਹੇਠਾਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ (ਨਿਯਮ 269(c))।",
        "ਕਿਹੜਾ ਮਹੀਨਾ, ਇਹ ਐਕਟ ਦਾ ਪਾਠ ਤੈਅ ਨਹੀਂ ਕਰਦਾ: ਇਹ ਪੰਨਾ ਮਿਆਦ ਦੀ ਸ਼ੁਰੂਆਤ ਤੋਂ ਮਹੀਨੇ ਗਿਣਦਾ ਹੈ, ਜੇ ਤੁਸੀਂ ਕੈਲੰਡਰ ਮਹੀਨੇ ਨਾ ਚੁਣੋ, ਅਤੇ ਦੂਜੇ ਤਰੀਕੇ ਦਾ ਨਤੀਜਾ ਵੀ ਵਿਖਾਉਂਦਾ ਹੈ। ਹਰ ਭੁਗਤਾਨ ਨੋਟਿਸ ਦੀ ਰਕਮ ਵਿੱਚੋਂ ਘਟਦਾ ਹੈ, ਪਹਿਲਾਂ ਵਾਲਾ ਪਹਿਲਾਂ; ਵਿਭਾਗ ਭੁਗਤਾਨ ਨੂੰ ਟੈਕਸ ਅਤੇ ਵਿਆਜ ਵਿੱਚ ਕਿਵੇਂ ਵੰਡਦਾ ਹੈ, ਇਹ ਇੱਥੇ ਪੱਕਾ ਨਹੀਂ।",
    ]), ("ਕਿਸ਼ਤਾਂ, ਮੁਆਫ਼ੀ ਅਤੇ ਅਪੀਲ", [
        "ਵੱਧ ਸਮਾਂ ਜਾਂ ਕਿਸ਼ਤਾਂ: ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ ਟੈਕਸ ਅਧਿਕਾਰੀ (Assessing Officer) ਨੂੰ ਅਰਜ਼ੀ ਦਿਓ (ਧਾਰਾ 411(5))। ਫਿਰ ਕੋਈ ਕਿਸ਼ਤ ਖੁੰਝੀ, ਤਾਂ ਬਾਕੀ ਪੂਰੀ ਰਕਮ ਉਸੇ ਦਿਨ ਤੋਂ ਡਿਫ਼ਾਲਟ ਵਿੱਚ (ਧਾਰਾ 411(11))।",
        "ਵਿਆਜ ਮੁਆਫ਼ੀ: ਤਿੰਨੇ ਸ਼ਰਤਾਂ ਹੋਣ ਤਾਂ ਅਰਜ਼ੀ 'ਤੇ ਵਿਆਜ ਘਟਾਇਆ ਜਾਂ ਮੁਆਫ਼ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ: ਭਰਨ ਨਾਲ ਸੱਚੀ ਔਖ, ਦੇਰੀ ਤੁਹਾਡੇ ਵੱਸ ਤੋਂ ਬਾਹਰ, ਅਤੇ ਤੁਸੀਂ ਟੈਕਸ ਨਿਰਧਾਰਨ ਅਤੇ ਵਸੂਲੀ ਵਿੱਚ ਸਹਿਯੋਗ ਕੀਤਾ (ਧਾਰਾ 411(7))। ਅਰਜ਼ੀ ਮਿਲਣ ਦੇ ਮਹੀਨੇ ਦੇ ਅੰਤ ਤੋਂ 12 ਮਹੀਨਿਆਂ ਵਿੱਚ ਹੁਕਮ (ਧਾਰਾ 411(8))।",
        "ਅਪੀਲ ਕੀਤੀ ਹੋਵੇ ਤਾਂ: ਅਪੀਲ ਬਕਾਇਆ ਹੋਣ ਦੌਰਾਨ ਵਿਵਾਦਿਤ ਰਕਮ 'ਤੇ ਟੈਕਸ ਅਧਿਕਾਰੀ ਤੁਹਾਨੂੰ ਡਿਫ਼ਾਲਟਰ ਨਾ ਮੰਨਣ ਦਾ ਫ਼ੈਸਲਾ ਕਰ ਸਕਦਾ ਹੈ (ਧਾਰਾ 411(12)); ਇਸ ਨਾਲ ਵਸੂਲੀ ਰੁਕਦੀ ਹੈ, ਵਿਆਜ ਨਹੀਂ। ਅਪੀਲ ਵਿੱਚ ਡਿਮਾਂਡ ਘਟੀ ਤਾਂ ਵਿਆਜ ਵੀ ਘਟਦਾ ਹੈ ਅਤੇ ਵੱਧ ਭਰਿਆ ਵਾਪਸ ਮਿਲਦਾ ਹੈ (ਧਾਰਾ 411(6))। ਧਾਰਾ 439 ਦੇ ਜੁਰਮਾਨੇ ਦੀ ਡਿਮਾਂਡ 'ਤੇ ਅਪੀਲ ਦੇ ਹੁਕਮ ਦੀ ਤਾਰੀਖ਼ ਤੱਕ ਵਿਆਜ ਨਹੀਂ (ਧਾਰਾ 411(3)(b), ਵਿੱਤ ਐਕਟ, 2026)।",
        "1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਪਹਿਲਾਂ ਮਿਲਿਆ ਨੋਟਿਸ 1961 ਦੇ ਐਕਟ (ਧਾਰਾ 220) ਹੇਠ ਆਉਂਦਾ ਹੈ; ਉਸ ਦਾ ਹਿਸਾਬ ਇੱਥੇ ਨਹੀਂ।",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "ਛੂਹੇ ਗਏ ਕੈਲੰਡਰ ਮਹੀਨੇ",
    "months from the start date": "ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣੇ ਮਹੀਨੇ",
    "calendar months": "ਕੈਲੰਡਰ ਮਹੀਨਿਆਂ",
    "months counted from the start date": "ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣੇ ਮਹੀਨਿਆਂ",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "ਮਹੀਨੇ ਦੇ ਹਿੱਸੇ ਨੂੰ ਕਿਵੇਂ ਗਿਣੀਏ",
    "Each calendar month touched":
        "ਛੂਹਿਆ ਗਿਆ ਹਰ ਕੈਲੰਡਰ ਮਹੀਨਾ",
    "Months from the start date":
        "ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਮਹੀਨੇ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ਐਕਟ “every month or part of a month” ਕਹਿੰਦਾ ਹੈ, ਪਰ ਇਹ ਨਹੀਂ ਕਿ ਕਿਹੜਾ ਮਹੀਨਾ। ਕੈਲੰਡਰ ਮਹੀਨਿਆਂ ਨਾਲ ਓਨਾ ਹੀ ਜਾਂ ਵੱਧ ਬਣਦਾ ਹੈ।",
    "The notice of demand":
        "ਡਿਮਾਂਡ ਨੋਟਿਸ",
    "Amount in the notice":
        "ਨੋਟਿਸ ਦੀ ਰਕਮ",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ਡਿਮਾਂਡ ਨੋਟਿਸ ਵਿੱਚ ਮੰਗਿਆ ਟੈਕਸ, ਵਿਆਜ ਜਾਂ ਜੁਰਮਾਨਾ",
    "Date the notice was served on you":
        "ਨੋਟਿਸ ਤੁਹਾਨੂੰ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼",
    "The day you received it, not the date printed on it":
        "ਜਿਸ ਦਿਨ ਤੁਹਾਨੂੰ ਮਿਲਿਆ, ਉਸ 'ਤੇ ਛਪੀ ਤਾਰੀਖ਼ ਨਹੀਂ",
    "Days allowed to pay":
        "ਭਰਨ ਲਈ ਦਿੱਤੇ ਦਿਨ",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"ਖ਼ਾਲੀ ਛੱਡੋ ਤਾਂ {_N}। ਘੱਟ ਮਿਆਦ ਤਾਂ ਹੀ ਭਰੋ ਜੇ ਨੋਟਿਸ ਵਿੱਚ ਦਿੱਤੀ ਹੋਵੇ",
    "What you have paid":
        "ਤੁਸੀਂ ਕੀ ਭਰਿਆ",
    "Paid on":
        "ਭਰਨ ਦੀ ਤਾਰੀਖ਼",
    "Blank if nothing is paid yet":
        "ਅਜੇ ਕੁਝ ਨਹੀਂ ਭਰਿਆ ਤਾਂ ਖ਼ਾਲੀ ਛੱਡੋ",
    "Blank if nothing more was paid":
        "ਹੋਰ ਕੁਝ ਨਹੀਂ ਭਰਿਆ ਤਾਂ ਖ਼ਾਲੀ ਛੱਡੋ",
    "Work out interest up to":
        "ਇਸ ਤਾਰੀਖ਼ ਤੱਕ ਵਿਆਜ ਕੱਢੋ",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "ਬਾਕੀ ਰਕਮ ਲਈ: ਜਿਸ ਦਿਨ ਭਰਨ ਦਾ ਇਰਾਦਾ ਹੈ। ਖ਼ਾਲੀ ਛੱਡੋ ਤਾਂ ਅੱਜ",
    "Appeal, and counting months":
        "ਅਪੀਲ, ਅਤੇ ਮਹੀਨੇ ਕਿਵੇਂ ਗਿਣਨੇ",
    "Have you filed an appeal against this demand?":
        "ਕੀ ਤੁਸੀਂ ਇਸ ਡਿਮਾਂਡ ਵਿਰੁੱਧ ਅਪੀਲ ਕੀਤੀ ਹੈ?",
    "Interest on this demand":
        "ਇਸ ਡਿਮਾਂਡ 'ਤੇ ਵਿਆਜ",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "ਵਿਆਜ ਵੇਖਣ ਲਈ ਨੋਟਿਸ ਦੀ ਰਕਮ ਅਤੇ ਉਸ ਦੇ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ।",
    "Understand the notice":
        "ਨੋਟਿਸ ਨੂੰ ਸਮਝੋ",
    "Check a 143(1) intimation":
        "143(1) ਦੀ ਸੂਚਨਾ ਜਾਂਚੋ",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "ਦਰਾਂ ਲੋਡ ਨਹੀਂ ਹੋਈਆਂ। ਪੰਨਾ ਮੁੜ ਖੋਲ੍ਹੋ।",
    "Enter the amount in the notice and the date it was served on you.":
        "ਨੋਟਿਸ ਦੀ ਰਕਮ ਅਤੇ ਉਸ ਦੇ ਤੁਹਾਨੂੰ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ।",
    "The amount can’t be below zero.":
        "ਰਕਮ ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦੀ।",
    "A payment can’t be below zero.":
        "ਭੁਗਤਾਨ ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦਾ।",
    "Each payment needs both an amount and the date it was paid.":
        "ਹਰ ਭੁਗਤਾਨ ਦੀ ਰਕਮ ਅਤੇ ਭਰਨ ਦੀ ਤਾਰੀਖ਼, ਦੋਵੇਂ ਚਾਹੀਦੀਆਂ ਹਨ।",
    "A payment can’t be dated before the notice was served.":
        "ਭੁਗਤਾਨ ਦੀ ਤਾਰੀਖ਼ ਨੋਟਿਸ ਮਿਲਣ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਨਹੀਂ ਹੋ ਸਕਦੀ।",
    "The payments add up to more than the amount in the notice.":
        "ਭੁਗਤਾਨਾਂ ਦਾ ਜੋੜ ਨੋਟਿਸ ਦੀ ਰਕਮ ਤੋਂ ਵੱਧ ਹੈ।",
    "The date to work out interest up to can’t be before the notice was served.":
        "ਜਿਸ ਤਾਰੀਖ਼ ਤੱਕ ਵਿਆਜ ਕੱਢਣਾ ਹੈ, ਉਹ ਨੋਟਿਸ ਮਿਲਣ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਨਹੀਂ ਹੋ ਸਕਦੀ।",
    "As you entered":
        "ਜਿਵੇਂ ਤੁਸੀਂ ਭਰਿਆ",
    "Last date to pay, section 411(1)":
        "ਭਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼, ਧਾਰਾ 411(1)",
    "Paid by the last date: no interest":
        "ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ ਭਰਿਆ: ਕੋਈ ਵਿਆਜ ਨਹੀਂ",
    "Interest in all, section 411(3)":
        "ਕੁੱਲ ਵਿਆਜ, ਧਾਰਾ 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>ਅਪੀਲ ਕੀਤੀ ਹੈ।</b> ਅਪੀਲ ਬਕਾਇਆ ਹੋਣ ਦੌਰਾਨ ਵਿਵਾਦਿਤ ਰਕਮ 'ਤੇ ਟੈਕਸ ਅਧਿਕਾਰੀ ਤੁਹਾਨੂੰ ਡਿਫ਼ਾਲਟਰ ਨਾ ਮੰਨਣ ਦਾ ਫ਼ੈਸਲਾ ਕਰ ਸਕਦਾ ਹੈ (ਧਾਰਾ 411(12))। ਇਸ ਨਾਲ ਵਸੂਲੀ ਰੁਕਦੀ ਹੈ, ਪਰ ਵਿਆਜ ਨਹੀਂ ਰੁਕਦਾ। ਅਪੀਲ ਵਿੱਚ ਡਿਮਾਂਡ ਘਟੀ, ਤਾਂ ਵਿਆਜ ਵੀ ਘਟੇਗਾ ਅਤੇ ਵੱਧ ਭਰਿਆ ਵਾਪਸ ਮਿਲੇਗਾ (ਧਾਰਾ 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ਇਹ ਡਿਮਾਂਡ ਧਾਰਾ 439 ਦੇ ਜੁਰਮਾਨੇ ਦੀ ਹੈ, ਤਾਂ ਅਪੀਲ ਦੇ ਹੁਕਮ ਦੀ ਤਾਰੀਖ਼ ਤੱਕ ਕੋਈ ਵਿਆਜ ਨਹੀਂ ਲੱਗਦਾ (ਧਾਰਾ 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>ਮੁਆਫ਼ੀ।</b> ਇਹ ਵਿਆਜ ਭਰਨ ਨਾਲ ਸੱਚੀ ਔਖ ਹੋਵੇ, ਦੇਰੀ ਤੁਹਾਡੇ ਵੱਸ ਤੋਂ ਬਾਹਰ ਰਹੀ ਹੋਵੇ, ਅਤੇ ਤੁਸੀਂ ਟੈਕਸ ਨਿਰਧਾਰਨ ਅਤੇ ਵਸੂਲੀ ਵਿੱਚ ਸਹਿਯੋਗ ਕੀਤਾ ਹੋਵੇ, ਤਾਂ ਇਸ ਨੂੰ ਘਟਾਉਣ ਜਾਂ ਮੁਆਫ਼ ਕਰਨ ਲਈ ਅਰਜ਼ੀ ਦੇ ਸਕਦੇ ਹੋ (ਧਾਰਾ 411(7))।",
    "No interest on these dates.":
        "ਇਨ੍ਹਾਂ ਤਾਰੀਖ਼ਾਂ 'ਤੇ ਕੋਈ ਵਿਆਜ ਨਹੀਂ।",
    "No interest <em>on these dates</em>":
        "<em>ਇਨ੍ਹਾਂ ਤਾਰੀਖ਼ਾਂ 'ਤੇ</em> ਕੋਈ ਵਿਆਜ ਨਹੀਂ",
    "No interest on these dates": "ਇਨ੍ਹਾਂ ਤਾਰੀਖ਼ਾਂ 'ਤੇ ਕੋਈ ਵਿਆਜ ਨਹੀਂ",
    "Last date to pay":
        "ਭਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼",
    "Interest starts":
        "ਵਿਆਜ ਸ਼ੁਰੂ",
    "Paid":
        "ਭਰਿਆ ਗਿਆ",
    "Still unpaid":
        "ਅਜੇ ਬਾਕੀ",
    "Interest":
        "ਵਿਆਜ",
    "Total with the unpaid amount":
        "ਬਾਕੀ ਰਕਮ ਸਮੇਤ ਕੁੱਲ",
    "Step":
        "ਕਦਮ",
    "How":
        "ਕਿਵੇਂ",
    "Amount":
        "ਰਕਮ",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "ਭੁਗਤਾਨ $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "ਵਿਆਜ: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "ਭਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼: $1। ਮਹੀਨੇ ਗਿਣਨ ਦਾ ਤਰੀਕਾ: $2।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "ਇਹ ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਤਹਿਤ $1 ਤੋਂ ਮਿਲੇ ਨੋਟਿਸ ਲਈ ਹੈ। ਪਹਿਲਾਂ ਦੇ ਨੋਟਿਸ 'ਤੇ ਉਸ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਸਮੇਂ ਲਈ 1961 ਦਾ ਐਕਟ (ਧਾਰਾ 220) ਲਾਗੂ ਹੈ।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "ਭਰਨ ਲਈ ਦਿੱਤੇ ਦਿਨ $1 ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੋ ਸਕਦੇ (ਧਾਰਾ 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 ਤੋਂ $1 ਦਿਨ, ਜਿਸ ਦਿਨ ਨੋਟਿਸ ਮਿਲਿਆ"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 ਨੂੰ $1 ਭਰੇ"),
    (r"^Still unpaid: " + A + r"$",
     "ਅਜੇ ਬਾਕੀ: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 ਨੂੰ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਨਹੀਂ ਲੰਘੀ: ਕੋਈ ਵਿਆਜ ਨਹੀਂ"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 ਤੋਂ $2 ਤੱਕ: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>ਗਿਣਨ ਦਾ ਦੂਜਾ ਤਰੀਕਾ।</b> $1 ਨਾਲ ਵਿਆਜ $3 ਦੀ ਥਾਂ $2 ਬਣਦਾ ਹੈ। ਐਕਟ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਕਿਹੜਾ ਮਹੀਨਾ ਮਤਲਬ ਹੈ।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "ਵਿਆਜ ਕੱਢਣ ਤੋਂ ਪਹਿਲਾਂ ਹਰ ਰਕਮ $1 ਦੇ ਗੁਣਜ ਤੱਕ ਹੇਠਾਂ ਕੀਤੀ ਗਈ (ਨਿਯਮ 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>ਵੱਧ ਸਮਾਂ ਜਾਂ ਕਿਸ਼ਤਾਂ ਚਾਹੀਦੀਆਂ ਹਨ?</b> $1 ਤੋਂ ਪਹਿਲਾਂ ਟੈਕਸ ਅਧਿਕਾਰੀ (Assessing Officer) ਨੂੰ ਅਰਜ਼ੀ ਦਿਓ (ਧਾਰਾ 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਲੰਘ ਗਈ।</b> ਬਾਕੀ ਰਕਮ 'ਤੇ ਹਰ ਮਹੀਨੇ $1 ਵਿਆਜ ਚੱਲਦਾ ਹੈ, ਅਤੇ ਤੁਹਾਨੂੰ ਡਿਫ਼ਾਲਟਰ (in default) ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ (ਧਾਰਾ 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ਟੈਕਸ ਡਿਮਾਂਡ 'ਤੇ ਵਿਆਜ: $2 ਦੇ ਨੋਟਿਸ 'ਤੇ $1, ਭਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ $3। TaxBachat 'ਤੇ ਕੱਢਿਆ ਗਿਆ; ਸਲਾਹ ਨਹੀਂ।"),
]
