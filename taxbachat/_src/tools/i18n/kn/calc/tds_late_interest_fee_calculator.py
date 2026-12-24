"""Kannada page hi/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS ವಿಳಂಬದ ಬಡ್ಡಿ ಮತ್ತು ತಡ ಶುಲ್ಕ",
    title=f"TDS ವಿಳಂಬದ ಬಡ್ಡಿ ಮತ್ತು ತಡ ಶುಲ್ಕ ಕ್ಯಾಲ್ಕುಲೇಟರ್, ಕನ್ನಡದಲ್ಲಿ | {C.SITE_NAME}",
    desc=f"TDS ತಡವಾಗಿ ಕಡಿತ ಮಾಡಿದಿರಾ, ಕಡಿತವೇ ಮಾಡಲಿಲ್ಲವೇ ಅಥವಾ ತಡವಾಗಿ ಜಮೆ ಮಾಡಿದಿರಾ? ತಿಂಗಳಿಗೆ {_R1} ಮತ್ತು {_R15} ಬಡ್ಡಿ ಮತ್ತು ತಡವಾಗಿ ಸಲ್ಲಿಸಿದ ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ಗೆ ದಿನಕ್ಕೆ {_FEE} ಶುಲ್ಕವನ್ನು ಪ್ರತಿ ಹಂತದೊಂದಿಗೆ ನೋಡಿ.",
    blurb=f"TDS ತಡವಾಗಿ ಕಡಿತ ಅಥವಾ ಜಮೆ ಮಾಡಿದರೆ ತಿಂಗಳಿಗೆ {_R1} ಮತ್ತು {_R15} ಬಡ್ಡಿ, ಮತ್ತು ತಡವಾಗಿ ಸಲ್ಲಿಸಿದ ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ಗೆ ದಿನಕ್ಕೆ {_FEE} ಶುಲ್ಕ.",
    h1="TDS ವಿಳಂಬದ ಬಡ್ಡಿ ಮತ್ತು ತಡ ಶುಲ್ಕ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ಉದ್ಯೋಗದಾತರು, ವ್ಯಾಪಾರಗಳು, ಬಾಡಿಗೆಯ ಮೇಲೆ TDS ಕಡಿತ ಮಾಡುವ ಬಾಡಿಗೆದಾರರು ಅಥವಾ ಆಸ್ತಿ ಖರೀದಿದಾರರಿಗಾಗಿ. TDS ಮೊತ್ತ, ಅದನ್ನು ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ದಿನಾಂಕ, ನೀವು ಯಾವಾಗ ಕಡಿತ ಮಾಡಿದಿರಿ ಮತ್ತು ಜಮೆ ಮಾಡಿದಿರಿ, ಮತ್ತು ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಯಾವಾಗ ಸಲ್ಲಿಸಿದಿರಿ ಎಂದು ನಮೂದಿಸಿ. ವಿಳಂಬದ ಪ್ರತಿ ತಿಂಗಳ ಬಡ್ಡಿ ಮತ್ತು ತಡ ಶುಲ್ಕವನ್ನು ಲೆಕ್ಕದ ಪ್ರತಿ ಹಂತದೊಂದಿಗೆ ನೋಡಿ.",
    small="1 ಏಪ್ರಿಲ್ 2026ರಿಂದ ಬರಬೇಕಾದ TDSಗಾಗಿ, ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಅಡಿಯಲ್ಲಿ, ಸರ್ಕಾರಿ ಕಚೇರಿ ಅಲ್ಲದ ಪಾವತಿದಾರರಿಗಾಗಿ. TDSನ ಒಂದು ಮೊತ್ತ, ಒಂದೇ ಸಲ ಜಮೆ. ಬಡ್ಡಿ ನಮೂದಿಸಿದ TDS ಮೊತ್ತದ ಮೇಲೆ, ಹತ್ತಿರದ ರೂಪಾಯಿಗೆ. ಇದು ಲೆಕ್ಕದ ಹಾಳೆ (worksheet): ಕೇಳಲಾಗುವ ಮೊತ್ತವನ್ನು TRACESನಲ್ಲಿ TDS ಪ್ರಕ್ರಿಯೆ ನಿರ್ಧರಿಸುತ್ತದೆ. " + SHORT,
    secs=[("ಏನು ಬೀಳುತ್ತದೆ, ಮತ್ತು ಯಾವಾಗಿನಿಂದ", [
        f"TDS ಕಡಿತ ಮಾಡಲಿಲ್ಲ, ಅಥವಾ ತಡವಾಗಿ ಮಾಡಿದಿರಿ: ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ದಿನಾಂಕದಿಂದ ಕಡಿತ ಮಾಡಿದ ದಿನಾಂಕದವರೆಗೆ, ಪ್ರತಿ ತಿಂಗಳು ಅಥವಾ ತಿಂಗಳ ಭಾಗಕ್ಕೆ {_R1} ಬಡ್ಡಿ (ಸೆಕ್ಷನ್ 398(3)(a)(i), ಹಳೆಯ 201(1A)(i)).",
        f"ಕಡಿತ ಮಾಡಿದಿರಿ, ಆದರೆ ತಡವಾಗಿ ಜಮೆ ಮಾಡಿದಿರಿ: ಕಡಿತ ಮಾಡಿದ ದಿನಾಂಕದಿಂದ (ಜಮೆಯ ಕೊನೆಯ ದಿನಾಂಕದಿಂದ ಅಲ್ಲ) ಜಮೆ ಮಾಡಿದ ದಿನಾಂಕದವರೆಗೆ, ಪ್ರತಿ ತಿಂಗಳು ಅಥವಾ ತಿಂಗಳ ಭಾಗಕ್ಕೆ {_R15} ಬಡ್ಡಿ (ಸೆಕ್ಷನ್ 398(3)(a)(ii), ಹಳೆಯ 201(1A)(ii)).",
        f"ಸ್ಟೇಟ್‌ಮೆಂಟ್ ತಡವಾಗಿ ಸಲ್ಲಿಸಿದಿರಿ: ಕೊನೆಯ ದಿನಾಂಕದ ಮರುದಿನದಿಂದ ಸಲ್ಲಿಸಿದ ದಿನದವರೆಗೆ ದಿನಕ್ಕೆ {_FEE}, ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ನ TDSಗೆ ಸೀಮಿತ (ಸೆಕ್ಷನ್ 427, ಹಳೆಯ 234E).",
        "ಬಡ್ಡಿ ಸರಳ ಬಡ್ಡಿ. ಒಂದೇ TDSಗೆ ಎರಡೂ ಭಾಗಗಳು ಬೀಳಬಹುದು. ಬಡ್ಡಿಯನ್ನು ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಸಲ್ಲಿಸುವ ಮೊದಲು ಕಟ್ಟಬೇಕು (ಸೆಕ್ಷನ್ 398(3)(b)), ಶುಲ್ಕವನ್ನೂ (ಸೆಕ್ಷನ್ 427(2)(b))."]),
          ("ಬಳಸಿದ ಕೊನೆಯ ದಿನಾಂಕಗಳು", [
        "ಜಮೆ, Form 138, 140, 144: ಮುಂದಿನ ತಿಂಗಳ 7ನೇ ತಾರೀಖಿನೊಳಗೆ; ಮಾರ್ಚ್‌ನಲ್ಲಿ ಕಡಿತವಾದ TDS 30 ಏಪ್ರಿಲ್‌ನೊಳಗೆ (ಆದಾಯ ತೆರಿಗೆ ನಿಯಮಗಳು, 2026ರ ನಿಯಮ 218(2)).",
        "ಜಮೆ ಮತ್ತು ಸ್ಟೇಟ್‌ಮೆಂಟ್, Form 141: ಕಡಿತದ ತಿಂಗಳು ಮುಗಿದ 30 ದಿನಗಳೊಳಗೆ (ನಿಯಮ 218(3) ಮತ್ತು 219(5)).",
        "ತ್ರೈಮಾಸಿಕ ಸ್ಟೇಟ್‌ಮೆಂಟ್, Form 138, 140, 144: 31 ಜುಲೈ (ಏಪ್ರಿಲ್‌ನಿಂದ ಜೂನ್), 31 ಅಕ್ಟೋಬರ್ (ಜುಲೈನಿಂದ ಸೆಪ್ಟೆಂಬರ್), 31 ಜನವರಿ (ಅಕ್ಟೋಬರ್‌ನಿಂದ ಡಿಸೆಂಬರ್), 31 ಮೇ (ಜನವರಿಯಿಂದ ಮಾರ್ಚ್) (ನಿಯಮ 219(4)).",
        "ತಡವಾಗಿ ಕಡಿತ ಮಾಡಿದ್ದರೆ ಜಮೆ ಮತ್ತು ಸ್ಟೇಟ್‌ಮೆಂಟ್ ದಿನಾಂಕಗಳು ನೀವು ನಿಜವಾಗಿ ಕಡಿತ ಮಾಡಿದ ತಿಂಗಳಿನಿಂದ ಎಣಿಕೆಯಾಗುತ್ತವೆ; ಎಂದೂ ಕಡಿತ ಮಾಡದಿದ್ದರೆ TDS ಬರಬೇಕಿದ್ದ ತಿಂಗಳಿನಿಂದ. ನಿಮ್ಮ ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ನ ಕೊನೆಯ ದಿನಾಂಕ ಬೇರೆ ಇದ್ದರೆ, ಉದಾಹರಣೆಗೆ ವಿಸ್ತರಿಸಿದ್ದರೆ, ಅದನ್ನು ನಮೂದಿಸಿ."]),
          ("ತಿಂಗಳುಗಳನ್ನು ಹೇಗೆ ಎಣಿಸಲಾಗುತ್ತದೆ", [
        "ತಿಂಗಳ ಭಾಗ ಪೂರ್ತಿ ತಿಂಗಳು: ಸೆಕ್ಷನ್ 398(3)(a)ಯಲ್ಲಿ “every month or part of a month” ಎಂದಿದೆ, ಮತ್ತು ನಿಯಮ 269(b)ಯಲ್ಲಿ “any fraction of a month shall be deemed to be a full month”.",
        "ಯಾವ ತಿಂಗಳು ಎಂಬುದನ್ನು ಪಠ್ಯ ನಿರ್ಧರಿಸುವುದಿಲ್ಲ. ಒಂದು ಓದಿನಲ್ಲಿ ಅವಧಿ ಮುಟ್ಟುವ ಎಲ್ಲ ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳುಗಳನ್ನು ಎಣಿಸಲಾಗುತ್ತದೆ: 31 ಮೇ ಬರಬೇಕಿದ್ದು 1 ಜೂನ್ ಕಡಿತ ಮಾಡಿದರೆ 2 ತಿಂಗಳು. ಇನ್ನೊಂದರಲ್ಲಿ ಶುರುವಿನ ದಿನಾಂಕದಿಂದ ತಿಂಗಳುಗಳನ್ನು ಎಣಿಸಲಾಗುತ್ತದೆ: 31 ಮೇಯಿಂದ 1 ಜೂನ್ 1 ತಿಂಗಳು. ನೀವು ಬೇರೆ ಆರಿಸದಿದ್ದರೆ ಈ ಪುಟ ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳುಗಳನ್ನು ಬಳಸುತ್ತದೆ, ಮತ್ತು ಇನ್ನೊಂದು ಓದಿನ ಫಲಿತಾಂಶವನ್ನೂ ತೋರಿಸುತ್ತದೆ. ನಿಮ್ಮ ಅಕೌಂಟೆಂಟ್ ಅಥವಾ TRACESನ ಡೀಫಾಲ್ಟ್ ಸಾರಾಂಶದೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.",
        "ಪೂರ್ಣಾಂಕ: ನಿಯಮ 269(c) “payable by the assessee” ಬಡ್ಡಿಗಾಗಿ ಮೊತ್ತವನ್ನು ₹100ರ ಗುಣಕಕ್ಕೆ ಇಳಿಸುತ್ತದೆ. TDS ಪ್ರಕ್ರಿಯೆ ಇದನ್ನು ಪಾವತಿದಾರರಿಗೆ ಅನ್ವಯಿಸುತ್ತದೆಯೇ ಎಂಬುದು ಖಚಿತವಿಲ್ಲ, ಆದ್ದರಿಂದ ಪುಟ ಪೂರ್ತಿ ಮೊತ್ತದ ಮೇಲೆ ಲೆಕ್ಕ ಹಾಕುತ್ತದೆ ಮತ್ತು ವ್ಯತ್ಯಾಸವಿದ್ದರೆ ಪೂರ್ಣಾಂಕಿತ ಅಂಕಿಯನ್ನು ಟಿಪ್ಪಣಿಯಲ್ಲಿ ತೋರಿಸುತ್ತದೆ.",
        "ಸ್ಟೇಟ್‌ಮೆಂಟ್ ತಡವಾಗಿ ಸಲ್ಲಿಸಿದರೆ ತೆರಿಗೆ ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿ (Assessing Officer) ₹10,000ರಿಂದ ₹1,00,000ರವರೆಗೆ ದಂಡವನ್ನೂ ಹಾಕಬಹುದು (ಸೆಕ್ಷನ್ 461, ಹಳೆಯ 271H); TDS, ಶುಲ್ಕ ಮತ್ತು ಬಡ್ಡಿ ಕಟ್ಟಿ ಕೊನೆಯ ದಿನಾಂಕದ ಒಂದು ತಿಂಗಳೊಳಗೆ ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಸಲ್ಲಿಸಿದರೆ ವಿಳಂಬದ ದಂಡ ಇಲ್ಲ.",
        "1 ಏಪ್ರಿಲ್ 2026ಕ್ಕೆ ಮೊದಲು ಬರಬೇಕಿದ್ದ TDSಗೆ (ಪಾವತಿ ಅಥವಾ ಜಮೆ, ಯಾವುದು ಮೊದಲೋ ಅದು, 31 ಮಾರ್ಚ್ 2026 ಅಥವಾ ಅದಕ್ಕೆ ಮೊದಲು) 1961ರ ಕಾಯ್ದೆ ಅನ್ವಯಿಸುತ್ತದೆ (ಸೆಕ್ಷನ್ 201(1A) ಮತ್ತು 234E)."])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "ಮುಟ್ಟಿದ ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳುಗಳು", "months from the start date": "ಶುರುವಿನ ದಿನಾಂಕದಿಂದ ತಿಂಗಳುಗಳು",
    "calendar months": "ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳುಗಳು", "months counted from the start date": "ಶುರುವಿನ ದಿನಾಂಕದಿಂದ ಎಣಿಸಿದ ತಿಂಗಳುಗಳು",
    "for deducting late": "ತಡವಾಗಿ ಕಡಿತ ಮಾಡಿದ್ದಕ್ಕೆ", "for not deducting": "ಕಡಿತ ಮಾಡದಿದ್ದಕ್ಕೆ", "for depositing late": "ತಡವಾಗಿ ಜಮೆ ಮಾಡಿದ್ದಕ್ಕೆ",
    "late fee": "ತಡ ಶುಲ್ಕ",
    ", the date you deducted it": ", ನೀವು ಕಡಿತ ಮಾಡಿದ ದಿನಾಂಕ", ", the date you deposited it": ", ನೀವು ಜಮೆ ಮಾಡಿದ ದಿನಾಂಕ",
    ", the date of the payee’s return (398(3)(c))": ", ಹಣ ಪಡೆದವರ ರಿಟರ್ನ್ ದಿನಾಂಕ (398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS ಮೊತ್ತ",
    "The tax that should have been deducted on this payment": "ಈ ಪಾವತಿಯ ಮೇಲೆ ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ತೆರಿಗೆ",
    "Date it should have been deducted": "ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ದಿನಾಂಕ",
    "The date you paid or credited the amount, whichever came first": "ನೀವು ಮೊತ್ತ ಪಾವತಿಸಿದ ಅಥವಾ ಜಮೆ ಮಾಡಿದ ದಿನಾಂಕ, ಯಾವುದು ಮೊದಲೋ ಅದು",
    "Did you deduct it?": "ನೀವು ಕಡಿತ ಮಾಡಿದಿರಾ?", "Yes, late": "ಹೌದು, ತಡವಾಗಿ", "Yes, on time": "ಹೌದು, ಸಮಯಕ್ಕೆ", "No, not deducted": "ಇಲ್ಲ, ಕಡಿತ ಮಾಡಿಲ್ಲ",
    "Date you actually deducted it": "ನೀವು ನಿಜವಾಗಿ ಕಡಿತ ಮಾಡಿದ ದಿನಾಂಕ", "Only if you deducted it late": "ನೀವು ತಡವಾಗಿ ಕಡಿತ ಮಾಡಿದ್ದರೆ ಮಾತ್ರ",
    "Date you deposited it": "ನೀವು ಜಮೆ ಮಾಡಿದ ದಿನಾಂಕ", "Or the day you plan to deposit it": "ಅಥವಾ ಜಮೆ ಮಾಡಲು ಯೋಜಿಸಿರುವ ದಿನ",
    "The statement": "ಸ್ಟೇಟ್‌ಮೆಂಟ್", "Statement or return": "ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಅಥವಾ ರಿಟರ್ನ್",
    "This also sets the deposit due date": "ಇದು ಜಮೆಯ ಕೊನೆಯ ದಿನಾಂಕವನ್ನೂ ನಿರ್ಧರಿಸುತ್ತದೆ",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ತ್ರೈಮಾಸಿಕ ಸ್ಟೇಟ್‌ಮೆಂಟ್, ನಿವಾಸಿಗಳಿಗೆ ಪಾವತಿಗಳು (ಹಳೆಯ 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ತ್ರೈಮಾಸಿಕ ಸ್ಟೇಟ್‌ಮೆಂಟ್, ಸಂಬಳ (ಹಳೆಯ 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ತ್ರೈಮಾಸಿಕ ಸ್ಟೇಟ್‌ಮೆಂಟ್, ಅನಿವಾಸಿಗಳಿಗೆ ಪಾವತಿಗಳು (ಹಳೆಯ 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: ಚಲನ್-ಸಹ-ಸ್ಟೇಟ್‌ಮೆಂಟ್, ವ್ಯಕ್ತಿ ಕಟ್ಟುವ ಬಾಡಿಗೆ ಅಥವಾ ಖರೀದಿಸಿದ ಆಸ್ತಿ, 194M ಪಾವತಿಗಳು, ಕ್ರಿಪ್ಟೋ",
    "Due date of the statement": "ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ನ ಕೊನೆಯ ದಿನಾಂಕ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "ಖಾಲಿ: ಕಡಿತದ ತ್ರೈಮಾಸಿಕ ಅಥವಾ ತಿಂಗಳಿಗೆ ನಿಯಮಗಳಿಂದ ಲೆಕ್ಕ ಹಾಕಲಾಗುತ್ತದೆ",
    "Date you filed it": "ನೀವು ಸಲ್ಲಿಸಿದ ದಿನಾಂಕ",
    "Or the day you plan to file it. Blank: no late fee is worked out": "ಅಥವಾ ಸಲ್ಲಿಸಲು ಯೋಜಿಸಿರುವ ದಿನ. ಖಾಲಿ: ತಡ ಶುಲ್ಕ ಲೆಕ್ಕ ಹಾಕುವುದಿಲ್ಲ",
    "TDS in the whole statement": "ಇಡೀ ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ನ TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "ಶುಲ್ಕ ಇದಕ್ಕಿಂತ ಹೆಚ್ಚಿರಲಾಗದು. ಖಾಲಿ: ಮೇಲಿನ TDS ಮೊತ್ತ",
    "Counting months, and the payee’s own return": "ತಿಂಗಳುಗಳ ಎಣಿಕೆ, ಮತ್ತು ಹಣ ಪಡೆದವರ ಸ್ವಂತ ರಿಟರ್ನ್",
    "Count part of a month as": "ತಿಂಗಳ ಭಾಗವನ್ನು ಹೀಗೆ ಎಣಿಸಿ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ಕಾಯ್ದೆ “every month or part of a month” ಎನ್ನುತ್ತದೆ, ಆದರೆ ಯಾವ ಬಗೆಯ ತಿಂಗಳು ಎಂದು ಹೇಳುವುದಿಲ್ಲ. ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳುಗಳು ಅಷ್ಟೇ ಅಥವಾ ಹೆಚ್ಚು ಕೊಡುತ್ತವೆ.",
    "Each calendar month touched": "ಮುಟ್ಟಿದ ಪ್ರತಿ ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳು", "Months from the start date": "ಶುರುವಿನ ದಿನಾಂಕದಿಂದ ತಿಂಗಳುಗಳು",
    "Payee filed their return on": "ಹಣ ಪಡೆದವರು ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ದಿನ",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "ನೀವು ಕಡಿತ ಮಾಡದಿದ್ದು, ಹಣ ಪಡೆದವರು ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿ, ಈ ಆದಾಯವನ್ನು ಸೇರಿಸಿ ತೆರಿಗೆ ಕಟ್ಟಿದ್ದರೆ, ಮತ್ತು ಅಕೌಂಟೆಂಟ್ Form 149ರಲ್ಲಿ ಪ್ರಮಾಣೀಕರಿಸಿದರೆ ಮಾತ್ರ",
    "Interest and fee on this TDS": "ಈ TDS ಮೇಲಿನ ಬಡ್ಡಿ ಮತ್ತು ಶುಲ್ಕ",
    "Keep a TDS ledger for the year": "ವರ್ಷದ TDS ಲೆಡ್ಜರ್ ಇಟ್ಟುಕೊಳ್ಳಿ", "Check the TDS rate and limit": "TDS ದರ ಮತ್ತು ಮಿತಿ ಪರಿಶೀಲಿಸಿ",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "ದರಗಳು ಲೋಡ್ ಆಗಲಿಲ್ಲ. ಪುಟವನ್ನು ಮರುಲೋಡ್ ಮಾಡಿ.",
    "Enter the TDS amount and the date it should have been deducted.": "TDS ಮೊತ್ತ ಮತ್ತು ಅದನ್ನು ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ದಿನಾಂಕವನ್ನು ನಮೂದಿಸಿ.",
    "The TDS amount can’t be below zero.": "TDS ಮೊತ್ತ ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಇರಲಾಗದು.",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ದಿನಾಂಕ ನಮೂದಿಸಿ: ನೀವು ಮೊತ್ತ ಪಾವತಿಸಿದ ಅಥವಾ ಜಮೆ ಮಾಡಿದ ದಿನಾಂಕ, ಯಾವುದು ಮೊದಲೋ ಅದು.",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "ನೀವು ನಿಜವಾಗಿ TDS ಕಡಿತ ಮಾಡಿದ ದಿನಾಂಕ ನಮೂದಿಸಿ, ಅಥವಾ “ಹೌದು, ಸಮಯಕ್ಕೆ” ಅಥವಾ “ಇಲ್ಲ, ಕಡಿತ ಮಾಡಿಲ್ಲ” ಆರಿಸಿ.",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "ನೀವು ಕಡಿತ ಮಾಡಿದ ದಿನಾಂಕ ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ದಿನಾಂಕಕ್ಕಿಂತ ಮೊದಲಿರಲಾಗದು. ಮುಂಚೆಯೇ ಕಡಿತ ಮಾಡಿದ್ದರೆ “ಹೌದು, ಸಮಯಕ್ಕೆ” ಆರಿಸಿ.",
    "Enter the date you deposited the TDS, or the day you plan to.": "ನೀವು TDS ಜಮೆ ಮಾಡಿದ ದಿನಾಂಕ, ಅಥವಾ ಯೋಜಿಸಿರುವ ದಿನ ನಮೂದಿಸಿ.",
    "The deposit date can’t be before the date you deducted the TDS.": "ಜಮೆ ದಿನಾಂಕ ನೀವು TDS ಕಡಿತ ಮಾಡಿದ ದಿನಾಂಕಕ್ಕಿಂತ ಮೊದಲಿರಲಾಗದು.",
    "The deposit date can’t be before the date the TDS should have been deducted.": "ಜಮೆ ದಿನಾಂಕ TDS ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ದಿನಾಂಕಕ್ಕಿಂತ ಮೊದಲಿರಲಾಗದು.",
    "No interest or fee <em>on these dates</em>": "<em>ಈ ದಿನಾಂಕಗಳಲ್ಲಿ</em> ಬಡ್ಡಿ ಅಥವಾ ಶುಲ್ಕ ಇಲ್ಲ",
    "No interest or fee on these dates": "ಈ ದಿನಾಂಕಗಳಲ್ಲಿ ಬಡ್ಡಿ ಅಥವಾ ಶುಲ್ಕ ಇಲ್ಲ",
    "No interest or fee on these dates.": "ಈ ದಿನಾಂಕಗಳಲ್ಲಿ ಬಡ್ಡಿ ಅಥವಾ ಶುಲ್ಕ ಇಲ್ಲ.",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS ಸಮಯಕ್ಕೆ ಕಡಿತವಾಗಿ ಜಮೆಯಾಗಿದೆ ಮತ್ತು ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಕೊನೆಯ ದಿನಾಂಕದೊಳಗೆ ಸಲ್ಲಿಕೆಯಾಗಿದೆ.",
    "TDS deducted and deposited on time.": "TDS ಸಮಯಕ್ಕೆ ಕಡಿತವಾಗಿ ಜಮೆಯಾಗಿದೆ.",
    "Late statement fee": "ತಡವಾದ ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಶುಲ್ಕ", "Days late": "ತಡವಾದ ದಿನಗಳು", "Not entered": "ನಮೂದಿಸಿಲ್ಲ",
    "Deposit was due by": "ಜಮೆಯ ಕೊನೆಯ ದಿನಾಂಕ", "Statement was due by": "ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ನ ಕೊನೆಯ ದಿನಾಂಕ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಸಲ್ಲಿಸುವ ಮೊದಲು ಬಡ್ಡಿ ಕಟ್ಟಿ (ಸೆಕ್ಷನ್ 398(3)(b)). ತಡ ಶುಲ್ಕ ನೋಡಲು ಸಲ್ಲಿಕೆ ದಿನಾಂಕ ಸೇರಿಸಿ.",
    "Should have been deducted on": "ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ದಿನ", "The date of payment or credit, whichever came first": "ಪಾವತಿ ಅಥವಾ ಜಮೆಯ ದಿನಾಂಕ, ಯಾವುದು ಮೊದಲೋ ಅದು",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "ತಡವಾಗಿ ಕಡಿತ ಮಾಡಿದ್ದಕ್ಕೆ ಬಡ್ಡಿ, 398(3)(a)(i), ಹಳೆಯ 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "ಕಡಿತ ಮಾಡದಿದ್ದಕ್ಕೆ ಬಡ್ಡಿ, 398(3)(a)(i), ಹಳೆಯ 201(1A)",
    "Deducted on time, so nothing is charged": "ಸಮಯಕ್ಕೆ ಕಡಿತ ಮಾಡಲಾಗಿದೆ, ಆದ್ದರಿಂದ ಏನೂ ಬೀಳುವುದಿಲ್ಲ",
    "Deposit due date": "ಜಮೆಯ ಕೊನೆಯ ದಿನಾಂಕ",
    "The 7th of the next month after you deducted it (rule 218)": "ನೀವು ಕಡಿತ ಮಾಡಿದ ನಂತರದ ತಿಂಗಳ 7ನೇ ತಾರೀಖು (ನಿಯಮ 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS ಬರಬೇಕಾದ ನಂತರದ ತಿಂಗಳ 7ನೇ ತಾರೀಖು (ನಿಯಮ 218)",
    "30 April, for March after you deducted it (rule 218)": "30 ಏಪ್ರಿಲ್, ನೀವು ಕಡಿತ ಮಾಡಿದ ಮಾರ್ಚ್‌ಗೆ (ನಿಯಮ 218)",
    "30 April, for March after the TDS fell due (rule 218)": "30 ಏಪ್ರಿಲ್, TDS ಬರಬೇಕಾದ ಮಾರ್ಚ್‌ಗೆ (ನಿಯಮ 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "ನೀವು ಕಡಿತ ಮಾಡಿದ ತಿಂಗಳು ಮುಗಿದ 30 ದಿನಗಳು (ನಿಯಮ 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS ಬರಬೇಕಾದ ತಿಂಗಳು ಮುಗಿದ 30 ದಿನಗಳು (ನಿಯಮ 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "ತಡವಾಗಿ ಜಮೆ ಮಾಡಿದ್ದಕ್ಕೆ ಬಡ್ಡಿ, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "ತಡವಾಗಿ ಜಮೆ ಮಾಡಿದ್ದಕ್ಕೆ ಬಡ್ಡಿ, 398(3)(a)(ii), ಹಳೆಯ 201(1A)",
    "Nothing was deducted, so this part does not apply": "ಏನೂ ಕಡಿತ ಮಾಡಿಲ್ಲ, ಆದ್ದರಿಂದ ಈ ಭಾಗ ಅನ್ವಯಿಸುವುದಿಲ್ಲ",
    "Statement due date": "ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ನ ಕೊನೆಯ ದಿನಾಂಕ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: ತಿಂಗಳು ಮುಗಿದ 30 ದಿನಗಳು (ನಿಯಮ 219(5))",
    "Late fee, section 427, old 234E": "ತಡ ಶುಲ್ಕ, ಸೆಕ್ಷನ್ 427, ಹಳೆಯ 234E",
    "Enter the date you filed or plan to file to work it out": "ಲೆಕ್ಕ ಹಾಕಲು ನೀವು ಸಲ್ಲಿಸಿದ ಅಥವಾ ಸಲ್ಲಿಸಲು ಯೋಜಿಸಿರುವ ದಿನಾಂಕ ನಮೂದಿಸಿ",
    "Interest and fee in all": "ಒಟ್ಟು ಬಡ್ಡಿ ಮತ್ತು ಶುಲ್ಕ",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "ನಿಮ್ಮನ್ನು ಡೀಫಾಲ್ಟರ್ ಎಂದು ಪರಿಗಣಿಸದಿದ್ದರೆ ಮಾತ್ರ 1% ಹಣ ಪಡೆದವರ ರಿಟರ್ನ್‌ವರೆಗೆ ಎಣಿಕೆಯಾಗುತ್ತದೆ: ಹಣ ಪಡೆದವರು ಆದಾಯವನ್ನು ಸೇರಿಸಿ, ತೆರಿಗೆ ಕಟ್ಟಿ, ಅಕೌಂಟೆಂಟ್ Form 149ರಲ್ಲಿ ಪ್ರಮಾಣೀಕರಿಸಿರಬೇಕು (ಸೆಕ್ಷನ್ 398(2)).",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "ಕಾಯ್ದೆ 1%ಅನ್ನು ತೆರಿಗೆ “is deducted” ದಿನಾಂಕದವರೆಗೆ ಎಣಿಸುತ್ತದೆ. ಎಂದೂ ಕಡಿತವಾಗದಿದ್ದರೆ, ನೀವು ಜಮೆ ಮಾಡುವ ದಿನಾಂಕದವರೆಗೆ ಎಣಿಸುತ್ತೇವೆ. ಈ ಓದು ಖಚಿತವಾಗಿಲ್ಲ; ಹಣ ಪಡೆದವರು ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿ ತೆರಿಗೆ ಕಟ್ಟಿದ್ದರೆ, ಅವರ ರಿಟರ್ನ್‌ನ ಐಚ್ಛಿಕ ಬಾಕ್ಸ್ ನೋಡಿ.",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "ಸ್ಟೇಟ್‌ಮೆಂಟ್ ದಿನಾಂಕ TDS ಬರಬೇಕಾದ ತಿಂಗಳನ್ನು ಅನುಸರಿಸುತ್ತದೆ. ಅದರ ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಬೇರೆ ದಿನಾಂಕಕ್ಕೆ ಬರಬೇಕಿದ್ದರೆ, ಅದನ್ನು ನಮೂದಿಸಿ.",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "ಬಡ್ಡಿ ಮತ್ತು ಶುಲ್ಕ: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1. ತಿಂಗಳುಗಳ ಎಣಿಕೆಯ ವಿಧಾನ: $2."),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 ಮತ್ತು $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "ತಡವಾಗಿ ಕಡಿತ, ತಿಂಗಳಿಗೆ $1"),
    (r"^Depositing late, " + RATE + r" a month$", "ತಡವಾಗಿ ಜಮೆ, ತಿಂಗಳಿಗೆ $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>ದಂಡದ ಅಪಾಯ.</b> $1ರ ಒಂದು ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ನಂತರ ಸಲ್ಲಿಸಲಾಗಿದೆ, ಆದ್ದರಿಂದ ತೆರಿಗೆ ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿ (Assessing Officer) $2ರಿಂದ $3ರವರೆಗೆ ದಂಡವನ್ನೂ ಹಾಕಬಹುದು (ಸೆಕ್ಷನ್ 461, ಹಳೆಯ 271H)."),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "TDS, ಶುಲ್ಕ ಮತ್ತು ಬಡ್ಡಿಯನ್ನು ಸಲ್ಲಿಸುವ ಮೊದಲು ಕಟ್ಟಿ, $1ರೊಳಗೆ ಸಲ್ಲಿಸಿದರೆ <b>ವಿಳಂಬಕ್ಕೆ ದಂಡ ಇಲ್ಲ</b> (ಸೆಕ್ಷನ್ 461(2))."),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1ರಿಂದ $2ರವರೆಗೆ$3: $4 ($5). $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1ರಂದು ಜಮೆ, ಕೊನೆಯ ದಿನಾಂಕದೊಳಗೆ, ಆದ್ದರಿಂದ ಏನೂ ಬೀಳುವುದಿಲ್ಲ"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1ರಂದು ಜಮೆ, ಕೊನೆಯ ದಿನಾಂಕದ ನಂತರ, ಆದ್ದರಿಂದ ಬಡ್ಡಿ ಕಡಿತದ ದಿನಾಂಕ $2ರಿಂದ ಎಣಿಕೆ: $3 ($4). $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ತ್ರೈಮಾಸಿಕದ ಕೊನೆಯ ದಿನಾಂಕ (ನಿಯಮ 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1ರಂದು ಸಲ್ಲಿಕೆ, ಕೊನೆಯ ದಿನಾಂಕದೊಳಗೆ, ಆದ್ದರಿಂದ ಶುಲ್ಕ ಇಲ್ಲ"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1ರಿಂದ $2ರವರೆಗೆ: $3 × $4 = $5, ಕಡಿತ ಮಾಡಬೇಕಿದ್ದ ತೆರಿಗೆ $6ಕ್ಕೆ ಸೀಮಿತ"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1ರಿಂದ $2ರವರೆಗೆ: $3 × $4 = $5, $6 ಮಿತಿಯೊಳಗೆ"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>ಎಣಿಕೆಯ ಇನ್ನೊಂದು ವಿಧಾನ.</b> $1 ಬಳಸಿದರೆ ಬಡ್ಡಿ $3 ಬದಲು $2 ($4), ಒಟ್ಟು $5. ಯಾವ ತಿಂಗಳು ಎಂದು ಕಾಯ್ದೆ ಹೇಳುವುದಿಲ್ಲ."),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 ದರದಲ್ಲಿ $1, $4 ದರದಲ್ಲಿ $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 ದರದಲ್ಲಿ $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "TDSಅನ್ನು ಮೊದಲು $1ಕ್ಕೆ ಕೆಳಗೆ ಪೂರ್ಣಾಂಕಗೊಳಿಸಿದರೆ (ನಿಯಮ 269(c); TDS ಬಡ್ಡಿಗೆ ಖಚಿತವಿಲ್ಲ), ಬಡ್ಡಿ $2 ಆಗುತ್ತದೆ."),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "ಜಮೆ ಮತ್ತು ಸ್ಟೇಟ್‌ಮೆಂಟ್ ದಿನಾಂಕಗಳು ನೀವು ಕಡಿತ ಮಾಡಿದ $1 ತಿಂಗಳಿನಿಂದ ಎಣಿಕೆಯಾಗುತ್ತವೆ. ಆ ಪಾವತಿಯ ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಬೇರೆ ದಿನಾಂಕಕ್ಕೆ ಬರಬೇಕಿದ್ದರೆ, ಅದನ್ನು ನಮೂದಿಸಿ."),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "ಇಡೀ ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ನ TDS ಈ TDSಗಿಂತ ಕಡಿಮೆ ಇರಲಾಗದು, ಆದ್ದರಿಂದ ಮಿತಿ $1."),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "ಇದು ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಅಡಿಯಲ್ಲಿ $1ರಿಂದ ಬರಬೇಕಾದ TDSಗಾಗಿ. ಪಾವತಿ ಅಥವಾ ಜಮೆ 31 ಮಾರ್ಚ್ 2026 ಅಥವಾ ಅದಕ್ಕೆ ಮೊದಲು ಆಗಿದ್ದರೆ, 1961ರ ಕಾಯ್ದೆ ಅನ್ವಯಿಸುತ್ತದೆ (ಸೆಕ್ಷನ್ 201(1A) ಮತ್ತು 234E)."),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS ವಿಳಂಬದ ಬಡ್ಡಿ ಮತ್ತು ಶುಲ್ಕ: $1 (ತಡವಾಗಿ ಕಡಿತಕ್ಕೆ $2, ತಡವಾಗಿ ಜಮೆಗೆ $3, ತಡ ಶುಲ್ಕ $4). TaxBachatನಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕಿದ್ದು; ಸಲಹೆ ಅಲ್ಲ."),
]
