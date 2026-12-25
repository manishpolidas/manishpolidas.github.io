"""Punjabi page pa/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="ਕਿਹੜਾ ਸਾਲ? ਟੈਕਸ ਸਾਲ ਅਤੇ ਮੁਲਾਂਕਣ ਸਾਲ",
    title=f"ਕਿਹੜਾ ਸਾਲ? ਟੈਕਸ ਸਾਲ, ਵਿੱਤੀ ਸਾਲ ਅਤੇ ਮੁਲਾਂਕਣ ਸਾਲ (AY), ਪੰਜਾਬੀ ਵਿੱਚ | {C.SITE_NAME}",
    desc="ਕੋਈ ਤਾਰੀਖ਼ ਜਾਂ ਵਿੱਤੀ ਸਾਲ ਭਰੋ: ਉਹ ਆਮਦਨ ਕਿਸ ਸਾਲ ਦੀ ਹੈ, ਉਸ ਦਾ ਪੁਰਾਣਾ ਮੁਲਾਂਕਣ ਸਾਲ (AY) ਕੀ ਹੈ, ਅਤੇ ਕਿਹੜਾ ਇਨਕਮ ਟੈਕਸ ਐਕਟ ਲਾਗੂ ਹੁੰਦਾ ਹੈ।",
    blurb="ਤਾਰੀਖ਼ ਤੋਂ ਵਿੱਤੀ ਸਾਲ, ਪੁਰਾਣਾ ਮੁਲਾਂਕਣ ਸਾਲ (AY) ਅਤੇ ਲਾਗੂ ਹੋਣ ਵਾਲਾ ਐਕਟ।",
    h1="ਕਿਹੜਾ ਸਾਲ? ਟੈਕਸ ਸਾਲ ਅਤੇ ਮੁਲਾਂਕਣ ਸਾਲ",
    lede="ਜਿਸ ਤਾਰੀਖ਼ ਨੂੰ ਆਮਦਨ ਹੋਈ ਉਹ ਭਰੋ, ਜਾਂ ਕੋਈ ਵਿੱਤੀ ਸਾਲ। ਤੁਹਾਨੂੰ ਦਿਸੇਗਾ ਕਿ ਆਮਦਨ ਕਿਸ ਸਾਲ ਦੀ ਹੈ, ਉਸ ਦਾ ਪੁਰਾਣਾ ਮੁਲਾਂਕਣ ਸਾਲ (assessment year) "
         "ਕੀ ਹੈ ਜੇ ਹੋਵੇ, ਅਤੇ ਕਿਹੜਾ ਐਕਟ ਲਾਗੂ ਹੁੰਦਾ ਹੈ। 1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਸਿਰਫ਼ ਟੈਕਸ ਸਾਲ (tax year) ਦੀ ਗੱਲ ਕਰਦਾ ਹੈ: "
         "ਉਸ ਵਿੱਚ ਮੁਲਾਂਕਣ ਸਾਲ ਨਹੀਂ ਹੈ।",
    small=f"ਵਿੱਤੀ ਸਾਲ 1 ਅਪ੍ਰੈਲ ਤੋਂ 31 ਮਾਰਚ ਤੱਕ ਚੱਲਦਾ ਹੈ। ਇਹ ਪੰਨਾ 2000-01 ਤੋਂ {Y} ਤੱਕ ਦੇ ਸਾਲ ਦੱਸਦਾ ਹੈ। ਸਾਲ ਦੇ ਵਿਚਕਾਰ ਸ਼ੁਰੂ ਹੋਏ ਕਾਰੋਬਾਰ ਦਾ ਪਹਿਲਾ "
          "ਟੈਕਸ ਸਾਲ ਛੋਟਾ ਹੁੰਦਾ ਹੈ, ਪਰ ਨਾਂ ਉਹੀ ਰਹਿੰਦਾ ਹੈ। " + SHORT,
    secs=[("ਨਿਯਮ", [
        "1 ਅਪ੍ਰੈਲ 2025 ਤੋਂ 31 ਮਾਰਚ 2026 ਤੱਕ ਦੀ ਆਮਦਨ: ਵਿੱਤੀ ਸਾਲ 2025-26 (ਪਿਛਲਾ ਸਾਲ, previous year), ਮੁਲਾਂਕਣ ਸਾਲ 2026-27, ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 1961।",
        "1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ 31 ਮਾਰਚ 2027 ਤੱਕ ਦੀ ਆਮਦਨ: ਟੈਕਸ ਸਾਲ 2026-27, ਕੋਈ ਮੁਲਾਂਕਣ ਸਾਲ ਨਹੀਂ, ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025।",
        "1961 ਦੇ ਐਕਟ ਵਿੱਚ ਇੱਕ ਵਿੱਤੀ ਸਾਲ (ਪਿਛਲਾ ਸਾਲ) ਦੀ ਆਮਦਨ 'ਤੇ ਅਗਲੇ ਸਾਲ, ਯਾਨੀ ਮੁਲਾਂਕਣ ਸਾਲ ਵਿੱਚ ਟੈਕਸ ਲੱਗਦਾ ਸੀ: 2025-26 ਦੀ ਆਮਦਨ ਦਾ ਮੁਲਾਂਕਣ ਸਾਲ 2026-27 ਹੈ।",
        "2025 ਦਾ ਐਕਟ ਇਨ੍ਹਾਂ ਦੋਹਾਂ ਸ਼ਬਦਾਂ ਦੀ ਥਾਂ ਟੈਕਸ ਸਾਲ ਰੱਖਦਾ ਹੈ: ਉਹੀ ਵਿੱਤੀ ਸਾਲ ਜਿਸ ਵਿੱਚ ਆਮਦਨ ਹੋਈ। ਇਨਕਮ ਟੈਕਸ ਵਿਭਾਗ ਦੇ FAQ ਮੁਤਾਬਕ "
        "1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋਏ ਸਾਰੇ ਟੈਕਸ ਸਾਲਾਂ 'ਤੇ 1961 ਦੇ ਐਕਟ ਦੀਆਂ ਵਿਵਸਥਾਵਾਂ ਲਾਗੂ ਰਹਿਣਗੀਆਂ।"]),
          ("ਧਿਆਨ ਰੱਖੋ", [
        "2026 ਵਿੱਚ 2025-26 ਦੀ ਆਮਦਨ ਦੀ ਰਿਟਰਨ ਭਰ ਰਹੇ ਹੋ ਤਾਂ 1961 ਦਾ ਐਕਟ ਲਾਗੂ ਹੈ: ਵਿੱਤੀ ਸਾਲ 2025-26, ਮੁਲਾਂਕਣ ਸਾਲ 2026-27।",
        "“ਟੈਕਸ ਸਾਲ 2026-27” ਅਤੇ “AY 2026-27” ਇੱਕ ਨਹੀਂ ਹਨ। AY 2026-27 ਵਿੱਤੀ ਸਾਲ 2025-26 ਦੀ ਆਮਦਨ ਦਾ ਪੁਰਾਣਾ ਨਾਂ ਹੈ; ਟੈਕਸ ਸਾਲ 2026-27 "
        "1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ 31 ਮਾਰਚ 2027 ਤੱਕ ਦੀ ਆਮਦਨ ਹੈ।",
        "ਹਰ ਸਾਲ ਦੀ ਰਿਟਰਨ ਦੀ ਸਮਾਂ-ਹੱਦ ਹੁੰਦੀ ਹੈ: ਪਹਿਲਾਂ ਦੇਰ ਵਾਲੀ (belated) ਅਤੇ ਸੋਧੀ (revised) ਰਿਟਰਨ, ਫਿਰ ਅੱਪਡੇਟ ਰਿਟਰਨ (ITR-U)। "
        "ਇਹ ਲੰਘ ਜਾਣ ਤਾਂ ਉਹ ਸਾਲ ਸਿਰਫ਼ ਨੋਟਿਸ ਜਾਂ ਦੇਰੀ ਮੁਆਫ਼ੀ (condonation) ਨਾਲ ਖੁੱਲ੍ਹਦਾ ਹੈ।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "ਆਮਦਨ ਕਦੋਂ ਹੋਈ?",
    "Look up by": "ਕਿਸ ਨਾਲ ਲੱਭੀਏ", "A date": "ਇੱਕ ਤਾਰੀਖ਼", "A financial year": "ਇੱਕ ਵਿੱਤੀ ਸਾਲ",
    "Date the income was earned": "ਜਿਸ ਤਾਰੀਖ਼ ਨੂੰ ਆਮਦਨ ਹੋਈ",
    "A salary month, a sale date, the day interest was credited": "ਤਨਖਾਹ ਦਾ ਮਹੀਨਾ, ਵਿਕਰੀ ਦੀ ਤਾਰੀਖ਼, ਜਾਂ ਜਿਸ ਦਿਨ ਵਿਆਜ ਖਾਤੇ ਵਿੱਚ ਆਇਆ",
    "Or a financial year": "ਜਾਂ ਕੋਈ ਵਿੱਤੀ ਸਾਲ",
    "Like 2021-22; used when you pick “A financial year”": "ਜਿਵੇਂ 2021-22; ਉਦੋਂ ਕੰਮ ਆਉਂਦਾ ਹੈ ਜਦੋਂ ਤੁਸੀਂ “ਇੱਕ ਵਿੱਤੀ ਸਾਲ” ਚੁਣੋ",
    "Your year": "ਤੁਹਾਡਾ ਸਾਲ",
    "Enter a date or a financial year.": "ਕੋਈ ਤਾਰੀਖ਼ ਜਾਂ ਵਿੱਤੀ ਸਾਲ ਭਰੋ।",
    "Enter a financial year, like 2021-22.": "ਕੋਈ ਵਿੱਤੀ ਸਾਲ ਭਰੋ, ਜਿਵੇਂ 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "ਇਹ ਵਿੱਤੀ ਸਾਲ ਨਹੀਂ ਹੈ। ਇਸ ਨੂੰ 2021-22 ਵਾਂਗ ਲਿਖੋ: ਲਗਾਤਾਰ ਦੋ ਸਾਲ।",
    "Enter the date the income was earned.": "ਜਿਸ ਤਾਰੀਖ਼ ਨੂੰ ਆਮਦਨ ਹੋਈ ਉਹ ਭਰੋ।",
    "That isn’t a real date. Pick it from the calendar.": "ਇਹ ਅਸਲ ਤਾਰੀਖ਼ ਨਹੀਂ ਹੈ। ਕੈਲੰਡਰ ਤੋਂ ਚੁਣੋ।",
    "Date or year": "ਤਾਰੀਖ਼ ਜਾਂ ਸਾਲ", "Year": "ਸਾਲ", "Law": "ਕਾਨੂੰਨ", "Assessment year": "ਮੁਲਾਂਕਣ ਸਾਲ",
    "Financial year (previous year)": "ਵਿੱਤੀ ਸਾਲ (ਪਿਛਲਾ ਸਾਲ)",
    "Income-tax Act, 2025": "ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025", "Income-tax Act, 1961": "ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 1961",
    "None: the 2025 Act dropped the term": "ਕੋਈ ਨਹੀਂ: 2025 ਦੇ ਐਕਟ ਨੇ ਇਹ ਸ਼ਬਦ ਹਟਾ ਦਿੱਤਾ",
    "The belated and revised windows have closed; an updated return may still be open.":
        "ਦੇਰ ਵਾਲੀ (belated) ਅਤੇ ਸੋਧੀ (revised) ਰਿਟਰਨ ਦੀ ਸਮਾਂ-ਹੱਦ ਲੰਘ ਚੁੱਕੀ ਹੈ; ਅੱਪਡੇਟ ਰਿਟਰਨ (updated return) ਹਾਲੇ ਖੁੱਲ੍ਹੀ ਹੋ ਸਕਦੀ ਹੈ।",
}

P = [
    # "Copy result" lines "label: value" (TB.msg translates a whole line, else only the label before ": ")
    (r"^(Date or year|Year|Assessment year|Law|Financial year \(previous year\)): (.+)$", "$1: $2"),
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "ਵਿੱਤੀ ਸਾਲ $1"),
    (r"^Earned on " + D + r"$", "ਆਮਦਨ ਦੀ ਤਾਰੀਖ਼: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "ਟੈਕਸ ਸਾਲ $1: <em>ਹਾਲੇ ਜੋੜਿਆ ਨਹੀਂ ਗਿਆ</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "ਇਹ ਸਾਈਟ ਟੈਕਸ ਸਾਲ $1 ($2 ਤੱਕ) ਤੱਕ ਦੀ ਆਮਦਨ ਦੱਸਦੀ ਹੈ। $3 ਦੀਆਂ ਦਰਾਂ ਅਤੇ ਤਾਰੀਖ਼ਾਂ ਐਲਾਨ ਹੋਣ 'ਤੇ ਜੋੜੀਆਂ ਜਾਣਗੀਆਂ।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "ਵਿੱਤੀ ਸਾਲ $1: <em>ਇਸ ਪੰਨੇ ਦੀ ਹੱਦ ਤੋਂ ਪੁਰਾਣਾ</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "ਇਹ ਪੰਨਾ $1 ਤੱਕ ਪਿੱਛੇ ਜਾਂਦਾ ਹੈ। 1961 ਦੇ ਐਕਟ ਵਿੱਚ ਮੁਲਾਂਕਣ ਸਾਲ ਅਗਲਾ ਸਾਲ ਹੁੰਦਾ ਹੈ: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "ਟੈਕਸ ਸਾਲ <em>$1</em>, ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਤਹਿਤ"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 ਦੇ ਐਕਟ ਵਿੱਚ ਮੁਲਾਂਕਣ ਸਾਲ ਨਹੀਂ ਹੈ: $1 ਤੋਂ $2 ਤੱਕ ਦੀ ਆਮਦਨ ਟੈਕਸ ਸਾਲ $3 ਦੀ ਹੈ, ਅਤੇ ਉਸ ਦੀ ਰਿਟਰਨ 'ਤੇ ਇਹੀ ਨਾਂ ਹੁੰਦਾ ਹੈ।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "ਟੈਕਸ ਸਾਲ $1 ($2 ਤੋਂ $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 ਤੋਂ $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "ਬਹੁਤੇ ਲੋਕਾਂ ਲਈ $1 ਦੀ ਰਿਟਰਨ $2 ਤੱਕ ਭਰਨੀ ਹੈ।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "ਟੈਕਸ ਕੱਢੋ: $1ਇਨਕਮ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ$2, $3ਪੁਰਾਣੀ ਜਾਂ ਨਵੀਂ ਪ੍ਰਣਾਲੀ$4 ਅਤੇ $5ਅਗਾਊਂ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ$6।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "ਵਿੱਤੀ ਸਾਲ $1: <em>ਮੁਲਾਂਕਣ ਸਾਲ $2</em>, ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 1961 ਤਹਿਤ"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਵਿੱਤੀ ਸਾਲ ਦੀ ਆਮਦਨ 'ਤੇ 1961 ਦੇ ਐਕਟ ਤਹਿਤ ਅਗਲੇ ਸਾਲ, ਯਾਨੀ ਮੁਲਾਂਕਣ ਸਾਲ ਵਿੱਚ ਟੈਕਸ ਲੱਗਦਾ ਹੈ। ਉਸ ਦੀ ਰਿਟਰਨ ਅਤੇ ਨੋਟਿਸ ਵਿੱਚ AY $1 ਲਿਖਿਆ ਹੁੰਦਾ ਹੈ, ਭਾਵੇਂ ਉਹ 1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਬਾਅਦ ਭਰੇ ਜਾਂ ਭੇਜੇ ਜਾਣ।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 ਦੀ ਦੇਰ ਵਾਲੀ (belated) ਰਿਟਰਨ $1 ਤੱਕ ਭਰੀ ਜਾ ਸਕਦੀ ਹੈ; ਭਰੀ ਹੋਈ ਰਿਟਰਨ ਨੂੰ $2 ਤੱਕ ਸੋਧਿਆ (revise) ਜਾ ਸਕਦਾ ਹੈ।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "ਦੇਰ ਵਾਲੀ (belated) ਰਿਟਰਨ ਦੀ ਸਮਾਂ-ਹੱਦ $1 ਨੂੰ ਲੰਘ ਗਈ; ਭਰੀ ਹੋਈ ਰਿਟਰਨ ਨੂੰ $2 ਤੱਕ ਸੋਧਿਆ (revise) ਜਾ ਸਕਦਾ ਹੈ।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "ਵੇਖੋ: $1ਅੱਜ 2025-26 ਲਈ ਤੁਹਾਡੇ ਵਿਕਲਪ$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 ਦੀ ਦੇਰ ਵਾਲੀ (belated) ਅਤੇ ਸੋਧੀ (revised) ਰਿਟਰਨ ਦੀ ਸਮਾਂ-ਹੱਦ ਲੰਘ ਚੁੱਕੀ ਹੈ। ਅੱਪਡੇਟ ਰਿਟਰਨ (ITR-U) $2 ਤੱਕ ਖੁੱਲ੍ਹੀ ਹੈ, ਵਾਧੂ ਟੈਕਸ ਨਾਲ।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 ਦੀ ਰਿਟਰਨ ਭਰਨ ਜਾਂ ਬਦਲਣ ਦੀਆਂ ਸਾਰੀਆਂ ਸਮਾਂ-ਹੱਦਾਂ ਲੰਘ ਚੁੱਕੀਆਂ ਹਨ: ਦੇਰ ਵਾਲੀ, ਸੋਧੀ ਅਤੇ ਅੱਪਡੇਟ (ITR-U, ਜੋ $2 ਤੱਕ ਖੁੱਲ੍ਹੀ ਸੀ)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 ਦੀ ਰਿਟਰਨ ਭਰਨ ਜਾਂ ਬਦਲਣ ਦੀਆਂ ਸਾਰੀਆਂ ਸਮਾਂ-ਹੱਦਾਂ ਲੰਘ ਚੁੱਕੀਆਂ ਹਨ: ਦੇਰ ਵਾਲੀ, ਸੋਧੀ ਅਤੇ ਅੱਪਡੇਟ ਰਿਟਰਨ।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "ਵੇਖੋ: $1ਸੋਧੀ ਰਿਟਰਨ ਜਾਂਚ$2 ਅਤੇ $3ਅੱਪਡੇਟ ਰਿਟਰਨ ਕੈਲਕੁਲੇਟਰ$4।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "ਇਸ ਸਾਲ ਦੇ ਕਿਸੇ ਨੋਟਿਸ ਲਈ $1ਨੋਟਿਸ ਦੀ ਵਿਆਖਿਆ$2 ਵੇਖੋ।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 ਦੀ ਸਥਿਤੀ ਮੁਤਾਬਕ। ਇਹ ਜਾਣਕਾਰੀ ਹੈ, ਸਲਾਹ ਨਹੀਂ।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "ਵਿੱਤੀ ਸਾਲ $1 ਦਾ ਮੁਲਾਂਕਣ ਸਾਲ $2 ਹੈ (ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 ਤੋਂ ਦੀ ਆਮਦਨ ਟੈਕਸ ਸਾਲ $2 ਦੀ ਹੈ (ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025, ਕੋਈ ਮੁਲਾਂਕਣ ਸਾਲ ਨਹੀਂ)।"),
]
