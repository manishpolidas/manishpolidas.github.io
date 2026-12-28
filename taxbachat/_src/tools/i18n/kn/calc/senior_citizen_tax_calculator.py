"""Kannada page hi/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ಹಿರಿಯ ನಾಗರಿಕರ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"ಹಿರಿಯ ನಾಗರಿಕರ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="60 ವರ್ಷ ಅಥವಾ ಮೇಲ್ಪಟ್ಟವರಿಗಾಗಿ: ಪಿಂಚಣಿ, ಬಡ್ಡಿ, SCSS ಮತ್ತು ಬಾಡಿಗೆಯ ಮೇಲೆ ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ತೆರಿಗೆ, 80TTB, TDS, ಮುಂಗಡ ತೆರಿಗೆ ಮತ್ತು 75 ವರ್ಷದಲ್ಲಿ ರಿಟರ್ನ್ ಸಲ್ಲಿಸದಿರುವ ನಿಯಮ.",
    blurb="60 ವರ್ಷ ಮತ್ತು ಮೇಲ್ಪಟ್ಟವರು: ಪಿಂಚಣಿ, ಬಡ್ಡಿ ಮತ್ತು ಬಾಡಿಗೆಯ ಮೇಲೆ ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ತೆರಿಗೆ, 80TTB ಸಹಿತ.",
    h1="ಹಿರಿಯ ನಾಗರಿಕರ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ನಿಮ್ಮ ಪಿಂಚಣಿ, ಬಡ್ಡಿ, SCSS ಮತ್ತು ಬಾಡಿಗೆಯನ್ನು ನಮೂದಿಸಿ. ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ನಿಮ್ಮ ತೆರಿಗೆ, ಹಳೆಯದರಲ್ಲಿ 80TTBಯಿಂದ ಏನು ಉಳಿಯುತ್ತದೆ, TDS ಯಾವಾಗ ಕಡಿತವಾಗುತ್ತದೆ, ಮತ್ತು 75 ವರ್ಷದಲ್ಲಿ ನೀವು ರಿಟರ್ನ್ ಸಲ್ಲಿಸಬೇಕಿಲ್ಲವೇ ಎಂದು ನೋಡಿ.",
    small=f"{Y}ರಲ್ಲಿ ಯಾವುದೇ ಸಮಯದಲ್ಲಿ ನಿಮ್ಮ ವಯಸ್ಸು 60 ವರ್ಷ ಅಥವಾ ಹೆಚ್ಚು ಎಂದು ಭಾವಿಸಲಾಗಿದೆ. ಬಾಡಿಗೆಯನ್ನು 30% ಕಡಿತದ ನಂತರ, ಪುರಸಭೆ ತೆರಿಗೆ ಇಲ್ಲದೆ ತೋರಿಸಲಾಗಿದೆ. SCSS ಬಡ್ಡಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ ಮತ್ತು 80TTBಯಲ್ಲಿ ನಿಮ್ಮ ಇತರ ಠೇವಣಿಗಳ ಬಡ್ಡಿಯೊಂದಿಗೆ ಅದೇ ₹50,000ರ ಒಂದೇ ಮಿತಿಯಲ್ಲಿ ಎಣಿಕೆಯಾಗುತ್ತದೆ. " + SHORT,
    secs=[("ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ", [
        "ಹಿಂದಿನ ಉದ್ಯೋಗದಾತರಿಂದ ಬರುವ ಪಿಂಚಣಿ ಸಂಬಳದಂತೆ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ, ಆದ್ದರಿಂದ ಅದಕ್ಕೆ ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ ಸಿಗುತ್ತದೆ: ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ₹75,000, ಹಳೆಯದರಲ್ಲಿ ₹50,000, ಪಿಂಚಣಿಗಿಂತ ಹೆಚ್ಚಿಲ್ಲ. ವರ್ಷಾಶನ (annuity) ಮತ್ತು ಕುಟುಂಬ ಪಿಂಚಣಿ ಸಂಬಳವಲ್ಲ.",
        "ಠೇವಣಿ ಬಡ್ಡಿ, SCSS ಬಡ್ಡಿ ಮತ್ತು ಬಾಡಿಗೆ (30% ಕಳೆದು) ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ಸೇರುತ್ತವೆ.",
        "ಹೊಸ ಪದ್ಧತಿ: ಯಾವುದೇ ವಯಸ್ಸಿನಲ್ಲಿ ₹4 ಲಕ್ಷದವರೆಗೆ ಶೂನ್ಯ, ಮತ್ತು ರಿಬೇಟ್ (rebate) ₹12 ಲಕ್ಷದವರೆಗಿನ ಆದಾಯವನ್ನು ತೆರಿಗೆ-ಮುಕ್ತಗೊಳಿಸುತ್ತದೆ. ಹಳೆಯ ಪದ್ಧತಿ: ನಿವಾಸಿಗಳಿಗೆ 60ರಿಂದ ₹3 ಲಕ್ಷ ಮತ್ತು 80ರಿಂದ ₹5 ಲಕ್ಷದವರೆಗೆ ಶೂನ್ಯ, ಠೇವಣಿ ಬಡ್ಡಿಯ ₹50,000ವರೆಗೆ 80TTB, ಮತ್ತು ನಿಮ್ಮ ಇತರ ಕಡಿತಗಳು.",
        "ವ್ಯಾಪಾರ ಆದಾಯ ಇಲ್ಲದಿದ್ದರೆ ನೀವು ಪ್ರತಿ ವರ್ಷ ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವಾಗ ಪದ್ಧತಿಯನ್ನು ಆರಿಸುತ್ತೀರಿ."]),
          ("TDS, ಮುಂಗಡ ತೆರಿಗೆ ಮತ್ತು ರಿಟರ್ನ್", [
        "ಬ್ಯಾಂಕ್, ಸಹಕಾರಿ ಬ್ಯಾಂಕ್ ಅಥವಾ ಅಂಚೆ ಕಚೇರಿ ಹಿರಿಯ ನಾಗರಿಕರ ಬಡ್ಡಿಯ ಮೇಲೆ TDS ಕಡಿತ ಮಾಡುವುದು ಆ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿ ಬಡ್ಡಿ ವರ್ಷಕ್ಕೆ ₹1 ಲಕ್ಷ ಮೀರಿದಾಗ ಮಾತ್ರ. ವರ್ಷದ ತೆರಿಗೆ ಶೂನ್ಯವಾಗಿದ್ದರೆ ಪ್ರತಿ ಬ್ಯಾಂಕ್‌ಗೆ Form 121 ಕೊಡಿ (ಇದು Form 15G ಮತ್ತು 15H ಬದಲಿಗೆ ಬಂದಿದೆ).",
        "ವ್ಯಾಪಾರ ಅಥವಾ ವೃತ್ತಿಯ ಆದಾಯ ಇಲ್ಲದ 60 ವರ್ಷ ಅಥವಾ ಮೇಲ್ಪಟ್ಟ ನಿವಾಸಿಗಳು ಮುಂಗಡ ತೆರಿಗೆ ಕಟ್ಟುವುದಿಲ್ಲ. ಉಳಿದ ತೆರಿಗೆಯನ್ನು ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವ ಮೊದಲು ಸ್ವ-ನಿರ್ಧಾರಣಾ ತೆರಿಗೆಯಾಗಿ (self-assessment tax) ಕಟ್ಟಿ.",
        "ಪಿಂಚಣಿ ಮತ್ತು ಪಿಂಚಣಿ ಕೊಡುವ ಅದೇ ಬ್ಯಾಂಕ್‌ನ ಬಡ್ಡಿ ಮಾತ್ರ ಆದಾಯವಾಗಿರುವ 75 ವರ್ಷ ಅಥವಾ ಮೇಲ್ಪಟ್ಟ ನಿವಾಸಿಗಳು ಆ ಬ್ಯಾಂಕ್‌ಗೆ Form 125 (ಹಳೆಯ Form 12BBA) ಕೊಡುತ್ತಾರೆ ಮತ್ತು ಬ್ಯಾಂಕ್ ತೆರಿಗೆ ಕಡಿತ ಮಾಡುತ್ತದೆ. ಆಗ ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವುದು ಕಡ್ಡಾಯವಲ್ಲ; ರಿಫಂಡ್‌ಗಾಗಿ ಅಥವಾ ಇತರ ಆದಾಯ ಇದ್ದರೆ ಸಲ್ಲಿಸಿ."])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS ಬಡ್ಡಿ ಸೇರಿ", "60 to 79": "60ರಿಂದ 79", "80 or older": "80 ಅಥವಾ ಮೇಲ್ಪಟ್ಟು",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "ನಿಮ್ಮ ಬಗ್ಗೆ", "60 to 79, or 80 and over": "60ರಿಂದ 79, ಅಥವಾ 80 ಮತ್ತು ಮೇಲ್ಪಟ್ಟು",
    "Only residents get the higher old-regime limit and 80TTB": "ಹಳೆಯ ಪದ್ಧತಿಯ ಹೆಚ್ಚಿನ ಮಿತಿ ಮತ್ತು 80TTB ನಿವಾಸಿಗಳಿಗೆ ಮಾತ್ರ",
    "Your income for the year": "ವರ್ಷದ ನಿಮ್ಮ ಆದಾಯ",
    "Pension from a former employer": "ಹಿಂದಿನ ಉದ್ಯೋಗದಾತರಿಂದ ಪಿಂಚಣಿ",
    "Taxed as salary; the standard deduction comes off": "ಸಂಬಳದಂತೆ ತೆರಿಗೆ; ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ ಕಳೆಯುತ್ತದೆ",
    "Interest on bank, co-operative bank and post office deposits": "ಬ್ಯಾಂಕ್, ಸಹಕಾರಿ ಬ್ಯಾಂಕ್ ಮತ್ತು ಅಂಚೆ ಕಚೇರಿ ಠೇವಣಿಗಳ ಬಡ್ಡಿ",
    "Savings, fixed and recurring deposits": "ಉಳಿತಾಯ, ನಿಶ್ಚಿತ ಮತ್ತು ಆವರ್ತಕ ಠೇವಣಿಗಳು",
    "Senior Citizens Savings Scheme interest": "ಹಿರಿಯ ನಾಗರಿಕರ ಉಳಿತಾಯ ಯೋಜನೆಯ ಬಡ್ಡಿ",
    "Taxable; counts for 80TTB with your deposit interest": "ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ; ನಿಮ್ಮ ಠೇವಣಿ ಬಡ್ಡಿಯೊಂದಿಗೆ 80TTBಗೆ ಎಣಿಕೆ",
    "Annuity and other income": "ವರ್ಷಾಶನ ಮತ್ತು ಇತರ ಆದಾಯ",
    "Annuity from an insurer, dividends and the like": "ವಿಮಾ ಕಂಪನಿಯ ವರ್ಷಾಶನ, ಲಾಭಾಂಶ ಮತ್ತು ಅಂಥವು",
    "Rent received a year": "ವರ್ಷಕ್ಕೆ ಬಂದ ಬಾಡಿಗೆ", "30% comes off automatically": "30% ತಾನಾಗಿಯೇ ಕಳೆಯುತ್ತದೆ",
    "Deductions and other facts": "ಕಡಿತಗಳು ಮತ್ತು ಇತರ ವಿವರಗಳು", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB ಮತ್ತು ಅಂಥವು",
    "I have business or professional income": "ನನಗೆ ವ್ಯಾಪಾರ ಅಥವಾ ವೃತ್ತಿಯ ಆದಾಯ ಇದೆ",
    "No advance tax exemption then": "ಆಗ ಮುಂಗಡ ತೆರಿಗೆ ವಿನಾಯಿತಿ ಇಲ್ಲ",
    "My pension and interest are all with the one bank that pays my pension": "ನನ್ನ ಪಿಂಚಣಿ ಮತ್ತು ಬಡ್ಡಿ ಎಲ್ಲವೂ ಪಿಂಚಣಿ ಕೊಡುವ ಒಂದೇ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿದೆ",
    "For the 75-and-over no-return rule": "75 ಮತ್ತು ಮೇಲ್ಪಟ್ಟವರ ರಿಟರ್ನ್-ಬೇಡದ ನಿಯಮಕ್ಕಾಗಿ",
    "Can you file Form 15H?": "ನೀವು Form 15H ಕೊಡಬಹುದೇ?",
    "Senior Citizens Savings Scheme": "ಹಿರಿಯ ನಾಗರಿಕರ ಉಳಿತಾಯ ಯೋಜನೆ",
    "Health insurance deduction (80D)": "ಆರೋಗ್ಯ ವಿಮೆ ಕಡಿತ (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "ವರ್ಷದ ನಿಮ್ಮ ಪಿಂಚಣಿ, ಬಡ್ಡಿ ಅಥವಾ ಬಾಡಿಗೆಯನ್ನು ನಮೂದಿಸಿ.",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 ಮಾರ್ಚ್ 2027ರಂದು ನಿಮ್ಮ ವಯಸ್ಸನ್ನು ನಮೂದಿಸಿ. ಹಳೆಯ ಪದ್ಧತಿಯ ಹೆಚ್ಚಿನ ತೆರಿಗೆ-ಮುಕ್ತ ಮಿತಿ 60ರಲ್ಲಿ ಮತ್ತು ಮತ್ತೆ 80ರಲ್ಲಿ ಶುರುವಾಗುತ್ತದೆ.",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ವರ್ಷದ ಯಾವುದೇ ಸಮಯದಲ್ಲಿ 60 ಅಥವಾ ಹೆಚ್ಚು ವಯಸ್ಸಿನವರಿಗಾಗಿ. ಕಿರಿಯ ತೆರಿಗೆದಾರರು ಆದಾಯ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಬಳಸಿ.",
    "Check the age: it should be your age in years.": "ವಯಸ್ಸನ್ನು ಪರಿಶೀಲಿಸಿ: ಅದು ವರ್ಷಗಳಲ್ಲಿ ನಿಮ್ಮ ವಯಸ್ಸಾಗಿರಬೇಕು.",
    "Both regimes give the same tax.": "ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಒಂದೇ ತೆರಿಗೆ.",
    "Non-resident.": "ಅನಿವಾಸಿ.",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "ಅನಿವಾಸಿಗಳಿಗೆ ಹೆಚ್ಚಿನ ತೆರಿಗೆ-ಮುಕ್ತ ಮಿತಿ, 80TTB ಮತ್ತು ರಿಬೇಟ್ ಇಲ್ಲ, ಆದ್ದರಿಂದ ಹಳೆಯ ಪದ್ಧತಿ ₹2.5 ಲಕ್ಷದಿಂದ ಶುರುವಾಗುತ್ತದೆ.",
    "80TTB.": "80TTB.", "TDS.": "TDS.", "Form 121.": "Form 121.",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "ವರ್ಷದ ನಿಮ್ಮ ತೆರಿಗೆ ಶೂನ್ಯ, ಆದ್ದರಿಂದ ನಿಮ್ಮ ಬಡ್ಡಿಯ ಮೇಲಿನ TDS ನಿಲ್ಲಿಸಲು ಪ್ರತಿ ಬ್ಯಾಂಕ್‌ಗೆ Form 121 ಘೋಷಣೆ (ಹಳೆಯ Form 15H) ಕೊಡಬಹುದು.",
    "No advance tax.": "ಮುಂಗಡ ತೆರಿಗೆ ಇಲ್ಲ.",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "ನೀವು ವ್ಯಾಪಾರ ಆದಾಯ ಇಲ್ಲದ 60 ಅಥವಾ ಹೆಚ್ಚು ವಯಸ್ಸಿನ ನಿವಾಸಿ, ಆದ್ದರಿಂದ ಬಾಕಿ ತೆರಿಗೆಯನ್ನು ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವ ಮೊದಲು ಒಂದೇ ಸಲ ಕಟ್ಟಬಹುದು.",
    "Advance tax applies.": "ಮುಂಗಡ ತೆರಿಗೆ ಅನ್ವಯಿಸುತ್ತದೆ.",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ವ್ಯಾಪಾರ ಅಥವಾ ವೃತ್ತಿಯ ಆದಾಯ ಇದ್ದರೆ ಹಿರಿಯರ ವಿನಾಯಿತಿ ಹೋಗುತ್ತದೆ, ಆದ್ದರಿಂದ TDS ನಂತರ ಉಳಿದ ತೆರಿಗೆ ₹10,000 ಅಥವಾ ಹೆಚ್ಚಿದ್ದರೆ ಕಂತುಗಳಲ್ಲಿ ತೆರಿಗೆ ಕಟ್ಟಿ.",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ಅನಿವಾಸಿಯಾಗಿ, TDS ನಂತರ ಉಳಿದ ತೆರಿಗೆ ₹10,000 ಅಥವಾ ಹೆಚ್ಚಿದ್ದರೆ ಕಂತುಗಳಲ್ಲಿ ತೆರಿಗೆ ಕಟ್ಟಿ.",
    "You may not need to file a return.": "ನೀವು ರಿಟರ್ನ್ ಸಲ್ಲಿಸಬೇಕಾಗಿಲ್ಲದಿರಬಹುದು.",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 ಅಥವಾ ಹೆಚ್ಚು ವಯಸ್ಸಿನಲ್ಲಿ, ಪಿಂಚಣಿ ಮತ್ತು ಬಡ್ಡಿ ಮಾತ್ರ ಇದ್ದು ಎಲ್ಲವೂ ಪಿಂಚಣಿ ಕೊಡುವ ಒಂದೇ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿದ್ದರೆ, ಆ ಬ್ಯಾಂಕ್‌ಗೆ Form 125 (ಇದು Form 12BBA ಬದಲಿಗೆ ಬಂದಿದೆ) ಕೊಡಬಹುದು ಮತ್ತು ಅದು ನಿಮ್ಮ ತೆರಿಗೆ ಕಡಿತ ಮಾಡುತ್ತದೆ. ಹೆಚ್ಚುವರಿ ತೆರಿಗೆಯ ರಿಫಂಡ್ ಬೇಕಿದ್ದರೆ ಅಥವಾ ಇತರ ಆದಾಯ ಇದ್ದರೆ ನೀವು ಸಲ್ಲಿಸಲೇಬೇಕು.",
    "The no-return rule for age 75 and over does not apply yet.": "75 ಮತ್ತು ಮೇಲ್ಪಟ್ಟವರ ರಿಟರ್ನ್-ಬೇಡದ ನಿಯಮ ಇನ್ನೂ ಅನ್ವಯಿಸುವುದಿಲ್ಲ.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "ಅದಕ್ಕೆ ಪಿಂಚಣಿ ಮತ್ತು ಬಡ್ಡಿ ಮಾತ್ರ ಇರಬೇಕು, ಬಡ್ಡಿ ಪಿಂಚಣಿ ಕೊಡುವ ಅದೇ ಬ್ಯಾಂಕ್‌ನಿಂದ, ಮತ್ತು ಬಾಡಿಗೆ, SCSS ಅಥವಾ ವರ್ಷಾಶನದಂತಹ ಬೇರೆ ಆದಾಯ ಇರಬಾರದು.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "ಅದಕ್ಕೆ ಪಿಂಚಣಿ ಮತ್ತು ಬಡ್ಡಿ ಮಾತ್ರ ಇರಬೇಕು, ಬಡ್ಡಿ ಪಿಂಚಣಿ ಕೊಡುವ ಅದೇ ಬ್ಯಾಂಕ್‌ನಿಂದ, ಮತ್ತು ಬಾಡಿಗೆ, SCSS ಅಥವಾ ವರ್ಷಾಶನದಂತಹ ಬೇರೆ ಆದಾಯ ಇರಬಾರದು. ನಿಮ್ಮ ಪಿಂಚಣಿ ಮತ್ತು ಬಡ್ಡಿ ಒಂದೇ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿದ್ದರೆ ಬಾಕ್ಸ್ ಗುರುತಿಸಿ.",
    "Taxed as salary": "ಸಂಬಳದಂತೆ ತೆರಿಗೆ", "Standard deduction on it": "ಅದರ ಮೇಲೆ ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್",
    "Bank, co-operative and post office deposit interest": "ಬ್ಯಾಂಕ್, ಸಹಕಾರಿ ಮತ್ತು ಅಂಚೆ ಕಚೇರಿ ಠೇವಣಿ ಬಡ್ಡಿ",
    "SCSS interest": "SCSS ಬಡ್ಡಿ", "No standard deduction": "ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ ಇಲ್ಲ",
    "Rent after the 30% deduction": "30% ಕಡಿತದ ನಂತರದ ಬಾಡಿಗೆ",
    "New regime: income taxed at slab rates": "ಹೊಸ ಪದ್ಧತಿ: ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಆದಾಯ",
    "New regime: tax with cess": "ಹೊಸ ಪದ್ಧತಿ: ಸೆಸ್ ಸಹಿತ ತೆರಿಗೆ",
    "Old regime: income before deductions": "ಹಳೆಯ ಪದ್ಧತಿ: ಕಡಿತಗಳಿಗೆ ಮೊದಲಿನ ಆದಾಯ",
    "Less 80TTB": "80TTB ಕಳೆಯಿರಿ", "Less other old-regime deductions": "ಇತರ ಹಳೆಯ ಪದ್ಧತಿಯ ಕಡಿತಗಳನ್ನು ಕಳೆಯಿರಿ",
    "80C, 80D and the like": "80C, 80D ಮತ್ತು ಅಂಥವು",
    "Old regime: income taxed at slab rates": "ಹಳೆಯ ಪದ್ಧತಿ: ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಆದಾಯ",
    "Old regime: tax with cess": "ಹಳೆಯ ಪದ್ಧತಿ: ಸೆಸ್ ಸಹಿತ ತೆರಿಗೆ", "The cheaper regime": "ಅಗ್ಗದ ಪದ್ಧತಿ",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "TDS ಕಡಿತವಾಗಲಿ ಬಿಡಲಿ ಬಡ್ಡಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ; ನಿಮ್ಮ Form 26AS ಮತ್ತು AIS ಪರಿಶೀಲಿಸಿ. ಬಾಡಿಗೆಯನ್ನು 30% ಕಡಿತದ ನಂತರ, ಪುರಸಭೆ ತೆರಿಗೆ ಇಲ್ಲದೆ ತೋರಿಸಲಾಗಿದೆ; ಗೃಹ ಸಾಲದ ಬಡ್ಡಿಗಾಗಿ ಕಡಿತವನ್ನು ಹಳೆಯ ಪದ್ಧತಿಯ ಕಡಿತಗಳಲ್ಲಿ ಸೇರಿಸಿ.",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "ನಿಮ್ಮ ತೆರಿಗೆ: $2 ಪದ್ಧತಿಯಲ್ಲಿ <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "ನಿಮ್ಮ ತೆರಿಗೆ: $2 ಪದ್ಧತಿಯಲ್ಲಿ $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "ತೆರಿಗೆ ಇಲ್ಲ: $1 ಪದ್ಧತಿಯಲ್ಲಿ <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "ತೆರಿಗೆ ಇಲ್ಲ: $1 ಪದ್ಧತಿಯಲ್ಲಿ ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 ಪದ್ಧತಿ $2 ಅಗ್ಗ."),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "ಬ್ಯಾಂಕ್, ಸಹಕಾರಿ ಬ್ಯಾಂಕ್ ಮತ್ತು ಅಂಚೆ ಕಚೇರಿ ಠೇವಣಿಗಳ ನಿಮ್ಮ ಬಡ್ಡಿಯಲ್ಲಿ $1 ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಕಳೆಯಬಹುದು$2. ವರ್ಷಾಶನ ಮತ್ತು ಇತರ ಆದಾಯವನ್ನು ಎಣಿಸುವುದಿಲ್ಲ."),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "ನಿಮ್ಮ $1 ಠೇವಣಿ ಬಡ್ಡಿ ಪೂರ್ತಿ ಒಂದೇ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿದ್ದರೆ, ಅದು ₹1 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚಾದ್ದರಿಂದ ಆ ಬ್ಯಾಂಕ್ ಅದರ ಮೇಲೆ 10% TDS ($2) ಕಡಿತ ಮಾಡುತ್ತದೆ, ನೀವು Form 121 ಕೊಡದಿದ್ದರೆ. ಹಲವು ಬ್ಯಾಂಕ್‌ಗಳ ಬಡ್ಡಿಯನ್ನು ಪ್ರತಿ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿ ಬೇರೆಯಾಗಿ ಎಣಿಸಲಾಗುತ್ತದೆ."),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "ಪ್ರತಿ ಬ್ಯಾಂಕ್, ಅಂಚೆ ಕಚೇರಿ ಅಥವಾ ಸಹಕಾರಿ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿ ಬಡ್ಡಿ ವರ್ಷಕ್ಕೆ ₹1 ಲಕ್ಷ ಅಥವಾ ಕಡಿಮೆ ಇರುವವರೆಗೆ, ನಿಮ್ಮ $1 ಠೇವಣಿ ಬಡ್ಡಿಯ ಮೇಲೆ TDS ಕಡಿತವಾಗುವುದಿಲ್ಲ."),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ $1, ಹಳೆಯದರಲ್ಲಿ $2, ಪಿಂಚಣಿಗಿಂತ ಹೆಚ್ಚಿಲ್ಲ"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 ವರೆಗೆ ಶೂನ್ಯ; ರಿಬೇಟ್ (rebate) $2 ವರೆಗಿನ ಆದಾಯವನ್ನು ತೆರಿಗೆ-ಮುಕ್ತಗೊಳಿಸುತ್ತದೆ"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "ಠೇವಣಿ ಮತ್ತು SCSS ಬಡ್ಡಿಯ $1ವರೆಗೆ"),
    (r"^Nil up to " + A + r" for your age$", "ನಿಮ್ಮ ವಯಸ್ಸಿಗೆ $1ವರೆಗೆ ಶೂನ್ಯ"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 ವರ್ಷ ವಯಸ್ಸಿನಲ್ಲಿ ನೀವು $2 ಗುಂಪಿನಲ್ಲಿದ್ದೀರಿ: ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಆದಾಯದ ಮೊದಲ $3 ತೆರಿಗೆ-ಮುಕ್ತ."),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 ವರ್ಷ ವಯಸ್ಸಿನಲ್ಲಿ ನೀವು $2 ಗುಂಪಿನಲ್ಲಿದ್ದೀರಿ: ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಆದಾಯದ ಮೊದಲ $3 ನಿವಾಸಿಗಳಿಗೆ ಮಾತ್ರ ತೆರಿಗೆ-ಮುಕ್ತ, ಆದ್ದರಿಂದ ಅನಿವಾಸಿಗಳಿಗೆ ತೆರಿಗೆ ₹2.5 ಲಕ್ಷದಿಂದ ಶುರುವಾಗುತ್ತದೆ."),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "ಹಿರಿಯ ನಾಗರಿಕನಾಗಿ $1ಕ್ಕೆ ನನ್ನ ತೆರಿಗೆ: $3 ಪದ್ಧತಿಯಲ್ಲಿ $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, ಆನ್ಯುಟಿ ಅಥವಾ ಬಾಡಿಗೆ",
    "Open if you have any other income":
        "ಬೇರೆ ಆದಾಯವಿದ್ದರೆ ತೆರೆಯಿರಿ",
})
