"""Kannada page hi/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_KN = ("<b>ಪಿತ್ರಾರ್ಜಿತ ಅಥವಾ ಉಡುಗೊರೆ.</b> ನಿಮ್ಮ ವೆಚ್ಚ ಹಿಂದಿನ ಮಾಲೀಕರು ಕೊಟ್ಟದ್ದು, ಮತ್ತು ಅವರು ಇಟ್ಟುಕೊಂಡಿದ್ದ ಅವಧಿಯನ್ನು ನಿಮ್ಮದೆಂದು ಎಣಿಸಲಾಗುತ್ತದೆ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025, ಸೆಕ್ಷನ್ 73(1), ಕೋಷ್ಟಕ ಕ್ರಮ 1; ಸೆಕ್ಷನ್ 2(101)(c) ಮತ್ತು 90(9)-(10); ಹಳೆಯ ಸೆಕ್ಷನ್ 49(1) ಮತ್ತು 2(42A)). 31 ಜನವರಿ 2018ರ ನಿಯಮ ಹಿಂದಿನ ಮಾಲೀಕರ ಖರೀದಿ ದಿನಾಂಕದಿಂದ ಅನ್ವಯಿಸುತ್ತದೆ.")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Kannada page, so the other two go up a level.
_NEXT_KN = ("<b>ಮುಂದೆ ಏನು ಮಾಡಬೇಕು:</b> <a href=\"../advance-tax-calculator/\">ಲಾಭದ ಮೇಲೆ ಮುಂಗಡ ತೆರಿಗೆ ಬೀಳಬಹುದು</a> · <a hreflang=\"en-IN\" href=\"../../which-itr-form/\">ಯಾವ ITR ಫಾರ್ಮ್? (ಅಲ್ಪಾವಧಿ ಲಾಭ, ಅಥವಾ ₹1.25 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ದೀರ್ಘಾವಧಿ ಲಾಭ ಇದ್ದರೆ ಸಾಮಾನ್ಯವಾಗಿ ITR-2)</a> · <a hreflang=\"en-IN\" href=\"../../capital-gains-statement-analyser/\">ಬ್ರೋಕರ್‌ನ ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಇದೆಯೇ?</a>")

PAGE = dict(
    name="ಷೇರು ಬಂಡವಾಳ ಲಾಭ (capital gains) ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"ಷೇರು ಬಂಡವಾಳ ಲಾಭ ಕ್ಯಾಲ್ಕುಲೇಟರ್: STCG, LTCG, ₹1.25 ಲಕ್ಷದ ವಿನಾಯಿತಿ, ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ಮಾರಿದ ಷೇರುಗಳನ್ನು ನಮೂದಿಸಿ: ಪ್ರತಿ ಮಾರಾಟದ ಲಾಭ ಅಥವಾ ನಷ್ಟ, ಅಲ್ಪಾವಧಿ ಅಥವಾ ದೀರ್ಘಾವಧಿ, ₹1.25 ಲಕ್ಷದ ತೆರಿಗೆ-ಮುಕ್ತ ಮಿತಿ, 2018ರ ವೆಚ್ಚದ ನಿಯಮ ಮತ್ತು ನಿಮ್ಮ ಇತರ ಆದಾಯದ ಮೇಲೆ ಬೀಳುವ ತೆರಿಗೆ.",
    blurb="ಮಾರಿದ ಷೇರುಗಳ ಮೇಲೆ ಲಾಭ ಅಥವಾ ನಷ್ಟ, ಅಲ್ಪಾವಧಿ ಅಥವಾ ದೀರ್ಘಾವಧಿ, ₹1.25 ಲಕ್ಷದ ವಿನಾಯಿತಿ ಮತ್ತು ತೆರಿಗೆ.",
    h1="ಷೇರು ಬಂಡವಾಳ ಲಾಭ (capital gains) ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ನೀವು ಮಾರಿದ ಷೇರುಗಳನ್ನು ನಮೂದಿಸಿ: ಯಾವಾಗ ಖರೀದಿಸಿದಿರಿ ಮತ್ತು ಯಾವಾಗ ಮಾರಿದಿರಿ, ಎಷ್ಟು, ಮತ್ತು ಎರಡೂ ಬೆಲೆಗಳು. ಪ್ರತಿ ಮಾರಾಟದ ಲಾಭ ಅಥವಾ ನಷ್ಟ, ಅದು ಅಲ್ಪಾವಧಿಯೋ ದೀರ್ಘಾವಧಿಯೋ, ಅದರ ಎಷ್ಟು ಭಾಗ ತೆರಿಗೆ-ಮುಕ್ತ, ಮತ್ತು ನಿಮ್ಮ ಇತರ ಆದಾಯದ ಮೇಲೆ ಅದಕ್ಕೆ ಎಷ್ಟು ತೆರಿಗೆ ಬೀಳುತ್ತದೆ ಎಂದು ತಿಳಿಯುತ್ತದೆ.",
    small="ಷೇರುಗಳನ್ನು ಭಾರತೀಯ ಎಕ್ಸ್‌ಚೇಂಜ್‌ನಲ್ಲಿ STT ಕಟ್ಟಿ ಮಾರಲಾಗಿದೆ, ನೀವು ಅವನ್ನು ಟ್ರೇಡರ್ ಆಗಿ ಅಲ್ಲ, ಹೂಡಿಕೆದಾರರಾಗಿ ಇಟ್ಟುಕೊಂಡಿದ್ದೀರಿ, ಮತ್ತು ನಿಮ್ಮ ಎಲ್ಲ ಮಾರಾಟಗಳು ಒಂದೇ ತೆರಿಗೆ ವರ್ಷದಲ್ಲಿವೆ ಎಂದು ಭಾವಿಸಲಾಗಿದೆ. ದರಗಳು 23 ಜುಲೈ 2024ರಿಂದ ಆದ ಮಾರಾಟಗಳಿಗೆ. " + SHORT,
    secs=[("ಷೇರುಗಳ ಮೇಲೆ ತೆರಿಗೆ ಹೇಗೆ ಲೆಕ್ಕವಾಗುತ್ತದೆ", [
        "ಲಾಭ: ಮಾರಾಟ ಮೊತ್ತ, ಮೈನಸ್ ಮಾರಾಟದ ಬ್ರೋಕರೇಜ್ ಮತ್ತು ಇತರ ಶುಲ್ಕಗಳು, ಮೈನಸ್ ಷೇರುಗಳ ವೆಚ್ಚ (ಖರೀದಿ ಶುಲ್ಕಗಳು ಸೇರಿ). STT ಕಳೆಯುವುದಿಲ್ಲ.",
        "ಎಷ್ಟು ತಿಂಗಳು ಇಟ್ಟಿದ್ದೀರಿ: ಪಟ್ಟಿ ಮಾಡಿದ (listed) ಷೇರುಗಳನ್ನು 12 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟರೆ ದೀರ್ಘಾವಧಿ, ಪಟ್ಟಿ ಮಾಡದ (unlisted) ಷೇರುಗಳನ್ನು 24 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು. ಅವಧಿಯ ಕೊನೆಯ ದಿನವೇ ಮಾರಿದರೂ ಅದು ಅಲ್ಪಾವಧಿಯೇ.",
        "2018ರ ನಿಯಮ: 1 ಫೆಬ್ರವರಿ 2018ಕ್ಕೆ ಮೊದಲು ಖರೀದಿಸಿದ ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳ ವೆಚ್ಚ, ನೀವು ಕೊಟ್ಟ ಬೆಲೆ ಮತ್ತು (31 ಜನವರಿ 2018ರ ಬೆಲೆ ಮತ್ತು ಮಾರಾಟ ಬೆಲೆಗಳಲ್ಲಿ ಕಡಿಮೆಯದು) ಇವುಗಳಲ್ಲಿ ಹೆಚ್ಚಿನದು ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ.",
        "ನಷ್ಟದ ಹೊಂದಾಣಿಕೆ: ಅಲ್ಪಾವಧಿ ನಷ್ಟ ಯಾವುದೇ ಲಾಭದಿಂದ ಕಳೆಯುತ್ತದೆ, ದೀರ್ಘಾವಧಿ ನಷ್ಟ ದೀರ್ಘಾವಧಿ ಲಾಭದಿಂದ ಮಾತ್ರ. ರಿಟರ್ನ್ ಸಮಯಕ್ಕೆ ಸಲ್ಲಿಸಿದ್ದರೆ ಉಳಿದ ನಷ್ಟ 8 ವರ್ಷ ಮುಂದಕ್ಕೆ ಹೋಗುತ್ತದೆ.",
        "₹1.25 ಲಕ್ಷದ ವಿನಾಯಿತಿ: ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್‌ಗಳ ದೀರ್ಘಾವಧಿ ಲಾಭದ ಮೊದಲ ₹1,25,000 ಪ್ರತಿ ವರ್ಷ ತೆರಿಗೆ-ಮುಕ್ತ. ಇದು ವರ್ಷದ ಎಲ್ಲ ಮಾರಾಟಗಳು ಮತ್ತು ಫಂಡ್‌ಗಳಿಗೆ ಒಂದೇ ಮಿತಿ.",
        "ತೆರಿಗೆ: ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳ ಅಲ್ಪಾವಧಿ ಲಾಭಕ್ಕೆ 20%, ದೀರ್ಘಾವಧಿಗೆ 12.5%. ಪಟ್ಟಿ ಮಾಡದ ಷೇರುಗಳ ಅಲ್ಪಾವಧಿ ಲಾಭ ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಸೇರಿ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ. ನಂತರ ಸರ್‌ಚಾರ್ಜ್ (surcharge), ಈ ಲಾಭಗಳ ಮೇಲೆ 15%ಕ್ಕೆ ಸೀಮಿತ, ಮತ್ತು 4% ಸೆಸ್ (cess)."]),
          ("ಗಮನದಲ್ಲಿಡಿ", [
        "₹1.25 ಲಕ್ಷ, 2018ರ ನಿಯಮ ಮತ್ತು ಸರ್‌ಚಾರ್ಜ್‌ನ 15% ಮಿತಿ ಹಳೆಯ ಮತ್ತು ಹೊಸ, ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಒಂದೇ. ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ 87A ರಿಬೇಟ್ (rebate) ಈ ಲಾಭಗಳ ತೆರಿಗೆಯನ್ನು ಕಡಿಮೆ ಮಾಡುವುದಿಲ್ಲ.",
        "ನಿವಾಸಿಯ ಇತರ ಆದಾಯ ಮೂಲ ವಿನಾಯಿತಿ ಮಿತಿಗಿಂತ ಕಡಿಮೆ ಇದ್ದರೆ, ಉಳಿದ ಭಾಗ ಮೊದಲು ಲಾಭದಿಂದ ಕಳೆಯುತ್ತದೆ.",
        "ಡಿಮ್ಯಾಟ್ ಖಾತೆಯ ಷೇರುಗಳು ಖರೀದಿಸಿದ ಕ್ರಮದಲ್ಲೇ ಮಾರಾಟವಾದವು ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ (ಮೊದಲು ಬಂದದ್ದು ಮೊದಲು ಹೋಗುತ್ತದೆ). ಬೇರೆ ಬೇರೆ ದಿನ ಖರೀದಿಸಿದ್ದರೆ ಪ್ರತಿ ಖರೀದಿಗೆ ಬೇರೆ ಸಾಲು ನಮೂದಿಸಿ.",
        "ಪಿತ್ರಾರ್ಜಿತ ಅಥವಾ ಉಡುಗೊರೆಯಾಗಿ ಬಂದ ಷೇರುಗಳು: ಹಿಂದಿನ ಮಾಲೀಕರ ವೆಚ್ಚ ಮತ್ತು ಅವರು ಇಟ್ಟುಕೊಂಡಿದ್ದ ಅವಧಿ ನಿಮ್ಮದೆಂದು ಎಣಿಸಲಾಗುತ್ತದೆ.",
        "ಇಂಟ್ರಾಡೇ ಮತ್ತು F&O ವ್ಯವಹಾರಗಳು ವ್ಯಾಪಾರ ಆದಾಯ, ಬಂಡವಾಳ ಲಾಭವಲ್ಲ. 2026-27ರಿಂದ ಕಂಪನಿಯ ಬೈಬ್ಯಾಕ್ (buyback) ಕೂಡ ಬಂಡವಾಳ ಲಾಭ: ಅದನ್ನು ಬೈಬ್ಯಾಕ್ ಬೆಲೆಯಲ್ಲಿ ಮಾರಾಟವಾಗಿ ನಮೂದಿಸಿ."])])

W = {
    "Jan": "ಜನವರಿ", "Feb": "ಫೆಬ್ರವರಿ", "Mar": "ಮಾರ್ಚ್", "Apr": "ಏಪ್ರಿಲ್", "Jun": "ಜೂನ್", "Jul": "ಜುಲೈ", "Aug": "ಆಗಸ್ಟ್",
    "Sep": "ಸೆಪ್ಟೆಂಬರ್", "Oct": "ಅಕ್ಟೋಬರ್", "Nov": "ನವೆಂಬರ್", "Dec": "ಡಿಸೆಂಬರ್",
    "the purchase date": "ಖರೀದಿ ದಿನಾಂಕ", "the sale date": "ಮಾರಾಟ ದಿನಾಂಕ", "the quantity": "ಸಂಖ್ಯೆ",
    "the buy price": "ಖರೀದಿ ಬೆಲೆ", "the sell price": "ಮಾರಾಟ ಬೆಲೆ",
    "long-term, 12.5% over ₹1.25 lakh": "ದೀರ್ಘಾವಧಿ, ₹1.25 ಲಕ್ಷಕ್ಕಿಂತ ಮೇಲೆ 12.5%", "short-term, 20%": "ಅಲ್ಪಾವಧಿ, 20%",
    "long-term, 12.5%": "ದೀರ್ಘಾವಧಿ, 12.5%", "short-term, slab rate": "ಅಲ್ಪಾವಧಿ, ಸ್ಲ್ಯಾಬ್ ದರ",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "ನಿಮಗೆ ಅವು ಹೇಗೆ ಬಂದವು",
    "Did you buy the shares you sold, or inherit them?": "ನೀವು ಮಾರಿದ ಷೇರುಗಳನ್ನು ಖರೀದಿಸಿದ್ದೀರಾ, ಅಥವಾ ಪಿತ್ರಾರ್ಜಿತವಾಗಿ ಬಂದವೇ?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>ಖರೀದಿಸಿದ್ದು</b>: ನಿಮ್ಮ ಸ್ವಂತ ಖರೀದಿ ದಿನಾಂಕ ಮತ್ತು ಬೆಲೆ ನಮೂದಿಸಿ. <b>ಪಿತ್ರಾರ್ಜಿತ, ಅಥವಾ ಉಡುಗೊರೆ ಅಥವಾ ಉಯಿಲಿನಿಂದ ಬಂದದ್ದು</b>: ಹಿಂದಿನ ಮಾಲೀಕರ ಖರೀದಿ ದಿನಾಂಕ ಮತ್ತು ವೆಚ್ಚ ನಮೂದಿಸಿ, ಏಕೆಂದರೆ ಅವರ ಅವಧಿ ಮತ್ತು ವೆಚ್ಚ ನಿಮ್ಮದೆಂದು ಎಣಿಕೆಯಾಗುತ್ತದೆ.",
    "Bought them": "ಖರೀದಿಸಿದ್ದು", "Inherited, or got by gift or will": "ಪಿತ್ರಾರ್ಜಿತ, ಅಥವಾ ಉಡುಗೊರೆ ಅಥವಾ ಉಯಿಲಿನಿಂದ ಬಂದದ್ದು",
    "Your sales": "ನಿಮ್ಮ ಮಾರಾಟಗಳು", "Sale": "ಮಾರಾಟ",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "ನೀವು ಮಾರಿದ ಪ್ರತಿ ಖರೀದಿಗೆ ಒಂದು ಸಾಲು. ಬೇರೆ ಬೇರೆ ದಿನ ಖರೀದಿಸಿದ ಷೇರುಗಳನ್ನು ಮಾರಿದ್ದೀರಾ? ಪ್ರತಿ ದಿನಕ್ಕೆ ಒಂದು ಸಾಲು ಸೇರಿಸಿ.",
    "Share name": "ಷೇರಿನ ಹೆಸರು", "Optional, to tell the sales apart": "ಐಚ್ಛಿಕ, ಮಾರಾಟಗಳನ್ನು ಬೇರ್ಪಡಿಸಿ ಗುರುತಿಸಲು",
    "Kind of share": "ಷೇರಿನ ಬಗೆ", "Listed share, bought and sold on an exchange": "ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರು, ಎಕ್ಸ್‌ಚೇಂಜ್‌ನಲ್ಲಿ ಖರೀದಿಸಿ ಮಾರಿದ್ದು",
    "Listed share, STT not paid when you bought it": "ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರು, ಖರೀದಿಸುವಾಗ STT ಕಟ್ಟಿಲ್ಲ", "Unlisted share": "ಪಟ್ಟಿ ಮಾಡದ ಷೇರು",
    "Bought on": "ಖರೀದಿಸಿದ ದಿನ", "Sold on": "ಮಾರಿದ ದಿನ", "Quantity": "ಸಂಖ್ಯೆ", "Number of shares sold": "ಮಾರಿದ ಷೇರುಗಳ ಸಂಖ್ಯೆ",
    "Buy price a share": "ಪ್ರತಿ ಷೇರಿನ ಖರೀದಿ ಬೆಲೆ", "₹, without charges. 0 for bonus shares.": "₹, ಶುಲ್ಕಗಳಿಲ್ಲದೆ. ಬೋನಸ್ ಷೇರುಗಳಿಗೆ 0.",
    "Sell price a share": "ಪ್ರತಿ ಷೇರಿನ ಮಾರಾಟ ಬೆಲೆ", "₹, without charges": "₹, ಶುಲ್ಕಗಳಿಲ್ಲದೆ",
    "Charges and the 2018 price": "ಶುಲ್ಕಗಳು ಮತ್ತು 2018ರ ಬೆಲೆ",
    "Charges when buying": "ಖರೀದಿಸುವಾಗಿನ ಶುಲ್ಕಗಳು", "Brokerage, stamp duty, GST on them. Leave out STT.": "ಬ್ರೋಕರೇಜ್, ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ, ಅವುಗಳ ಮೇಲಿನ GST. STT ಬಿಟ್ಟುಬಿಡಿ.",
    "Charges when selling": "ಮಾರುವಾಗಿನ ಶುಲ್ಕಗಳು", "Brokerage, DP charges, GST on them. Leave out STT.": "ಬ್ರೋಕರೇಜ್, DP ಶುಲ್ಕ, ಅವುಗಳ ಮೇಲಿನ GST. STT ಬಿಟ್ಟುಬಿಡಿ.",
    "Price on 31 January 2018 a share": "31 ಜನವರಿ 2018ರಂದು ಪ್ರತಿ ಷೇರಿನ ಬೆಲೆ",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "1 ಫೆಬ್ರವರಿ 2018ಕ್ಕೆ ಮೊದಲು ಖರೀದಿಸಿದ ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳಿಗೆ ಮಾತ್ರ: ಆ ದಿನದ ಅತಿ ಹೆಚ್ಚು ಬೆಲೆ",
    "Add another sale": "ಇನ್ನೊಂದು ಮಾರಾಟ ಸೇರಿಸಿ",
    "Your income": "ನಿಮ್ಮ ಆದಾಯ", "Your other taxable income this year": "ಈ ವರ್ಷದ ನಿಮ್ಮ ಇತರ ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಆದಾಯ",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "ಕಡಿತಗಳ ನಂತರದ ಸಂಬಳ, ಬಡ್ಡಿ, ಬಾಡಿಗೆ ಇತ್ಯಾದಿ, ಈ ಲಾಭಗಳನ್ನು ಬಿಟ್ಟು. ಇಲ್ಲದಿದ್ದರೆ 0.",
    "Tax regime": "ತೆರಿಗೆ ಪದ್ಧತಿ",     "Where you live for tax": "ತೆರಿಗೆಗಾಗಿ ನಿಮ್ಮ ನಿವಾಸ",
    "The rest of your year": "ನಿಮ್ಮ ವರ್ಷದ ಉಳಿದ ಭಾಗ",
    "Other long-term gains on listed shares and equity funds this year": "ಈ ವರ್ಷ ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್‌ಗಳ ಇತರ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "ಬೇರೆಡೆ ಮಾರಿದ್ದು. ₹1.25 ಲಕ್ಷದ ತೆರಿಗೆ-ಮುಕ್ತ ಮಿತಿ ಇವೆಲ್ಲಕ್ಕೂ ಒಂದೇ.",
    "Other short-term gains on listed shares and equity funds this year": "ಈ ವರ್ಷ ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್‌ಗಳ ಇತರ ಅಲ್ಪಾವಧಿ ಲಾಭಗಳು",
    "Taxed at 20%": "20% ತೆರಿಗೆ",
    "Long-term capital losses brought forward": "ಹಿಂದಿನಿಂದ ಬಂದ ದೀರ್ಘಾವಧಿ ಬಂಡವಾಳ ನಷ್ಟಗಳು",
    "From returns for the last 8 years, filed on time": "ಕಳೆದ 8 ವರ್ಷಗಳ, ಸಮಯಕ್ಕೆ ಸಲ್ಲಿಸಿದ ರಿಟರ್ನ್‌ಗಳಿಂದ",
    "Short-term capital losses brought forward": "ಹಿಂದಿನಿಂದ ಬಂದ ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ನಷ್ಟಗಳು",
    "Can meet any capital gain": "ಯಾವುದೇ ಬಂಡವಾಳ ಲಾಭದ ವಿರುದ್ಧ ಹೊಂದಿಸಬಹುದು",
    "Previous owner’s purchase date": "ಹಿಂದಿನ ಮಾಲೀಕರ ಖರೀದಿ ದಿನಾಂಕ", "Previous owner’s cost a share": "ಹಿಂದಿನ ಮಾಲೀಕರ ಪ್ರತಿ ಷೇರಿನ ವೆಚ್ಚ",
    "Previous owner’s charges when buying": "ಹಿಂದಿನ ಮಾಲೀಕರ ಖರೀದಿ ಶುಲ್ಕಗಳು",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "ಲಾಭ ಮತ್ತು ತೆರಿಗೆ ನೋಡಲು ಮಾರಾಟ ಸೇರಿಸಿ.",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "ಮಾರಾಟ ಸೇರಿಸಿ: ಖರೀದಿಸಿದ ಮತ್ತು ಮಾರಿದ ದಿನಾಂಕಗಳು, ಸಂಖ್ಯೆ ಮತ್ತು ಎರಡೂ ಬೆಲೆಗಳು.",
    "No tax": "ತೆರಿಗೆ ಇಲ್ಲ", "<em>No tax</em> on these sales": "ಈ ಮಾರಾಟಗಳ ಮೇಲೆ <em>ತೆರಿಗೆ ಇಲ್ಲ</em>",
    "Losses cancel the gains.": "ನಷ್ಟಗಳು ಲಾಭಗಳನ್ನು ಸರಿದೂಗಿಸುತ್ತವೆ.",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "ಲಾಭಗಳು ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್‌ಗಳ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು, ವರ್ಷಕ್ಕೆ ತೆರಿಗೆ-ಮುಕ್ತವಾದ ₹1.25 ಲಕ್ಷದೊಳಗೆ.",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "ನಿಮ್ಮ ಇತರ ಆದಾಯ ಎಷ್ಟು ಕಡಿಮೆ ಇದೆಯೆಂದರೆ ಬಳಸದ ಮೂಲ ವಿನಾಯಿತಿ ಅಥವಾ ರಿಬೇಟ್ ತೆರಿಗೆಯನ್ನು ಭರಿಸುತ್ತದೆ.",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್‌ಗಳ ನಿಮ್ಮ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು ₹1.25 ಲಕ್ಷದ ಮುಕ್ತ ಮಿತಿಯೊಳಗಿವೆ.",
    "Held": "ಇಟ್ಟ ಅವಧಿ", "Taxed as": "ತೆರಿಗೆ ಬಗೆ", "Cost": "ವೆಚ್ಚ", "Sale value less charges": "ಮಾರಾಟ ಮೌಲ್ಯ ಮೈನಸ್ ಶುಲ್ಕಗಳು", "Gain or loss": "ಲಾಭ ಅಥವಾ ನಷ್ಟ",
    "Short-term, listed shares (20%)": "ಅಲ್ಪಾವಧಿ, ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು (20%)", "Short-term, unlisted shares (your slab rate)": "ಅಲ್ಪಾವಧಿ, ಪಟ್ಟಿ ಮಾಡದ ಷೇರುಗಳು (ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರ)",
    "Long-term, listed shares": "ದೀರ್ಘಾವಧಿ, ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು", "Long-term, unlisted shares (12.5%)": "ದೀರ್ಘಾವಧಿ, ಪಟ್ಟಿ ಮಾಡದ ಷೇರುಗಳು (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "ದೀರ್ಘಾವಧಿ, ₹1.25 ಲಕ್ಷಕ್ಕಿಂತ ಮೇಲೆ 12.5%", "Short-term, 20%": "ಅಲ್ಪಾವಧಿ, 20%",
    "Long-term, 12.5%": "ದೀರ್ಘಾವಧಿ, 12.5%", "Short-term, slab rate": "ಅಲ್ಪಾವಧಿ, ಸ್ಲ್ಯಾಬ್ ದರ",
    "Of which tax-free, up to ₹1.25 lakh a year": "ಇದರಲ್ಲಿ ತೆರಿಗೆ-ಮುಕ್ತ, ವರ್ಷಕ್ಕೆ ₹1.25 ಲಕ್ಷದವರೆಗೆ",
    "Your tax with these gains": "ಈ ಲಾಭಗಳ ಸಹಿತ ನಿಮ್ಮ ತೆರಿಗೆ", "Your tax without them": "ಇವಿಲ್ಲದೆ ನಿಮ್ಮ ತೆರಿಗೆ", "Extra tax": "ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ",
    "Next steps:": "ಮುಂದಿನ ಹೆಜ್ಜೆಗಳು:", "Gains can mean advance tax": "ಲಾಭಗಳಿಂದ ಮುಂಗಡ ತೆರಿಗೆ ಬೀಳಬಹುದು",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "ಯಾವ ITR ಫಾರ್ಮ್? (ಅಲ್ಪಾವಧಿ ಲಾಭ, ಅಥವಾ ₹1.25 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ದೀರ್ಘಾವಧಿ ಲಾಭ ಇದ್ದರೆ ಸಾಮಾನ್ಯವಾಗಿ ITR-2)",
    "Got a broker statement?": "ಬ್ರೋಕರ್‌ನ ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಇದೆಯೇ?",
    _NEXT_EN: _NEXT_KN,
    "Inherited or gifted.": "ಪಿತ್ರಾರ್ಜಿತ ಅಥವಾ ಉಡುಗೊರೆ.", _INH: _INH_KN,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_KN.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“ಶುಲ್ಕಗಳು ಮತ್ತು 2018ರ ಬೆಲೆ” ಅಡಿಯಲ್ಲಿ 31 ಜನವರಿ 2018ರ ಅತಿ ಹೆಚ್ಚು ಬೆಲೆ ಸೇರಿಸಿ, ನಿಮ್ಮ ವೆಚ್ಚ ಹೆಚ್ಚಾಗಬಹುದು, ಇದರಿಂದ ಲಾಭ ಕಡಿಮೆಯಾಗುತ್ತದೆ.",
    "Other gains you entered": "ನೀವು ನಮೂದಿಸಿದ ಇತರ ಲಾಭಗಳು", "Losses set off": "ಹೊಂದಿಸಿದ ನಷ್ಟಗಳು",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "ಅಲ್ಪಾವಧಿ ನಷ್ಟ ಯಾವುದೇ ಲಾಭದ ವಿರುದ್ಧ, ದೀರ್ಘಾವಧಿ ನಷ್ಟ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳ ವಿರುದ್ಧ ಮಾತ್ರ. ಹಿಂದಿನಿಂದ ಬಂದ ನಷ್ಟಗಳೂ ಹಾಗೆಯೇ.",
    "Tax-free long-term gains on listed shares and equity funds": "ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್‌ಗಳ ತೆರಿಗೆ-ಮುಕ್ತ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು",
    "Tax on your income and these gains": "ನಿಮ್ಮ ಆದಾಯ ಮತ್ತು ಈ ಲಾಭಗಳ ಮೇಲಿನ ತೆರಿಗೆ",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "ಸ್ಲ್ಯಾಬ್‌ಗಳು, ವಿಶೇಷ ದರಗಳು, ರಿಬೇಟ್, ಸರ್‌ಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್, ಸ್ಲ್ಯಾಬ್ ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ನ ಅದೇ ಎಂಜಿನ್‌ನಿಂದ ಲೆಕ್ಕ",
    "Less tax without them": "ಇವಿಲ್ಲದ ತೆರಿಗೆ ಕಳೆಯಿರಿ", "Your other income, and any other gains you entered": "ನಿಮ್ಮ ಇತರ ಆದಾಯ, ಮತ್ತು ನೀವು ನಮೂದಿಸಿದ ಇತರ ಲಾಭಗಳು",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (ಸೆಕ್ಯುರಿಟೀಸ್ ವಹಿವಾಟು ತೆರಿಗೆ) ಲಾಭದಿಂದ ಕಳೆಯುವುದಿಲ್ಲ. ಅಲ್ಪಾವಧಿ ಲಾಭಕ್ಕೆ ಮಾರಾಟದ ಮೇಲೆ STT ಬೇಕು; ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳ ದೀರ್ಘಾವಧಿ ಲಾಭಕ್ಕೆ ಖರೀದಿಯ ಮೇಲೂ ಬೇಕು, ಸರ್ಕಾರ ಸೂಚಿಸಿದ ವಿನಾಯಿತಿಗಳೊಂದಿಗೆ. ದರಗಳು 23 ಜುಲೈ 2024ರಿಂದ ಆದ ಮಾರಾಟಗಳಿಗೆ.",
    "Bought": "ಖರೀದಿ", "Sold": "ಮಾರಾಟ",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "ಮಾರಾಟ $1"),
    (r"^Trade (\d+)$", "ವ್ಯವಹಾರ $1"),
    (r"^Table: (.+) \(scrollable\)$", "ಕೋಷ್ಟಕ: $1 (ಸ್ಕ್ರೋಲ್ ಮಾಡಿ)"),
    (r"^1 month$", "1 ತಿಂಗಳು"),
    (r"^(\d+) months?$", "$1 ತಿಂಗಳು"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 ಮತ್ತು $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 ಮತ್ತು $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "ಮಾರಾಟ $1 ಇನ್ನೂ ಎಣಿಕೆಯಾಗಿಲ್ಲ: $2 ನಮೂದಿಸಿ."),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "ಮಾರಾಟ $1: ಮಾರಾಟ ದಿನಾಂಕ ಖರೀದಿ ದಿನಾಂಕಕ್ಕಿಂತ ಮೊದಲಿದೆ. ಎರಡೂ ದಿನಾಂಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ."),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "ಮಾರಾಟ $1, ಇಂದಿನ ಬಂಡವಾಳ ಲಾಭ ದರಗಳು ಶುರುವಾದ 23 ಜುಲೈ 2024ಕ್ಕಿಂತ ಮೊದಲಿನದು. ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಆ ದಿನ ಅಥವಾ ನಂತರದ ಮಾರಾಟಗಳಿಗಾಗಿ."),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "ನಿಮ್ಮ ಮಾರಾಟಗಳು ಬೇರೆ ಬೇರೆ ತೆರಿಗೆ ವರ್ಷಗಳಲ್ಲಿವೆ ($1). ಪ್ರತಿ ವರ್ಷಕ್ಕೆ ತನ್ನದೇ ₹1.25 ಲಕ್ಷದ ವಿನಾಯಿತಿ ಮತ್ತು ಸ್ಲ್ಯಾಬ್‌ಗಳಿವೆ, ಆದ್ದರಿಂದ ಒಮ್ಮೆಗೆ ಒಂದು ವರ್ಷದ ಮಾರಾಟಗಳನ್ನು ನಮೂದಿಸಿ."),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "ಈ ಮಾರಾಟಗಳ ಮೇಲೆ ತೆರಿಗೆ: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> ನಷ್ಟ, ಆದ್ದರಿಂದ ತೆರಿಗೆ ಇಲ್ಲ"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "ಇದು ನಿಮ್ಮ $2 ಲಾಭದ $1."),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "ನೀವು ಕೊನೆಯ ದಿನಾಂಕದೊಳಗೆ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದರೆ $1 ನಷ್ಟ 8 ವರ್ಷ ಮುಂದಕ್ಕೆ ಹೋಗುತ್ತದೆ."),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "ಈ ಮಾರಾಟ ತೆರಿಗೆ ವರ್ಷ $1ರ ನಂತರದ್ದು; ಅಂಕಿಗಳು $2ರ ಸ್ಲ್ಯಾಬ್‌ಗಳಿಂದ."),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>ಮಾರಾಟ $1 1 ಫೆಬ್ರವರಿ 2018ಕ್ಕೆ ಮೊದಲು ಖರೀದಿಸಿದ್ದು.</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "ಮಾರಾಟ $1 1 ಫೆಬ್ರವರಿ 2018ಕ್ಕೆ ಮೊದಲು ಖರೀದಿಸಿದ್ದು."),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>ಮಾರಾಟ $1:</b> $2"),
    (r"^Sale (\d+):$", "ಮಾರಾಟ $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 ಜನವರಿ 2018ರ ಮೌಲ್ಯದಿಂದಾಗಿ ವೆಚ್ಚ $1ರಿಂದ $2ಕ್ಕೆ ಏರಿದೆ."),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>ಮಾರಾಟ $1 ದೀರ್ಘಾವಧಿ ಆಗಲು $2 ದಿನ ಬಾಕಿ ಇತ್ತು.</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "ಮಾರಾಟ $1 ದೀರ್ಘಾವಧಿ ಆಗಲು $2 ದಿನ ಬಾಕಿ ಇತ್ತು."),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 ಅಥವಾ ನಂತರ ಮಾರಿದ್ದರೆ, ಲಾಭಕ್ಕೆ 20% ಬದಲು 12.5% ತೆರಿಗೆ ಬೀಳುತ್ತಿತ್ತು."),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; ವೆಚ್ಚ $2. ಇಟ್ಟ ಅವಧಿ $3: $4."),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 ಮಾರಾಟ$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 ಶುಲ್ಕ = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", $1 ಶುಲ್ಕ ಕಳೆದು"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 ಜನವರಿ 2018ಕ್ಕಾಗಿ $1ಕ್ಕೆ ಏರಿಸಲಾಗಿದೆ"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "ದೀರ್ಘಾವಧಿ $1, ಅಲ್ಪಾವಧಿ $2. ಇವು ಅದೇ ಮಿತಿಗಳಲ್ಲಿ ಎಣಿಕೆಯಾಗುತ್ತವೆ."),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "ವರ್ಷದ ಮೊದಲ $1 (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 198; ಹಿಂದೆ 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1ರಲ್ಲಿ ನನ್ನ ಷೇರು ಮಾರಾಟಗಳ ಮೇಲೆ ತೆರಿಗೆ: $3 ಲಾಭದ ಮೇಲೆ $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "ಲಿಸ್ಟೆಡ್ ಎಂದು ಪರಿಗಣಿಸಲಾಗಿದೆ",
    "Regime and residence":
        "ಪದ್ಧತಿ ಮತ್ತು ವಾಸ",
    "New, resident":
        "ಹೊಸ, ನಿವಾಸಿ",
    "Inherited, a gift?":
        "ಆನುವಂಶಿಕವಾಗಿ ಬಂದದ್ದೇ, ಉಡುಗೊರೆಯೇ?",
})
