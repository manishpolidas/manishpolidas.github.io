"""Punjabi page pa/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>ਵਿਰਾਸਤ ਜਾਂ ਤੋਹਫ਼ਾ।</b> ਤੁਹਾਡੀ ਲਾਗਤ ਉਹ ਹੈ ਜੋ ਪਿਛਲੇ ਮਾਲਕ ਨੇ ਦਿੱਤੀ ਸੀ, ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਰੱਖਣ ਦਾ ਸਮਾਂ ਤੁਹਾਡਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ "
           "(ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025, ਧਾਰਾ 73(1), ਸਾਰਣੀ ਲੜੀ 1; ਧਾਰਾਵਾਂ 2(101)(c) ਅਤੇ 90(9)-(10); ਪੁਰਾਣੀਆਂ ਧਾਰਾਵਾਂ 49(1) ਅਤੇ 2(42A))। "
           "31 ਜਨਵਰੀ 2018 ਦਾ ਨਿਯਮ ਪਿਛਲੇ ਮਾਲਕ ਦੀ ਖ਼ਰੀਦ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਲੱਗਦਾ ਹੈ।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on pa/<slug>/ only advance-tax-calculator has a Punjabi page, so the other two go up a level.
_NEXT_HI = ("<b>ਅੱਗੇ ਕੀ ਕਰੀਏ:</b> <a href=\"../advance-tax-calculator/\">ਲਾਭ 'ਤੇ ਅਗਾਊਂ ਟੈਕਸ ਲੱਗ ਸਕਦਾ ਹੈ</a> · "
            "<a hreflang=\"en-IN\" href=\"../../which-itr-form/\">ਕਿਹੜਾ ITR ਫ਼ਾਰਮ? (ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ, ਜਾਂ ₹1.25 ਲੱਖ ਤੋਂ ਉੱਪਰ ਦਾ ਲੰਮੇ ਸਮੇਂ ਦਾ ਲਾਭ, ਹੋਵੇ ਤਾਂ ਆਮ ਤੌਰ 'ਤੇ ITR-2)</a> · "
            "<a hreflang=\"en-IN\" href=\"../../capital-gains-statement-analyser/\">ਬ੍ਰੋਕਰ ਦੀ ਸਟੇਟਮੈਂਟ ਹੈ?</a>")

PAGE = dict(
    name="ਸ਼ੇਅਰ ਪੂੰਜੀ ਲਾਭ (capital gains) ਕੈਲਕੁਲੇਟਰ",
    title=f"ਸ਼ੇਅਰ ਪੂੰਜੀ ਲਾਭ ਕੈਲਕੁਲੇਟਰ: STCG, LTCG, ₹1.25 ਲੱਖ ਦੀ ਛੋਟ, ਪੰਜਾਬੀ ਵਿੱਚ, {Y} | {C.SITE_NAME}",
    desc="ਵੇਚੇ ਗਏ ਸ਼ੇਅਰ ਭਰੋ: ਹਰ ਵਿਕਰੀ 'ਤੇ ਲਾਭ ਜਾਂ ਘਾਟਾ, ਥੋੜ੍ਹੇ ਜਾਂ ਲੰਮੇ ਸਮੇਂ ਦਾ, ₹1.25 ਲੱਖ ਦੀ ਟੈਕਸ-ਮੁਕਤ ਹੱਦ, 2018 ਦਾ ਲਾਗਤ ਨਿਯਮ "
         "ਅਤੇ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਦੇ ਉੱਪਰ ਲੱਗਣ ਵਾਲਾ ਟੈਕਸ।",
    blurb="ਵੇਚੇ ਗਏ ਸ਼ੇਅਰਾਂ 'ਤੇ ਲਾਭ ਜਾਂ ਘਾਟਾ, ਥੋੜ੍ਹੇ ਜਾਂ ਲੰਮੇ ਸਮੇਂ ਦਾ, ₹1.25 ਲੱਖ ਦੀ ਛੋਟ ਅਤੇ ਟੈਕਸ।",
    h1="ਸ਼ੇਅਰ ਪੂੰਜੀ ਲਾਭ (capital gains) ਕੈਲਕੁਲੇਟਰ",
    lede="ਆਪਣੇ ਵੇਚੇ ਹੋਏ ਸ਼ੇਅਰ ਭਰੋ: ਕਦੋਂ ਖ਼ਰੀਦੇ ਅਤੇ ਕਦੋਂ ਵੇਚੇ, ਕਿੰਨੇ, ਅਤੇ ਦੋਵੇਂ ਭਾਅ। ਤੁਹਾਨੂੰ ਹਰ ਵਿਕਰੀ 'ਤੇ ਲਾਭ ਜਾਂ ਘਾਟਾ ਮਿਲੇਗਾ, ਉਹ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਹੈ ਜਾਂ "
         "ਲੰਮੇ ਸਮੇਂ ਦਾ, ਉਸ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਟੈਕਸ-ਮੁਕਤ ਹੈ, ਅਤੇ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਦੇ ਉੱਪਰ ਉਸ 'ਤੇ ਕਿੰਨਾ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।",
    small="ਇਹ ਮੰਨ ਕੇ ਚੱਲਿਆ ਗਿਆ ਹੈ ਕਿ ਸ਼ੇਅਰ ਭਾਰਤੀ ਐਕਸਚੇਂਜ 'ਤੇ STT ਭਰ ਕੇ ਵੇਚੇ ਗਏ, ਤੁਸੀਂ ਉਨ੍ਹਾਂ ਨੂੰ ਨਿਵੇਸ਼ਕ ਵਾਂਗ ਰੱਖਦੇ ਹੋ, ਟ੍ਰੇਡਰ ਵਾਂਗ ਨਹੀਂ, ਅਤੇ ਤੁਹਾਡੀ ਸਾਰੀ "
          "ਵਿਕਰੀ ਇੱਕੋ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਹੈ। ਦਰਾਂ 23 ਜੁਲਾਈ 2024 ਤੋਂ ਹੋਈ ਵਿਕਰੀ ਲਈ ਹਨ। " + SHORT,
    secs=[("ਸ਼ੇਅਰਾਂ 'ਤੇ ਟੈਕਸ ਕਿਵੇਂ ਨਿਕਲਦਾ ਹੈ", [
        "ਲਾਭ: ਵਿਕਰੀ ਦੀ ਰਕਮ, ਘਟਾਓ ਵੇਚਣ ਦੀ ਬ੍ਰੋਕਰੇਜ ਅਤੇ ਹੋਰ ਖ਼ਰਚੇ, ਘਟਾਓ ਸ਼ੇਅਰਾਂ ਦੀ ਲਾਗਤ (ਖ਼ਰੀਦਣ ਦੇ ਖ਼ਰਚਿਆਂ ਸਮੇਤ)। STT ਨਹੀਂ ਘਟਦਾ।",
        "ਕਿੰਨੇ ਮਹੀਨੇ ਰੱਖੇ: ਸੂਚੀਬੱਧ (listed) ਸ਼ੇਅਰ 12 ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਰੱਖੋ ਤਾਂ ਲੰਮੇ ਸਮੇਂ ਦੇ, ਗ਼ੈਰ-ਸੂਚੀਬੱਧ (unlisted) 24 ਮਹੀਨੇ ਤੋਂ ਵੱਧ। "
        "ਮਿਆਦ ਦੇ ਬਿਲਕੁਲ ਆਖ਼ਰੀ ਦਿਨ ਦੀ ਵਿਕਰੀ ਹਾਲੇ ਵੀ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੀ ਹੈ।",
        "2018 ਦਾ ਨਿਯਮ: 1 ਫ਼ਰਵਰੀ 2018 ਤੋਂ ਪਹਿਲਾਂ ਖ਼ਰੀਦੇ ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਦੀ ਲਾਗਤ, ਤੁਹਾਡੇ ਦਿੱਤੇ ਭਾਅ ਅਤੇ (31 ਜਨਵਰੀ 2018 ਦੇ ਭਾਅ ਅਤੇ ਵਿਕਰੀ ਦੇ ਭਾਅ ਵਿੱਚੋਂ ਘੱਟ) "
        "ਵਿੱਚੋਂ ਜੋ ਵੱਧ ਹੋਵੇ, ਉਹ ਮੰਨੀ ਜਾਂਦੀ ਹੈ।",
        "ਘਾਟਾ ਸਮਾਯੋਜਨ: ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਕਿਸੇ ਵੀ ਲਾਭ ਤੋਂ ਘਟਦਾ ਹੈ, ਲੰਮੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਸਿਰਫ਼ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਤੋਂ। ਬਚਿਆ ਘਾਟਾ 8 ਸਾਲ ਅੱਗੇ ਜਾਂਦਾ ਹੈ, ਜੇ ਰਿਟਰਨ ਸਮੇਂ ਸਿਰ ਭਰੀ ਹੋਵੇ।",
        "₹1.25 ਲੱਖ ਦੀ ਛੋਟ: ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਦੇ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਦੇ ਪਹਿਲੇ ₹1,25,000 ਹਰ ਸਾਲ ਟੈਕਸ-ਮੁਕਤ ਹਨ। ਇਹ ਸਾਲ ਭਰ ਦੀ ਸਾਰੀ ਵਿਕਰੀ ਅਤੇ ਫ਼ੰਡਾਂ ਲਈ ਇੱਕੋ ਹੱਦ ਹੈ।",
        "ਟੈਕਸ: ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਦਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ 20%, ਲੰਮੇ ਸਮੇਂ ਦਾ 12.5%। ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਦਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ ਤੁਹਾਡੀ ਆਮਦਨ ਵਿੱਚ ਜੁੜ ਕੇ ਸਲੈਬ ਦਰ 'ਤੇ। "
        "ਫਿਰ ਸਰਚਾਰਜ (surcharge), ਇਨ੍ਹਾਂ ਲਾਭਾਂ 'ਤੇ 15% ਤੱਕ ਸੀਮਤ, ਅਤੇ 4% ਸੈੱਸ (cess)।"]),
          ("ਧਿਆਨ ਰੱਖੋ", [
        "₹1.25 ਲੱਖ, 2018 ਦਾ ਨਿਯਮ ਅਤੇ ਸਰਚਾਰਜ ਦੀ 15% ਹੱਦ ਪੁਰਾਣੀ ਅਤੇ ਨਵੀਂ, ਦੋਹਾਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿੱਚ ਇੱਕੋ ਜਿਹੇ ਹਨ। ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ 87A ਦੀ ਛੋਟ (rebate) "
        "ਇਨ੍ਹਾਂ ਲਾਭਾਂ ਦਾ ਟੈਕਸ ਨਹੀਂ ਘਟਾਉਂਦੀ।",
        "ਨਿਵਾਸੀ ਦੀ ਹੋਰ ਆਮਦਨ ਮੂਲ ਛੋਟ ਹੱਦ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਤਾਂ ਬਚਿਆ ਹਿੱਸਾ ਪਹਿਲਾਂ ਲਾਭ ਤੋਂ ਘਟਦਾ ਹੈ।",
        "ਡੀਮੈਟ ਖਾਤੇ ਦੇ ਸ਼ੇਅਰ ਉਸੇ ਕ੍ਰਮ ਵਿੱਚ ਵਿਕੇ ਮੰਨੇ ਜਾਂਦੇ ਹਨ ਜਿਸ ਵਿੱਚ ਖ਼ਰੀਦੇ ਗਏ (ਪਹਿਲਾਂ ਆਇਆ, ਪਹਿਲਾਂ ਗਿਆ)। ਕਈ ਦਿਨ ਖ਼ਰੀਦੇ ਹੋਣ ਤਾਂ ਹਰ ਖੇਪ ਦੀ ਵੱਖਰੀ ਕਤਾਰ ਭਰੋ।",
        "ਵਿਰਾਸਤ ਜਾਂ ਤੋਹਫ਼ੇ ਵਿੱਚ ਮਿਲੇ ਸ਼ੇਅਰ: ਪਿਛਲੇ ਮਾਲਕ ਦੀ ਲਾਗਤ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਰੱਖਣ ਦਾ ਸਮਾਂ ਤੁਹਾਡਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ।",
        "ਇੰਟ੍ਰਾਡੇ ਅਤੇ F&O ਦੇ ਸੌਦੇ ਕਾਰੋਬਾਰ ਦੀ ਆਮਦਨ ਹਨ, ਪੂੰਜੀ ਲਾਭ ਨਹੀਂ। 2026-27 ਤੋਂ ਕੰਪਨੀ ਦਾ ਬਾਇਬੈਕ (buyback) ਵੀ ਪੂੰਜੀ ਲਾਭ ਹੈ: ਉਸ ਨੂੰ ਬਾਇਬੈਕ ਦੇ ਭਾਅ 'ਤੇ ਵਿਕਰੀ ਵਾਂਗ ਭਰੋ।"])])

W = {
    "Jan": "ਜਨਵਰੀ", "Feb": "ਫ਼ਰਵਰੀ", "Mar": "ਮਾਰਚ", "Apr": "ਅਪ੍ਰੈਲ", "Jun": "ਜੂਨ", "Jul": "ਜੁਲਾਈ", "Aug": "ਅਗਸਤ",
    "Sep": "ਸਤੰਬਰ", "Oct": "ਅਕਤੂਬਰ", "Nov": "ਨਵੰਬਰ", "Dec": "ਦਸੰਬਰ",
    "the purchase date": "ਖ਼ਰੀਦ ਦੀ ਤਾਰੀਖ਼", "the sale date": "ਵਿਕਰੀ ਦੀ ਤਾਰੀਖ਼", "the quantity": "ਗਿਣਤੀ",
    "the buy price": "ਖ਼ਰੀਦ ਦਾ ਭਾਅ", "the sell price": "ਵਿਕਰੀ ਦਾ ਭਾਅ",
    "long-term, 12.5% over ₹1.25 lakh": "ਲੰਮੇ ਸਮੇਂ ਦਾ, ₹1.25 ਲੱਖ ਤੋਂ ਉੱਪਰ 12.5%", "short-term, 20%": "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ, 20%",
    "long-term, 12.5%": "ਲੰਮੇ ਸਮੇਂ ਦਾ, 12.5%", "short-term, slab rate": "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ, ਸਲੈਬ ਦਰ",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "ਸ਼ੇਅਰ ਕਿਵੇਂ ਮਿਲੇ",
    "Did you buy the shares you sold, or inherit them?": "ਵੇਚੇ ਗਏ ਸ਼ੇਅਰ ਤੁਸੀਂ ਖ਼ਰੀਦੇ ਸਨ, ਜਾਂ ਵਿਰਾਸਤ ਵਿੱਚ ਮਿਲੇ?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>ਖ਼ਰੀਦੇ ਸਨ</b>: ਆਪਣੀ ਖ਼ਰੀਦ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਭਾਅ ਭਰੋ। <b>ਵਿਰਾਸਤ, ਤੋਹਫ਼ੇ ਜਾਂ ਵਸੀਅਤ ਤੋਂ ਮਿਲੇ</b>: ਪਿਛਲੇ ਮਾਲਕ ਦੀ ਖ਼ਰੀਦ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਲਾਗਤ ਭਰੋ, "
        "ਕਿਉਂਕਿ ਉਨ੍ਹਾਂ ਦੇ ਰੱਖਣ ਦਾ ਸਮਾਂ ਅਤੇ ਲਾਗਤ ਤੁਹਾਡੇ ਗਿਣੇ ਜਾਂਦੇ ਹਨ।",
    "Bought them": "ਖ਼ਰੀਦੇ ਸਨ", "Inherited, or got by gift or will": "ਵਿਰਾਸਤ, ਤੋਹਫ਼ੇ ਜਾਂ ਵਸੀਅਤ ਤੋਂ ਮਿਲੇ",
    "Your sales": "ਤੁਹਾਡੀ ਵਿਕਰੀ", "Sale": "ਵਿਕਰੀ",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "ਵੇਚੀ ਗਈ ਹਰ ਖ਼ਰੀਦ ਦੀ ਇੱਕ ਕਤਾਰ। ਵੱਖ-ਵੱਖ ਦਿਨ ਖ਼ਰੀਦੇ ਸ਼ੇਅਰ ਵੇਚੇ? ਹਰ ਦਿਨ ਦੀ ਇੱਕ ਕਤਾਰ ਜੋੜੋ।",
    "Share name": "ਸ਼ੇਅਰ ਦਾ ਨਾਂ", "Optional, to tell the sales apart": "ਚੋਣਵਾਂ, ਵਿਕਰੀ ਨੂੰ ਵੱਖਰਾ ਪਛਾਣਨ ਲਈ",
    "Kind of share": "ਸ਼ੇਅਰ ਦੀ ਕਿਸਮ", "Listed share, bought and sold on an exchange": "ਸੂਚੀਬੱਧ (listed) ਸ਼ੇਅਰ, ਐਕਸਚੇਂਜ 'ਤੇ ਖ਼ਰੀਦਿਆ ਅਤੇ ਵੇਚਿਆ",
    "Listed share, STT not paid when you bought it": "ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ, ਖ਼ਰੀਦਣ ਵੇਲੇ STT ਨਹੀਂ ਭਰਿਆ", "Unlisted share": "ਗ਼ੈਰ-ਸੂਚੀਬੱਧ (unlisted) ਸ਼ੇਅਰ",
    "Bought on": "ਖ਼ਰੀਦਣ ਦੀ ਤਾਰੀਖ਼", "Sold on": "ਵੇਚਣ ਦੀ ਤਾਰੀਖ਼", "Quantity": "ਗਿਣਤੀ", "Number of shares sold": "ਵੇਚੇ ਗਏ ਸ਼ੇਅਰਾਂ ਦੀ ਗਿਣਤੀ",
    "Buy price a share": "ਹਰ ਸ਼ੇਅਰ ਦਾ ਖ਼ਰੀਦ ਭਾਅ", "₹, without charges. 0 for bonus shares.": "₹, ਖ਼ਰਚਿਆਂ ਤੋਂ ਬਿਨਾਂ। ਬੋਨਸ ਸ਼ੇਅਰਾਂ ਲਈ 0।",
    "Sell price a share": "ਹਰ ਸ਼ੇਅਰ ਦਾ ਵਿਕਰੀ ਭਾਅ", "₹, without charges": "₹, ਖ਼ਰਚਿਆਂ ਤੋਂ ਬਿਨਾਂ",
    "Charges and the 2018 price": "ਖ਼ਰਚੇ ਅਤੇ 2018 ਦਾ ਭਾਅ",
    "Charges when buying": "ਖ਼ਰੀਦਣ ਵੇਲੇ ਦੇ ਖ਼ਰਚੇ", "Brokerage, stamp duty, GST on them. Leave out STT.": "ਬ੍ਰੋਕਰੇਜ, ਸਟੈਂਪ ਡਿਊਟੀ, ਉਨ੍ਹਾਂ 'ਤੇ GST। STT ਨਾ ਜੋੜੋ।",
    "Charges when selling": "ਵੇਚਣ ਵੇਲੇ ਦੇ ਖ਼ਰਚੇ", "Brokerage, DP charges, GST on them. Leave out STT.": "ਬ੍ਰੋਕਰੇਜ, DP ਖ਼ਰਚੇ, ਉਨ੍ਹਾਂ 'ਤੇ GST। STT ਨਾ ਜੋੜੋ।",
    "Price on 31 January 2018 a share": "31 ਜਨਵਰੀ 2018 ਨੂੰ ਹਰ ਸ਼ੇਅਰ ਦਾ ਭਾਅ",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "ਸਿਰਫ਼ 1 ਫ਼ਰਵਰੀ 2018 ਤੋਂ ਪਹਿਲਾਂ ਖ਼ਰੀਦੇ ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਲਈ: ਉਸ ਦਿਨ ਦਾ ਸਭ ਤੋਂ ਉੱਚਾ ਭਾਅ",
    "Add another sale": "ਇੱਕ ਹੋਰ ਵਿਕਰੀ ਜੋੜੋ",
    "Your income": "ਤੁਹਾਡੀ ਆਮਦਨ", "Your other taxable income this year": "ਇਸ ਸਾਲ ਤੁਹਾਡੀ ਹੋਰ ਟੈਕਸਯੋਗ ਆਮਦਨ",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "ਤਨਖਾਹ, ਵਿਆਜ, ਕਿਰਾਇਆ ਵਗੈਰਾ, ਕਟੌਤੀਆਂ ਤੋਂ ਬਾਅਦ, ਇਨ੍ਹਾਂ ਲਾਭਾਂ ਤੋਂ ਬਿਨਾਂ। ਨਾ ਹੋਵੇ ਤਾਂ 0।",
    "Tax regime": "ਟੈਕਸ ਪ੍ਰਣਾਲੀ",     "Where you live for tax": "ਟੈਕਸ ਲਈ ਤੁਸੀਂ ਕਿੱਥੋਂ ਦੇ ਨਿਵਾਸੀ ਹੋ",
    "The rest of your year": "ਤੁਹਾਡੇ ਸਾਲ ਦਾ ਬਾਕੀ ਹਿੱਸਾ",
    "Other long-term gains on listed shares and equity funds this year": "ਇਸ ਸਾਲ ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਦੇ ਹੋਰ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "ਕਿਤੇ ਹੋਰ ਵੇਚੇ ਗਏ। ₹1.25 ਲੱਖ ਦੀ ਟੈਕਸ-ਮੁਕਤ ਹੱਦ ਇਨ੍ਹਾਂ ਸਾਰਿਆਂ ਵਿੱਚ ਵੰਡੀ ਜਾਂਦੀ ਹੈ।",
    "Other short-term gains on listed shares and equity funds this year": "ਇਸ ਸਾਲ ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਦੇ ਹੋਰ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ",
    "Taxed at 20%": "20% 'ਤੇ ਟੈਕਸ",
    "Long-term capital losses brought forward": "ਪਿਛਲੇ ਸਾਲਾਂ ਤੋਂ ਅੱਗੇ ਲਿਆਂਦਾ ਲੰਮੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਘਾਟਾ",
    "From returns for the last 8 years, filed on time": "ਪਿਛਲੇ 8 ਸਾਲਾਂ ਦੀਆਂ ਸਮੇਂ ਸਿਰ ਭਰੀਆਂ ਰਿਟਰਨਾਂ ਤੋਂ",
    "Short-term capital losses brought forward": "ਪਿਛਲੇ ਸਾਲਾਂ ਤੋਂ ਅੱਗੇ ਲਿਆਂਦਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਪੂੰਜੀ ਘਾਟਾ",
    "Can meet any capital gain": "ਕਿਸੇ ਵੀ ਪੂੰਜੀ ਲਾਭ ਤੋਂ ਘਟ ਸਕਦਾ ਹੈ",
    "Previous owner’s purchase date": "ਪਿਛਲੇ ਮਾਲਕ ਦੀ ਖ਼ਰੀਦ ਦੀ ਤਾਰੀਖ਼", "Previous owner’s cost a share": "ਪਿਛਲੇ ਮਾਲਕ ਦੀ ਹਰ ਸ਼ੇਅਰ ਦੀ ਲਾਗਤ",
    "Previous owner’s charges when buying": "ਪਿਛਲੇ ਮਾਲਕ ਦੇ ਖ਼ਰੀਦਣ ਵੇਲੇ ਦੇ ਖ਼ਰਚੇ",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "ਲਾਭ ਅਤੇ ਟੈਕਸ ਵੇਖਣ ਲਈ ਇੱਕ ਵਿਕਰੀ ਜੋੜੋ।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "ਇੱਕ ਵਿਕਰੀ ਜੋੜੋ: ਖ਼ਰੀਦਣ ਅਤੇ ਵੇਚਣ ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ, ਗਿਣਤੀ ਅਤੇ ਦੋਵੇਂ ਭਾਅ।",
    "No tax": "ਕੋਈ ਟੈਕਸ ਨਹੀਂ", "<em>No tax</em> on these sales": "ਇਸ ਵਿਕਰੀ 'ਤੇ <em>ਕੋਈ ਟੈਕਸ ਨਹੀਂ</em>",
    "Losses cancel the gains.": "ਘਾਟੇ ਨੇ ਲਾਭ ਨੂੰ ਬਰਾਬਰ ਕਰ ਦਿੱਤਾ।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "ਇਹ ਲਾਭ ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਦੇ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਹਨ, ਸਾਲ ਦੇ ₹1.25 ਲੱਖ ਦੇ ਅੰਦਰ ਜੋ ਟੈਕਸ-ਮੁਕਤ ਹਨ।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ ਇੰਨੀ ਘੱਟ ਹੈ ਕਿ ਬਚੀ ਮੂਲ ਛੋਟ ਜਾਂ ਛੋਟ (rebate) ਟੈਕਸ ਨੂੰ ਢੱਕ ਲੈਂਦੀ ਹੈ।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ 'ਤੇ ਤੁਹਾਡੇ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ₹1.25 ਲੱਖ ਦੀ ਮੁਕਤ ਹੱਦ ਦੇ ਅੰਦਰ ਹਨ।",
    "Held": "ਕਿੰਨਾ ਰੱਖਿਆ", "Taxed as": "ਟੈਕਸ ਕਿਸ ਤਰ੍ਹਾਂ", "Cost": "ਲਾਗਤ", "Sale value less charges": "ਵਿਕਰੀ ਦੀ ਰਕਮ, ਘਟਾਓ ਖ਼ਰਚੇ", "Gain or loss": "ਲਾਭ ਜਾਂ ਘਾਟਾ",
    "Short-term, listed shares (20%)": "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ, ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ (20%)", "Short-term, unlisted shares (your slab rate)": "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ, ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ (ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ)",
    "Long-term, listed shares": "ਲੰਮੇ ਸਮੇਂ ਦਾ, ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ", "Long-term, unlisted shares (12.5%)": "ਲੰਮੇ ਸਮੇਂ ਦਾ, ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "ਲੰਮੇ ਸਮੇਂ ਦਾ, ₹1.25 ਲੱਖ ਤੋਂ ਉੱਪਰ 12.5%", "Short-term, 20%": "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ, 20%",
    "Long-term, 12.5%": "ਲੰਮੇ ਸਮੇਂ ਦਾ, 12.5%", "Short-term, slab rate": "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ, ਸਲੈਬ ਦਰ",
    "Of which tax-free, up to ₹1.25 lakh a year": "ਇਸ ਵਿੱਚ ਟੈਕਸ-ਮੁਕਤ, ਸਾਲ ਵਿੱਚ ₹1.25 ਲੱਖ ਤੱਕ",
    "Your tax with these gains": "ਇਨ੍ਹਾਂ ਲਾਭਾਂ ਸਮੇਤ ਤੁਹਾਡਾ ਟੈਕਸ", "Your tax without them": "ਇਨ੍ਹਾਂ ਤੋਂ ਬਿਨਾਂ ਤੁਹਾਡਾ ਟੈਕਸ", "Extra tax": "ਵਾਧੂ ਟੈਕਸ",
    "Next steps:": "ਅੱਗੇ ਕੀ ਕਰੀਏ:", "Gains can mean advance tax": "ਲਾਭ 'ਤੇ ਅਗਾਊਂ ਟੈਕਸ ਲੱਗ ਸਕਦਾ ਹੈ",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "ਕਿਹੜਾ ITR ਫ਼ਾਰਮ? (ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ, ਜਾਂ ₹1.25 ਲੱਖ ਤੋਂ ਉੱਪਰ ਦਾ ਲੰਮੇ ਸਮੇਂ ਦਾ ਲਾਭ, ਹੋਵੇ ਤਾਂ ਆਮ ਤੌਰ 'ਤੇ ITR-2)",
    "Got a broker statement?": "ਬ੍ਰੋਕਰ ਦੀ ਸਟੇਟਮੈਂਟ ਹੈ?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "ਵਿਰਾਸਤ ਜਾਂ ਤੋਹਫ਼ਾ।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“ਖ਼ਰਚੇ ਅਤੇ 2018 ਦਾ ਭਾਅ” ਵਿੱਚ 31 ਜਨਵਰੀ 2018 ਦਾ ਸਭ ਤੋਂ ਉੱਚਾ ਭਾਅ ਭਰੋ; ਤੁਹਾਡੀ ਲਾਗਤ ਵਧ ਸਕਦੀ ਹੈ, ਜਿਸ ਨਾਲ ਲਾਭ ਘਟਦਾ ਹੈ।",
    "Other gains you entered": "ਤੁਹਾਡੇ ਭਰੇ ਹੋਰ ਲਾਭ", "Losses set off": "ਘਾਟੇ ਦਾ ਸਮਾਯੋਜਨ",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਕਿਸੇ ਵੀ ਲਾਭ ਤੋਂ ਘਟਦਾ ਹੈ, ਲੰਮੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਸਿਰਫ਼ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਤੋਂ। ਅੱਗੇ ਲਿਆਂਦੇ ਘਾਟੇ ਵੀ ਇਸੇ ਤਰ੍ਹਾਂ ਚੱਲਦੇ ਹਨ।",
    "Tax-free long-term gains on listed shares and equity funds": "ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਦੇ ਟੈਕਸ-ਮੁਕਤ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ",
    "Tax on your income and these gains": "ਤੁਹਾਡੀ ਆਮਦਨ ਅਤੇ ਇਨ੍ਹਾਂ ਲਾਭਾਂ 'ਤੇ ਟੈਕਸ",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "ਸਲੈਬ, ਖ਼ਾਸ ਦਰਾਂ, ਛੋਟ (rebate), ਸਰਚਾਰਜ (surcharge) ਅਤੇ ਸੈੱਸ (cess), ਸਲੈਬ ਕੈਲਕੁਲੇਟਰ ਵਾਲੇ ਉਸੇ ਹਿਸਾਬ ਨਾਲ",
    "Less tax without them": "ਘਟਾਓ: ਇਨ੍ਹਾਂ ਤੋਂ ਬਿਨਾਂ ਟੈਕਸ", "Your other income, and any other gains you entered": "ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ, ਅਤੇ ਤੁਹਾਡੇ ਭਰੇ ਕੋਈ ਹੋਰ ਲਾਭ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (ਪ੍ਰਤੀਭੂਤੀ ਲੈਣ-ਦੇਣ ਟੈਕਸ) ਲਾਭ ਤੋਂ ਨਹੀਂ ਘਟਦਾ। ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ ਲਈ ਵਿਕਰੀ 'ਤੇ STT ਭਰਿਆ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ; ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਦੇ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਲਈ "
        "ਖ਼ਰੀਦ 'ਤੇ ਵੀ, ਸਰਕਾਰ ਦੀਆਂ ਅਧਿਸੂਚਿਤ ਛੋਟਾਂ ਨੂੰ ਛੱਡ ਕੇ। ਦਰਾਂ 23 ਜੁਲਾਈ 2024 ਤੋਂ ਹੋਈ ਵਿਕਰੀ ਲਈ ਹਨ।",
    "Bought": "ਖ਼ਰੀਦਿਆ", "Sold": "ਵੇਚਿਆ",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "ਵਿਕਰੀ $1"),
    (r"^Trade (\d+)$", "ਸੌਦਾ $1"),
    (r"^Table: (.+) \(scrollable\)$", "ਸਾਰਣੀ: $1 (ਸਕ੍ਰੋਲ ਕਰੋ)"),
    (r"^1 month$", "1 ਮਹੀਨਾ"),
    (r"^(\d+) months?$", "$1 ਮਹੀਨੇ"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 ਅਤੇ $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 ਅਤੇ $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "ਵਿਕਰੀ $1 ਹਾਲੇ ਨਹੀਂ ਗਿਣੀ ਗਈ: $2 ਭਰੋ।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "ਵਿਕਰੀ $1: ਵਿਕਰੀ ਦੀ ਤਾਰੀਖ਼ ਖ਼ਰੀਦ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ ਹੈ। ਦੋਵੇਂ ਤਾਰੀਖ਼ਾਂ ਜਾਂਚੋ।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "ਵਿਕਰੀ $1 23 ਜੁਲਾਈ 2024 ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਹੈ, ਜਦੋਂ ਅੱਜ ਦੀਆਂ ਪੂੰਜੀ ਲਾਭ ਦਰਾਂ ਸ਼ੁਰੂ ਹੋਈਆਂ। ਇਹ ਕੈਲਕੁਲੇਟਰ ਉਸ ਤਾਰੀਖ਼ ਨੂੰ ਜਾਂ ਉਸ ਤੋਂ ਬਾਅਦ ਦੀ ਵਿਕਰੀ ਲਈ ਹੈ।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "ਤੁਹਾਡੀ ਵਿਕਰੀ ਵੱਖ-ਵੱਖ ਟੈਕਸ ਸਾਲਾਂ ਵਿੱਚ ਹੈ ($1)। ਹਰ ਸਾਲ ਦੀ ਆਪਣੀ ₹1.25 ਲੱਖ ਦੀ ਛੋਟ ਅਤੇ ਸਲੈਬ ਹਨ, ਇਸ ਲਈ ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਸਾਲ ਦੀ ਵਿਕਰੀ ਭਰੋ।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "ਇਸ ਵਿਕਰੀ 'ਤੇ ਟੈਕਸ: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> ਦਾ ਘਾਟਾ, ਇਸ ਲਈ ਕੋਈ ਟੈਕਸ ਨਹੀਂ"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "ਇਹ ਤੁਹਾਡੇ $2 ਦੇ ਲਾਭ ਦਾ $1 ਹੈ।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 ਦਾ ਘਾਟਾ 8 ਸਾਲ ਅੱਗੇ ਜਾਂਦਾ ਹੈ, ਜੇ ਤੁਸੀਂ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੱਕ ਰਿਟਰਨ ਭਰੋ।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "ਇਹ ਵਿਕਰੀ ਟੈਕਸ ਸਾਲ $1 ਤੋਂ ਬਾਅਦ ਦੀ ਹੈ; ਅੰਕੜੇ $2 ਦੇ ਸਲੈਬ ਤੋਂ ਹਨ।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>ਵਿਕਰੀ $1 1 ਫ਼ਰਵਰੀ 2018 ਤੋਂ ਪਹਿਲਾਂ ਖ਼ਰੀਦੀ ਗਈ ਸੀ।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "ਵਿਕਰੀ $1 1 ਫ਼ਰਵਰੀ 2018 ਤੋਂ ਪਹਿਲਾਂ ਖ਼ਰੀਦੀ ਗਈ ਸੀ।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>ਵਿਕਰੀ $1:</b> $2"),
    (r"^Sale (\d+):$", "ਵਿਕਰੀ $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 ਜਨਵਰੀ 2018 ਦੇ ਮੁੱਲ ਕਾਰਨ ਲਾਗਤ $1 ਤੋਂ ਵਧ ਕੇ $2 ਹੋ ਗਈ ਹੈ।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>ਵਿਕਰੀ $1 ਲੰਮੇ ਸਮੇਂ ਦੀ ਹੋਣ ਤੋਂ $2 ਦਿਨ ਪਿੱਛੇ ਹੈ।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "ਵਿਕਰੀ $1 ਲੰਮੇ ਸਮੇਂ ਦੀ ਹੋਣ ਤੋਂ $2 ਦਿਨ ਪਿੱਛੇ ਹੈ।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 ਨੂੰ ਜਾਂ ਉਸ ਤੋਂ ਬਾਅਦ ਵੇਚਦੇ, ਤਾਂ ਲਾਭ 'ਤੇ 20% ਦੀ ਥਾਂ 12.5% ਟੈਕਸ ਲੱਗਦਾ।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; ਲਾਗਤ $2। $3 ਰੱਖੇ: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 ਵਿਕਰੀ$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 ਖ਼ਰਚੇ = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", ਘਟਾਓ $1 ਖ਼ਰਚੇ"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 ਜਨਵਰੀ 2018 ਲਈ ਵਧ ਕੇ $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "ਲੰਮੇ ਸਮੇਂ ਦਾ $1, ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ $2। ਇਹ ਉਨ੍ਹਾਂ ਹੀ ਹੱਦਾਂ ਵਿੱਚ ਗਿਣੇ ਜਾਂਦੇ ਹਨ।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "ਸਾਲ ਦੇ ਪਹਿਲੇ $1 (ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 198; ਪਹਿਲਾਂ 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 ਵਿੱਚ ਮੇਰੀ ਸ਼ੇਅਰ ਵਿਕਰੀ 'ਤੇ ਟੈਕਸ: $3 ਦੇ ਲਾਭ 'ਤੇ $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "ਲਿਸਟਿਡ ਮੰਨਿਆ ਗਿਆ",
    "Regime and residence":
        "ਪ੍ਰਣਾਲੀ ਅਤੇ ਨਿਵਾਸ",
    "New, resident":
        "ਨਵੀਂ, ਨਿਵਾਸੀ",
    "Inherited, a gift?":
        "ਵਿਰਾਸਤ ਵਿੱਚ ਮਿਲਿਆ, ਜਾਂ ਤੋਹਫ਼ਾ?",
})
