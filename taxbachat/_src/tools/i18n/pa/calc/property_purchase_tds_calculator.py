"""Punjabi page pa/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "ਸਟੈਂਪ ਡਿਊਟੀ ਮੁੱਲ"   # stamp duty value

PAGE = dict(
    name="ਜਾਇਦਾਦ ਖ਼ਰੀਦ 'ਤੇ TDS",
    title=f"ਜਾਇਦਾਦ ਖ਼ਰੀਦ 'ਤੇ TDS ਕੈਲਕੁਲੇਟਰ (ਖ਼ਰੀਦਦਾਰ ਲਈ), ਪੰਜਾਬੀ ਵਿੱਚ | {C.SITE_NAME}",
    desc="ਨਿਵਾਸੀ ਤੋਂ ਮਕਾਨ, ਫ਼ਲੈਟ ਜਾਂ ਪਲਾਟ ਖ਼ਰੀਦ ਰਹੇ ਹੋ? ਹਰ ਕਿਸ਼ਤ 'ਤੇ 1% TDS, ਹਰ ਖ਼ਰੀਦਦਾਰ ਦਾ ਹਿੱਸਾ, ਵੇਚਣ ਵਾਲੇ ਨੂੰ ਮਿਲਣ ਵਾਲੀ ਰਕਮ "
         "ਅਤੇ Form 141 ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਵੇਖੋ।",
    blurb="ਨਿਵਾਸੀ ਤੋਂ ਜਾਇਦਾਦ ਖ਼ਰੀਦ ਰਹੇ ਹੋ? ਹਰ ਕਿਸ਼ਤ 'ਤੇ 1% TDS, ਹਰ ਖ਼ਰੀਦਦਾਰ ਦਾ ਹਿੱਸਾ, ਵੇਚਣ ਵਾਲੇ ਨੂੰ ਮਿਲਣ ਵਾਲੀ ਰਕਮ ਅਤੇ Form 141 ਦੀਆਂ "
          "ਆਖ਼ਰੀ ਤਾਰੀਖ਼ਾਂ।",
    h1="ਜਾਇਦਾਦ ਖ਼ਰੀਦ 'ਤੇ TDS ਕੈਲਕੁਲੇਟਰ: ਖ਼ਰੀਦਦਾਰ ਲਈ 1% TDS",
    lede=f"ਜੇ ਤੁਸੀਂ ਕਿਸੇ ਨਿਵਾਸੀ ਤੋਂ ਮਕਾਨ, ਫ਼ਲੈਟ ਜਾਂ ਪਲਾਟ ਖ਼ਰੀਦਦੇ ਹੋ ਅਤੇ ਕੀਮਤ ਜਾਂ {_SDV} ₹50 ਲੱਖ ਜਾਂ ਉਸ ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਵੇਚਣ ਵਾਲੇ ਨੂੰ "
         "ਪੈਸਾ ਦੇਣ ਤੋਂ ਪਹਿਲਾਂ ਤੁਸੀਂ ਦੋਹਾਂ ਵਿੱਚੋਂ ਜੋ ਵੱਧ ਹੋਵੇ ਉਸ ਦਾ 1% ਕੱਟਦੇ ਹੋ। ਕੀਮਤ, ਖ਼ਰੀਦਦਾਰ, ਵੇਚਣ ਵਾਲੇ ਅਤੇ ਹਰ ਭੁਗਤਾਨ ਭਰੋ, ਅਤੇ TDS, "
         "ਵੇਚਣ ਵਾਲੇ ਨੂੰ ਮਿਲਣ ਵਾਲੀ ਰਕਮ ਅਤੇ ਜਮ੍ਹਾਂ ਕਰਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਵੇਖੋ।",
    small=f"ਟੈਕਸ ਸਾਲ {Y}, ਨਿਵਾਸੀ ਵੇਚਣ ਵਾਲੇ ਤੋਂ ਮਕਾਨ, ਫ਼ਲੈਟ ਜਾਂ ਗ਼ੈਰ-ਖੇਤੀ ਜ਼ਮੀਨ ਦੀ ਖ਼ਰੀਦ। ਦੇਰ ਨਾਲ ਕੱਟਣ ਜਾਂ ਜਮ੍ਹਾਂ ਕਰਨ ਦਾ ਵਿਆਜ ਅਤੇ ਫ਼ੀਸ ਇੱਥੇ "
          "ਨਹੀਂ ਕੱਢੇ ਜਾਂਦੇ। " + SHORT,
    secs=[("ਹਿਸਾਬ ਕਿਵੇਂ ਲੱਗਦਾ ਹੈ", [
        f"<b>ਕੀਮਤ ਅਤੇ {_SDV} ਜਾਂਚੋ।</b> TDS ਉਦੋਂ ਲੱਗਦਾ ਹੈ ਜਦੋਂ ਕੀਮਤ ਜਾਂ {_SDV} ₹50 ਲੱਖ ਜਾਂ ਉਸ ਤੋਂ ਵੱਧ ਹੋਵੇ, ਅਤੇ ਇਹ ਦੋਹਾਂ ਵਿੱਚੋਂ ਜੋ ਵੱਧ "
        "ਹੋਵੇ ਉਸ ਦਾ 1% ਹੁੰਦਾ ਹੈ, ਪੂਰੀ ਰਕਮ 'ਤੇ, ਸਿਰਫ਼ ₹50 ਲੱਖ ਤੋਂ ਉੱਪਰ ਦੇ ਹਿੱਸੇ 'ਤੇ ਨਹੀਂ। ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 393(1), ਸਾਰਣੀ "
        "(Table) item 3(i) (ਪੁਰਾਣੀ ਧਾਰਾ 194IA) ਅਤੇ ਉਸ ਦਾ Note 3; Finance Act, 2026 ਦੀ ਧਾਰਾ 84(a) ਇਸ Note ਨੂੰ 1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ item "
        "3(i) 'ਤੇ ਲਾਗੂ ਕਰਦੀ ਹੈ। ਪੇਂਡੂ ਇਲਾਕੇ ਦੀ ਖੇਤੀ ਵਾਲੀ ਜ਼ਮੀਨ 'ਤੇ ਨਹੀਂ; ਵੇਚਣ ਵਾਲਾ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਹੋਵੇ ਤਾਂ ਵੀ ਨਹੀਂ।",
        f"<b>ਹਰ ਭੁਗਤਾਨ 'ਤੇ ਦਰ ਲਾਓ।</b> ਹਰ ਕਿਸ਼ਤ ਦਾ 1%, ਟੋਕਨ ਅਤੇ ਐਡਵਾਂਸ ਵੀ। ਜਿੱਥੇ {_SDV} ਵੱਧ ਹੈ, ਉੱਥੇ ਹਰ ਭੁਗਤਾਨ ਦਾ TDS ਉਸ ਦੇ "
        f"ਹਿਸਾਬ ਨਾਲ ਵਧਦਾ ਹੈ: {_SDV} ਵਿੱਚ ਉਸ ਭੁਗਤਾਨ ਦਾ ਹਿੱਸਾ। ਕਿਸੇ ਵੇਚਣ ਵਾਲੇ ਦਾ PAN ਨਾ ਹੋਵੇ ਜਾਂ ਨਿਸ਼ਕਿਰਿਆ (inoperative) ਹੋਵੇ, ਤਾਂ ਉਸ ਵੇਚਣ ਵਾਲੇ "
        "ਦੇ ਹਿੱਸੇ 'ਤੇ 20% (ਧਾਰਾ 397)।",
        "<b>ਵੰਡੋ।</b> ਹਰ ਖ਼ਰੀਦਦਾਰ ਆਪਣੇ ਹਿੱਸੇ 'ਤੇ TDS ਕੱਟਦਾ ਹੈ; ਹਰ ਵੇਚਣ ਵਾਲੇ ਦੇ ਹਿੱਸੇ 'ਤੇ PAN ਵੱਖਰਾ ਵੇਖਿਆ ਜਾਂਦਾ ਹੈ।",
        "<b>ਜਮ੍ਹਾਂ ਕਰੋ।</b> ਕਟੌਤੀ ਦੇ ਮਹੀਨੇ ਦੇ ਖ਼ਤਮ ਹੋਣ ਤੋਂ 30 ਦਿਨਾਂ ਦੇ ਅੰਦਰ, ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ 'ਤੇ Form 141 ਚਲਾਨ-ਕਮ-ਸਟੇਟਮੈਂਟ ਨਾਲ। TAN "
        "ਦੀ ਲੋੜ ਨਹੀਂ। ਵੇਚਣ ਵਾਲਾ TDS ਸਰਟੀਫ਼ਿਕੇਟ TRACES ਪੋਰਟਲ ਤੋਂ ਡਾਊਨਲੋਡ ਕਰ ਸਕਦਾ ਹੈ (Form 141 FAQs 11 ਅਤੇ 22)।"]),
          ("ਉਦਾਹਰਨ", [
        "₹75 ਲੱਖ, ₹25 ਲੱਖ ਦੀਆਂ ਤਿੰਨ ਕਿਸ਼ਤਾਂ ਵਿੱਚ। ਕੀਮਤ ₹50 ਲੱਖ ਤੋਂ ਉੱਪਰ ਹੈ, ਇਸ ਲਈ ਹਰ ਕਿਸ਼ਤ 'ਤੇ 1%: ₹25,000 ਕੱਟੇ ਅਤੇ ਵੇਚਣ ਵਾਲੇ ਨੂੰ "
        "₹24,75,000 ਦਿੱਤੇ, ਕੁੱਲ ₹75,000 TDS। ਦੋ ਬਰਾਬਰ ਦੇ ਖ਼ਰੀਦਦਾਰ ਹੋਣ ਤਾਂ ਹਰ ਕਿਸ਼ਤ ਤੋਂ ਹਰ ਇੱਕ ₹12,500 ਕੱਟਦਾ ਹੈ।"]),
          ("ਖ਼ਾਸ ਹਾਲਾਤ", [
        f"<b>ਕੀਮਤ ₹49 ਲੱਖ, {_SDV} ₹52 ਲੱਖ।</b> {_SDV} ₹50 ਲੱਖ ਜਾਂ ਉਸ ਤੋਂ ਵੱਧ ਹੈ, ਇਸ ਲਈ TDS ਲੱਗਦਾ ਹੈ: ₹52 ਲੱਖ ਦਾ 1%, ₹52,000, "
        "ਭਾਵੇਂ ਤੁਸੀਂ ਵੇਚਣ ਵਾਲੇ ਨੂੰ ₹49 ਲੱਖ ਵਿੱਚੋਂ ₹52,000 ਘਟਾ ਕੇ ਦਿੰਦੇ ਹੋ।",
        f"<b>ਕੀਮਤ ₹60 ਲੱਖ, {_SDV} ₹55 ਲੱਖ।</b> ਕੀਮਤ ਵੱਧ ਹੈ, ਇਸ ਲਈ TDS ₹60 ਲੱਖ ਦਾ 1%, ₹60,000।",
        "<b>ਹਰ ਖ਼ਰੀਦਦਾਰ ਦਾ ਹਿੱਸਾ ₹50 ਲੱਖ ਤੋਂ ਘੱਟ, ਪਰ ਕੁੱਲ ਉਸ ਤੋਂ ਵੱਧ।</b> ਹੱਦ ਸਾਰੇ ਖ਼ਰੀਦਦਾਰਾਂ ਵੱਲੋਂ ਸਾਰੇ ਵੇਚਣ ਵਾਲਿਆਂ ਨੂੰ ਦਿੱਤੀ ਕੁੱਲ "
        "ਰਕਮ 'ਤੇ ਵੇਖੀ ਜਾਂਦੀ ਹੈ (Note 1), ਇਸ ਲਈ ਹਰ ਖ਼ਰੀਦਦਾਰ ਆਪਣੇ ਹਿੱਸੇ 'ਤੇ TDS ਕੱਟਦਾ ਹੈ।",
        "<b>ਗ਼ੈਰ-ਨਿਵਾਸੀ (NRI) ਵੇਚਣ ਵਾਲਾ।</b> ਵੱਖਰੇ ਨਿਯਮ, ਪੂੰਜੀ ਲਾਭ ਦੀ ਦਰ 'ਤੇ: "
        "<a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI ਜਾਇਦਾਦ TDS ਕੈਲਕੁਲੇਟਰ</a> (ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ) ਵੇਖੋ।",
        "<b>ਪੇਂਡੂ ਇਲਾਕੇ ਦੀ ਖੇਤੀ ਵਾਲੀ ਜ਼ਮੀਨ</b> 'ਤੇ ਇਹ TDS ਨਹੀਂ ਲੱਗਦਾ।",
        "ਦੇਰ ਨਾਲ ਕੱਟਣ ਜਾਂ ਜਮ੍ਹਾਂ ਕਰਨ ਦਾ ਵਿਆਜ ਅਤੇ ਲੇਟ ਫ਼ੀਸ ਇੱਥੇ ਨਹੀਂ ਕੱਢੇ ਜਾਂਦੇ; ਪੁਰਾਣੀਆਂ ਦਰਾਂ 1% ਅਤੇ 1.5% ਮਹੀਨਾ ਸਨ, ਮੌਜੂਦਾ ਨਿਯਮ ਵੇਖੋ।"]),
          ("ਸਵਾਲ", [
        "<b>ਕੀ TAN ਚਾਹੀਦਾ ਹੈ?</b> ਨਹੀਂ। ਵਿਅਕਤੀ ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ 'ਤੇ Form 141 ਚਲਾਨ-ਕਮ-ਸਟੇਟਮੈਂਟ ਭਰਦੇ ਹਨ।",
        "<b>TDS ਦਾ ਬੋਝ ਕਿਸ 'ਤੇ ਹੈ?</b> ਵੇਚਣ ਵਾਲੇ 'ਤੇ। ਤੁਸੀਂ ਉਸ ਨੂੰ ਕੀਮਤ ਵਿੱਚੋਂ TDS ਘਟਾ ਕੇ ਦਿੰਦੇ ਹੋ, ਅਤੇ ਉਹ ਆਪਣੀ ਰਿਟਰਨ ਵਿੱਚ TDS ਦਾ ਦਾਅਵਾ ਕਰਦਾ ਹੈ।",
        f"<b>TDS {_SDV} 'ਤੇ ਲੱਗਦਾ ਹੈ ਜਾਂ ਕੀਮਤ 'ਤੇ?</b> ਜੋ ਵੱਧ ਹੋਵੇ ਉਸ 'ਤੇ (ਧਾਰਾ 393(1) Table item 3(i) ਅਤੇ Note 3)। {_SDV} ਭਰੋ, "
        "ਇਹ ਕੈਲਕੁਲੇਟਰ ਵੱਧ ਵਾਲਾ ਅੰਕੜਾ ਲੈਂਦਾ ਹੈ।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "ਹਰ ਭੁਗਤਾਨ ਦਾ 1%",
    "20% on a seller with no PAN, 1% on the rest": "ਬਿਨਾਂ PAN ਵਾਲੇ ਵੇਚਣ ਵਾਲੇ 'ਤੇ 20%, ਬਾਕੀ 'ਤੇ 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "ਜਾਇਦਾਦ",
    "Price you pay, in all": "ਤੁਸੀਂ ਕੁੱਲ ਕਿੰਨੀ ਕੀਮਤ ਦਿੰਦੇ ਹੋ", "As in the agreement": "ਜਿਵੇਂ ਇਕਰਾਰਨਾਮੇ (agreement) ਵਿੱਚ ਲਿਖਿਆ ਹੈ",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "ਰਾਜ ਦਾ ਤੈਅ ਕੀਤਾ ਮੁੱਲ, ਰਜਿਸਟਰੀ ਦੇ ਕਾਗ਼ਜ਼ਾਂ ਤੋਂ। ਇਹ ਕੀਮਤ ਤੋਂ ਵੱਧ ਹੋਵੇ ਤਾਂ TDS ਇਸੇ 'ਤੇ ਲੱਗਦਾ ਹੈ। ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਕੀਮਤ ਦੇ ਬਰਾਬਰ",
    "What is it?": "ਇਹ ਕੀ ਹੈ?", "House, flat, shop or plot": "ਮਕਾਨ, ਫ਼ਲੈਟ, ਦੁਕਾਨ ਜਾਂ ਪਲਾਟ",
    "Agricultural land in a rural area": "ਪੇਂਡੂ ਇਲਾਕੇ ਦੀ ਖੇਤੀ ਵਾਲੀ ਜ਼ਮੀਨ",
    "Is the seller a resident?": "ਕੀ ਵੇਚਣ ਵਾਲਾ ਨਿਵਾਸੀ ਹੈ?", "Resident in India": "ਭਾਰਤ ਦਾ ਨਿਵਾਸੀ", "Non-resident (NRI)": "ਗ਼ੈਰ-ਨਿਵਾਸੀ (NRI)",
    "Sellers": "ਵੇਚਣ ਵਾਲਾ", "Seller": "ਵੇਚਣ ਵਾਲਾ", "Add a seller": "ਇੱਕ ਵੇਚਣ ਵਾਲਾ ਜੋੜੋ",
    "Share of the price (%)": "ਕੀਮਤ ਵਿੱਚ ਹਿੱਸਾ (%)", "Blank: shared equally": "ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਬਰਾਬਰ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ",
    "Valid PAN": "ਜਾਇਜ਼ PAN", "No PAN or inoperative": "PAN ਨਹੀਂ, ਜਾਂ ਨਿਸ਼ਕਿਰਿਆ",
    "Buyers (you and co-buyers)": "ਖ਼ਰੀਦਦਾਰ (ਤੁਸੀਂ ਅਤੇ ਨਾਲ ਦੇ ਖ਼ਰੀਦਦਾਰ)", "Buyer": "ਖ਼ਰੀਦਦਾਰ", "Add a buyer": "ਇੱਕ ਖ਼ਰੀਦਦਾਰ ਜੋੜੋ",
    "Payments (instalments)": "ਭੁਗਤਾਨ (ਕਿਸ਼ਤਾਂ)", "Payment": "ਭੁਗਤਾਨ", "Add a payment": "ਇੱਕ ਭੁਗਤਾਨ ਜੋੜੋ",
    "Date": "ਤਾਰੀਖ਼", "Amount": "ਰਕਮ",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "ਟੋਕਨ, ਐਡਵਾਂਸ ਅਤੇ ਹਰ ਕਿਸ਼ਤ। ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਪੂਰੀ ਕੀਮਤ ਇੱਕੋ ਵਾਰ ਵਿੱਚ ਦਿੱਤੀ ਮੰਨੀ ਜਾਂਦੀ ਹੈ, ਬਿਨਾਂ ਤਾਰੀਖ਼ ਦੇ।",
    f"Property TDS, tax year {Y}": f"ਜਾਇਦਾਦ 'ਤੇ TDS, ਟੈਕਸ ਸਾਲ {Y}",
    "Enter the price to see the TDS.": "TDS ਵੇਖਣ ਲਈ ਕੀਮਤ ਭਰੋ।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "ਤੁਸੀਂ ਜੋ ਕੀਮਤ ਦਿੰਦੇ ਹੋ, ਉਹ ਭਰੋ।",
    "No TDS on agricultural land in a rural area": "ਪੇਂਡੂ ਇਲਾਕੇ ਦੀ ਖੇਤੀ ਵਾਲੀ ਜ਼ਮੀਨ 'ਤੇ TDS ਨਹੀਂ",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "ਇਹ TDS ਮਕਾਨ, ਫ਼ਲੈਟ, ਦੁਕਾਨ ਅਤੇ ਹੋਰ ਜ਼ਮੀਨ ਲਈ ਹੈ। ਜਾਂਚ ਲਓ ਕਿ ਜ਼ਮੀਨ ਐਕਟ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦੇ ਹਿਸਾਬ ਨਾਲ ਪੇਂਡੂ ਖੇਤੀ ਵਾਲੀ ਜ਼ਮੀਨ ਹੈ।",
    "An NRI seller is a different rule": "NRI ਵੇਚਣ ਵਾਲੇ ਲਈ ਵੱਖਰਾ ਨਿਯਮ ਹੈ",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% ਨਹੀਂ, ਪੂੰਜੀ ਲਾਭ ਦੀ ਦਰ 'ਤੇ ਕੱਟੋ। NRI ਜਾਇਦਾਦ TDS ਕੈਲਕੁਲੇਟਰ (ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ) ਵੇਖੋ।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS ਨਹੀਂ: ਕੀਮਤ ਅਤੇ {_SDV} ਦੋਵੇਂ ₹50 ਲੱਖ ਤੋਂ ਘੱਟ ਹਨ",
    "No TDS: the price is under ₹50 lakh": "TDS ਨਹੀਂ: ਕੀਮਤ ₹50 ਲੱਖ ਤੋਂ ਘੱਟ ਹੈ",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS ਉਦੋਂ ਲੱਗਦਾ ਹੈ ਜਦੋਂ ਕੀਮਤ ਜਾਂ {_SDV} ₹50 ਲੱਖ ਜਾਂ ਉਸ ਤੋਂ ਵੱਧ ਹੋਵੇ, ਦੋਹਾਂ ਵਿੱਚੋਂ ਜੋ ਵੱਧ ਹੋਵੇ ਉਸ ਦਾ 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "ਇਨਕਮ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 393(1) Table item 3(i) ਅਤੇ ਉਸ ਦਾ Note 3 (ਪੁਰਾਣੀ 194IA)। ਜਾਣਕਾਰੀ, ਸਲਾਹ ਨਹੀਂ।",
    "Information, not advice.": "ਜਾਣਕਾਰੀ, ਸਲਾਹ ਨਹੀਂ।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "ਹਰ ਖ਼ਰੀਦਦਾਰ ਦਾ ਹਿੱਸਾ ₹50 ਲੱਖ ਤੋਂ ਘੱਟ ਹੈ, ਪਰ ਪੂਰੀ ਕੀਮਤ ਨਹੀਂ। ਹੱਦ ਇਸ 'ਤੇ ਵੇਖੀ ਜਾਂਦੀ ਹੈ ਕਿ ਸਾਰੇ ਖ਼ਰੀਦਦਾਰ ਸਾਰੇ ਵੇਚਣ ਵਾਲਿਆਂ ਨੂੰ ਮਿਲਾ ਕੇ "
        "ਕਿੰਨਾ ਦਿੰਦੇ ਹਨ (Table item 3 ਦਾ Note 1), ਇਸ ਲਈ ਹਰ ਖ਼ਰੀਦਦਾਰ TDS ਕੱਟਦਾ ਹੈ।",
    # the payments table
    "Paid to seller": "ਵੇਚਣ ਵਾਲੇ ਨੂੰ ਦਿੱਤਾ", "Form 141 due": "Form 141 ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼", "Add the date": "ਤਾਰੀਖ਼ ਭਰੋ",
    "Total": "ਕੁੱਲ",
    # result rows and working
    "Price": "ਕੀਮਤ", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS ਇਸੇ 'ਤੇ ਕੱਢਿਆ ਗਿਆ)",
    "TDS rate": "TDS ਦੀ ਦਰ", "1% (20% for a seller with no PAN)": "1% (ਬਿਨਾਂ PAN ਵਾਲੇ ਵੇਚਣ ਵਾਲੇ ਲਈ 20%)",
    "Total TDS": "ਕੁੱਲ TDS", "Net paid to seller": "ਵੇਚਣ ਵਾਲੇ ਨੂੰ ਕੁੱਲ ਦਿੱਤਾ ਗਿਆ",
    "Test": "ਜਾਂਚ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"ਕੀਮਤ ਜਾਂ {_SDV} ₹50 ਲੱਖ ਜਾਂ ਉਸ ਤੋਂ ਵੱਧ; TDS ਵੱਧ ਵਾਲੇ 'ਤੇ, ਯਾਨੀ {_SDV} 'ਤੇ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"ਕੀਮਤ ਜਾਂ {_SDV} ₹50 ਲੱਖ ਜਾਂ ਉਸ ਤੋਂ ਵੱਧ; TDS ਵੱਧ ਵਾਲੇ 'ਤੇ, ਯਾਨੀ ਕੀਮਤ 'ਤੇ",
    "Rate": "ਦਰ", "1%, 20% where the seller gave no PAN (section 397)": "1%, ਜਿੱਥੇ ਵੇਚਣ ਵਾਲੇ ਨੇ PAN ਨਹੀਂ ਦਿੱਤਾ ਉੱਥੇ 20% (ਧਾਰਾ 397)",
    "Section 393(1) item 3(i)": "ਧਾਰਾ 393(1) item 3(i)",
    "Each payment, each seller’s share": "ਹਰ ਭੁਗਤਾਨ, ਹਰ ਵੇਚਣ ਵਾਲੇ ਦਾ ਹਿੱਸਾ",
    # what to do (hint)
    "What to do.": "ਕੀ ਕਰੀਏ।",
    "Get each seller’s PAN before the first payment.": "ਪਹਿਲੇ ਭੁਗਤਾਨ ਤੋਂ ਪਹਿਲਾਂ ਹਰ ਵੇਚਣ ਵਾਲੇ ਦਾ PAN ਲੈ ਲਓ।",
    "Deduct from every payment, the token and advances too.": "ਹਰ ਭੁਗਤਾਨ ਤੋਂ ਕੱਟੋ, ਟੋਕਨ ਅਤੇ ਐਡਵਾਂਸ ਤੋਂ ਵੀ।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "ਕਟੌਤੀ ਦੇ ਮਹੀਨੇ ਦੇ ਖ਼ਤਮ ਹੋਣ ਤੋਂ 30 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ 'ਤੇ Form 141 ਚਲਾਨ-ਕਮ-ਸਟੇਟਮੈਂਟ ਨਾਲ TDS ਜਮ੍ਹਾਂ ਕਰੋ। TAN ਦੀ ਲੋੜ ਨਹੀਂ।",
    "Give the seller the certificate from the portal.": "ਵੇਚਣ ਵਾਲੇ ਨੂੰ ਪੋਰਟਲ ਤੋਂ ਮਿਲਿਆ ਸਰਟੀਫ਼ਿਕੇਟ ਦਿਓ।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>ਕੀ ਕਰੀਏ।</b><ol><li>ਪਹਿਲੇ ਭੁਗਤਾਨ ਤੋਂ ਪਹਿਲਾਂ ਹਰ ਵੇਚਣ ਵਾਲੇ ਦਾ PAN ਲੈ ਲਓ।</li><li>ਹਰ ਭੁਗਤਾਨ ਤੋਂ ਕੱਟੋ, ਟੋਕਨ ਅਤੇ ਐਡਵਾਂਸ ਤੋਂ ਵੀ।</li>"
        "<li>ਕਟੌਤੀ ਦੇ ਮਹੀਨੇ ਦੇ ਖ਼ਤਮ ਹੋਣ ਤੋਂ 30 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਈ-ਫ਼ਾਈਲਿੰਗ ਪੋਰਟਲ 'ਤੇ Form 141 ਚਲਾਨ-ਕਮ-ਸਟੇਟਮੈਂਟ ਨਾਲ TDS ਜਮ੍ਹਾਂ ਕਰੋ। TAN ਦੀ "
        "ਲੋੜ ਨਹੀਂ।</li><li>ਵੇਚਣ ਵਾਲੇ ਨੂੰ ਪੋਰਟਲ ਤੋਂ ਮਿਲਿਆ ਸਰਟੀਫ਼ਿਕੇਟ ਦਿਓ।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "ਹਿੱਸੇ ਜੋੜ ਕੇ 100% ਨਹੀਂ ਬਣਦੇ: ਉਨ੍ਹਾਂ ਨੂੰ 100% ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਬਦਲਿਆ ਗਿਆ ਹੈ।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} 'ਤੇ ਕੱਢਿਆ ਗਿਆ TDS ਇੱਕ ਭੁਗਤਾਨ ਤੋਂ ਵੱਧ ਹੈ, ਇਸ ਲਈ ਉਸ ਨੂੰ ਪੂਰੇ ਭੁਗਤਾਨ ਦੇ ਬਰਾਬਰ ਵਿਖਾਇਆ ਗਿਆ ਹੈ: ਤੁਹਾਡਾ ਭਰਿਆ {_SDV} ਜਾਂਚ ਲਓ।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 ਦੀਆਂ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ਾਂ ਵੇਖਣ ਲਈ ਹਰ ਭੁਗਤਾਨ ਦੀ ਤਾਰੀਖ਼ ਭਰੋ।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "ਦੇਰ ਨਾਲ ਕੱਟਣ ਜਾਂ ਜਮ੍ਹਾਂ ਕਰਨ ਦਾ ਵਿਆਜ ਅਤੇ ਫ਼ੀਸ ਇੱਥੇ ਨਹੀਂ ਕੱਢੇ ਜਾਂਦੇ। ਜਾਣਕਾਰੀ, ਸਲਾਹ ਨਹੀਂ।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     "1% ਨਹੀਂ, ਪੂੰਜੀ ਲਾਭ ਦੀ ਦਰ 'ਤੇ ਕੱਟੋ। <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI ਜਾਇਦਾਦ TDS "
     "ਕੈਲਕੁਲੇਟਰ</a> (ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ) ਵੇਖੋ।"),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "ਖ਼ਰੀਦਦਾਰ $1 ਦਾ TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "ਖ਼ਰੀਦਦਾਰ $1 ਦਾ TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "ਵੇਚਣ ਵਾਲੇ $1 ਨੂੰ ਮਿਲਦਾ ਹੈ ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "ਕੁੱਲ TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 ਭੁਗਤਾਨ, ਕੁੱਲ $2: ਵੇਚਣ ਵਾਲੇ ਨੂੰ $3 ਮਿਲਦੇ ਹਨ। $4, {_SDV} ਦੇ ਹਿਸਾਬ ਨਾਲ ਵਧਾ ਕੇ।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 ਭੁਗਤਾਨ, ਕੁੱਲ $2: ਵੇਚਣ ਵਾਲੇ ਨੂੰ $3 ਮਿਲਦੇ ਹਨ। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, ਕੀਮਤ ਤੋਂ ਵੱਧ ਹੈ, ਇਸ ਲਈ TDS {_SDV} ਦਾ 1% ਹੈ: ਹਰ ਭੁਗਤਾਨ 'ਤੇ, $2 ਵਿੱਚ ਉਸ ਦਾ ਹਿੱਸਾ। ਵੇਚਣ ਵਾਲੇ ਨੂੰ ਫਿਰ ਵੀ ਕੀਮਤ ਵਿੱਚੋਂ "
     "ਇਹ TDS ਘਟਾ ਕੇ ਹੀ ਮਿਲਦਾ ਹੈ।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "ਭੁਗਤਾਨ ਜੋੜ ਕੇ $1 ਬਣਦੇ ਹਨ, ਕੀਮਤ $2 ਨਹੀਂ: ਜਾਂਚ ਲਓ।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"ਜਾਇਦਾਦ 'ਤੇ TDS: $2 ਦੀ ਕੀਮਤ 'ਤੇ $1 ({_SDV} $3)। ਵੇਚਣ ਵਾਲੇ ਨੂੰ $4 ਮਿਲਦੇ ਹਨ।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "ਜਾਇਦਾਦ 'ਤੇ TDS: $2 ਦੀ ਕੀਮਤ 'ਤੇ $1। ਵੇਚਣ ਵਾਲੇ ਨੂੰ $3 ਮਿਲਦੇ ਹਨ।"),
]
