"""Kannada page hi/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ "

PAGE = dict(
    name="ಗೃಹ ಸಾಲ (home loan) ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"ಗೃಹ ಸಾಲ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್: ಬಡ್ಡಿ, ಅಸಲು, 80EE, 80EEA, ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ಸಾಲದಾತರ ಪ್ರಮಾಣಪತ್ರದಿಂದ ಬಡ್ಡಿ ಮತ್ತು ಅಸಲನ್ನು ನಮೂದಿಸಿ: ಗೃಹ ಸಾಲದಿಂದ ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಎಷ್ಟು ತೆರಿಗೆ ಉಳಿಯುತ್ತದೆ, ಸ್ವಂತ ಅಥವಾ ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆಯ ಮೇಲೆ, ಒಬ್ಬರೇ ಅಥವಾ ಸಹ-ಮಾಲೀಕರೊಂದಿಗೆ.",
    blurb="ಗೃಹ ಸಾಲದಿಂದ ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಎಷ್ಟು ತೆರಿಗೆ ಉಳಿಯುತ್ತದೆ: ಬಡ್ಡಿ, ಅಸಲು, ಬಾಡಿಗೆ ಮನೆ, ಜಂಟಿ ಸಾಲ.",
    h1="ಗೃಹ ಸಾಲ (home loan) ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ನಿಮ್ಮ ಸಾಲದಾತರ ಪ್ರಮಾಣಪತ್ರದಿಂದ ಈ ವರ್ಷದ ಬಡ್ಡಿ ಮತ್ತು ಅಸಲನ್ನು ನಮೂದಿಸಿ, ನಿಮ್ಮ ಗೃಹ ಸಾಲ ಪ್ರತಿ ಪದ್ಧತಿಯಲ್ಲಿ ಎಷ್ಟು ತೆರಿಗೆ ಉಳಿಸುತ್ತದೆ ಎಂದು ನೋಡಿ — ನೀವು ವಾಸಿಸುವ ಮನೆಗೆ ಅಥವಾ ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆಗೆ, ಒಬ್ಬರೇ ಅಥವಾ ಸಹ-ಮಾಲೀಕರೊಂದಿಗೆ.",
    small="ಒಂದು ಮನೆ ಮತ್ತು ಒಂದು ಸಾಲ ಇದೆ, ನೀವು ವಯಸ್ಸು ನಮೂದಿಸದಿದ್ದರೆ ನೀವು 60 ವರ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ ವಯಸ್ಸಿನ ನಿವಾಸಿ, ಮತ್ತು ಮನೆಯಿಂದ ಬೇರೆ ಆದಾಯ ಇಲ್ಲ ಎಂದು ಭಾವಿಸಲಾಗಿದೆ. " + SHORT,
    secs=[("ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ", [
        "ನೀವು ವಾಸಿಸುವ ಮನೆ: ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ವರ್ಷಕ್ಕೆ ₹2 ಲಕ್ಷದವರೆಗಿನ ಬಡ್ಡಿ ಮನೆ ಆಸ್ತಿಯ ನಷ್ಟವಾಗಿ ನಿಮ್ಮ ಆದಾಯದಿಂದ ಕಳೆಯುತ್ತದೆ. ಸಾಲ ದುರಸ್ತಿಗಾಗಿ ಇದ್ದರೆ, ಅಥವಾ ಸಾಲ ಪಡೆದ ವರ್ಷದ ಕೊನೆಯಿಂದ ಐದು ವರ್ಷಗಳ ನಂತರ ಮನೆ ಪೂರ್ಣಗೊಂಡಿದ್ದರೆ, ಮಿತಿ ₹30,000. ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ಏನೂ ಸಿಗುವುದಿಲ್ಲ.",
        "ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆ: ಬಾಡಿಗೆ ಮೈನಸ್ ಆಸ್ತಿ ತೆರಿಗೆ, ಮೈನಸ್ 30%, ಮೈನಸ್ ಪೂರ್ತಿ ಬಡ್ಡಿ. ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಬಡ್ಡಿ ಬಾಡಿಗೆಯಿಂದ ಪೂರ್ತಿ ಕಳೆಯುತ್ತದೆ. ನಷ್ಟ ಉಳಿದರೆ ಹಳೆಯ ಪದ್ಧತಿ ಅದರಲ್ಲಿ ₹2 ಲಕ್ಷದವರೆಗೆ ಸಂಬಳದಿಂದ ಕಳೆದು ಉಳಿದದ್ದನ್ನು 8 ವರ್ಷ ಮುಂದಕ್ಕೆ ಒಯ್ಯುತ್ತದೆ; ಹೊಸ ಪದ್ಧತಿ ಅದನ್ನು ಪರಿಗಣಿಸುವುದಿಲ್ಲ.",
        "ಅಸಲು ಮತ್ತು ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ: ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ 80Cಯಲ್ಲಿ, ನಿಮ್ಮ EPF, PPF ಮತ್ತು ವಿಮೆಯೊಂದಿಗೆ ಅದೇ ₹1.5 ಲಕ್ಷದೊಳಗೆ. ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಅಸಲನ್ನು ಮನೆ ಪೂರ್ಣಗೊಂಡ ವರ್ಷದಿಂದ ಎಣಿಸುತ್ತದೆ.",
        "ಸ್ವಾಧೀನಕ್ಕೆ ಮೊದಲಿನ ಬಡ್ಡಿ: ಮನೆ ಪೂರ್ಣಗೊಂಡ ವರ್ಷದಿಂದ ಐದು ಸಮಾನ ಭಾಗಗಳಲ್ಲಿ ಕಳೆಯುತ್ತದೆ. ನೀವು ವಾಸಿಸುವ ಮನೆಗೆ ಇದು ಅದೇ ₹2 ಲಕ್ಷದ ಮಿತಿಯೊಳಗೆ.",
        "ಜಂಟಿ ಸಾಲ: ಸಹ-ಸಾಲಗಾರರೂ ಆಗಿರುವ ಪ್ರತಿ ಸಹ-ಮಾಲೀಕರು ಬಡ್ಡಿ ಮತ್ತು ಅಸಲಿನ ತಮ್ಮ ಪಾಲನ್ನು ಕ್ಲೈಮ್ ಮಾಡುತ್ತಾರೆ, ತಮ್ಮದೇ ₹2 ಲಕ್ಷ ಮತ್ತು ₹1.5 ಲಕ್ಷದ ಮಿತಿಗಳೊಂದಿಗೆ."]),
          ("ಕಾನೂನು ಈಗ ಎಲ್ಲಿದೆ", [
        "ಬಡ್ಡಿ: 1961ರ ಕಾಯ್ದೆಯ ಸೆಕ್ಷನ್ 24(b) ಈಗ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 22. ನಷ್ಟದ ಹೊಂದಾಣಿಕೆ ಮತ್ತು ಮುಂದಕ್ಕೆ ಒಯ್ಯುವುದು: ಸೆಕ್ಷನ್ 109 ಮತ್ತು 110.",
        "ಹೊಸ ಪದ್ಧತಿ: ಸೆಕ್ಷನ್ 202 (ಹಳೆಯ 115BAC) ನೀವು ವಾಸಿಸುವ ಮನೆಯ ಬಡ್ಡಿ ಮತ್ತು ಮನೆ ಆಸ್ತಿಯ ನಷ್ಟವನ್ನು ಪರಿಗಣಿಸುವುದಿಲ್ಲ.",
        "ಅಸಲು ಮತ್ತು ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ: 80C ಈಗ ಸೆಕ್ಷನ್ 123. 80EE ಮತ್ತು 80EEA ಈಗ ಸೆಕ್ಷನ್ 130 ಮತ್ತು 131, ಹಿಂದಿನ ದಿನಾಂಕಗಳು ಮತ್ತು ಮಿತಿಗಳೊಂದಿಗೆ."])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        " ಏಕೆಂದರೆ ಸಾಲ ದುರಸ್ತಿಗಾಗಿ ಇದೆ ಅಥವಾ ಸಾಲ ಪಡೆದ ವರ್ಷದ ಐದು ವರ್ಷಗಳ ನಂತರ ಮನೆ ಪೂರ್ಣಗೊಂಡಿದೆ",
    ", after 80EE or 80EEA": ", 80EE ಅಥವಾ 80EEA ನಂತರ", ", inside the same cap": ", ಅದೇ ಮಿತಿಯೊಳಗೆ",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "ನಿಮ್ಮ ಗೃಹ ಸಾಲ", "The home": "ಮನೆ",
    "I live in it, or it’s empty": "ನಾನು ಅಲ್ಲಿ ವಾಸಿಸುತ್ತೇನೆ, ಅಥವಾ ಖಾಲಿ ಇದೆ", "It’s let out": "ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟಿದೆ",
    "Interest this year": "ಈ ವರ್ಷದ ಬಡ್ಡಿ",
    "From your lender’s certificate, for the whole loan": "ನಿಮ್ಮ ಸಾಲದಾತರ ಪ್ರಮಾಣಪತ್ರದಿಂದ, ಪೂರ್ತಿ ಸಾಲಕ್ಕೆ",
    "Principal repaid this year": "ಈ ವರ್ಷ ಮರುಪಾವತಿಸಿದ ಅಸಲು",
    "Your share of the loan and home, %": "ಸಾಲ ಮತ್ತು ಮನೆಯಲ್ಲಿ ನಿಮ್ಮ ಪಾಲು, %",
    "For a joint loan with a co-owner; blank for 100%": "ಸಹ-ಮಾಲೀಕರೊಂದಿಗೆ ಜಂಟಿ ಸಾಲಕ್ಕೆ; 100%ಕ್ಕೆ ಖಾಲಿ ಬಿಡಿ",
    "Rent you receive a year": "ವರ್ಷಕ್ಕೆ ನಿಮಗೆ ಬರುವ ಬಾಡಿಗೆ", "Your whole home’s rent": "ಇಡೀ ಮನೆಯ ಬಾಡಿಗೆ",
    "Property tax you pay a year": "ವರ್ಷಕ್ಕೆ ನೀವು ಕಟ್ಟುವ ಆಸ್ತಿ ತೆರಿಗೆ",
    "The loan was to": "ಸಾಲ ಯಾವುದಕ್ಕಾಗಿ", "Buy or build": "ಖರೀದಿ ಅಥವಾ ನಿರ್ಮಾಣ", "Repair or renovate": "ದುರಸ್ತಿ ಅಥವಾ ನವೀಕರಣ",
    "Bought under construction, first-home deductions, stamp duty": "ನಿರ್ಮಾಣ ಹಂತದಲ್ಲಿ ಖರೀದಿ, ಮೊದಲ ಮನೆಯ ಕಡಿತಗಳು, ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ",
    "When you got possession": "ನಿಮಗೆ ಸ್ವಾಧೀನ ಸಿಕ್ಕಿದ್ದು ಯಾವಾಗ", "Or when building was completed": "ಅಥವಾ ನಿರ್ಮಾಣ ಪೂರ್ಣಗೊಂಡಾಗ",
    "Before April 2022, or none": "ಏಪ್ರಿಲ್ 2022ಕ್ಕೆ ಮೊದಲು, ಅಥವಾ ಇಲ್ಲ", "2026-27, this year": "2026-27, ಈ ವರ್ಷ",
    "Not finished yet": "ಇನ್ನೂ ಪೂರ್ಣಗೊಂಡಿಲ್ಲ",
    "Interest paid before that year, in total": "ಆ ವರ್ಷಕ್ಕೆ ಮೊದಲು ಕಟ್ಟಿದ ಬಡ್ಡಿ, ಒಟ್ಟು",
    "Before possession; it comes off in five parts": "ಸ್ವಾಧೀನಕ್ಕೆ ಮೊದಲು; ಇದು ಐದು ಭಾಗಗಳಲ್ಲಿ ಕಳೆಯುತ್ತದೆ",
    "Finished more than five years after the year you borrowed": "ಸಾಲ ಪಡೆದ ವರ್ಷದ ಐದು ವರ್ಷಗಳ ನಂತರ ಪೂರ್ಣಗೊಂಡಿದೆ",
    "The limit for a home you live in drops to ₹30,000": "ನೀವು ವಾಸಿಸುವ ಮನೆಯ ಮಿತಿ ₹30,000ಕ್ಕೆ ಇಳಿಯುತ್ತದೆ",
    "Extra deduction for a first home": "ಮೊದಲ ಮನೆಗೆ ಹೆಚ್ಚುವರಿ ಕಡಿತ",
    "Only if the loan and home meet its conditions": "ಸಾಲ ಮತ್ತು ಮನೆ ಅದರ ಷರತ್ತುಗಳನ್ನು ಪೂರೈಸಿದರೆ ಮಾತ್ರ",
    "No, or not sure": "ಇಲ್ಲ, ಅಥವಾ ಖಚಿತವಿಲ್ಲ",
    "80EE: loan sanctioned in 2016-17": "80EE: 2016-17ರಲ್ಲಿ ಮಂಜೂರಾದ ಸಾಲ",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ಏಪ್ರಿಲ್ 2019ರಿಂದ ಮಾರ್ಚ್ 2022ರವರೆಗೆ ಮಂಜೂರಾದ ಸಾಲ",
    "Stamp duty and registration paid this year": "ಈ ವರ್ಷ ಕಟ್ಟಿದ ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮತ್ತು ನೋಂದಣಿ ಶುಲ್ಕ",
    "For 80C, in the year you bought": "80Cಗಾಗಿ, ನೀವು ಖರೀದಿಸಿದ ವರ್ಷದಲ್ಲಿ",
    "Tax-free HRA you claim": "ನೀವು ಕ್ಲೈಮ್ ಮಾಡುವ ತೆರಿಗೆ-ಮುಕ್ತ HRA",
    "Old regime only; work it out with the HRA calculator": "ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಮಾತ್ರ; HRA ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ನಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕಿ",
    "Interest and the like": "ಬಡ್ಡಿ ಮತ್ತು ಅಂಥವು", "Your other old-regime deductions": "ನಿಮ್ಮ ಇತರ ಹಳೆಯ ಪದ್ಧತಿಯ ಕಡಿತಗಳು",
    "Your own EPF a year": "ವರ್ಷಕ್ಕೆ ನಿಮ್ಮ ಸ್ವಂತ EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "ಇದು ಅಸಲಿನೊಂದಿಗೆ ₹1.5 ಲಕ್ಷದ 80C ಮಿತಿಯನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತದೆ",
    "Other 80C: PPF, ELSS, insurance, school fees": "ಇತರ 80C: PPF, ELSS, ವಿಮೆ, ಶಾಲಾ ಶುಲ್ಕ",
    "Other deductions: 80D, NPS and the like": "ಇತರ ಕಡಿತಗಳು: 80D, NPS ಮತ್ತು ಅಂಥವು",
    "Prepay the loan or not?": "ಸಾಲ ಮುಂಗಡವಾಗಿ ತೀರಿಸಬೇಕೇ ಬೇಡವೇ?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "ನಿಮ್ಮ ಪಾಲು 0%ಕ್ಕಿಂತ ಹೆಚ್ಚು ಮತ್ತು ಗರಿಷ್ಠ 100% ಇರಬೇಕು.",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "ಈ ವರ್ಷ ನೀವು ಕಟ್ಟುವ ಬಡ್ಡಿ ಮತ್ತು ಅಸಲನ್ನು ನಿಮ್ಮ ಸಾಲದಾತರ ಪ್ರಮಾಣಪತ್ರದಿಂದ ನಮೂದಿಸಿ.",
    "The property tax is more than the rent. Check the two figures.": "ಆಸ್ತಿ ತೆರಿಗೆ ಬಾಡಿಗೆಗಿಂತ ಹೆಚ್ಚು ಇದೆ. ಎರಡೂ ಅಂಕಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "ಮನೆ ಪೂರ್ಣಗೊಳ್ಳುವವರೆಗೆ ಕಳೆಯಲು ಏನೂ ಇಲ್ಲ: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "ಮನೆ ಪೂರ್ಣಗೊಳ್ಳುವವರೆಗೆ ಕಳೆಯಲು ಏನೂ ಇಲ್ಲ: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "ಸ್ವಾಧೀನಕ್ಕೆ ಮೊದಲು ನೀವು ಕಟ್ಟುವ ಬಡ್ಡಿ ಮನೆ ಪೂರ್ಣಗೊಂಡ ವರ್ಷದಿಂದ ಐದು ಸಮಾನ ಭಾಗಗಳಲ್ಲಿ ಕಳೆಯುತ್ತದೆ, ಮತ್ತು ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ 80Cಗಾಗಿ ಅಸಲನ್ನು ಅಂದಿನಿಂದ ಮಾತ್ರ ಎಣಿಸುತ್ತದೆ.",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "ಅದರಿಂದ ಎಷ್ಟು ತೆರಿಗೆ ಉಳಿಯುತ್ತದೆ ಮತ್ತು ಯಾವ ಪದ್ಧತಿ ಅಗ್ಗ ಎಂದು ನೋಡಲು ನಿಮ್ಮ ಸಂಬಳ ಅಥವಾ ಇತರ ಆದಾಯವನ್ನು ಸೇರಿಸಿ.",
    "Keep every interest certificate.": "ಪ್ರತಿ ಬಡ್ಡಿ ಪ್ರಮಾಣಪತ್ರವನ್ನೂ ಇಟ್ಟುಕೊಳ್ಳಿ.",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "ಪೂರ್ಣಗೊಂಡ ವರ್ಷಕ್ಕೆ ಹಿಂದಿನ 31 ಮಾರ್ಚ್‌ವರೆಗೆ ಕಟ್ಟಿದ ಬಡ್ಡಿಯನ್ನು ಕೂಡಿಸಿ; ಅಂದಿನಿಂದ ಐದು ವರ್ಷ ಪ್ರತಿ ವರ್ಷ ಅದರ ಐದನೇ ಒಂದು ಭಾಗ ಕಳೆಯುತ್ತದೆ.",
    "The new regime can’t use the loss.": "ಹೊಸ ಪದ್ಧತಿ ಈ ನಷ್ಟವನ್ನು ಬಳಸಲಾಗದು.",
    "The new regime is still cheaper.": "ಹೊಸ ಪದ್ಧತಿಯೇ ಇನ್ನೂ ಅಗ್ಗ.",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "ನೀವು HRA ಕೂಡ ಕ್ಲೈಮ್ ಮಾಡುತ್ತೀರಿ: ನೀವು ಬಾಡಿಗೆ ಮನೆಯಲ್ಲಿ ವಾಸಿಸುತ್ತಿದ್ದರೆ ಮಾತ್ರ ಅದು ಸಾಧ್ಯ, ಉದಾಹರಣೆಗೆ ನಿಮ್ಮ ಸ್ವಂತ ಮನೆ ಬೇರೆ ಊರಿನಲ್ಲಿದ್ದರೆ ಅಥವಾ ಇನ್ನೂ ನಿರ್ಮಾಣ ಹಂತದಲ್ಲಿದ್ದರೆ.",
    "Your share of the interest": "ಬಡ್ಡಿಯಲ್ಲಿ ನಿಮ್ಮ ಪಾಲು", "Rent after property tax": "ಆಸ್ತಿ ತೆರಿಗೆಯ ನಂತರದ ಬಾಡಿಗೆ",
    "Less 30% for repairs": "ದುರಸ್ತಿಗಾಗಿ 30% ಕಳೆಯಿರಿ", "Interest deducted, old regime": "ಕಳೆದ ಬಡ್ಡಿ, ಹಳೆಯ ಪದ್ಧತಿ",
    "Interest above the limit": "ಮಿತಿಗಿಂತ ಹೆಚ್ಚಿನ ಬಡ್ಡಿ", "Principal and stamp duty in 80C": "80Cಯಲ್ಲಿ ಅಸಲು ಮತ್ತು ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ",
    "Income or loss from the house": "ಮನೆಯಿಂದ ಆದಾಯ ಅಥವಾ ನಷ್ಟ", "Loss carried forward, old regime": "ಮುಂದಕ್ಕೆ ಒಯ್ದ ನಷ್ಟ, ಹಳೆಯ ಪದ್ಧತಿ",
    "Loss lost in the new regime": "ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ವ್ಯರ್ಥವಾದ ನಷ್ಟ", "Old regime tax": "ಹಳೆಯ ಪದ್ಧತಿಯ ತೆರಿಗೆ",
    "Your co-owner’s share: interest": "ನಿಮ್ಮ ಸಹ-ಮಾಲೀಕರ ಪಾಲು: ಬಡ್ಡಿ", "Your co-owner’s share: principal": "ನಿಮ್ಮ ಸಹ-ಮಾಲೀಕರ ಪಾಲು: ಅಸಲು",
    "Your share": "ನಿಮ್ಮ ಪಾಲು", "Rent less property tax": "ಬಾಡಿಗೆ ಮೈನಸ್ ಆಸ್ತಿ ತೆರಿಗೆ",
    "Less 30% standard deduction": "30% ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ ಕಳೆಯಿರಿ", "Whatever you spend on repairs": "ದುರಸ್ತಿಗೆ ನೀವು ಎಷ್ಟೇ ಖರ್ಚು ಮಾಡಿದರೂ",
    "Less interest": "ಬಡ್ಡಿ ಕಳೆಯಿರಿ", "In full, in both regimes": "ಪೂರ್ತಿ, ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ", "Interest": "ಬಡ್ಡಿ",
    "Pre-construction interest": "ನಿರ್ಮಾಣಕ್ಕೆ ಮೊದಲಿನ ಬಡ್ಡಿ", "Income from the house": "ಮನೆಯಿಂದ ಆದಾಯ",
    "Loss from the house, old regime": "ಮನೆಯಿಂದ ನಷ್ಟ, ಹಳೆಯ ಪದ್ಧತಿ", "Negative is a loss": "ಋಣ ಸಂಖ್ಯೆ ಎಂದರೆ ನಷ್ಟ",
    "Set off against other income, old regime": "ಇತರ ಆದಾಯದ ವಿರುದ್ಧ ಹೊಂದಿಸಿದ್ದು, ಹಳೆಯ ಪದ್ಧತಿ",
    "Carried forward, old regime": "ಮುಂದಕ್ಕೆ ಒಯ್ದದ್ದು, ಹಳೆಯ ಪದ್ಧತಿ",
    "Against house income for up to 8 years": "8 ವರ್ಷಗಳವರೆಗೆ ಮನೆ ಆದಾಯದ ವಿರುದ್ಧ",
    "80C room left": "80Cಯಲ್ಲಿ ಉಳಿದ ಅವಕಾಶ", "Principal and stamp duty used": "ಬಳಸಿದ ಅಸಲು ಮತ್ತು ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ",
    "Old regime tax without the loan": "ಸಾಲ ಇಲ್ಲದೆ ಹಳೆಯ ಪದ್ಧತಿಯ ತೆರಿಗೆ",
    "New regime tax without the loan": "ಸಾಲ ಇಲ್ಲದೆ ಹೊಸ ಪದ್ಧತಿಯ ತೆರಿಗೆ", "New regime tax with it": "ಸಾಲ ಸಹಿತ ಹೊಸ ಪದ್ಧತಿಯ ತೆರಿಗೆ",
    "Interest comes off the rent; a loss isn’t set off": "ಬಡ್ಡಿ ಬಾಡಿಗೆಯಿಂದ ಕಳೆಯುತ್ತದೆ; ನಷ್ಟವನ್ನು ಹೊಂದಿಸಲಾಗುವುದಿಲ್ಲ",
    "Nothing for a home you live in": "ನೀವು ವಾಸಿಸುವ ಮನೆಗೆ ಏನೂ ಇಲ್ಲ", "Saved": "ಉಳಿತಾಯ",
    "Cheaper regime without the loan minus cheaper regime with it": "ಸಾಲ ಇಲ್ಲದ ಅಗ್ಗದ ಪದ್ಧತಿ ಮೈನಸ್ ಸಾಲ ಸಹಿತ ಅಗ್ಗದ ಪದ್ಧತಿ",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "ಹಳೆಯ ಪದ್ಧತಿ ನೀವು ವಾಸಿಸುವ ಮನೆಯ ಬಡ್ಡಿ, ಅಸಲು ಮತ್ತು ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ, ಮತ್ತು 80EE ಅಥವಾ 80EEA ಅನ್ನು ಪರಿಗಣಿಸುತ್ತದೆ; ಹೊಸ ಪದ್ಧತಿ ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆಯ ಬಡ್ಡಿಯನ್ನು ಮಾತ್ರ, ಅದರ ಬಾಡಿಗೆಯ ವಿರುದ್ಧ ಪರಿಗಣಿಸುತ್ತದೆ.",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "ಹಳೆಯ ಪದ್ಧತಿ ಬಳಸಲು ನೀವು ಕೊನೆಯ ದಿನಾಂಕದೊಳಗೆ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಬೇಕು, ಹೆಚ್ಚಿನ ಸಂಬಳದಾರರಿಗೆ 31 ಜುಲೈ.",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EEಗೆ 1 ಏಪ್ರಿಲ್ 2016ರಿಂದ 31 ಮಾರ್ಚ್ 2017ರವರೆಗೆ ಮಂಜೂರಾದ, ₹35 ಲಕ್ಷದವರೆಗಿನ ಸಾಲ, ₹50 ಲಕ್ಷದವರೆಗಿನ ಮೌಲ್ಯದ ಮನೆಗೆ, ಮತ್ತು ಆಗ ಬೇರೆ ಮನೆ ಇರಬಾರದು.",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEAಗೆ 1 ಏಪ್ರಿಲ್ 2019ರಿಂದ 31 ಮಾರ್ಚ್ 2022ರವರೆಗೆ ಮಂಜೂರಾದ ಸಾಲ, ₹45 ಲಕ್ಷದವರೆಗಿನ ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯದ ಮನೆಗೆ, ಆಗ ಬೇರೆ ಮನೆ ಇರಬಾರದು, ಮತ್ತು 80EE ಅಡಿಯಲ್ಲಿ ಕ್ಲೈಮ್ ಮಾಡಿರಬಾರದು.",
    "Interest deducted": "ಕಳೆದ ಬಡ್ಡಿ", "Principal in 80C": "80Cಯಲ್ಲಿ ಅಸಲು", "80EE or 80EEA": "80EE ಅಥವಾ 80EEA",
    "Saved by the loan": "ಸಾಲದಿಂದ ಉಳಿತಾಯ", "Loss not used": "ಬಳಸದ ನಷ್ಟ", "Principal": "ಅಸಲು",
    "Tax without the loan": "ಸಾಲ ಇಲ್ಲದೆ ತೆರಿಗೆ", "Tax with the loan": "ಸಾಲ ಸಹಿತ ತೆರಿಗೆ",
    "My home isn’t finished yet, so nothing is deductible this year.": "ನನ್ನ ಮನೆ ಇನ್ನೂ ಪೂರ್ಣಗೊಂಡಿಲ್ಲ, ಆದ್ದರಿಂದ ಈ ವರ್ಷ ಕಳೆಯಲು ಏನೂ ಇಲ್ಲ.",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "ನೀವು <em>$1</em> ಕಳೆಯಬಹುದು"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "ನೀವು $1 ಕಳೆಯಬಹುದು"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "ನಿಮ್ಮ ಗೃಹ ಸಾಲ ಈ ವರ್ಷ <em>$1</em> ತೆರಿಗೆ ಉಳಿಸುತ್ತದೆ"),
    (r"^Your home loan saves " + A + r" in tax this year$", "ನಿಮ್ಮ ಗೃಹ ಸಾಲ ಈ ವರ್ಷ $1 ತೆರಿಗೆ ಉಳಿಸುತ್ತದೆ"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "ಹಳೆಯ ಪದ್ಧತಿ: $1 (ಸಾಲ ಇಲ್ಲದ್ದಕ್ಕಿಂತ $2 ಕಡಿಮೆ). ಹೊಸ ಪದ್ಧತಿ: $3 ($4 ಕಡಿಮೆ). $5 ಪದ್ಧತಿ $6 ಅಗ್ಗ."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "ಹಳೆಯ ಪದ್ಧತಿ: $1 (ಸಾಲ ಇಲ್ಲದ್ದಕ್ಕಿಂತ $2 ಕಡಿಮೆ). ಹೊಸ ಪದ್ಧತಿ: $3 ($4 ಕಡಿಮೆ). $5 ಪದ್ಧತಿ ಅಗ್ಗ."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "ಹಳೆಯ ಪದ್ಧತಿ: $1 (ಸಾಲ ಇಲ್ಲದ್ದಕ್ಕಿಂತ $2 ಕಡಿಮೆ). ಹೊಸ ಪದ್ಧತಿ: $3, ಇದರಲ್ಲಿ ನೀವು ವಾಸಿಸುವ ಮನೆಗೆ ಏನೂ ಸಿಗುವುದಿಲ್ಲ. $4 ಪದ್ಧತಿ $5 ಅಗ್ಗ."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "ಹಳೆಯ ಪದ್ಧತಿ: $1 (ಸಾಲ ಇಲ್ಲದ್ದಕ್ಕಿಂತ $2 ಕಡಿಮೆ). ಹೊಸ ಪದ್ಧತಿ: $3, ಇದರಲ್ಲಿ ನೀವು ವಾಸಿಸುವ ಮನೆಗೆ ಏನೂ ಸಿಗುವುದಿಲ್ಲ. $4 ಪದ್ಧತಿ ಅಗ್ಗ."),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 ಬಡ್ಡಿಗೆ ಯಾವುದೇ ಕಡಿತ ಸಿಗುವುದಿಲ್ಲ."),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "ನೀವು ವಾಸಿಸುವ ಮನೆಗೆ ವರ್ಷಕ್ಕೆ $1 ಮಿತಿ ಇದೆ$2$3. ಮನೆಯನ್ನು ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟಿದ್ದರೆ ಪೂರ್ತಿ ಬಡ್ಡಿ ಬಾಡಿಗೆಯ ವಿರುದ್ಧ ಎಣಿಕೆಯಾಗುತ್ತಿತ್ತು."),
    (r"^" + A + r" of the loss carries forward\.$", "ನಷ್ಟದ $1 ಮುಂದಕ್ಕೆ ಹೋಗುತ್ತದೆ."),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "ಮನೆ ಆಸ್ತಿಯ ನಷ್ಟದಲ್ಲಿ ₹2 ಲಕ್ಷ ಮಾತ್ರ ಈ ವರ್ಷ ನಿಮ್ಮ ಇತರ ಆದಾಯದಿಂದ ಕಳೆಯುತ್ತದೆ; ಉಳಿದದ್ದನ್ನು ಮುಂದಿನ 8 ವರ್ಷಗಳಲ್ಲಿ ಮನೆ ಆಸ್ತಿಯ ಆದಾಯದ ವಿರುದ್ಧ ಹೊಂದಿಸಬಹುದು. ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ $1 ಪೂರ್ತಿ ನಷ್ಟ ವ್ಯರ್ಥವಾಗುತ್ತದೆ."),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "ಮನೆಯಿಂದ ನಿಮ್ಮ $1 ನಷ್ಟ ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ನಿಮ್ಮ ಸಂಬಳ ಅಥವಾ ಇತರ ಆದಾಯವನ್ನು ಕಡಿಮೆ ಮಾಡಲಾಗದು, ಮತ್ತು ಮುಂದಕ್ಕೂ ಒಯ್ಯಲಾಗದು. ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಇದು ಪೂರ್ತಿ ಈ ವರ್ಷವೇ ಕಳೆಯುತ್ತದೆ."),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ನೀವು ವಾಸಿಸುವ ಮನೆಗೆ ಏನೂ ಸಿಗುವುದಿಲ್ಲ, ಆದರೂ ಸಾಲ ಸಹಿತವೂ ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ $1 ಹೆಚ್ಚು ತೆರಿಗೆ ಬೀಳುತ್ತದೆ. ನಿಮ್ಮ ಹಳೆಯ ಪದ್ಧತಿಯ ಕಡಿತಗಳು ಇದಕ್ಕಿಂತ ಹೆಚ್ಚಿದ್ದರೆ ಮಾತ್ರ ಬಡ್ಡಿ ಮತ್ತು ಅಸಲು ಸಹಾಯ ಮಾಡುತ್ತವೆ."),
    (r"^Pre-construction interest, part (\d) of 5$", "ನಿರ್ಮಾಣಕ್ಕೆ ಮೊದಲಿನ ಬಡ್ಡಿ, 5ರಲ್ಲಿ ಭಾಗ $1"),
    (r"^(80EEA?) on interest above the limit$", "ಮಿತಿಗಿಂತ ಹೆಚ್ಚಿನ ಬಡ್ಡಿಯ ಮೇಲೆ $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "ಬಡ್ಡಿ $2 ಮತ್ತು ಅಸಲು $3ರ $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "ನೀವು ವಾಸಿಸುವ ಮನೆಗೆ $1ಕ್ಕೆ ಸೀಮಿತ, ಹಳೆಯ ಪದ್ಧತಿ ಮಾತ್ರ"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5ರಲ್ಲಿ ಭಾಗ $2$3"),
    (r"^Up to " + _RS + r" a year$", "ವರ್ಷಕ್ಕೆ $1 ವರೆಗೆ"),
    (r"^Interest above the limit, up to " + A + r"$", "ಮಿತಿಗಿಂತ ಹೆಚ್ಚಿನ ಬಡ್ಡಿ, $1 ವರೆಗೆ"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 ಮೈನಸ್ EPF $2 ಮತ್ತು ಇತರ 80C $3"),
    (r"^" + A + r" paid$", "$1 ಕಟ್ಟಲಾಗಿದೆ"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "ಸಾಲಗಾರರೂ ಆಗಿರುವ ಮತ್ತು ತಮ್ಮ ಹಣದಿಂದ ಕಟ್ಟುವ ಪ್ರತಿ ಸಹ-ಮಾಲೀಕರು ತಮ್ಮ ರಿಟರ್ನ್‌ನಲ್ಲಿ ತಮ್ಮ ಪಾಲನ್ನು ಕ್ಲೈಮ್ ಮಾಡುತ್ತಾರೆ, ತಮ್ಮದೇ $1 ಮತ್ತು $2 ಮಿತಿಗಳೊಂದಿಗೆ."),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "ನನ್ನ ಗೃಹ ಸಾಲ ಈ ವರ್ಷ ನನಗೆ $1 ತೆರಿಗೆ ಉಳಿಸುತ್ತದೆ."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; ಇತರ ಆದಾಯ ಮತ್ತು ವಯಸ್ಸು ಕೂಡ",
    "Joint loan, or a loan for repairs":
        "ಜಂಟಿ ಸಾಲ, ಅಥವಾ ದುರಸ್ತಿಗಾಗಿ ಸಾಲ",
    "Can lower what you can claim":
        "ನೀವು ಕೇಳಬಹುದಾದ ಮೊತ್ತವನ್ನು ಇದು ಕಡಿಮೆ ಮಾಡಬಹುದು",
})
