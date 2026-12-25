"""Kannada page kn/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/tds_payer.py (_prop), static/t/tdsp-prop.js and static/t/tdsp-common.js."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ"   # stamp duty value

PAGE = dict(
    name="ಆಸ್ತಿ ಖರೀದಿಯ ಮೇಲೆ TDS",
    title=f"ಆಸ್ತಿ ಖರೀದಿಯ ಮೇಲೆ TDS ಕ್ಯಾಲ್ಕುಲೇಟರ್ (ಖರೀದಿದಾರರಿಗೆ), ಕನ್ನಡದಲ್ಲಿ | {C.SITE_NAME}",
    desc="ನಿವಾಸಿಯಿಂದ ಮನೆ, ಫ್ಲ್ಯಾಟ್ ಅಥವಾ ನಿವೇಶನ ಖರೀದಿಸುತ್ತಿದ್ದೀರಾ? ಪ್ರತಿ ಕಂತಿನ ಮೇಲೆ 1% TDS, ಪ್ರತಿ ಖರೀದಿದಾರರ ಪಾಲು, ಮಾರಾಟಗಾರರಿಗೆ "
         "ಸಿಗುವ ಮೊತ್ತ ಮತ್ತು Form 141ರ ಕೊನೆಯ ದಿನಾಂಕ ನೋಡಿ.",
    blurb="ನಿವಾಸಿಯಿಂದ ಆಸ್ತಿ ಖರೀದಿಸುತ್ತಿದ್ದೀರಾ? ಪ್ರತಿ ಕಂತಿನ ಮೇಲೆ 1% TDS, ಪ್ರತಿ ಖರೀದಿದಾರರ ಪಾಲು, ಮಾರಾಟಗಾರರಿಗೆ ಸಿಗುವ ಮೊತ್ತ ಮತ್ತು "
          "Form 141ರ ಕೊನೆಯ ದಿನಾಂಕಗಳು.",
    h1="ಆಸ್ತಿ ಖರೀದಿಯ ಮೇಲೆ TDS ಕ್ಯಾಲ್ಕುಲೇಟರ್: ಖರೀದಿದಾರರಿಗೆ 1% TDS",
    lede=f"ನೀವು ನಿವಾಸಿಯಿಂದ ಮನೆ, ಫ್ಲ್ಯಾಟ್ ಅಥವಾ ನಿವೇಶನ ಖರೀದಿಸಿದರೆ ಮತ್ತು ಬೆಲೆ ಅಥವಾ {_SDV} ₹50 ಲಕ್ಷ ಅಥವಾ ಹೆಚ್ಚಿದ್ದರೆ, ಮಾರಾಟಗಾರರಿಗೆ "
         "ಹಣ ಕೊಡುವ ಮೊದಲು ಎರಡರಲ್ಲಿ ಯಾವುದು ಹೆಚ್ಚೋ ಅದರ 1% ಕಡಿತ ಮಾಡುತ್ತೀರಿ. ಬೆಲೆ, ಖರೀದಿದಾರರು, ಮಾರಾಟಗಾರರು ಮತ್ತು ಪ್ರತಿ ಪಾವತಿಯನ್ನು "
         "ನಮೂದಿಸಿ, TDS, ಮಾರಾಟಗಾರರಿಗೆ ಸಿಗುವ ಮೊತ್ತ ಮತ್ತು ಜಮೆಯ ಕೊನೆಯ ದಿನಾಂಕ ನೋಡಿ.",
    small=f"ತೆರಿಗೆ ವರ್ಷ {Y}, ನಿವಾಸಿ ಮಾರಾಟಗಾರರಿಂದ ಮನೆ, ಫ್ಲ್ಯಾಟ್ ಅಥವಾ ಕೃಷಿಯೇತರ ಭೂಮಿಯ ಖರೀದಿ. ತಡವಾಗಿ ಕಡಿತ ಅಥವಾ ಜಮೆ ಮಾಡಿದ್ದಕ್ಕೆ "
          "ಬಡ್ಡಿ ಮತ್ತು ಶುಲ್ಕವನ್ನು ಇಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕುವುದಿಲ್ಲ. " + SHORT,
    secs=[("ಲೆಕ್ಕ ಹೇಗೆ", [
        f"<b>ಬೆಲೆ ಮತ್ತು {_SDV} ಪರಿಶೀಲಿಸಿ.</b> ಬೆಲೆ ಅಥವಾ {_SDV} ₹50 ಲಕ್ಷ ಅಥವಾ ಹೆಚ್ಚಿದ್ದಾಗ TDS ಅನ್ವಯಿಸುತ್ತದೆ, ಮತ್ತು ಅದು ಎರಡರಲ್ಲಿ "
        "ಹೆಚ್ಚಿನದರ 1%, ಪೂರ್ತಿ ಮೊತ್ತದ ಮೇಲೆ, ₹50 ಲಕ್ಷಕ್ಕಿಂತ ಮೇಲಿನ ಭಾಗದ ಮೇಲೆ ಮಾತ್ರವಲ್ಲ. ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ "
        "393(1), ಕೋಷ್ಟಕ (Table) item 3(i) (ಹಳೆಯ ಸೆಕ್ಷನ್ 194IA) ಮತ್ತು ಅದರ Note 3; Finance Act, 2026ರ ಸೆಕ್ಷನ್ 84(a) ಈ Note ಅನ್ನು "
        "1 ಏಪ್ರಿಲ್ 2026ರಿಂದ item 3(i)ಗೆ ಅನ್ವಯಿಸುತ್ತದೆ. ಗ್ರಾಮೀಣ ಪ್ರದೇಶದ ಕೃಷಿ ಭೂಮಿಗೆ ಇಲ್ಲ; ಮಾರಾಟಗಾರರು ಅನಿವಾಸಿಯಾಗಿದ್ದರೂ ಇಲ್ಲ.",
        f"<b>ಪ್ರತಿ ಪಾವತಿಗೆ ದರ ಅನ್ವಯಿಸಿ.</b> ಪ್ರತಿ ಕಂತಿನ 1%, ಟೋಕನ್ ಮತ್ತು ಮುಂಗಡಕ್ಕೂ. {_SDV} ಹೆಚ್ಚಿರುವಲ್ಲಿ ಪ್ರತಿ ಪಾವತಿಯ TDS ಅದರ "
        f"ಪ್ರಕಾರ ಏರುತ್ತದೆ: {_SDV}ದಲ್ಲಿ ಆ ಪಾವತಿಯ ಪಾಲು. ಯಾವುದೇ ಮಾರಾಟಗಾರರ PAN ಇಲ್ಲದಿದ್ದರೆ ಅಥವಾ ನಿಷ್ಕ್ರಿಯವಾಗಿದ್ದರೆ (inoperative), ಆ "
        "ಮಾರಾಟಗಾರರ ಪಾಲಿಗೆ 20% (ಸೆಕ್ಷನ್ 397).",
        "<b>ಹಂಚಿ.</b> ಪ್ರತಿ ಖರೀದಿದಾರರೂ ತಮ್ಮ ಪಾಲಿನ ಮೇಲೆ TDS ಕಡಿತ ಮಾಡುತ್ತಾರೆ; ಪ್ರತಿ ಮಾರಾಟಗಾರರ ಪಾಲಿಗೆ PAN ಬೇರೆಯಾಗಿ ನೋಡಲಾಗುತ್ತದೆ.",
        "<b>ಜಮೆ ಮಾಡಿ.</b> ಕಡಿತದ ತಿಂಗಳು ಮುಗಿದ 30 ದಿನಗಳೊಳಗೆ, ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ Form 141 ಚಲನ್-ಸಹ-ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಮೂಲಕ. TAN "
        "ಬೇಕಿಲ್ಲ. ಮಾರಾಟಗಾರರು TDS ಪ್ರಮಾಣಪತ್ರವನ್ನು TRACES ಪೋರ್ಟಲ್‌ನಿಂದ ಡೌನ್‌ಲೋಡ್ ಮಾಡಬಹುದು (Form 141 FAQ 11 ಮತ್ತು 22)."]),
          ("ಉದಾಹರಣೆ", [
        "₹75 ಲಕ್ಷ, ₹25 ಲಕ್ಷದ ಮೂರು ಕಂತುಗಳಲ್ಲಿ. ಬೆಲೆ ₹50 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚು, ಆದ್ದರಿಂದ ಪ್ರತಿ ಕಂತಿಗೆ 1%: ₹25,000 ಕಡಿತ ಮಾಡಿ "
        "ಮಾರಾಟಗಾರರಿಗೆ ₹24,75,000 ಕೊಡಲಾಗುತ್ತದೆ, ಒಟ್ಟು ₹75,000 TDS. ಸಮಾನ ಪಾಲಿನ ಇಬ್ಬರು ಖರೀದಿದಾರರಿದ್ದರೆ ಪ್ರತಿ ಕಂತಿನಿಂದ ಪ್ರತಿಯೊಬ್ಬರೂ "
        "₹12,500 ಕಡಿತ ಮಾಡುತ್ತಾರೆ."]),
          ("ವಿಶೇಷ ಸಂದರ್ಭಗಳು", [
        f"<b>ಬೆಲೆ ₹49 ಲಕ್ಷ, {_SDV} ₹52 ಲಕ್ಷ.</b> {_SDV} ₹50 ಲಕ್ಷ ಅಥವಾ ಹೆಚ್ಚು, ಆದ್ದರಿಂದ TDS ಅನ್ವಯಿಸುತ್ತದೆ: ₹52 ಲಕ್ಷದ 1%, ₹52,000, "
        "ನೀವು ಮಾರಾಟಗಾರರಿಗೆ ₹49 ಲಕ್ಷದಿಂದ ₹52,000 ಕಳೆದು ಕೊಟ್ಟರೂ.",
        f"<b>ಬೆಲೆ ₹60 ಲಕ್ಷ, {_SDV} ₹55 ಲಕ್ಷ.</b> ಬೆಲೆ ಹೆಚ್ಚು, ಆದ್ದರಿಂದ TDS ₹60 ಲಕ್ಷದ 1%, ₹60,000.",
        "<b>ಪ್ರತಿ ಖರೀದಿದಾರರ ಪಾಲು ₹50 ಲಕ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ, ಆದರೆ ಒಟ್ಟು ಹೆಚ್ಚು.</b> ಎಲ್ಲ ಖರೀದಿದಾರರು ಎಲ್ಲ ಮಾರಾಟಗಾರರಿಗೆ ಕೊಡುವ ಒಟ್ಟು "
        "ಮೊತ್ತದ ಮೇಲೆ ಮಿತಿ ನೋಡಲಾಗುತ್ತದೆ (Note 1), ಆದ್ದರಿಂದ ಪ್ರತಿ ಖರೀದಿದಾರರೂ ತಮ್ಮ ಪಾಲಿನ ಮೇಲೆ TDS ಕಡಿತ ಮಾಡುತ್ತಾರೆ.",
        "<b>ಅನಿವಾಸಿ (NRI) ಮಾರಾಟಗಾರರು.</b> ಬೇರೆ ನಿಯಮ, ಬಂಡವಾಳ ಲಾಭದ ದರದಲ್ಲಿ: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ಆಸ್ತಿ TDS ಕ್ಯಾಲ್ಕುಲೇಟರ್</a> (ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ) ನೋಡಿ.',
        "<b>ಗ್ರಾಮೀಣ ಪ್ರದೇಶದ ಕೃಷಿ ಭೂಮಿಗೆ</b> ಈ TDS ಅನ್ವಯಿಸುವುದಿಲ್ಲ.",
        "ತಡವಾಗಿ ಕಡಿತ ಅಥವಾ ಜಮೆ ಮಾಡಿದ್ದಕ್ಕೆ ಬಡ್ಡಿ ಮತ್ತು ತಡ ಶುಲ್ಕವನ್ನು ಇಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕುವುದಿಲ್ಲ; ಹಳೆಯ ದರಗಳು ತಿಂಗಳಿಗೆ 1% ಮತ್ತು 1.5% "
        "ಇದ್ದವು, ಈಗಿನ ನಿಯಮಗಳನ್ನು ನೋಡಿ."]),
          ("ಪ್ರಶ್ನೆಗಳು", [
        "<b>TAN ಬೇಕೇ?</b> ಇಲ್ಲ. ವ್ಯಕ್ತಿಗಳು ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ Form 141 ಚಲನ್-ಸಹ-ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಸಲ್ಲಿಸುತ್ತಾರೆ.",
        "<b>TDSನ ಹೊರೆ ಯಾರ ಮೇಲೆ?</b> ಮಾರಾಟಗಾರರ ಮೇಲೆ. ನೀವು ಬೆಲೆಯಿಂದ TDS ಕಳೆದು ಅವರಿಗೆ ಕೊಡುತ್ತೀರಿ, ಮತ್ತು ಅವರು ತಮ್ಮ ರಿಟರ್ನ್‌ನಲ್ಲಿ "
        "TDS ಕ್ಲೈಮ್ ಮಾಡುತ್ತಾರೆ.",
        f"<b>TDS {_SDV}ದ ಮೇಲೋ ಬೆಲೆಯ ಮೇಲೋ?</b> ಯಾವುದು ಹೆಚ್ಚೋ ಅದರ ಮೇಲೆ (ಸೆಕ್ಷನ್ 393(1) Table item 3(i) ಮತ್ತು Note 3). {_SDV} "
        "ನಮೂದಿಸಿ, ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಹೆಚ್ಚಿನ ಅಂಕಿಯನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ."])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "ಪ್ರತಿ ಪಾವತಿಯ 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN ಇಲ್ಲದ ಮಾರಾಟಗಾರರಿಗೆ 20%, ಉಳಿದವರಿಗೆ 1%",
    "Seller": "ಮಾರಾಟಗಾರ", "Buyer": "ಖರೀದಿದಾರ", "Payment": "ಪಾವತಿ",
}

E = {
    # the form (tools/tds_payer.py _prop)
    "The property": "ಆಸ್ತಿ",
    "Price you pay, in all": "ನೀವು ಕೊಡುವ ಒಟ್ಟು ಬೆಲೆ", "As in the agreement": "ಒಪ್ಪಂದದಲ್ಲಿ (agreement) ಇರುವಂತೆ",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "ರಾಜ್ಯ ನಿಗದಿಪಡಿಸಿದ ಮೌಲ್ಯ, ನೋಂದಣಿ ಪತ್ರಗಳಿಂದ. ಇದು ಬೆಲೆಗಿಂತ ಹೆಚ್ಚಿದ್ದರೆ TDS ಇದರ ಮೇಲೆ. ಖಾಲಿ: ಬೆಲೆಯಷ್ಟೇ",
    "What is it?": "ಇದು ಏನು?", "House, flat, shop or plot": "ಮನೆ, ಫ್ಲ್ಯಾಟ್, ಅಂಗಡಿ ಅಥವಾ ನಿವೇಶನ",
    "Agricultural land in a rural area": "ಗ್ರಾಮೀಣ ಪ್ರದೇಶದ ಕೃಷಿ ಭೂಮಿ",
    "Is the seller a resident?": "ಮಾರಾಟಗಾರರು ನಿವಾಸಿಯೇ?", "Resident in India": "ಭಾರತದ ನಿವಾಸಿ", "Non-resident (NRI)": "ಅನಿವಾಸಿ (NRI)",
    "Sellers": "ಮಾರಾಟಗಾರರು", "Seller": "ಮಾರಾಟಗಾರ", "Add a seller": "ಮಾರಾಟಗಾರರನ್ನು ಸೇರಿಸಿ",
    "Share of the price (%)": "ಬೆಲೆಯಲ್ಲಿ ಪಾಲು (%)", "Blank: shared equally": "ಖಾಲಿ: ಸಮಾನವಾಗಿ ಹಂಚಿಕೆ",
    "Valid PAN": "ಮಾನ್ಯ PAN", "No PAN or inoperative": "PAN ಇಲ್ಲ, ಅಥವಾ ನಿಷ್ಕ್ರಿಯ",
    "Buyers (you and co-buyers)": "ಖರೀದಿದಾರರು (ನೀವು ಮತ್ತು ಜೊತೆಗಿನ ಖರೀದಿದಾರರು)", "Buyer": "ಖರೀದಿದಾರ",
    "Add a buyer": "ಖರೀದಿದಾರರನ್ನು ಸೇರಿಸಿ",
    "Payments (instalments)": "ಪಾವತಿಗಳು (ಕಂತುಗಳು)", "Payment": "ಪಾವತಿ", "Add a payment": "ಪಾವತಿ ಸೇರಿಸಿ",
    "Date": "ದಿನಾಂಕ", "Amount": "ಮೊತ್ತ",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "ಟೋಕನ್, ಮುಂಗಡ ಮತ್ತು ಪ್ರತಿ ಕಂತು. ಖಾಲಿ: ಪೂರ್ತಿ ಬೆಲೆಯನ್ನು ಒಂದೇ ಸಲ, ದಿನಾಂಕವಿಲ್ಲದೆ ಕೊಟ್ಟಿದೆ ಎಂದು ಪರಿಗಣನೆ.",
    f"Property TDS, tax year {Y}": f"ಆಸ್ತಿಯ ಮೇಲೆ TDS, ತೆರಿಗೆ ವರ್ಷ {Y}",
    "Enter the price to see the TDS.": "TDS ನೋಡಲು ಬೆಲೆ ನಮೂದಿಸಿ.",
    # results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "ನೀವು ಕೊಡುವ ಬೆಲೆ ನಮೂದಿಸಿ.",
    "No TDS on agricultural land in a rural area": "ಗ್ರಾಮೀಣ ಪ್ರದೇಶದ ಕೃಷಿ ಭೂಮಿಗೆ TDS ಇಲ್ಲ",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "ಈ TDS ಮನೆ, ಫ್ಲ್ಯಾಟ್, ಅಂಗಡಿ ಮತ್ತು ಇತರ ಭೂಮಿಗೆ. ಕಾಯ್ದೆಯ ವ್ಯಾಖ್ಯಾನದ ಪ್ರಕಾರ ಭೂಮಿ ಗ್ರಾಮೀಣ ಕೃಷಿ ಭೂಮಿಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.",
    "An NRI seller is a different rule": "NRI ಮಾರಾಟಗಾರರಿಗೆ ಬೇರೆ ನಿಯಮ",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% ಅಲ್ಲ, ಬಂಡವಾಳ ಲಾಭದ ದರದಲ್ಲಿ ಕಡಿತ ಮಾಡಿ. NRI ಆಸ್ತಿ TDS ಕ್ಯಾಲ್ಕುಲೇಟರ್ (ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ) ನೋಡಿ.",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS ಇಲ್ಲ: ಬೆಲೆ ಮತ್ತು {_SDV} ಎರಡೂ ₹50 ಲಕ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ",
    "No TDS: the price is under ₹50 lakh": "TDS ಇಲ್ಲ: ಬೆಲೆ ₹50 ಲಕ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"ಬೆಲೆ ಅಥವಾ {_SDV} ₹50 ಲಕ್ಷ ಅಥವಾ ಹೆಚ್ಚಿದ್ದಾಗ TDS ಅನ್ವಯಿಸುತ್ತದೆ, ಎರಡರಲ್ಲಿ ಹೆಚ್ಚಿನದರ 1%.",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 393(1) Table item 3(i) ಮತ್ತು ಅದರ Note 3 (ಹಳೆಯ 194IA). ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ.",
    "Information, not advice.": "ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ.",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "ಪ್ರತಿ ಖರೀದಿದಾರರ ಪಾಲು ₹50 ಲಕ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ, ಆದರೆ ಪೂರ್ತಿ ಬೆಲೆ ಅಲ್ಲ. ಎಲ್ಲ ಖರೀದಿದಾರರು ಎಲ್ಲ ಮಾರಾಟಗಾರರಿಗೆ ಸೇರಿ ಕೊಡುವ "
        "ಮೊತ್ತದ ಮೇಲೆ ಮಿತಿ ನೋಡಲಾಗುತ್ತದೆ (Table item 3ರ Note 1), ಆದ್ದರಿಂದ ಪ್ರತಿ ಖರೀದಿದಾರರೂ ಕಡಿತ ಮಾಡುತ್ತಾರೆ.",
    # the payments table
    "Paid to seller": "ಮಾರಾಟಗಾರರಿಗೆ ಕೊಟ್ಟದ್ದು", "Form 141 due": "Form 141 ಕೊನೆಯ ದಿನಾಂಕ", "Add the date": "ದಿನಾಂಕ ಸೇರಿಸಿ",
    "Total": "ಒಟ್ಟು",
    # result rows and working
    "Price": "ಬೆಲೆ", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS ಇದರ ಮೇಲೆ ಲೆಕ್ಕ)",
    "TDS rate": "TDS ದರ", "1% (20% for a seller with no PAN)": "1% (PAN ಇಲ್ಲದ ಮಾರಾಟಗಾರರಿಗೆ 20%)",
    "Total TDS": "ಒಟ್ಟು TDS", "Net paid to seller": "ಮಾರಾಟಗಾರರಿಗೆ ನಿವ್ವಳ ಕೊಟ್ಟದ್ದು",
    "Test": "ಪರೀಕ್ಷೆ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"ಬೆಲೆ ಅಥವಾ {_SDV} ₹50 ಲಕ್ಷ ಅಥವಾ ಹೆಚ್ಚು; TDS ಹೆಚ್ಚಿನದರ ಮೇಲೆ, ಅಂದರೆ {_SDV}",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"ಬೆಲೆ ಅಥವಾ {_SDV} ₹50 ಲಕ್ಷ ಅಥವಾ ಹೆಚ್ಚು; TDS ಹೆಚ್ಚಿನದರ ಮೇಲೆ, ಅಂದರೆ ಬೆಲೆ",
    "Rate": "ದರ", "1%, 20% where the seller gave no PAN (section 397)": "1%, ಮಾರಾಟಗಾರರು PAN ಕೊಡದಿದ್ದಲ್ಲಿ 20% (ಸೆಕ್ಷನ್ 397)",
    "Section 393(1) item 3(i)": "ಸೆಕ್ಷನ್ 393(1) item 3(i)",
    "Each payment, each seller’s share": "ಪ್ರತಿ ಪಾವತಿ, ಪ್ರತಿ ಮಾರಾಟಗಾರರ ಪಾಲು",
    # what to do (hint)
    "What to do.": "ಏನು ಮಾಡಬೇಕು.",
    "Get each seller’s PAN before the first payment.": "ಮೊದಲ ಪಾವತಿಗೆ ಮೊದಲು ಪ್ರತಿ ಮಾರಾಟಗಾರರ PAN ಪಡೆಯಿರಿ.",
    "Deduct from every payment, the token and advances too.": "ಪ್ರತಿ ಪಾವತಿಯಿಂದ ಕಡಿತ ಮಾಡಿ, ಟೋಕನ್ ಮತ್ತು ಮುಂಗಡದಿಂದಲೂ.",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "ಕಡಿತದ ತಿಂಗಳು ಮುಗಿದ 30 ದಿನಗಳೊಳಗೆ ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ Form 141 ಚಲನ್-ಸಹ-ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಮೂಲಕ TDS ಜಮೆ ಮಾಡಿ. TAN ಬೇಕಿಲ್ಲ.",
    "Give the seller the certificate from the portal.": "ಪೋರ್ಟಲ್‌ನಿಂದ ಸಿಗುವ ಪ್ರಮಾಣಪತ್ರವನ್ನು ಮಾರಾಟಗಾರರಿಗೆ ಕೊಡಿ.",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>ಏನು ಮಾಡಬೇಕು.</b><ol><li>ಮೊದಲ ಪಾವತಿಗೆ ಮೊದಲು ಪ್ರತಿ ಮಾರಾಟಗಾರರ PAN ಪಡೆಯಿರಿ.</li><li>ಪ್ರತಿ ಪಾವತಿಯಿಂದ ಕಡಿತ ಮಾಡಿ, ಟೋಕನ್ "
        "ಮತ್ತು ಮುಂಗಡದಿಂದಲೂ.</li><li>ಕಡಿತದ ತಿಂಗಳು ಮುಗಿದ 30 ದಿನಗಳೊಳಗೆ ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ Form 141 ಚಲನ್-ಸಹ-ಸ್ಟೇಟ್‌ಮೆಂಟ್ "
        "ಮೂಲಕ TDS ಜಮೆ ಮಾಡಿ. TAN ಬೇಕಿಲ್ಲ.</li><li>ಪೋರ್ಟಲ್‌ನಿಂದ ಸಿಗುವ ಪ್ರಮಾಣಪತ್ರವನ್ನು ಮಾರಾಟಗಾರರಿಗೆ ಕೊಡಿ.</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "ಪಾಲುಗಳು ಸೇರಿ 100% ಆಗುವುದಿಲ್ಲ: ಅವನ್ನು 100%ಕ್ಕೆ ಅನುಪಾತದಲ್ಲಿ ಹೊಂದಿಸಲಾಗಿದೆ.",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV}ದ ಮೇಲೆ ಲೆಕ್ಕ ಹಾಕಿದ TDS ಒಂದು ಪಾವತಿಗಿಂತ ಹೆಚ್ಚು, ಆದ್ದರಿಂದ ಅದನ್ನು ಪೂರ್ತಿ ಪಾವತಿಯಷ್ಟು ತೋರಿಸಲಾಗಿದೆ: ನೀವು ನಮೂದಿಸಿದ "
        f"{_SDV} ಪರಿಶೀಲಿಸಿ.",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141ರ ಕೊನೆಯ ದಿನಾಂಕಗಳನ್ನು ನೋಡಲು ಪ್ರತಿ ಪಾವತಿಯ ದಿನಾಂಕ ಸೇರಿಸಿ.",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "ತಡವಾಗಿ ಕಡಿತ ಅಥವಾ ಜಮೆ ಮಾಡಿದ್ದಕ್ಕೆ ಬಡ್ಡಿ ಮತ್ತು ಶುಲ್ಕವನ್ನು ಇಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕುವುದಿಲ್ಲ. ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ.",
}

P = [
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% ಅಲ್ಲ, ಬಂಡವಾಳ ಲಾಭದ ದರದಲ್ಲಿ ಕಡಿತ ಮಾಡಿ. <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ಆಸ್ತಿ TDS '
     'ಕ್ಯಾಲ್ಕುಲೇಟರ್</a> (ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ) ನೋಡಿ.'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "ಖರೀದಿದಾರ $1ರ TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "ಖರೀದಿದಾರ $1ರ TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "ಮಾರಾಟಗಾರ $1ಗೆ ಸಿಗುವುದು ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "ಒಟ್ಟು TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 ಪಾವತಿ, ಒಟ್ಟು $2: ಮಾರಾಟಗಾರರಿಗೆ $3 ಸಿಗುತ್ತದೆ. $4, {_SDV}ದ ಪ್ರಕಾರ ಏರಿಸಿ."),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 ಪಾವತಿ, ಒಟ್ಟು $2: ಮಾರಾಟಗಾರರಿಗೆ $3 ಸಿಗುತ್ತದೆ. $4."),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV} $1 ಬೆಲೆಗಿಂತ ಹೆಚ್ಚು, ಆದ್ದರಿಂದ TDS {_SDV}ದ 1%: ಪ್ರತಿ ಪಾವತಿಯ ಮೇಲೆ, $2ರಲ್ಲಿ ಅದರ ಪಾಲು. ಮಾರಾಟಗಾರರಿಗೆ ಆದರೂ ಬೆಲೆಯಿಂದ "
     "ಈ TDS ಕಳೆದೇ ಸಿಗುತ್ತದೆ."),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "ಪಾವತಿಗಳು ಸೇರಿ $1, ಬೆಲೆ $2 ಅಲ್ಲ: ಪರಿಶೀಲಿಸಿ."),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"ಆಸ್ತಿಯ ಮೇಲೆ TDS: $2 ಬೆಲೆಯ ಮೇಲೆ $1 ({_SDV} $3). ಮಾರಾಟಗಾರರಿಗೆ $4 ಸಿಗುತ್ತದೆ."),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "ಆಸ್ತಿಯ ಮೇಲೆ TDS: $2 ಬೆಲೆಯ ಮೇಲೆ $1. ಮಾರಾಟಗಾರರಿಗೆ $3 ಸಿಗುತ್ತದೆ."),
    (r"^TDS in all: " + A + r"$", "ಒಟ್ಟು TDS: $1"),
]
