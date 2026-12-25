"""Punjabi page pa/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="ਬਕਾਇਆ ਕਿਰਾਏ 'ਤੇ ਟੈਕਸ".format(P=_P, K=_K),
    title="ਬਕਾਇਆ ਕਿਰਾਏ 'ਤੇ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ (ਧਾਰਾ 23, ਪੁਰਾਣੀ 25A), ਪੰਜਾਬੀ ਵਿੱਚ".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="ਕਿਰਾਏਦਾਰ ਤੋਂ ਪੁਰਾਣਾ ਬਕਾਇਆ ਕਿਰਾਇਆ ਜਾਂ ਡੁੱਬਿਆ ਕਿਰਾਇਆ ਵਾਪਸ ਮਿਲਿਆ? ਸਿੱਧੀ {P} ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ ਟੈਕਸਯੋਗ {K} ਹਿੱਸਾ ਅਤੇ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਵਾਧੂ ਟੈਕਸ ਵੇਖੋ।".format(P=_P, K=_K),
    blurb="ਪੁਰਾਣਾ ਬਕਾਇਆ ਜਾਂ ਡੁੱਬਿਆ ਕਿਰਾਇਆ ਵਾਪਸ ਮਿਲਿਆ? {P} ਘਟਾ ਕੇ ਟੈਕਸਯੋਗ ਹਿੱਸਾ ਅਤੇ ਹਰ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਵਾਧੂ ਟੈਕਸ ਵੇਖੋ।".format(P=_P, K=_K),
    h1="ਬਕਾਇਆ ਕਿਰਾਏ 'ਤੇ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ".format(P=_P, K=_K),
    lede="ਉਹਨਾਂ ਮਕਾਨ ਮਾਲਕਾਂ ਲਈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਪੁਰਾਣਾ ਕਿਰਾਇਆ ਦੇਰ ਨਾਲ ਮਿਲਦਾ ਹੈ: ਕਿਰਾਇਆ ਵਧਣ ਜਾਂ ਝਗੜੇ ਤੋਂ ਬਾਅਦ ਦਾ ਬਕਾਇਆ, ਜਾਂ ਡੁੱਬਿਆ ਮੰਨ ਕੇ ਛੱਡਿਆ ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਵਸੂਲ ਹੋਇਆ ਕਿਰਾਇਆ। ਰਕਮ ਅਤੇ ਆਪਣੀ ਹੋਰ ਆਮਦਨ ਭਰੋ, ਅਤੇ ਵੇਖੋ ਕਿ ਕਿੰਨੇ 'ਤੇ ਟੈਕਸ ਲੱਗੇਗਾ ਅਤੇ ਹਰ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਕਿੰਨਾ ਵਾਧੂ ਟੈਕਸ ਬਣੇਗਾ।".format(P=_P, K=_K),
    small="ਜਿਸ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਪੈਸਾ ਮਿਲਿਆ ਉਸੇ ਸਾਲ ਇਸ ਰਕਮ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ, ਘਰੇਲੂ ਜਾਇਦਾਦ ਤੋਂ ਆਮਦਨ ਵਜੋਂ, ਸਿੱਧੀ {P} ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ (ਧਾਰਾ 23)। ਵਾਧੂ ਟੈਕਸ ਇਸ ਰਕਮ ਸਮੇਤ ਅਤੇ ਬਿਨਾਂ ਤੁਹਾਡੇ ਟੈਕਸ ਦਾ ਫ਼ਰਕ ਹੈ, ਰਿਬੇਟ, ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ ਸਮੇਤ।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("ਹਿਸਾਬ ਕਿਵੇਂ ਹੁੰਦਾ ਹੈ", [
            "ਬਕਾਇਆ ਕਿਰਾਇਆ, ਜਾਂ ਬਾਅਦ ਵਿੱਚ ਵਸੂਲ ਹੋਇਆ ਡੁੱਬਿਆ ਕਿਰਾਇਆ, ਉਸ ਟੈਕਸ ਸਾਲ ਦੀ ਆਮਦਨ ਹੈ ਜਿਸ ਵਿੱਚ ਪੈਸਾ ਮਿਲਿਆ, ਨਾ ਕਿ ਉਸ ਸਾਲ ਦੀ ਜਿਸ ਦਾ ਕਿਰਾਇਆ ਸੀ (ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 23(1), ਪੁਰਾਣੀ 25A)।".format(P=_P, K=_K),
            "ਬਿਨਾਂ ਕਿਸੇ ਬਿੱਲ ਦੇ {P} ਘਟਦਾ ਹੈ (ਧਾਰਾ 23(3)); ਹੋਰ ਕੁਝ ਨਹੀਂ ਘਟਦਾ, ਨਾ ਕਰਜ਼ੇ ਦਾ ਵਿਆਜ, ਨਾ ਨਗਰ ਨਿਗਮ ਟੈਕਸ। ਬਾਕੀ {K} 'ਤੇ ਤੁਹਾਡੀਆਂ ਸਲੈਬ ਦਰਾਂ ਨਾਲ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।".format(P=_P, K=_K),
            "ਜਾਇਦਾਦ ਹੁਣ ਤੁਹਾਡੀ ਨਾ ਹੋਵੇ ਤਾਂ ਵੀ ਟੈਕਸ ਤੁਹਾਡੇ 'ਤੇ ਹੀ ਹੈ (ਧਾਰਾ 23(2))। {P} ਕਟੌਤੀ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਵੀ ਮਿਲਦੀ ਹੈ: ਧਾਰਾ 202(2) ਇਸ ਨੂੰ ਨਹੀਂ ਹਟਾਉਂਦੀ।".format(P=_P, K=_K),
        ]),
        ("ਇਹ ਜਾਂਚੋ", [
            "ਨਾ ਮਿਲਿਆ ਕਿਰਾਇਆ ਉਸ ਸਾਲ ਦੀ ਆਮਦਨ ਤੋਂ ਤਾਂ ਹੀ ਬਾਹਰ ਰਹਿੰਦਾ ਹੈ ਜੇ ਆਮਦਨ ਕਰ ਨਿਯਮ, 2026 ਦੇ ਨਿਯਮ 21 ਦੀਆਂ ਸ਼ਰਤਾਂ ਪੂਰੀਆਂ ਹੋਣ: ਸੱਚੀ ਕਿਰਾਏਦਾਰੀ, ਕਿਰਾਏਦਾਰ ਨੇ ਥਾਂ ਖ਼ਾਲੀ ਕਰ ਦਿੱਤੀ ਜਾਂ ਖ਼ਾਲੀ ਕਰਵਾਉਣ ਲਈ ਕਦਮ ਚੁੱਕੇ ਗਏ, ਅਤੇ ਵਸੂਲੀ ਲਈ ਕਾਨੂੰਨੀ ਕਦਮ ਚੁੱਕੇ ਗਏ ਜਾਂ ਉਹ ਬੇਕਾਰ ਹਨ। ਜਿਸ ਕਿਰਾਏ 'ਤੇ ਉਦੋਂ ਟੈਕਸ ਲੱਗ ਚੁੱਕਾ, ਉਸ ਨੂੰ ਮੁੜ ਨਾ ਗਿਣੋ।".format(P=_P, K=_K),
            "ਇਹ ਰਕਮ ਰਿਟਰਨ ਦੇ Schedule HP ਵਿੱਚ ਵਿਖਾਓ, ਅਤੇ ਕਿਰਾਏਦਾਰ ਦੇ ਭੁਗਤਾਨ ਦੇ ਰਿਕਾਰਡ ਅਤੇ ਅਦਾਲਤ ਜਾਂ ਸਮਝੌਤੇ ਦੇ ਕਾਗ਼ਜ਼ ਸੰਭਾਲ ਕੇ ਰੱਖੋ।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "ਦੇਰ ਨਾਲ ਮਿਲਿਆ ਕਿਰਾਇਆ",
    "Arrears of rent received":
        "ਮਿਲਿਆ ਬਕਾਇਆ ਕਿਰਾਇਆ",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "ਪਿਛਲੇ ਸਮੇਂ ਦਾ ਕਿਰਾਇਆ ਜੋ ਕਿਰਾਏਦਾਰ ਨੇ ਦੇਰ ਨਾਲ ਦਿੱਤਾ, ਜਿਵੇਂ ਕਿਰਾਇਆ ਵਧਣ ਤੋਂ ਬਾਅਦ ਦਾ ਬਕਾਇਆ",
    "Unpaid rent recovered":
        "ਵਸੂਲ ਹੋਇਆ ਡੁੱਬਿਆ ਕਿਰਾਇਆ",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "ਉਹ ਕਿਰਾਇਆ ਜੋ ਕਿਸੇ ਪਿਛਲੇ ਸਾਲ ਦੀ ਆਮਦਨ ਤੋਂ ਡੁੱਬਿਆ ਮੰਨ ਕੇ ਛੱਡਿਆ ਸੀ ਅਤੇ ਹੁਣ ਵਾਪਸ ਮਿਲਿਆ",
    "Do you still own the property?":
        "ਕੀ ਜਾਇਦਾਦ ਅਜੇ ਵੀ ਤੁਹਾਡੀ ਹੈ?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "ਵੇਚ ਦਿੱਤੀ ਜਾਂ ਤੋਹਫ਼ੇ ਵਿੱਚ ਦੇ ਦਿੱਤੀ? ਫਿਰ ਵੀ ਇਸ ਰਕਮ 'ਤੇ ਟੈਕਸ ਤੁਹਾਡੇ 'ਤੇ ਹੀ ਲੱਗੇਗਾ।",
    "Tax on rent received late":
        "ਦੇਰ ਨਾਲ ਮਿਲੇ ਕਿਰਾਏ 'ਤੇ ਟੈਕਸ",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "ਟੈਕਸ ਵੇਖਣ ਲਈ ਮਿਲਿਆ ਬਕਾਇਆ ਜਾਂ ਡੁੱਬਿਆ ਕਿਰਾਇਆ ਭਰੋ।",
    "Tax on this year’s rent":
        "ਇਸ ਸਾਲ ਦੇ ਕਿਰਾਏ 'ਤੇ ਟੈਕਸ",
    "With this rent, your tax for the year is the same in both regimes.":
        "ਇਸ ਕਿਰਾਏ ਸਮੇਤ, ਸਾਲ ਦਾ ਤੁਹਾਡਾ ਟੈਕਸ ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਬਰਾਬਰ ਹੈ।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "ਜਾਇਦਾਦ ਹੁਣ ਤੁਹਾਡੀ ਨਹੀਂ, ਫਿਰ ਵੀ ਇਹ ਰਕਮ ਤੁਹਾਡੀ ਹੀ ਆਮਦਨ ਹੈ (ਧਾਰਾ 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "ਇਸ ਰਕਮ ਵਿੱਚੋਂ ਹੋਰ ਕੁਝ ਨਹੀਂ ਘਟਦਾ: ਨਾ ਕਰਜ਼ੇ ਦਾ ਵਿਆਜ, ਨਾ ਨਗਰ ਨਿਗਮ ਟੈਕਸ।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "ਡੁੱਬਿਆ ਕਿਰਾਇਆ ਇੱਥੇ ਤਾਂ ਹੀ ਗਿਣੋ ਜੇ ਉਹ ਨਿਯਮ 21 ਅਧੀਨ ਕਿਸੇ ਪਿਛਲੇ ਸਾਲ ਦੀ ਆਮਦਨ ਤੋਂ ਬਾਹਰ ਰੱਖਿਆ ਗਿਆ ਸੀ। ਜੇ ਉਦੋਂ ਉਸ 'ਤੇ ਟੈਕਸ ਲੱਗ ਚੁੱਕਾ ਸੀ, ਤਾਂ ਮੁੜ ਨਾ ਗਿਣੋ।",
    "Received":
        "ਮਿਲਿਆ",
    "Arrears and unpaid rent recovered":
        "ਬਕਾਇਆ ਅਤੇ ਵਸੂਲ ਹੋਇਆ ਡੁੱਬਿਆ ਕਿਰਾਇਆ",
    "Section 23(3), no bills needed":
        "ਧਾਰਾ 23(3), ਬਿੱਲ ਦੀ ਲੋੜ ਨਹੀਂ",
    "Taxed as income from house property":
        "ਘਰੇਲੂ ਜਾਇਦਾਦ ਤੋਂ ਆਮਦਨ ਵਜੋਂ ਟੈਕਸਯੋਗ",
    "Extra tax, new regime":
        "ਵਾਧੂ ਟੈਕਸ, ਨਵੀਂ ਪ੍ਰਣਾਲੀ",
    "Extra tax, old regime":
        "ਵਾਧੂ ਟੈਕਸ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ",
    "Without this rent":
        "ਇਸ ਕਿਰਾਏ ਤੋਂ ਬਿਨਾਂ",
    "With this rent":
        "ਇਸ ਕਿਰਾਏ ਸਮੇਤ",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 ਘਟਾਓ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "ਘਰੇਲੂ ਜਾਇਦਾਦ ਤੋਂ ਆਮਦਨ ਵਜੋਂ ਟੈਕਸਯੋਗ: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "ਟੈਕਸ ਸਾਲ $2 ਵਿੱਚ $1 ਮਿਲੇ, $3 ਘਟਾ ਕੇ (ਧਾਰਾ 23(3))। ਵਾਧੂ ਟੈਕਸ: ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ $4, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "ਇਸ ਕਿਰਾਏ ਸਮੇਤ, ਸਾਲ ਦਾ ਤੁਹਾਡਾ ਟੈਕਸ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ $1 ਘੱਟ ਹੈ।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "ਇਸ ਕਿਰਾਏ ਸਮੇਤ, ਸਾਲ ਦਾ ਤੁਹਾਡਾ ਟੈਕਸ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ $1 ਘੱਟ ਹੈ।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 23 ਇਸ ਰਕਮ 'ਤੇ ਉਸ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਟੈਕਸ ਲਾਉਂਦੀ ਹੈ ਜਿਸ ਵਿੱਚ ਇਹ ਮਿਲੀ, ਘਰੇਲੂ ਜਾਇਦਾਦ ਤੋਂ ਆਮਦਨ ਵਜੋਂ, ਸਿੱਧੀ $1 ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 23 ਇਸ ਰਕਮ 'ਤੇ ਉਸ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਟੈਕਸ ਲਾਉਂਦੀ ਹੈ ਜਿਸ ਵਿੱਚ ਇਹ ਮਿਲੀ, ਘਰੇਲੂ ਜਾਇਦਾਦ ਤੋਂ ਆਮਦਨ ਵਜੋਂ, ਸਿੱਧੀ $1 ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ। 2026-27 ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਟੈਕਸ ਸਾਲ ਲਈ ਇਹੀ ਨਿਯਮ ਆਮਦਨ ਕਰ ਐਕਟ, 1961 ਦੀ ਧਾਰਾ 25A ਵਿੱਚ ਹੈ।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "ਟੈਕਸ ਸਾਲ $1 ਦੀ ਤੁਹਾਡੀ ਆਮਦਨ ਵਿੱਚ ਜੋੜਿਆ"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "ਇਸ ਸਮੇਤ ਟੈਕਸ $1, ਬਿਨਾਂ $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "ਦੇਰ ਨਾਲ ਮਿਲਿਆ ਕਿਰਾਇਆ $1, ਟੈਕਸ ਸਾਲ $2: $4 ਘਟਾ ਕੇ $3 'ਤੇ ਟੈਕਸ। ਵਾਧੂ ਟੈਕਸ $5 (ਨਵੀਂ ਪ੍ਰਣਾਲੀ), $6 (ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ)।"),
]
