"""Punjabi page pa/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "ਆਮ ਤੌਰ 'ਤੇ ਇਵੇਂ ਹੁੰਦਾ ਹੈ; ਤੁਹਾਡੇ ਰੁਜ਼ਗਾਰਦਾਤਾ ਦਾ ਪੇਰੋਲ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ।"

PAGE = dict(
    name="ਬਾਕੀ ਸਾਲ ਦਾ TDS",
    title=f"ਬਾਕੀ ਸਾਲ ਦਾ TDS: ਜਨਵਰੀ ਤੋਂ ਮਾਰਚ ਦੀ ਤਨਖਾਹ ਪਰਚੀ, ਪੰਜਾਬੀ ਵਿੱਚ | {C.SITE_NAME}",
    desc="ਸਾਲ ਦਾ ਟੈਕਸ ਅਤੇ ਹੁਣ ਤੱਕ ਕੱਟਿਆ TDS ਭਰੋ: ਮਾਰਚ ਤੱਕ ਬਾਕੀ ਮਹੀਨਿਆਂ ਵਿੱਚ ਹਰ ਮਹੀਨੇ ਤਨਖਾਹ ਤੋਂ ਕਿੰਨਾ TDS ਕੱਟਿਆ ਜਾਵੇਗਾ, ਅਤੇ ਕੀ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਵੱਧ ਭਰ ਚੁੱਕੇ ਹੋ।",
    blurb="ਮਾਰਚ ਤੱਕ ਬਾਕੀ ਮਹੀਨਿਆਂ ਵਿੱਚ ਤੁਹਾਡੀ ਤਨਖਾਹ ਪਰਚੀ ਤੋਂ ਹਰ ਮਹੀਨੇ ਕਿੰਨਾ TDS ਕੱਟਿਆ ਜਾਵੇਗਾ।",
    h1="ਬਾਕੀ ਸਾਲ ਦਾ TDS",
    lede="ਸਾਲ ਦਾ ਆਪਣਾ ਟੈਕਸ ਅਤੇ ਰੁਜ਼ਗਾਰਦਾਤਾ ਦਾ ਹੁਣ ਤੱਕ ਕੱਟਿਆ TDS ਭਰੋ। ਵੇਖੋ ਕਿ ਤਨਖਾਹ ਤੋਂ ਹਾਲੇ ਕਿੰਨਾ ਟੈਕਸ ਹੋਰ ਕੱਟਿਆ ਜਾਣਾ ਹੈ, ਮਾਰਚ ਤੱਕ ਹਰ ਮਹੀਨੇ "
         "ਇਹ ਕਿੰਨਾ ਬਣਦਾ ਹੈ, ਅਤੇ ਕੀ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਲੋੜ ਤੋਂ ਵੱਧ ਭਰ ਚੁੱਕੇ ਹੋ।",
    small=f"ਇੱਕ ਰੁਜ਼ਗਾਰਦਾਤਾ ਤੋਂ ਤਨਖਾਹ ਲੈਣ ਵਾਲੇ ਨਿਵਾਸੀ ਲਈ, ਟੈਕਸ ਸਾਲ {Y}। ਬਚਿਆ ਟੈਕਸ ਬਾਕੀ ਮਹੀਨਿਆਂ ਵਿੱਚ ਬਰਾਬਰ ਵੰਡਿਆ ਗਿਆ ਹੈ, ਨੇੜਲੇ ਰੁਪਏ ਤੱਕ, "
          "ਅਤੇ ਬਚੇ ਇੱਕ-ਦੋ ਰੁਪਏ ਆਖ਼ਰੀ ਮਹੀਨੇ ਵਿੱਚ ਜਾਂਦੇ ਹਨ। ਆਮ ਤੌਰ 'ਤੇ ਇਵੇਂ ਹੀ ਹੁੰਦਾ ਹੈ; ਤੁਹਾਡੇ ਰੁਜ਼ਗਾਰਦਾਤਾ ਦਾ ਪੇਰੋਲ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ, "
          "ਜਿਵੇਂ ਬੋਨਸ, ਦੇਰ ਨਾਲ ਦਿੱਤੇ ਐਲਾਨ ਜਾਂ ਨਾ ਮੰਨੇ ਗਏ ਸਬੂਤਾਂ ਤੋਂ ਬਾਅਦ। " + SHORT,
    secs=[("ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ", [
        "ਰੁਜ਼ਗਾਰਦਾਤਾ ਤਨਖਾਹ ਦਿੰਦੇ ਸਮੇਂ TDS ਕੱਟਦਾ ਹੈ (ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 392(1)), ਸਾਲ ਦੀ ਅਨੁਮਾਨਿਤ ਆਮਦਨ, ਕਟੌਤੀਆਂ ਅਤੇ ਪ੍ਰਣਾਲੀ ਦੇ ਆਧਾਰ 'ਤੇ।",
        "ਹਰ ਮਹੀਨੇ ਪੇਰੋਲ ਪੂਰੇ ਸਾਲ ਦਾ ਟੈਕਸ ਕੱਢਦਾ ਹੈ, ਹੁਣ ਤੱਕ ਕੱਟਿਆ TDS ਘਟਾਉਂਦਾ ਹੈ ਅਤੇ ਬਾਕੀ ਨੂੰ ਬਚੇ ਮਹੀਨਿਆਂ ਨਾਲ ਵੰਡਦਾ ਹੈ। ਇਹ ਪੰਨਾ ਤੁਹਾਡੇ ਅੰਕੜਿਆਂ ਨਾਲ ਇਹੀ ਕਰਦਾ ਹੈ।",
        "ਇਹ ਮਹੀਨਾ ਵੀ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ: ਜਨਵਰੀ ਵਿੱਚ 3 ਮਹੀਨੇ ਬਚਦੇ ਹਨ (ਜਨਵਰੀ, ਫ਼ਰਵਰੀ, ਮਾਰਚ), ਫ਼ਰਵਰੀ ਵਿੱਚ 2 ਅਤੇ ਮਾਰਚ ਵਿੱਚ 1। ਅਪ੍ਰੈਲ ਤੋਂ ਦਸੰਬਰ ਤੱਕ, "
        "ਮਾਰਚ ਤੱਕ ਦੇ ਮਹੀਨੇ, ਇਹ ਮਹੀਨਾ ਮਿਲਾ ਕੇ: ਅਪ੍ਰੈਲ ਵਿੱਚ 12, ਦਸੰਬਰ ਵਿੱਚ 4। ਤਾਰੀਖ਼ ਭਾਰਤ ਦੀ ਮੰਨੀ ਜਾਂਦੀ ਹੈ।",
        "ਹੁਣ ਤੱਕ ਦਾ TDS ਸਾਲ ਦੇ ਟੈਕਸ ਤੋਂ ਵੱਧ ਹੋਵੇ ਤਾਂ ਪੇਰੋਲ ਆਮ ਤੌਰ 'ਤੇ ਹੋਰ ਕੁਝ ਨਹੀਂ ਕੱਟਦਾ। ਵੱਧ ਕੱਟਿਆ ਪੈਸਾ ਰਿਟਰਨ ਭਰਨ 'ਤੇ ਰਿਫੰਡ ਵਜੋਂ ਵਾਪਸ ਆਉਂਦਾ ਹੈ।",
        "ਕੋਈ ਮਹੀਨਾ ਨਾ ਬਚਿਆ ਹੋਵੇ ਤਾਂ ਬਾਕੀ ਟੈਕਸ ਇਸ ਸਾਲ ਦੀ ਤਨਖਾਹ ਤੋਂ ਨਹੀਂ ਕੱਟਿਆ ਜਾ ਸਕਦਾ: ਰਿਟਰਨ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਸ ਨੂੰ ਖ਼ੁਦ ਭਰੋ।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "ਇਹ ਅੰਕੜੇ ਇੱਕ ਲਿੰਕ ਤੋਂ ਆਏ ਹਨ, ਇਸ ਲਈ ਸਾਂਭੇ ਨਹੀਂ ਗਏ ਅਤੇ ਤੁਹਾਡੇ ਆਪਣੇ ਸਾਂਭੇ ਅੰਕੜੇ ਜਿਉਂ ਦੇ ਤਿਉਂ ਹਨ।",
    "Keep these": "ਇਨ੍ਹਾਂ ਨੂੰ ਰੱਖੋ",
    "March": "ਮਾਰਚ", "Information, not advice.": "ਇਹ ਜਾਣਕਾਰੀ ਹੈ, ਸਲਾਹ ਨਹੀਂ।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "ਤੁਹਾਡਾ ਟੈਕਸ ਅਤੇ TDS",
    "Tax for the year, estimated": "ਸਾਲ ਦਾ ਟੈਕਸ, ਅਨੁਮਾਨਿਤ",
    "TDS deducted so far": "ਹੁਣ ਤੱਕ ਕੱਟਿਆ TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "ਅਪ੍ਰੈਲ ਤੋਂ ਆਪਣੀਆਂ ਤਨਖਾਹ ਪਰਚੀਆਂ (payslips) ਦਾ TDS ਜੋੜੋ, ਜਾਂ ਆਪਣੀ ਪਿਛਲੀ ਤਨਖਾਹ ਪਰਚੀ ਤੋਂ ਪੜ੍ਹੋ",
    "Months left, this month included": "ਬਾਕੀ ਮਹੀਨੇ, ਇਹ ਮਹੀਨਾ ਮਿਲਾ ਕੇ",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਗਿਣਤੀ ਭਾਰਤ ਦੀ ਅੱਜ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਹੁੰਦੀ ਹੈ: ਜਨਵਰੀ ਵਿੱਚ 3, ਫ਼ਰਵਰੀ ਵਿੱਚ 2, ਮਾਰਚ ਵਿੱਚ 1; ਅਪ੍ਰੈਲ ਤੋਂ ਦਸੰਬਰ ਤੱਕ, ਮਾਰਚ ਤੱਕ ਦੇ ਮਹੀਨੇ, ਇਹ ਮਹੀਨਾ ਮਿਲਾ ਕੇ",
    "Your TDS to March": "ਮਾਰਚ ਤੱਕ ਤੁਹਾਡਾ TDS",
    "Enter your tax for the year to see the months left.": "ਬਾਕੀ ਮਹੀਨਿਆਂ ਦਾ ਹਿਸਾਬ ਵੇਖਣ ਲਈ ਸਾਲ ਦਾ ਆਪਣਾ ਟੈਕਸ ਭਰੋ।",
    "Check your figures": "ਆਪਣੇ ਅੰਕੜੇ ਜਾਂਚੋ",
    "The tax for the year and the TDS so far can’t be below zero.": "ਸਾਲ ਦਾ ਟੈਕਸ ਅਤੇ ਹੁਣ ਤੱਕ ਦਾ TDS ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦੇ।",
    "Check the months left": "ਬਾਕੀ ਮਹੀਨੇ ਜਾਂਚੋ",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "ਬਾਕੀ ਮਹੀਨੇ 0 ਤੋਂ 12 ਤੱਕ ਦੀ ਪੂਰੀ ਗਿਣਤੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਭਾਰਤ ਦੀ ਅੱਜ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣਨ ਲਈ ਇਸ ਨੂੰ ਖਾਲੀ ਛੱਡੋ।",
    "No months are left in this tax year": "ਇਸ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਕੋਈ ਮਹੀਨਾ ਨਹੀਂ ਬਚਿਆ",
    "The TDS so far matches the tax for the year.": "ਹੁਣ ਤੱਕ ਦਾ TDS ਸਾਲ ਦੇ ਟੈਕਸ ਦੇ ਬਿਲਕੁਲ ਬਰਾਬਰ ਹੈ।",
    "No more TDS is needed": "ਹੋਰ TDS ਦੀ ਲੋੜ ਨਹੀਂ", "Nothing to deduct": "ਕੱਟਣ ਲਈ ਕੁਝ ਨਹੀਂ",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "ਜੇ ਰੁਜ਼ਗਾਰਦਾਤਾ ਦੇ ਹਿਸਾਬ ਨਾਲ ਸਾਲ ਦਾ ਟੈਕਸ ਵੱਧ ਹੈ ਤਾਂ ਉਹ ਫਿਰ ਵੀ TDS ਕੱਟ ਸਕਦਾ ਹੈ। ਤੁਹਾਨੂੰ ਇਹ ਵੱਧ ਲੱਗੇ ਤਾਂ ਪੇਰੋਲ ਤੋਂ ਉਸ ਦਾ ਹਿਸਾਬ ਮੰਗੋ।",
    "Tax for the year": "ਸਾਲ ਦਾ ਟੈਕਸ", "Paid over the tax for the year": "ਸਾਲ ਦੇ ਟੈਕਸ ਤੋਂ ਵੱਧ ਭਰਿਆ",
    "Tax left": "ਬਾਕੀ ਟੈਕਸ", "Months left": "ਬਾਕੀ ਮਹੀਨੇ", "TDS each month from now": "ਹੁਣ ਤੋਂ ਹਰ ਮਹੀਨੇ TDS",
    "In March, with the rupees left over": "ਮਾਰਚ ਵਿੱਚ, ਬਚੇ ਰੁਪਿਆਂ ਸਮੇਤ", "Average a month so far": "ਹੁਣ ਤੱਕ ਦੀ ਮਹੀਨਾਵਾਰ ਔਸਤ",
    "Refund when you file, on these figures": "ਰਿਟਰਨ ਭਰਨ 'ਤੇ ਰਿਫੰਡ, ਇਨ੍ਹਾਂ ਅੰਕੜਿਆਂ 'ਤੇ",
    "As you entered": "ਜਿਵੇਂ ਤੁਸੀਂ ਭਰਿਆ", "Less TDS so far": "ਘਟਾਓ: ਹੁਣ ਤੱਕ ਦਾ TDS", "Paid over": "ਵੱਧ ਭਰਿਆ",
    "TDS so far minus the tax for the year": "ਹੁਣ ਤੱਕ ਦਾ TDS ਘਟਾਓ ਸਾਲ ਦਾ ਟੈਕਸ",
    "Tax for the year minus TDS so far": "ਸਾਲ ਦਾ ਟੈਕਸ ਘਟਾਓ ਹੁਣ ਤੱਕ ਦਾ TDS",
    "Each month": "ਹਰ ਮਹੀਨੇ", "Average so far": "ਹੁਣ ਤੱਕ ਦੀ ਔਸਤ", "Each month from now": "ਹੁਣ ਤੋਂ ਹਰ ਮਹੀਨੇ",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "ਇਹ ਜਾਣਕਾਰੀ ਹੈ, ਸਲਾਹ ਨਹੀਂ। ਬਰਾਬਰ ਵੰਡਣਾ ਪੇਰੋਲ ਦਾ ਆਮ ਤਰੀਕਾ ਹੈ; ਤੁਹਾਡਾ ਰੁਜ਼ਗਾਰਦਾਤਾ ਆਖ਼ਰੀ TDS ਆਪਣੇ ਰਿਕਾਰਡ, ਮੰਨੇ ਗਏ ਸਬੂਤਾਂ ਅਤੇ ਕਿਸੇ ਬੋਨਸ ਦੇ ਆਧਾਰ 'ਤੇ ਕੱਢਦਾ ਹੈ।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "ਬਾਕੀ ਮਹੀਨੇ, ਇਹ ਮਹੀਨਾ ਮਿਲਾ ਕੇ: ਜਨਵਰੀ ਵਿੱਚ 3, ਫ਼ਰਵਰੀ ਵਿੱਚ 2, ਮਾਰਚ ਵਿੱਚ 1; ਅਪ੍ਰੈਲ ਤੋਂ ਦਸੰਬਰ ਤੱਕ, ਮਾਰਚ ਤੱਕ ਦੇ ਮਹੀਨੇ। ਨੇੜਲੇ ਰੁਪਏ ਤੱਕ ਪੂਰਨ-ਅੰਕ; ਜੋ ਬਚੇ ਉਹ ਆਖ਼ਰੀ ਮਹੀਨੇ ਵਿੱਚ ਜਾਂਦਾ ਹੈ।",
    "I worked out my TDS for the rest of the year.": "ਮੈਂ ਬਾਕੀ ਸਾਲ ਦਾ ਆਪਣਾ TDS ਕੱਢਿਆ।",
    "Cut the tax before 31 March": "31 ਮਾਰਚ ਤੋਂ ਪਹਿਲਾਂ ਟੈਕਸ ਘਟਾਓ",
    "Check your declaration and proofs": "ਆਪਣਾ ਐਲਾਨ ਅਤੇ ਸਬੂਤ ਜਾਂਚੋ",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 ਤੋਂ ਮਾਰਚ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "ਟੈਕਸ ਸਾਲ $1 ਦਾ ਤੁਹਾਡਾ ਪੂਰਾ ਟੈਕਸ, ਸੈੱਸ (cess) ਸਮੇਤ"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "ਸਾਲ ਦਾ ਆਪਣਾ ਟੈਕਸ ਨਹੀਂ ਪਤਾ? ਉਸ ਨੂੰ $1ਇਨਕਮ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ$2 'ਤੇ ਕੱਢੋ ਅਤੇ ਫਿਰ ਇੱਥੇ ਵਾਪਸ ਆਓ।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 ਦਾ ਟੈਕਸ ਹਾਲੇ ਬਾਕੀ ਹੈ। ਇਹ ਹੁਣ ਇਸ ਸਾਲ ਦੀ ਤਨਖਾਹ ਤੋਂ ਨਹੀਂ ਕੱਟਿਆ ਜਾ ਸਕਦਾ: ਰਿਟਰਨ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇਸ ਨੂੰ ਖ਼ੁਦ ਭਰੋ।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "ਤੁਸੀਂ ਸਾਲ ਦੇ ਟੈਕਸ ਤੋਂ $1 ਵੱਧ ਭਰਿਆ ਹੈ। ਇਹ ਰਿਟਰਨ ਭਰਨ 'ਤੇ ਰਿਫੰਡ ਵਜੋਂ ਵਾਪਸ ਆਉਂਦਾ ਹੈ।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "ਹੋਰ TDS ਨਹੀਂ: ਤੁਸੀਂ <em>$1</em> ਵੱਧ ਭਰ ਚੁੱਕੇ ਹੋ"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "ਹੁਣ ਤੱਕ ਦਾ TDS ਸਾਲ ਦੇ ਟੈਕਸ ਤੋਂ ਵੱਧ ਹੈ, ਇਸ ਲਈ ਪੇਰੋਲ ਆਮ ਤੌਰ 'ਤੇ $1 ਤੱਕ ਹੋਰ ਕੁਝ ਨਹੀਂ ਕੱਟਦਾ। ਵੱਧ ਕੱਟੇ $2 ਰਿਟਰਨ ਭਰਨ 'ਤੇ ਰਿਫੰਡ ਵਜੋਂ ਵਾਪਸ ਆਉਂਦੇ ਹਨ। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "ਹੁਣ ਤੱਕ ਦਾ TDS ਸਾਲ ਦੇ ਟੈਕਸ ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਪੂਰਾ ਕਰ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਪੇਰੋਲ ਆਮ ਤੌਰ 'ਤੇ $1 ਤੱਕ ਕੁਝ ਨਹੀਂ ਕੱਟਦਾ। " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "ਸਾਲ ਦਾ ਕੋਈ ਟੈਕਸ ਨਹੀਂ, ਇਸ ਲਈ $1 ਤੱਕ ਕੱਟਣ ਲਈ ਕੋਈ TDS ਨਹੀਂ।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 ਤੱਕ ਹਰ ਮਹੀਨੇ ਲਗਭਗ <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "ਮਾਰਚ ਵਿੱਚ ਲਗਭਗ <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "ਬਾਕੀ ਟੈਕਸ $1, $2 ਵਿੱਚ ਬਰਾਬਰ ਵੰਡਿਆ, ਮਾਰਚ ਵਿੱਚ $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "ਬਾਕੀ ਟੈਕਸ $1, $2 ਵਿੱਚ ਬਰਾਬਰ ਵੰਡਿਆ। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ਪਹਿਲਾਂ ਨਾਲੋਂ ਵੱਧ:</b> ਹੁਣ ਤੱਕ ਦੀ ਤੁਹਾਡੀ ਮਹੀਨਾਵਾਰ ਔਸਤ $2 ਨਾਲੋਂ ਹਰ ਮਹੀਨੇ $1 ਵੱਧ ($4 ਵਿੱਚ $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ਪਹਿਲਾਂ ਨਾਲੋਂ ਘੱਟ:</b> ਹੁਣ ਤੱਕ ਦੀ ਤੁਹਾਡੀ ਮਹੀਨਾਵਾਰ ਔਸਤ $2 ਨਾਲੋਂ ਹਰ ਮਹੀਨੇ $1 ਘੱਟ ($4 ਵਿੱਚ $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "ਹੁਣ ਤੱਕ ਦੀ ਤੁਹਾਡੀ ਮਹੀਨਾਵਾਰ ਔਸਤ $1 ਦੇ ਬਰਾਬਰ।"),
    (r"^" + _N + r" as you entered$", "$1, ਜਿਵੇਂ ਤੁਸੀਂ ਭਰਿਆ"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "ਭਾਰਤ ਦੀ ਅੱਜ ਦੀ ਤਾਰੀਖ਼ ($2) ਤੋਂ $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, ਨੇੜਲੇ ਰੁਪਏ ਤੱਕ ਪੂਰਨ-ਅੰਕ"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 ਤੱਕ ਮੇਰਾ TDS: ਹਰ ਮਹੀਨੇ ਲਗਭਗ $2।"),
]
