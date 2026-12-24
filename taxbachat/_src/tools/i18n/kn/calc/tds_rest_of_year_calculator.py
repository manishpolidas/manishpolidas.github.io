"""Kannada page hi/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "ಸಾಮಾನ್ಯವಾಗಿ ಹೀಗೆಯೇ ಆಗುತ್ತದೆ; ನಿಮ್ಮ ಉದ್ಯೋಗದಾತರ ಪೇರೋಲ್ ಬೇರೆ ಇರಬಹುದು."

PAGE = dict(
    name="ವರ್ಷದ ಉಳಿದ ಅವಧಿಯ TDS",
    title=f"ವರ್ಷದ ಉಳಿದ ಅವಧಿಯ TDS: ಜನವರಿಯಿಂದ ಮಾರ್ಚ್‌ವರೆಗಿನ ಸಂಬಳ ಚೀಟಿ, ಕನ್ನಡದಲ್ಲಿ | {C.SITE_NAME}",
    desc="ವರ್ಷದ ತೆರಿಗೆ ಮತ್ತು ಇಲ್ಲಿಯವರೆಗೆ ಕಡಿತವಾದ TDS ನಮೂದಿಸಿ: ಮಾರ್ಚ್‌ವರೆಗಿನ ಉಳಿದ ತಿಂಗಳುಗಳಲ್ಲಿ ಪ್ರತಿ ತಿಂಗಳು ಸಂಬಳದಿಂದ ಎಷ್ಟು TDS ಕಡಿತವಾಗುತ್ತದೆ, ಮತ್ತು ನೀವು ಈಗಾಗಲೇ ಹೆಚ್ಚು ಕಟ್ಟಿದ್ದೀರಾ.",
    blurb="ಮಾರ್ಚ್‌ವರೆಗಿನ ಉಳಿದ ತಿಂಗಳುಗಳಲ್ಲಿ ನಿಮ್ಮ ಸಂಬಳ ಚೀಟಿಯಿಂದ ಪ್ರತಿ ತಿಂಗಳು ಎಷ್ಟು TDS ಕಡಿತವಾಗುತ್ತದೆ.",
    h1="ವರ್ಷದ ಉಳಿದ ಅವಧಿಯ TDS",
    lede="ವರ್ಷದ ನಿಮ್ಮ ತೆರಿಗೆ ಮತ್ತು ಉದ್ಯೋಗದಾತರು ಇಲ್ಲಿಯವರೆಗೆ ಕಡಿತ ಮಾಡಿದ TDS ನಮೂದಿಸಿ. ಸಂಬಳದಿಂದ ಇನ್ನೂ ಎಷ್ಟು ತೆರಿಗೆ ಕಡಿತವಾಗಬೇಕು, ಮಾರ್ಚ್‌ವರೆಗೆ ಪ್ರತಿ ತಿಂಗಳು ಅದು ಎಷ್ಟು, ಮತ್ತು ನೀವು ಈಗಾಗಲೇ ಬೇಕಿದ್ದಕ್ಕಿಂತ ಹೆಚ್ಚು ಕಟ್ಟಿದ್ದೀರಾ ಎಂದು ನೋಡಿ.",
    small=f"ಒಬ್ಬ ಉದ್ಯೋಗದಾತರಿಂದ ಸಂಬಳ ಪಡೆಯುವ ನಿವಾಸಿಗಾಗಿ, ತೆರಿಗೆ ವರ್ಷ {Y}. ಉಳಿದ ತೆರಿಗೆಯನ್ನು ಉಳಿದ ತಿಂಗಳುಗಳಲ್ಲಿ ಸಮಾನವಾಗಿ ಹಂಚಲಾಗಿದೆ, ಹತ್ತಿರದ ರೂಪಾಯಿಗೆ, ಮತ್ತು ಉಳಿದ ಒಂದೆರಡು ರೂಪಾಯಿ ಕೊನೆಯ ತಿಂಗಳಿಗೆ ಹೋಗುತ್ತವೆ. ಸಾಮಾನ್ಯವಾಗಿ ಹೀಗೆಯೇ ಆಗುತ್ತದೆ; ನಿಮ್ಮ ಉದ್ಯೋಗದಾತರ ಪೇರೋಲ್ ಬೇರೆ ಇರಬಹುದು, ಉದಾಹರಣೆಗೆ ಬೋನಸ್, ತಡವಾಗಿ ಕೊಟ್ಟ ಘೋಷಣೆ ಅಥವಾ ಒಪ್ಪದ ಪುರಾವೆಗಳ ನಂತರ. " + SHORT,
    secs=[("ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ", [
        "ಉದ್ಯೋಗದಾತರು ಸಂಬಳ ಕೊಡುವಾಗ TDS ಕಡಿತ ಮಾಡುತ್ತಾರೆ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 392(1)), ವರ್ಷದ ಅಂದಾಜು ಆದಾಯ, ಕಡಿತಗಳು ಮತ್ತು ಪದ್ಧತಿಯ ಆಧಾರದ ಮೇಲೆ.",
        "ಪ್ರತಿ ತಿಂಗಳು ಪೇರೋಲ್ ಇಡೀ ವರ್ಷದ ತೆರಿಗೆ ಲೆಕ್ಕ ಹಾಕಿ, ಇಲ್ಲಿಯವರೆಗೆ ಕಡಿತವಾದ TDS ಕಳೆದು, ಉಳಿದದ್ದನ್ನು ಉಳಿದ ತಿಂಗಳುಗಳಿಂದ ಭಾಗಿಸುತ್ತದೆ. ಈ ಪುಟ ನಿಮ್ಮ ಅಂಕಿಗಳೊಂದಿಗೆ ಇದನ್ನೇ ಮಾಡುತ್ತದೆ.",
        "ಈ ತಿಂಗಳನ್ನೂ ಎಣಿಸಲಾಗುತ್ತದೆ: ಜನವರಿಯಲ್ಲಿ 3 ತಿಂಗಳು ಉಳಿಯುತ್ತವೆ (ಜನವರಿ, ಫೆಬ್ರವರಿ, ಮಾರ್ಚ್), ಫೆಬ್ರವರಿಯಲ್ಲಿ 2 ಮತ್ತು ಮಾರ್ಚ್‌ನಲ್ಲಿ 1. ಏಪ್ರಿಲ್‌ನಿಂದ ಡಿಸೆಂಬರ್‌ವರೆಗೆ, ಮಾರ್ಚ್‌ವರೆಗಿನ ತಿಂಗಳುಗಳು, ಈ ತಿಂಗಳು ಸೇರಿ: ಏಪ್ರಿಲ್‌ನಲ್ಲಿ 12, ಡಿಸೆಂಬರ್‌ನಲ್ಲಿ 4. ದಿನಾಂಕವನ್ನು ಭಾರತದ್ದು ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ.",
        "ಇಲ್ಲಿಯವರೆಗಿನ TDS ವರ್ಷದ ತೆರಿಗೆಗಿಂತ ಹೆಚ್ಚಿದ್ದರೆ ಪೇರೋಲ್ ಸಾಮಾನ್ಯವಾಗಿ ಇನ್ನೇನೂ ಕಡಿತ ಮಾಡುವುದಿಲ್ಲ. ಹೆಚ್ಚು ಕಡಿತವಾದ ಹಣ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದಾಗ ರಿಫಂಡ್ ಆಗಿ ಮರಳುತ್ತದೆ.",
        "ಯಾವ ತಿಂಗಳೂ ಉಳಿದಿಲ್ಲದಿದ್ದರೆ ಉಳಿದ ತೆರಿಗೆ ಈ ವರ್ಷದ ಸಂಬಳದಿಂದ ಕಡಿತವಾಗಲು ಸಾಧ್ಯವಿಲ್ಲ: ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವ ಮೊದಲು ಅದನ್ನು ನೀವೇ ಕಟ್ಟಿ."])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "ಈ ಅಂಕಿಗಳು ಲಿಂಕ್‌ನಿಂದ ಬಂದವು, ಆದ್ದರಿಂದ ಉಳಿಸಿಲ್ಲ ಮತ್ತು ನೀವು ಉಳಿಸಿದ ಅಂಕಿಗಳನ್ನು ಮುಟ್ಟಿಲ್ಲ.",
    "Keep these": "ಇವನ್ನು ಉಳಿಸಿ",
    "March": "ಮಾರ್ಚ್", "Information, not advice.": "ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ.",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "ನಿಮ್ಮ ತೆರಿಗೆ ಮತ್ತು TDS",
    "Tax for the year, estimated": "ವರ್ಷದ ತೆರಿಗೆ, ಅಂದಾಜು",
    "TDS deducted so far": "ಇಲ್ಲಿಯವರೆಗೆ ಕಡಿತವಾದ TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "ಏಪ್ರಿಲ್‌ನಿಂದ ನಿಮ್ಮ ಸಂಬಳ ಚೀಟಿಗಳ TDS ಕೂಡಿಸಿ, ಅಥವಾ ನಿಮ್ಮ ಕೊನೆಯ ಸಂಬಳ ಚೀಟಿಯಿಂದ ಓದಿ",
    "Months left, this month included": "ಉಳಿದ ತಿಂಗಳುಗಳು, ಈ ತಿಂಗಳು ಸೇರಿ",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "ಖಾಲಿ ಇದ್ದರೆ ಭಾರತದ ಇಂದಿನ ದಿನಾಂಕದಿಂದ ಎಣಿಕೆ: ಜನವರಿ 3, ಫೆಬ್ರವರಿ 2, ಮಾರ್ಚ್ 1; ಏಪ್ರಿಲ್‌ನಿಂದ ಡಿಸೆಂಬರ್, ಈ ತಿಂಗಳು ಸೇರಿ ಮಾರ್ಚ್‌ವರೆಗಿನ ತಿಂಗಳುಗಳು",
    "Your TDS to March": "ಮಾರ್ಚ್‌ವರೆಗೆ ನಿಮ್ಮ TDS",
    "Enter your tax for the year to see the months left.": "ಉಳಿದ ತಿಂಗಳುಗಳನ್ನು ನೋಡಲು ವರ್ಷದ ನಿಮ್ಮ ತೆರಿಗೆಯನ್ನು ನಮೂದಿಸಿ.",
    "Check your figures": "ನಿಮ್ಮ ಅಂಕಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ",
    "The tax for the year and the TDS so far can’t be below zero.": "ವರ್ಷದ ತೆರಿಗೆ ಮತ್ತು ಇಲ್ಲಿಯವರೆಗಿನ TDS ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಇರಲಾಗದು.",
    "Check the months left": "ಉಳಿದ ತಿಂಗಳುಗಳನ್ನು ಪರಿಶೀಲಿಸಿ",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "ಉಳಿದ ತಿಂಗಳುಗಳು 0ರಿಂದ 12ರವರೆಗಿನ ಪೂರ್ಣ ಸಂಖ್ಯೆ. ಭಾರತದ ಇಂದಿನ ದಿನಾಂಕದಿಂದ ಎಣಿಸಲು ಖಾಲಿ ಬಿಡಿ.",
    "No months are left in this tax year": "ಈ ತೆರಿಗೆ ವರ್ಷದಲ್ಲಿ ಯಾವ ತಿಂಗಳೂ ಉಳಿದಿಲ್ಲ",
    "The TDS so far matches the tax for the year.": "ಇಲ್ಲಿಯವರೆಗಿನ TDS ವರ್ಷದ ತೆರಿಗೆಗೆ ಸರಿಯಾಗಿದೆ.",
    "No more TDS is needed": "ಇನ್ನು TDS ಬೇಕಿಲ್ಲ", "Nothing to deduct": "ಕಡಿತ ಮಾಡಲು ಏನೂ ಇಲ್ಲ",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "ಉದ್ಯೋಗದಾತರ ಸ್ವಂತ ವರ್ಷದ ಅಂಕಿ ಹೆಚ್ಚಿದ್ದರೆ ಅವರು ಇನ್ನೂ ಕಡಿತ ಮಾಡಬಹುದು. ಅದು ತುಂಬಾ ಹೆಚ್ಚು ಎನಿಸಿದರೆ, ಪೇರೋಲ್‌ನಿಂದ ಅವರ ಲೆಕ್ಕ ಕೇಳಿ.",
    "Tax for the year": "ವರ್ಷದ ತೆರಿಗೆ", "Paid over the tax for the year": "ವರ್ಷದ ತೆರಿಗೆಗಿಂತ ಹೆಚ್ಚು ಕಟ್ಟಿದ್ದು",
    "Tax left": "ಉಳಿದ ತೆರಿಗೆ", "Months left": "ಉಳಿದ ತಿಂಗಳುಗಳು", "TDS each month from now": "ಇನ್ನು ಮುಂದೆ ಪ್ರತಿ ತಿಂಗಳ TDS",
    "In March, with the rupees left over": "ಮಾರ್ಚ್‌ನಲ್ಲಿ, ಉಳಿದ ರೂಪಾಯಿಗಳೊಂದಿಗೆ", "Average a month so far": "ಇಲ್ಲಿಯವರೆಗಿನ ತಿಂಗಳ ಸರಾಸರಿ",
    "Refund when you file, on these figures": "ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದಾಗ ರಿಫಂಡ್, ಈ ಅಂಕಿಗಳ ಪ್ರಕಾರ",
    "As you entered": "ನೀವು ನಮೂದಿಸಿದಂತೆ", "Less TDS so far": "ಇಲ್ಲಿಯವರೆಗಿನ TDS ಕಳೆಯಿರಿ", "Paid over": "ಹೆಚ್ಚು ಕಟ್ಟಿದ್ದು",
    "TDS so far minus the tax for the year": "ಇಲ್ಲಿಯವರೆಗಿನ TDS ಮೈನಸ್ ವರ್ಷದ ತೆರಿಗೆ",
    "Tax for the year minus TDS so far": "ವರ್ಷದ ತೆರಿಗೆ ಮೈನಸ್ ಇಲ್ಲಿಯವರೆಗಿನ TDS",
    "Each month": "ಪ್ರತಿ ತಿಂಗಳು", "Average so far": "ಇಲ್ಲಿಯವರೆಗಿನ ಸರಾಸರಿ", "Each month from now": "ಇನ್ನು ಮುಂದೆ ಪ್ರತಿ ತಿಂಗಳು",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ. ಸಮಾನ ಹಂಚಿಕೆ ಸಾಮಾನ್ಯ ಪೇರೋಲ್ ವಿಧಾನ; ನಿಮ್ಮ ಉದ್ಯೋಗದಾತರು ಅಂತಿಮ TDSಅನ್ನು ತಮ್ಮ ದಾಖಲೆಗಳು, ಒಪ್ಪಿದ ಪುರಾವೆಗಳು ಮತ್ತು ಯಾವುದೇ ಬೋನಸ್‌ನಿಂದ ಲೆಕ್ಕ ಹಾಕುತ್ತಾರೆ.",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "ಉಳಿದ ತಿಂಗಳುಗಳು, ಈ ತಿಂಗಳು ಸೇರಿ: ಜನವರಿ 3, ಫೆಬ್ರವರಿ 2, ಮಾರ್ಚ್ 1; ಏಪ್ರಿಲ್‌ನಿಂದ ಡಿಸೆಂಬರ್, ಮಾರ್ಚ್‌ವರೆಗಿನ ತಿಂಗಳುಗಳು. ಹತ್ತಿರದ ರೂಪಾಯಿಗೆ ಪೂರ್ಣಾಂಕ; ಉಳಿದದ್ದು ಕೊನೆಯ ತಿಂಗಳಿಗೆ.",
    "I worked out my TDS for the rest of the year.": "ವರ್ಷದ ಉಳಿದ ಅವಧಿಗೆ ನನ್ನ TDS ಲೆಕ್ಕ ಹಾಕಿದೆ.",
    "Cut the tax before 31 March": "31 ಮಾರ್ಚ್‌ಗೆ ಮೊದಲು ತೆರಿಗೆ ಕಡಿಮೆ ಮಾಡಿ",
    "Check your declaration and proofs": "ನಿಮ್ಮ ಘೋಷಣೆ ಮತ್ತು ಪುರಾವೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 ತಿಂಗಳಿನಿಂದ ಮಾರ್ಚ್‌ವರೆಗೆ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "ತೆರಿಗೆ ವರ್ಷ $1ರ ನಿಮ್ಮ ಪೂರ್ತಿ ತೆರಿಗೆ, ಸೆಸ್ (cess) ಸೇರಿ"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "ವರ್ಷದ ನಿಮ್ಮ ತೆರಿಗೆ ಗೊತ್ತಿಲ್ಲವೇ? ಅದನ್ನು $1ಆದಾಯ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್$2ನಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕಿ ಇಲ್ಲಿಗೆ ಮರಳಿ ಬನ್ನಿ."),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 ತೆರಿಗೆ ಇನ್ನೂ ಬಾಕಿ ಇದೆ. ಇದು ಇನ್ನು ಈ ವರ್ಷದ ಸಂಬಳದಿಂದ ಕಡಿತವಾಗಲು ಸಾಧ್ಯವಿಲ್ಲ: ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವ ಮೊದಲು ಇದನ್ನು ನೀವೇ ಕಟ್ಟಿ."),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "ನೀವು ವರ್ಷದ ತೆರಿಗೆಗಿಂತ $1 ಹೆಚ್ಚು ಕಟ್ಟಿದ್ದೀರಿ. ಇದು ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದಾಗ ರಿಫಂಡ್ ಆಗಿ ಮರಳುತ್ತದೆ."),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "ಇನ್ನು TDS ಇಲ್ಲ: ನೀವು <em>$1</em> ಹೆಚ್ಚು ಕಟ್ಟಿದ್ದೀರಿ"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "ಇಲ್ಲಿಯವರೆಗಿನ TDS ವರ್ಷದ ತೆರಿಗೆಗಿಂತ ಹೆಚ್ಚಿದೆ, ಆದ್ದರಿಂದ ಪೇರೋಲ್ ಸಾಮಾನ್ಯವಾಗಿ $1 ಇನ್ನೇನೂ ಕಡಿತ ಮಾಡುವುದಿಲ್ಲ. ಹೆಚ್ಚುವರಿ $2 ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದಾಗ ರಿಫಂಡ್ ಆಗಿ ಮರಳುತ್ತದೆ. " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "ಇಲ್ಲಿಯವರೆಗಿನ TDS ಈಗಾಗಲೇ ವರ್ಷದ ತೆರಿಗೆಯನ್ನು ಭರಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಪೇರೋಲ್ ಸಾಮಾನ್ಯವಾಗಿ $1 ಏನೂ ಕಡಿತ ಮಾಡುವುದಿಲ್ಲ. " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "ವರ್ಷಕ್ಕೆ ತೆರಿಗೆಯೇ ಇಲ್ಲ, ಆದ್ದರಿಂದ $1 ಕಡಿತ ಮಾಡಲು TDS ಇಲ್ಲ."),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 ಪ್ರತಿ ತಿಂಗಳು ಸುಮಾರು <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "ಮಾರ್ಚ್‌ನಲ್ಲಿ ಸುಮಾರು <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "ಉಳಿದ ತೆರಿಗೆ $1, $2ಗಳಲ್ಲಿ ಸಮಾನವಾಗಿ ಹಂಚಿಕೆ, ಮಾರ್ಚ್‌ನಲ್ಲಿ $3. " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "ಉಳಿದ ತೆರಿಗೆ $1, $2ಗಳಲ್ಲಿ ಸಮಾನವಾಗಿ ಹಂಚಿಕೆ. " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ಹಿಂದಿಗಿಂತ ಹೆಚ್ಚು:</b> ಇಲ್ಲಿಯವರೆಗಿನ ನಿಮ್ಮ ತಿಂಗಳ ಸರಾಸರಿ $2ಕ್ಕಿಂತ ಪ್ರತಿ ತಿಂಗಳು $1 ಹೆಚ್ಚು ($4ಗಳಲ್ಲಿ $3)."),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ಹಿಂದಿಗಿಂತ ಕಡಿಮೆ:</b> ಇಲ್ಲಿಯವರೆಗಿನ ನಿಮ್ಮ ತಿಂಗಳ ಸರಾಸರಿ $2ಕ್ಕಿಂತ ಪ್ರತಿ ತಿಂಗಳು $1 ಕಡಿಮೆ ($4ಗಳಲ್ಲಿ $3)."),
    (r"^The same as your average so far of " + A + r" a month\.$", "ಇಲ್ಲಿಯವರೆಗಿನ ನಿಮ್ಮ ತಿಂಗಳ ಸರಾಸರಿ $1ಕ್ಕೆ ಸಮಾನ."),
    (r"^" + _N + r" as you entered$", "$1, ನೀವು ನಮೂದಿಸಿದಂತೆ"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "ಭಾರತದ ಇಂದಿನ ದಿನಾಂಕದಿಂದ ($2) $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, ಹತ್ತಿರದ ರೂಪಾಯಿಗೆ ಪೂರ್ಣಾಂಕ"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 ನನ್ನ TDS: ಪ್ರತಿ ತಿಂಗಳು ಸುಮಾರು $2."),
]
