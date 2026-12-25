"""Kannada page kn/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="ತೆರಿಗೆ ಬೇಡಿಕೆಯ ಮೇಲಿನ ಬಡ್ಡಿ",
    title="ತೆರಿಗೆ ಬೇಡಿಕೆ ಬಡ್ಡಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್ (ಸೆಕ್ಷನ್ 411), ಕನ್ನಡದಲ್ಲಿ" + " | " + C.SITE_NAME,
    desc=f"ಬೇಡಿಕೆ ನೋಟಿಸ್ (demand notice) ಬಂದಿದೆಯೇ? ಕಟ್ಟಲು {_N} ದಿನಗಳ ಕೊನೆಯ ದಿನಾಂಕ, ನಂತರ ತಿಂಗಳಿಗೆ {_R} ಬಡ್ಡಿ, ಕಂತು ಅಥವಾ ಬಡ್ಡಿ ಮನ್ನಾ ಯಾವಾಗ ಕೇಳಬೇಕು, ನೋಡಿ.",
    blurb=f"ಬೇಡಿಕೆ ನೋಟಿಸ್\u200cನ ಕೊನೆಯ ದಿನಾಂಕ, ನಂತರ ತಿಂಗಳಿಗೆ {_R} ಬಡ್ಡಿ, ಕಂತು ಮತ್ತು ಮನ್ನಾದ ದಾರಿಗಳು.",
    h1="ತೆರಿಗೆ ಬೇಡಿಕೆ ಬಡ್ಡಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ಆದಾಯ ತೆರಿಗೆ ಇಲಾಖೆಯಿಂದ ಬೇಡಿಕೆ ನೋಟಿಸ್ (notice of demand) ಬಂದಿದ್ದರೆ. ಮೊತ್ತ, ನೋಟಿಸ್ ತಲುಪಿದ ದಿನಾಂಕ ಮತ್ತು ನೀವು ಕಟ್ಟಿದ್ದನ್ನು ಸೇರಿಸಿ. ಕಟ್ಟಲು ಕೊನೆಯ ದಿನಾಂಕ, ನಂತರ ಪ್ರತಿ ತಿಂಗಳ ಬಡ್ಡಿ, ಮತ್ತು ಕಂತು, ಹೆಚ್ಚು ಸಮಯ ಅಥವಾ ಬಡ್ಡಿ ಮನ್ನಾ ಯಾವಾಗ ಕೇಳಬಹುದು ಎಂದು ನೋಡಿ.",
    small="1 ಏಪ್ರಿಲ್ 2026ರಿಂದ ತಲುಪಿದ ಬೇಡಿಕೆ ನೋಟಿಸ್\u200cಗಳಿಗೆ, ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಅಡಿಯಲ್ಲಿ. ಪ್ರತಿ ಪಾವತಿ ನೋಟಿಸ್\u200cನ ಮೊತ್ತದಿಂದ ಕಳೆಯುತ್ತದೆ, ಮೊದಲಿನದು ಮೊದಲು. ಇದು ಒಂದು ವರ್ಕ್\u200cಶೀಟ್ (worksheet): ಕಟ್ಟಬೇಕಾದ್ದು ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ ಕಾಣುವ ಬೇಡಿಕೆ." + " " + SHORT,
    secs=[("ಕಾಯ್ದೆ ಏನು ಹೇಳುತ್ತದೆ", [
        f"ನೋಟಿಸ್ ತಲುಪಿದ ದಿನದಿಂದ {_N} ದಿನಗಳೊಳಗೆ ಕಟ್ಟಿ, ಅಥವಾ ನೋಟಿಸ್\u200cನಲ್ಲಿ ಬರೆದ ಕಡಿಮೆ ಅವಧಿಯೊಳಗೆ (ಸೆಕ್ಷನ್ 411(1), ಹಳೆಯ 220(1)).",
        f"ನಂತರ ಕೊನೆಯ ದಿನಾಂಕದ ಮರುದಿನದಿಂದ ಕಟ್ಟುವ ದಿನದವರೆಗೆ, ಪ್ರತಿ ತಿಂಗಳು ಅಥವಾ ತಿಂಗಳ ಭಾಗಕ್ಕೆ {_R} ಸರಳ ಬಡ್ಡಿ (ಸೆಕ್ಷನ್ 411(3), ಹಳೆಯ 220(2)). ತಿಂಗಳ ಭಾಗವನ್ನು ಪೂರ್ಣ ತಿಂಗಳು ಎಂದು ಎಣಿಸಲಾಗುತ್ತದೆ (ನಿಯಮ 269(b)), ಮೊತ್ತವನ್ನು {_RS}ರ ಗುಣಕಕ್ಕೆ ಇಳಿಸಲಾಗುತ್ತದೆ (ನಿಯಮ 269(c)).",
        "ಯಾವ ತಿಂಗಳು ಎಂಬುದನ್ನು ಕಾಯ್ದೆಯ ಪಠ್ಯ ನಿರ್ಧರಿಸುವುದಿಲ್ಲ: ಈ ಪುಟ ಅವಧಿಯ ಆರಂಭದಿಂದ ತಿಂಗಳು ಎಣಿಸುತ್ತದೆ, ನೀವು ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳು ಆರಿಸದಿದ್ದರೆ, ಮತ್ತು ಇನ್ನೊಂದು ವಿಧಾನದ ಫಲಿತಾಂಶವನ್ನೂ ತೋರಿಸುತ್ತದೆ. ಪ್ರತಿ ಪಾವತಿ ನೋಟಿಸ್\u200cನ ಮೊತ್ತದಿಂದ ಕಳೆಯುತ್ತದೆ, ಮೊದಲಿನದು ಮೊದಲು; ಇಲಾಖೆ ಪಾವತಿಯನ್ನು ತೆರಿಗೆ ಮತ್ತು ಬಡ್ಡಿಗೆ ಹೇಗೆ ಹಂಚುತ್ತದೆ ಎಂಬುದು ಇಲ್ಲಿ ಖಚಿತವಿಲ್ಲ.",
    ]), ("ಕಂತು, ಮನ್ನಾ ಮತ್ತು ಮೇಲ್ಮನವಿ", [
        "ಹೆಚ್ಚು ಸಮಯ ಅಥವಾ ಕಂತು: ಕೊನೆಯ ದಿನಾಂಕದ ಮೊದಲು ತೆರಿಗೆ ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿಗೆ (Assessing Officer) ಅರ್ಜಿ ಹಾಕಿ (ಸೆಕ್ಷನ್ 411(5)). ನಂತರ ಒಂದು ಕಂತು ತಪ್ಪಿದರೆ, ಉಳಿದ ಪೂರ್ಣ ಮೊತ್ತ ಅದೇ ದಿನದಿಂದ ಡೀಫಾಲ್ಟ್ (ಸೆಕ್ಷನ್ 411(11)).",
        "ಬಡ್ಡಿ ಮನ್ನಾ: ಮೂರೂ ಷರತ್ತುಗಳಿದ್ದರೆ ಅರ್ಜಿಯ ಮೇಲೆ ಬಡ್ಡಿ ಕಡಿಮೆ ಅಥವಾ ಮನ್ನಾ ಮಾಡಬಹುದು: ಕಟ್ಟುವುದರಿಂದ ನಿಜವಾದ ಕಷ್ಟ, ತಡ ನಿಮ್ಮ ಕೈಮೀರಿದ್ದು, ಮತ್ತು ನೀವು ತೆರಿಗೆ ನಿರ್ಧರಣೆ ಮತ್ತು ವಸೂಲಿಯಲ್ಲಿ ಸಹಕರಿಸಿದ್ದೀರಿ (ಸೆಕ್ಷನ್ 411(7)). ಅರ್ಜಿ ತಲುಪಿದ ತಿಂಗಳ ಕೊನೆಯಿಂದ 12 ತಿಂಗಳೊಳಗೆ ಆದೇಶ (ಸೆಕ್ಷನ್ 411(8)).",
        "ಮೇಲ್ಮನವಿ ಹಾಕಿದ್ದರೆ: ಮೇಲ್ಮನವಿ ಬಾಕಿ ಇರುವಾಗ ವಿವಾದದ ಮೊತ್ತಕ್ಕೆ ತೆರಿಗೆ ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿ ನಿಮ್ಮನ್ನು ಡೀಫಾಲ್ಟರ್ ಎಂದು ಪರಿಗಣಿಸದಿರಬಹುದು (ಸೆಕ್ಷನ್ 411(12)); ಇದರಿಂದ ವಸೂಲಿ ನಿಲ್ಲುತ್ತದೆ, ಬಡ್ಡಿ ಅಲ್ಲ. ಮೇಲ್ಮನವಿಯಲ್ಲಿ ಬೇಡಿಕೆ ಕಡಿಮೆಯಾದರೆ ಬಡ್ಡಿಯೂ ಕಡಿಮೆಯಾಗುತ್ತದೆ, ಹೆಚ್ಚು ಕಟ್ಟಿದ್ದು ವಾಪಸ್ ಬರುತ್ತದೆ (ಸೆಕ್ಷನ್ 411(6)). ಸೆಕ್ಷನ್ 439ರ ದಂಡದ ಬೇಡಿಕೆಗೆ ಮೇಲ್ಮನವಿ ಆದೇಶದ ದಿನಾಂಕದವರೆಗೆ ಬಡ್ಡಿ ಇಲ್ಲ (ಸೆಕ್ಷನ್ 411(3)(b), ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026).",
        "1 ಏಪ್ರಿಲ್ 2026ರ ಮೊದಲು ತಲುಪಿದ ನೋಟಿಸ್ 1961ರ ಕಾಯ್ದೆಯ (ಸೆಕ್ಷನ್ 220) ಅಡಿಗೆ ಬರುತ್ತದೆ; ಅದರ ಲೆಕ್ಕ ಇಲ್ಲಿಲ್ಲ.",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "ಮುಟ್ಟಿದ ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳುಗಳು",
    "months from the start date": "ಶುರುವಿನ ದಿನಾಂಕದಿಂದ ತಿಂಗಳುಗಳು",
    "calendar months": "ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳುಗಳು",
    "months counted from the start date": "ಶುರುವಿನ ದಿನಾಂಕದಿಂದ ಎಣಿಸಿದ ತಿಂಗಳುಗಳು",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "ತಿಂಗಳ ಭಾಗವನ್ನು ಹೀಗೆ ಎಣಿಸಿ",
    "Each calendar month touched":
        "ಮುಟ್ಟಿದ ಪ್ರತಿ ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳು",
    "Months from the start date":
        "ಶುರುವಿನ ದಿನಾಂಕದಿಂದ ತಿಂಗಳುಗಳು",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ಕಾಯ್ದೆ “every month or part of a month” ಎನ್ನುತ್ತದೆ, ಆದರೆ ಯಾವ ಬಗೆಯ ತಿಂಗಳು ಎಂದು ಹೇಳುವುದಿಲ್ಲ. ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳುಗಳು ಅಷ್ಟೇ ಅಥವಾ ಹೆಚ್ಚು ಕೊಡುತ್ತವೆ.",
    "The notice of demand":
        "ಬೇಡಿಕೆ ನೋಟಿಸ್",
    "Amount in the notice":
        "ನೋಟಿಸ್\u200cನಲ್ಲಿರುವ ಮೊತ್ತ",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ಬೇಡಿಕೆ ನೋಟಿಸ್ ಕೇಳುವ ತೆರಿಗೆ, ಬಡ್ಡಿ ಅಥವಾ ದಂಡ",
    "Date the notice was served on you":
        "ನೋಟಿಸ್ ನಿಮಗೆ ತಲುಪಿದ ದಿನಾಂಕ",
    "The day you received it, not the date printed on it":
        "ನಿಮಗೆ ತಲುಪಿದ ದಿನ, ಅದರ ಮೇಲೆ ಮುದ್ರಿಸಿದ ದಿನಾಂಕವಲ್ಲ",
    "Days allowed to pay":
        "ಕಟ್ಟಲು ಕೊಟ್ಟ ದಿನಗಳು",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"ಖಾಲಿ ಬಿಟ್ಟರೆ {_N}. ನೋಟಿಸ್ ಕಡಿಮೆ ಅವಧಿ ಕೊಟ್ಟಿದ್ದರೆ ಮಾತ್ರ ಸೇರಿಸಿ",
    "What you have paid":
        "ನೀವು ಕಟ್ಟಿದ್ದು",
    "Paid on":
        "ಕಟ್ಟಿದ ದಿನಾಂಕ",
    "Blank if nothing is paid yet":
        "ಇನ್ನೂ ಏನೂ ಕಟ್ಟದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ",
    "Blank if nothing more was paid":
        "ಇನ್ನೇನೂ ಕಟ್ಟದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ",
    "Work out interest up to":
        "ಈ ದಿನಾಂಕದವರೆಗೆ ಬಡ್ಡಿ ಲೆಕ್ಕ ಹಾಕಿ",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "ಇನ್ನೂ ಕಟ್ಟದ ಮೊತ್ತಕ್ಕೆ: ನೀವು ಕಟ್ಟಲು ಯೋಚಿಸಿರುವ ದಿನ. ಖಾಲಿ ಬಿಟ್ಟರೆ ಇಂದು",
    "Appeal, and counting months":
        "ಮೇಲ್ಮನವಿ, ಮತ್ತು ತಿಂಗಳ ಎಣಿಕೆ",
    "Have you filed an appeal against this demand?":
        "ಈ ಬೇಡಿಕೆಯ ವಿರುದ್ಧ ನೀವು ಮೇಲ್ಮನವಿ ಹಾಕಿದ್ದೀರಾ?",
    "Interest on this demand":
        "ಈ ಬೇಡಿಕೆಯ ಮೇಲಿನ ಬಡ್ಡಿ",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "ಬಡ್ಡಿ ನೋಡಲು ನೋಟಿಸ್\u200cನಲ್ಲಿರುವ ಮೊತ್ತ ಮತ್ತು ಅದು ತಲುಪಿದ ದಿನಾಂಕ ಸೇರಿಸಿ.",
    "Understand the notice":
        "ನೋಟಿಸ್ ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ",
    "Check a 143(1) intimation":
        "143(1) ಸೂಚನೆ ಪರಿಶೀಲಿಸಿ",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "ದರಗಳು ಲೋಡ್ ಆಗಲಿಲ್ಲ. ಪುಟವನ್ನು ಮರುಲೋಡ್ ಮಾಡಿ.",
    "Enter the amount in the notice and the date it was served on you.":
        "ನೋಟಿಸ್\u200cನಲ್ಲಿರುವ ಮೊತ್ತ ಮತ್ತು ಅದು ನಿಮಗೆ ತಲುಪಿದ ದಿನಾಂಕ ಸೇರಿಸಿ.",
    "The amount can’t be below zero.":
        "ಮೊತ್ತ ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಇರಲಾಗದು.",
    "A payment can’t be below zero.":
        "ಪಾವತಿ ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಇರಲಾಗದು.",
    "Each payment needs both an amount and the date it was paid.":
        "ಪ್ರತಿ ಪಾವತಿಗೆ ಮೊತ್ತ ಮತ್ತು ಕಟ್ಟಿದ ದಿನಾಂಕ ಎರಡೂ ಬೇಕು.",
    "A payment can’t be dated before the notice was served.":
        "ಪಾವತಿಯ ದಿನಾಂಕ ನೋಟಿಸ್ ತಲುಪುವ ಮೊದಲಿನದು ಆಗಿರಲಾಗದು.",
    "The payments add up to more than the amount in the notice.":
        "ಪಾವತಿಗಳ ಒಟ್ಟು ನೋಟಿಸ್\u200cನ ಮೊತ್ತಕ್ಕಿಂತ ಹೆಚ್ಚು.",
    "The date to work out interest up to can’t be before the notice was served.":
        "ಬಡ್ಡಿ ಲೆಕ್ಕ ಹಾಕುವ ದಿನಾಂಕ ನೋಟಿಸ್ ತಲುಪುವ ಮೊದಲಿನದು ಆಗಿರಲಾಗದು.",
    "As you entered":
        "ನೀವು ಸೇರಿಸಿದಂತೆ",
    "Last date to pay, section 411(1)":
        "ಕಟ್ಟಲು ಕೊನೆಯ ದಿನಾಂಕ, ಸೆಕ್ಷನ್ 411(1)",
    "Paid by the last date: no interest":
        "ಕೊನೆಯ ದಿನಾಂಕದೊಳಗೆ ಕಟ್ಟಲಾಗಿದೆ: ಬಡ್ಡಿ ಇಲ್ಲ",
    "Interest in all, section 411(3)":
        "ಒಟ್ಟು ಬಡ್ಡಿ, ಸೆಕ್ಷನ್ 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>ಮೇಲ್ಮನವಿ ಹಾಕಲಾಗಿದೆ.</b> ಮೇಲ್ಮನವಿ ಬಾಕಿ ಇರುವಾಗ ವಿವಾದದ ಮೊತ್ತಕ್ಕೆ ತೆರಿಗೆ ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿ ನಿಮ್ಮನ್ನು ಡೀಫಾಲ್ಟರ್ ಎಂದು ಪರಿಗಣಿಸದಿರಬಹುದು (ಸೆಕ್ಷನ್ 411(12)). ಇದರಿಂದ ವಸೂಲಿ ನಿಲ್ಲುತ್ತದೆ, ಆದರೆ ಬಡ್ಡಿ ನಿಲ್ಲುವುದಿಲ್ಲ. ಮೇಲ್ಮನವಿಯಲ್ಲಿ ಬೇಡಿಕೆ ಕಡಿಮೆಯಾದರೆ ಬಡ್ಡಿಯೂ ಕಡಿಮೆಯಾಗುತ್ತದೆ ಮತ್ತು ಹೆಚ್ಚು ಕಟ್ಟಿದ್ದು ವಾಪಸ್ ಸಿಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 411(6)).",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ಈ ಬೇಡಿಕೆ ಸೆಕ್ಷನ್ 439ರ ದಂಡದ್ದಾಗಿದ್ದರೆ, ಮೇಲ್ಮನವಿ ಆದೇಶದ ದಿನಾಂಕದವರೆಗೆ ಬಡ್ಡಿ ಬೀಳುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 411(3)(b)).",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>ಮನ್ನಾ.</b> ಈ ಬಡ್ಡಿ ಕಟ್ಟುವುದರಿಂದ ನಿಜವಾದ ಕಷ್ಟವಾಗುತ್ತಿದ್ದರೆ, ತಡ ನಿಮ್ಮ ಕೈಮೀರಿದ್ದಾಗಿದ್ದರೆ, ಮತ್ತು ನೀವು ತೆರಿಗೆ ನಿರ್ಧರಣೆ ಮತ್ತು ವಸೂಲಿಯಲ್ಲಿ ಸಹಕರಿಸಿದ್ದರೆ, ಅದನ್ನು ಕಡಿಮೆ ಅಥವಾ ಮನ್ನಾ ಮಾಡಲು ಅರ್ಜಿ ಹಾಕಬಹುದು (ಸೆಕ್ಷನ್ 411(7)).",
    "No interest on these dates.":
        "ಈ ದಿನಾಂಕಗಳಲ್ಲಿ ಬಡ್ಡಿ ಇಲ್ಲ.",
    "No interest <em>on these dates</em>":
        "<em>ಈ ದಿನಾಂಕಗಳಲ್ಲಿ</em> ಬಡ್ಡಿ ಇಲ್ಲ",
    "No interest on these dates": "ಈ ದಿನಾಂಕಗಳಲ್ಲಿ ಬಡ್ಡಿ ಇಲ್ಲ",
    "Last date to pay":
        "ಕಟ್ಟಲು ಕೊನೆಯ ದಿನಾಂಕ",
    "Interest starts":
        "ಬಡ್ಡಿ ಆರಂಭ",
    "Paid":
        "ಕಟ್ಟಿದ್ದು",
    "Still unpaid":
        "ಇನ್ನೂ ಬಾಕಿ",
    "Interest":
        "ಬಡ್ಡಿ",
    "Total with the unpaid amount":
        "ಬಾಕಿ ಮೊತ್ತ ಸೇರಿ ಒಟ್ಟು",
    "Step":
        "ಹಂತ",
    "How":
        "ಹೇಗೆ",
    "Amount":
        "ಮೊತ್ತ",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "ಪಾವತಿ $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "ಬಡ್ಡಿ: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "ಕಟ್ಟಲು ಕೊನೆಯ ದಿನಾಂಕ: $1. ತಿಂಗಳುಗಳ ಎಣಿಕೆಯ ವಿಧಾನ: $2."),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "ಇದು ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಅಡಿಯಲ್ಲಿ $1ರಿಂದ ತಲುಪಿದ ನೋಟಿಸ್\u200cಗಳಿಗೆ. ಹಿಂದಿನ ನೋಟಿಸ್\u200cಗೆ ಆ ದಿನಾಂಕದ ಮೊದಲಿನ ಅವಧಿಗೆ 1961ರ ಕಾಯ್ದೆ (ಸೆಕ್ಷನ್ 220) ಅನ್ವಯಿಸುತ್ತದೆ."),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "ಕಟ್ಟಲು ಕೊಟ್ಟ ದಿನಗಳು $1ಕ್ಕಿಂತ ಹೆಚ್ಚು ಇರಲಾಗದು (ಸೆಕ್ಷನ್ 411(1))."),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2ರಿಂದ $1 ದಿನಗಳು, ನೋಟಿಸ್ ತಲುಪಿದ ದಿನ"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2ರಂದು $1 ಕಟ್ಟಲಾಗಿದೆ"),
    (r"^Still unpaid: " + A + r"$",
     "ಇನ್ನೂ ಬಾಕಿ: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1ರಂದು ಕೊನೆಯ ದಿನಾಂಕ ದಾಟಿಲ್ಲ: ಬಡ್ಡಿ ಇಲ್ಲ"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1ರಿಂದ $2ರವರೆಗೆ: $3 ($4). $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>ಎಣಿಸುವ ಇನ್ನೊಂದು ವಿಧಾನ.</b> $1 ಪ್ರಕಾರ ಬಡ್ಡಿ $3ರ ಬದಲು $2 ಆಗುತ್ತದೆ. ಕಾಯ್ದೆ ಯಾವ ತಿಂಗಳು ಎಂದು ಹೇಳುವುದಿಲ್ಲ."),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "ಬಡ್ಡಿ ಲೆಕ್ಕದ ಮೊದಲು ಪ್ರತಿ ಮೊತ್ತವನ್ನು $1ರ ಗುಣಕಕ್ಕೆ ಇಳಿಸಲಾಗಿದೆ (ನಿಯಮ 269(c))."),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>ಹೆಚ್ಚು ಸಮಯ ಅಥವಾ ಕಂತು ಬೇಕೇ?</b> $1ರ ಮೊದಲು ತೆರಿಗೆ ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿಗೆ (Assessing Officer) ಅರ್ಜಿ ಹಾಕಿ (ಸೆಕ್ಷನ್ 411(5))."),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>ಕೊನೆಯ ದಿನಾಂಕ ದಾಟಿದೆ.</b> ಬಾಕಿ ಮೊತ್ತದ ಮೇಲೆ ತಿಂಗಳಿಗೆ $1 ಬಡ್ಡಿ ಓಡುತ್ತದೆ, ಮತ್ತು ನಿಮ್ಮನ್ನು ಡೀಫಾಲ್ಟರ್ (in default) ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 411(10))."),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ತೆರಿಗೆ ಬೇಡಿಕೆಯ ಮೇಲಿನ ಬಡ್ಡಿ: $2 ನೋಟಿಸ್ ಮೇಲೆ $1, ಕಟ್ಟಲು ಕೊನೆಯ ದಿನಾಂಕ $3. TaxBachatನಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕಿದ್ದು; ಸಲಹೆ ಅಲ್ಲ."),
]
