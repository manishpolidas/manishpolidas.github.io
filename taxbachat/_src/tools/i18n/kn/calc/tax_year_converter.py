"""Kannada page hi/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="ಯಾವ ವರ್ಷ? ತೆರಿಗೆ ವರ್ಷ ಮತ್ತು ಮೌಲ್ಯಮಾಪನ ವರ್ಷ",
    title=f"ಯಾವ ವರ್ಷ? ತೆರಿಗೆ ವರ್ಷ, ಹಣಕಾಸು ವರ್ಷ ಮತ್ತು ಮೌಲ್ಯಮಾಪನ ವರ್ಷ (AY), ಕನ್ನಡದಲ್ಲಿ | {C.SITE_NAME}",
    desc="ಯಾವುದೇ ದಿನಾಂಕ ಅಥವಾ ಹಣಕಾಸು ವರ್ಷ ನಮೂದಿಸಿ: ಆ ಆದಾಯ ಯಾವ ವರ್ಷದ್ದು, ಅದರ ಹಳೆಯ ಮೌಲ್ಯಮಾಪನ ವರ್ಷ (AY) ಯಾವುದು, ಮತ್ತು ಯಾವ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ ಅನ್ವಯಿಸುತ್ತದೆ.",
    blurb="ದಿನಾಂಕದಿಂದ ಹಣಕಾಸು ವರ್ಷ, ಹಳೆಯ ಮೌಲ್ಯಮಾಪನ ವರ್ಷ (AY) ಮತ್ತು ಅನ್ವಯಿಸುವ ಕಾಯ್ದೆ.",
    h1="ಯಾವ ವರ್ಷ? ತೆರಿಗೆ ವರ್ಷ ಮತ್ತು ಮೌಲ್ಯಮಾಪನ ವರ್ಷ",
    lede="ಆದಾಯ ಬಂದ ದಿನಾಂಕವನ್ನು, ಅಥವಾ ಯಾವುದೇ ಹಣಕಾಸು ವರ್ಷವನ್ನು ನಮೂದಿಸಿ. ಆದಾಯ ಯಾವ ವರ್ಷದ್ದು, ಇದ್ದರೆ ಅದರ ಹಳೆಯ ಮೌಲ್ಯಮಾಪನ ವರ್ಷ (assessment year) ಯಾವುದು, ಮತ್ತು ಯಾವ ಕಾಯ್ದೆ ಅನ್ವಯಿಸುತ್ತದೆ ಎಂದು ಕಾಣುತ್ತದೆ. 1 ಏಪ್ರಿಲ್ 2026ರಿಂದ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025 ತೆರಿಗೆ ವರ್ಷ (tax year) ಬಗ್ಗೆ ಮಾತ್ರ ಹೇಳುತ್ತದೆ: ಅದರಲ್ಲಿ ಮೌಲ್ಯಮಾಪನ ವರ್ಷ ಇಲ್ಲ.",
    small=f"ಹಣಕಾಸು ವರ್ಷ 1 ಏಪ್ರಿಲ್‌ನಿಂದ 31 ಮಾರ್ಚ್‌ವರೆಗೆ. ಈ ಪುಟ 2000-01ರಿಂದ {Y}ರವರೆಗಿನ ವರ್ಷಗಳನ್ನು ತಿಳಿಸುತ್ತದೆ. ವರ್ಷದ ಮಧ್ಯೆ ಶುರುವಾದ ವ್ಯಾಪಾರದ ಮೊದಲ ತೆರಿಗೆ ವರ್ಷ ಚಿಕ್ಕದಾಗಿರುತ್ತದೆ, ಆದರೆ ಹೆಸರು ಅದೇ. " + SHORT,
    secs=[("ನಿಯಮಗಳು", [
        "1 ಏಪ್ರಿಲ್ 2025ರಿಂದ 31 ಮಾರ್ಚ್ 2026ರವರೆಗಿನ ಆದಾಯ: ಹಣಕಾಸು ವರ್ಷ 2025-26 (ಹಿಂದಿನ ವರ್ಷ, previous year), ಮೌಲ್ಯಮಾಪನ ವರ್ಷ 2026-27, ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961.",
        "1 ಏಪ್ರಿಲ್ 2026ರಿಂದ 31 ಮಾರ್ಚ್ 2027ರವರೆಗಿನ ಆದಾಯ: ತೆರಿಗೆ ವರ್ಷ 2026-27, ಮೌಲ್ಯಮಾಪನ ವರ್ಷ ಇಲ್ಲ, ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025.",
        "1961ರ ಕಾಯ್ದೆಯಲ್ಲಿ ಒಂದು ಹಣಕಾಸು ವರ್ಷದ (ಹಿಂದಿನ ವರ್ಷ) ಆದಾಯಕ್ಕೆ ಮುಂದಿನ ವರ್ಷ, ಅಂದರೆ ಮೌಲ್ಯಮಾಪನ ವರ್ಷದಲ್ಲಿ ತೆರಿಗೆ ಬೀಳುತ್ತಿತ್ತು: 2025-26ರ ಆದಾಯದ ಮೌಲ್ಯಮಾಪನ ವರ್ಷ 2026-27.",
        "2025ರ ಕಾಯ್ದೆ ಈ ಎರಡೂ ಪದಗಳ ಬದಲು ತೆರಿಗೆ ವರ್ಷ ಎಂದು ಇಡುತ್ತದೆ: ಆದಾಯ ಬಂದ ಅದೇ ಹಣಕಾಸು ವರ್ಷ. ಆದಾಯ ತೆರಿಗೆ ಇಲಾಖೆಯ FAQ ಪ್ರಕಾರ 1 ಏಪ್ರಿಲ್ 2026ಕ್ಕೆ ಮೊದಲು ಶುರುವಾದ ಎಲ್ಲ ತೆರಿಗೆ ವರ್ಷಗಳಿಗೆ 1961ರ ಕಾಯ್ದೆಯ ನಿಯಮಗಳೇ ಅನ್ವಯಿಸುತ್ತವೆ."]),
          ("ಗಮನದಲ್ಲಿಡಿ", [
        "2026ರಲ್ಲಿ 2025-26ರ ಆದಾಯದ ರಿಟರ್ನ್ ಸಲ್ಲಿಸುತ್ತಿದ್ದರೆ 1961ರ ಕಾಯ್ದೆ ಅನ್ವಯಿಸುತ್ತದೆ: ಹಣಕಾಸು ವರ್ಷ 2025-26, ಮೌಲ್ಯಮಾಪನ ವರ್ಷ 2026-27.",
        "“ತೆರಿಗೆ ವರ್ಷ 2026-27” ಮತ್ತು “AY 2026-27” ಒಂದೇ ಅಲ್ಲ. AY 2026-27 ಹಣಕಾಸು ವರ್ಷ 2025-26ರ ಆದಾಯದ ಹಳೆಯ ಹೆಸರು; ತೆರಿಗೆ ವರ್ಷ 2026-27 ಎಂದರೆ 1 ಏಪ್ರಿಲ್ 2026ರಿಂದ 31 ಮಾರ್ಚ್ 2027ರವರೆಗಿನ ಆದಾಯ.",
        "ಪ್ರತಿ ವರ್ಷದ ರಿಟರ್ನ್‌ಗೆ ಸಮಯ ಮಿತಿ ಇದೆ: ಮೊದಲು ತಡವಾದ (belated) ಮತ್ತು ಪರಿಷ್ಕೃತ (revised) ರಿಟರ್ನ್, ನಂತರ ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ (ITR-U). ಇವು ಕಳೆದರೆ ಆ ವರ್ಷ ನೋಟಿಸ್ ಅಥವಾ ವಿಳಂಬ ಮನ್ನಾ (condonation) ಮೂಲಕ ಮಾತ್ರ ತೆರೆಯುತ್ತದೆ."])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "ಆದಾಯ ಯಾವಾಗ ಬಂತು?",
    "Look up by": "ಹುಡುಕುವ ವಿಧಾನ", "A date": "ಒಂದು ದಿನಾಂಕ", "A financial year": "ಒಂದು ಹಣಕಾಸು ವರ್ಷ",
    "Date the income was earned": "ಆದಾಯ ಬಂದ ದಿನಾಂಕ",
    "A salary month, a sale date, the day interest was credited": "ಸಂಬಳದ ತಿಂಗಳು, ಮಾರಾಟದ ದಿನಾಂಕ, ಬಡ್ಡಿ ಜಮೆಯಾದ ದಿನ",
    "Or a financial year": "ಅಥವಾ ಒಂದು ಹಣಕಾಸು ವರ್ಷ",
    "Like 2021-22; used when you pick “A financial year”": "2021-22ರಂತೆ; “ಒಂದು ಹಣಕಾಸು ವರ್ಷ” ಆರಿಸಿದಾಗ ಬಳಸಲಾಗುತ್ತದೆ",
    "Your year": "ನಿಮ್ಮ ವರ್ಷ",
    "Enter a date or a financial year.": "ದಿನಾಂಕ ಅಥವಾ ಹಣಕಾಸು ವರ್ಷ ನಮೂದಿಸಿ.",
    "Enter a financial year, like 2021-22.": "2021-22ರಂತೆ ಹಣಕಾಸು ವರ್ಷ ನಮೂದಿಸಿ.",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "ಅದು ಹಣಕಾಸು ವರ್ಷ ಅಲ್ಲ. 2021-22ರಂತೆ ಟೈಪ್ ಮಾಡಿ: ಸತತ ಎರಡು ವರ್ಷಗಳು.",
    "Enter the date the income was earned.": "ಆದಾಯ ಬಂದ ದಿನಾಂಕ ನಮೂದಿಸಿ.",
    "That isn’t a real date. Pick it from the calendar.": "ಅದು ನಿಜವಾದ ದಿನಾಂಕ ಅಲ್ಲ. ಕ್ಯಾಲೆಂಡರ್‌ನಿಂದ ಆರಿಸಿ.",
    "Date or year": "ದಿನಾಂಕ ಅಥವಾ ವರ್ಷ", "Year": "ವರ್ಷ", "Law": "ಕಾಯ್ದೆ", "Assessment year": "ಮೌಲ್ಯಮಾಪನ ವರ್ಷ",
    "Financial year (previous year)": "ಹಣಕಾಸು ವರ್ಷ (ಹಿಂದಿನ ವರ್ಷ)",
    "Income-tax Act, 2025": "ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025", "Income-tax Act, 1961": "ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961",
    "None: the 2025 Act dropped the term": "ಇಲ್ಲ: 2025ರ ಕಾಯ್ದೆ ಈ ಪದವನ್ನು ಕೈಬಿಟ್ಟಿದೆ",
    "The belated and revised windows have closed; an updated return may still be open.":
        "ತಡವಾದ ಮತ್ತು ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್‌ಗಳ ಅವಧಿ ಮುಗಿದಿದೆ; ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ ಇನ್ನೂ ತೆರೆದಿರಬಹುದು.",
}

P = [
    # Without the <em> (what Copy result and WhatsApp send), and a row whose label has ": " (found by i18n_parity.js).
    (r"^Financial year (\d{4}-\d{2}): older than this page covers$", "ಹಣಕಾಸು ವರ್ಷ $1: ಈ ಪುಟದ ಮಿತಿಗಿಂತ ಹಳೆಯದು"),
    (r"^Financial year (\d{4}-\d{2}): assessment year (\d{4}-\d{2}), under the Income-tax Act, 1961$",
     "ಹಣಕಾಸು ವರ್ಷ $1: ಮೌಲ್ಯಮಾಪನ ವರ್ಷ $2, ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961ರ ಅಡಿಯಲ್ಲಿ"),
    (r"^(Date or year|Year|Assessment year|Financial year \(previous year\)|Law): (.+)$", "$1: $2"),
    (r"^Tax year (\d{4}-\d{2}): not added yet$", "ತೆರಿಗೆ ವರ್ಷ $1: ಇನ್ನೂ ಸೇರಿಸಿಲ್ಲ"),
    (r"^((?:Tax year )?\d{4}-\d{2} \(\d{1,2} \w+ \d{4} to \d{1,2} \w+ \d{4}\)): (.+)$", "$1: $2"),
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "ಹಣಕಾಸು ವರ್ಷ $1"),
    (r"^Earned on " + D + r"$", "ಆದಾಯದ ದಿನಾಂಕ: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "ತೆರಿಗೆ ವರ್ಷ $1: <em>ಇನ್ನೂ ಸೇರಿಸಿಲ್ಲ</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "ಈ ಸೈಟ್ ತೆರಿಗೆ ವರ್ಷ $1 ($2ರವರೆಗೆ) ವರೆಗಿನ ಆದಾಯವನ್ನು ಒಳಗೊಂಡಿದೆ. $3ರ ದರಗಳು ಮತ್ತು ದಿನಾಂಕಗಳನ್ನು ಘೋಷಣೆಯಾದ ನಂತರ ಸೇರಿಸಲಾಗುವುದು."),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "ಹಣಕಾಸು ವರ್ಷ $1: <em>ಈ ಪುಟದ ಮಿತಿಗಿಂತ ಹಳೆಯದು</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "ಈ ಪುಟ $1ರವರೆಗೆ ಹಿಂದೆ ಹೋಗುತ್ತದೆ. 1961ರ ಕಾಯ್ದೆಯಲ್ಲಿ ಮೌಲ್ಯಮಾಪನ ವರ್ಷ ಮುಂದಿನ ವರ್ಷ: $2."),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "ತೆರಿಗೆ ವರ್ಷ <em>$1</em>, ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಅಡಿಯಲ್ಲಿ"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025ರ ಕಾಯ್ದೆಯಲ್ಲಿ ಮೌಲ್ಯಮಾಪನ ವರ್ಷ ಇಲ್ಲ: $1ರಿಂದ $2ರವರೆಗಿನ ಆದಾಯ ತೆರಿಗೆ ವರ್ಷ $3ರದ್ದು, ಮತ್ತು ಅದರ ರಿಟರ್ನ್‌ನಲ್ಲಿ ಇದೇ ಹೆಸರು ಇರುತ್ತದೆ."),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "ತೆರಿಗೆ ವರ್ಷ $1 ($2ರಿಂದ $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2ರಿಂದ $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "ಹೆಚ್ಚಿನವರಿಗೆ $1ರ ರಿಟರ್ನ್ $2ರೊಳಗೆ ಸಲ್ಲಿಸಬೇಕು."),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "ತೆರಿಗೆ ಲೆಕ್ಕ ಹಾಕಿ: $1ಆದಾಯ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್$2, $3ಹಳೆಯ ಅಥವಾ ಹೊಸ ಪದ್ಧತಿ$4 ಮತ್ತು $5ಮುಂಗಡ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್$6."),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "ಹಣಕಾಸು ವರ್ಷ $1: <em>ಮೌಲ್ಯಮಾಪನ ವರ್ಷ $2</em>, ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961ರ ಅಡಿಯಲ್ಲಿ"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27ಕ್ಕೆ ಮೊದಲಿನ ಹಣಕಾಸು ವರ್ಷದ ಆದಾಯಕ್ಕೆ 1961ರ ಕಾಯ್ದೆಯಡಿ ಮುಂದಿನ ವರ್ಷ, ಅಂದರೆ ಮೌಲ್ಯಮಾಪನ ವರ್ಷದಲ್ಲಿ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ. ಅದರ ರಿಟರ್ನ್ ಮತ್ತು ನೋಟಿಸ್‌ಗಳಲ್ಲಿ AY $1 ಎಂದಿರುತ್ತದೆ, 1 ಏಪ್ರಿಲ್ 2026ರ ನಂತರ ಸಲ್ಲಿಸಿದರೂ ಅಥವಾ ಕಳುಹಿಸಿದರೂ."),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26ರ ತಡವಾದ (belated) ರಿಟರ್ನ್ ಅನ್ನು $1ರವರೆಗೆ ಸಲ್ಲಿಸಬಹುದು; ಸಲ್ಲಿಸಿದ ರಿಟರ್ನ್ ಅನ್ನು $2ರವರೆಗೆ ಪರಿಷ್ಕರಿಸಬಹುದು (revise)."),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "ತಡವಾದ (belated) ರಿಟರ್ನ್‌ನ ಅವಧಿ $1ರಂದು ಮುಗಿಯಿತು; ಸಲ್ಲಿಸಿದ ರಿಟರ್ನ್ ಅನ್ನು $2ರವರೆಗೆ ಪರಿಷ್ಕರಿಸಬಹುದು (revise)."),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "ನೋಡಿ: $1ಇಂದು 2025-26ಕ್ಕೆ ನಿಮ್ಮ ಆಯ್ಕೆಗಳು$2."),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1ರ ತಡವಾದ (belated) ಮತ್ತು ಪರಿಷ್ಕೃತ (revised) ರಿಟರ್ನ್‌ಗಳ ಅವಧಿ ಮುಗಿದಿದೆ. ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ (ITR-U) $2ರವರೆಗೆ ತೆರೆದಿದೆ, ಹೆಚ್ಚುವರಿ ತೆರಿಗೆಯೊಂದಿಗೆ."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1ರ ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವ ಅಥವಾ ಬದಲಿಸುವ ಎಲ್ಲ ಅವಧಿಗಳು ಮುಗಿದಿವೆ: ತಡವಾದ, ಪರಿಷ್ಕೃತ ಮತ್ತು ನವೀಕರಿಸಿದ (ITR-U, ಇದು $2ರವರೆಗೆ ತೆರೆದಿತ್ತು)."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1ರ ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವ ಅಥವಾ ಬದಲಿಸುವ ಎಲ್ಲ ಅವಧಿಗಳು ಮುಗಿದಿವೆ: ತಡವಾದ, ಪರಿಷ್ಕೃತ ಮತ್ತು ನವೀಕರಿಸಿದ ರಿಟರ್ನ್."),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "ನೋಡಿ: $1ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ ಪರಿಶೀಲಕ$2 ಮತ್ತು $3ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ ಕ್ಯಾಲ್ಕುಲೇಟರ್$4."),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "ಈ ವರ್ಷದ ಯಾವುದೇ ನೋಟಿಸ್‌ಗಾಗಿ $1ನೋಟಿಸ್ ವಿವರಣೆ$2 ನೋಡಿ."),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1ರ ಸ್ಥಿತಿಯ ಪ್ರಕಾರ. ಇದು ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ."),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "ಹಣಕಾಸು ವರ್ಷ $1ರ ಮೌಲ್ಯಮಾಪನ ವರ್ಷ $2 (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961)."),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1ರಿಂದಿನ ಆದಾಯ ತೆರಿಗೆ ವರ್ಷ $2ರದ್ದು (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025, ಮೌಲ್ಯಮಾಪನ ವರ್ಷ ಇಲ್ಲ)."),
]
