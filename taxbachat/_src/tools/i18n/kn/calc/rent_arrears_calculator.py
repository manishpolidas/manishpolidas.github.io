"""Kannada page kn/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="ಬಾಕಿ ಬಾಡಿಗೆಗೆ ತೆರಿಗೆ".format(P=_P, K=_K),
    title="ಬಾಕಿ ಬಾಡಿಗೆ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್ (ಸೆಕ್ಷನ್ 23, ಹಳೆಯ 25A), ಕನ್ನಡದಲ್ಲಿ".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="ಬಾಡಿಗೆದಾರರಿಂದ ಹಳೆಯ ಬಾಕಿ ಬಾಡಿಗೆ ಅಥವಾ ಬಾರದ ಬಾಡಿಗೆ ವಾಪಸ್ ಬಂತೇ? ನೇರ {P} ಕಡಿತದ ನಂತರ ತೆರಿಗೆಗೆ ಒಳಪಡುವ {K} ಭಾಗ ಮತ್ತು ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ನೋಡಿ.".format(P=_P, K=_K),
    blurb="ಹಳೆಯ ಬಾಕಿ ಅಥವಾ ಬಾರದ ಬಾಡಿಗೆ ವಾಪಸ್ ಬಂತೇ? {P} ಕಳೆದು ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಭಾಗ ಮತ್ತು ಪ್ರತಿ ಪದ್ಧತಿಯಲ್ಲಿ ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ನೋಡಿ.".format(P=_P, K=_K),
    h1="ಬಾಕಿ ಬಾಡಿಗೆ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್".format(P=_P, K=_K),
    lede="ಹಳೆಯ ಬಾಡಿಗೆಯನ್ನು ತಡವಾಗಿ ಪಡೆಯುವ ಮನೆ ಮಾಲೀಕರಿಗೆ: ಬಾಡಿಗೆ ಏರಿಕೆ ಅಥವಾ ವಿವಾದದ ನಂತರದ ಬಾಕಿ, ಅಥವಾ ಬರುವುದಿಲ್ಲವೆಂದು ಬಿಟ್ಟು ನಂತರ ವಸೂಲಾದ ಬಾಡಿಗೆ. ಮೊತ್ತ ಮತ್ತು ನಿಮ್ಮ ಇತರ ಆದಾಯ ನಮೂದಿಸಿ, ಎಷ್ಟಕ್ಕೆ ತೆರಿಗೆ ಮತ್ತು ಪ್ರತಿ ಪದ್ಧತಿಯಲ್ಲಿ ಎಷ್ಟು ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ಎಂದು ನೋಡಿ.".format(P=_P, K=_K),
    small="ಹಣ ಬಂದ ತೆರಿಗೆ ವರ್ಷದಲ್ಲೇ ಈ ಮೊತ್ತಕ್ಕೆ ತೆರಿಗೆ, ಮನೆ ಆಸ್ತಿಯಿಂದ ಆದಾಯವಾಗಿ, ನೇರ {P} ಕಡಿತದ ನಂತರ (ಸೆಕ್ಷನ್ 23). ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ಎಂದರೆ ಈ ಮೊತ್ತದೊಂದಿಗೆ ಮತ್ತು ಇಲ್ಲದೆ ನಿಮ್ಮ ತೆರಿಗೆಯ ವ್ಯತ್ಯಾಸ, ರಿಬೇಟ್, ಸರ್‌ಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್ ಸೇರಿ.".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("ಲೆಕ್ಕ ಹೇಗೆ", [
            "ಬಾಕಿ ಬಾಡಿಗೆ, ಅಥವಾ ನಂತರ ವಸೂಲಾದ ಬಾರದ ಬಾಡಿಗೆ, ಹಣ ಬಂದ ತೆರಿಗೆ ವರ್ಷದ ಆದಾಯ, ಬಾಡಿಗೆ ಯಾವ ವರ್ಷದ್ದೋ ಆ ವರ್ಷದ್ದಲ್ಲ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 23(1), ಹಳೆಯ 25A).".format(P=_P, K=_K),
            "ಯಾವುದೇ ಬಿಲ್ ಇಲ್ಲದೆ {P} ಕಳೆಯಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 23(3)); ಬೇರೇನೂ ಕಳೆಯುವುದಿಲ್ಲ, ಸಾಲದ ಬಡ್ಡಿಯೂ ಇಲ್ಲ, ಪುರಸಭೆ ತೆರಿಗೆಯೂ ಇಲ್ಲ. ಉಳಿದ {K}ಕ್ಕೆ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆ.".format(P=_P, K=_K),
            "ಆಸ್ತಿ ಈಗ ನಿಮ್ಮದಲ್ಲದಿದ್ದರೂ ತೆರಿಗೆ ನಿಮ್ಮ ಮೇಲೆಯೇ (ಸೆಕ್ಷನ್ 23(2)). {P} ಕಡಿತ ಹೊಸ ಪದ್ಧತಿಯಲ್ಲೂ ಸಿಗುತ್ತದೆ: ಸೆಕ್ಷನ್ 202(2) ಅದನ್ನು ತೆಗೆಯುವುದಿಲ್ಲ.".format(P=_P, K=_K),
        ]),
        ("ಇದನ್ನು ಪರಿಶೀಲಿಸಿ", [
            "ಸಿಗದ ಬಾಡಿಗೆ ಆ ವರ್ಷದ ಆದಾಯದಿಂದ ಹೊರಗಿರುವುದು ಆದಾಯ ತೆರಿಗೆ ನಿಯಮಗಳು, 2026ರ ನಿಯಮ 21ರ ಷರತ್ತುಗಳು ಪೂರೈಸಿದಾಗ ಮಾತ್ರ: ನಿಜವಾದ ಬಾಡಿಗೆ ಒಪ್ಪಂದ, ಬಾಡಿಗೆದಾರರು ಖಾಲಿ ಮಾಡಿದ್ದಾರೆ ಅಥವಾ ಖಾಲಿ ಮಾಡಿಸಲು ಕ್ರಮ ಕೈಗೊಳ್ಳಲಾಗಿದೆ, ಮತ್ತು ವಸೂಲಿಗೆ ಕಾನೂನು ಕ್ರಮ ಕೈಗೊಳ್ಳಲಾಗಿದೆ ಅಥವಾ ಅದು ವ್ಯರ್ಥ. ಆಗಲೇ ತೆರಿಗೆ ಬಿದ್ದ ಬಾಡಿಗೆಯನ್ನು ಮತ್ತೆ ಎಣಿಸಬೇಡಿ.".format(P=_P, K=_K),
            "ಈ ಮೊತ್ತವನ್ನು ರಿಟರ್ನ್‌ನ Schedule HPಯಲ್ಲಿ ತೋರಿಸಿ, ಬಾಡಿಗೆದಾರರ ಪಾವತಿ ದಾಖಲೆಗಳು ಮತ್ತು ನ್ಯಾಯಾಲಯ ಅಥವಾ ರಾಜಿ ಕಾಗದಗಳನ್ನು ಇಟ್ಟುಕೊಳ್ಳಿ.".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "ತಡವಾಗಿ ಬಂದ ಬಾಡಿಗೆ",
    "Arrears of rent received":
        "ಬಂದ ಬಾಕಿ ಬಾಡಿಗೆ",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "ಬಾಡಿಗೆದಾರರು ತಡವಾಗಿ ಕೊಟ್ಟ ಹಿಂದಿನ ಅವಧಿಯ ಬಾಡಿಗೆ, ಉದಾ. ಬಾಡಿಗೆ ಏರಿಕೆಯ ನಂತರದ ಬಾಕಿ",
    "Unpaid rent recovered":
        "ವಸೂಲಾದ ಬಾರದ ಬಾಡಿಗೆ",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "ಹಿಂದಿನ ವರ್ಷದ ಆದಾಯದಿಂದ ಬರುವುದಿಲ್ಲವೆಂದು ಬಿಟ್ಟು ಈಗ ವಾಪಸ್ ಬಂದ ಬಾಡಿಗೆ",
    "Do you still own the property?":
        "ಆಸ್ತಿ ಇನ್ನೂ ನಿಮ್ಮದೇ?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "ಮಾರಿದ್ದೀರಾ ಅಥವಾ ಉಡುಗೊರೆ ಕೊಟ್ಟಿದ್ದೀರಾ? ಆಗಲೂ ಈ ಮೊತ್ತಕ್ಕೆ ತೆರಿಗೆ ನಿಮ್ಮ ಮೇಲೆಯೇ.",
    "Tax on rent received late":
        "ತಡವಾಗಿ ಬಂದ ಬಾಡಿಗೆಗೆ ತೆರಿಗೆ",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "ತೆರಿಗೆ ನೋಡಲು ಬಂದ ಬಾಕಿ ಬಾಡಿಗೆ ಅಥವಾ ಬಾರದ ಬಾಡಿಗೆ ನಮೂದಿಸಿ.",
    "Tax on this year’s rent":
        "ಈ ವರ್ಷದ ಬಾಡಿಗೆಗೆ ತೆರಿಗೆ",
    "With this rent, your tax for the year is the same in both regimes.":
        "ಈ ಬಾಡಿಗೆಯೊಂದಿಗೆ, ವರ್ಷದ ನಿಮ್ಮ ತೆರಿಗೆ ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಸಮ.",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "ಆಸ್ತಿ ಈಗ ನಿಮ್ಮದಲ್ಲ, ಆದರೂ ಈ ಮೊತ್ತ ನಿಮ್ಮ ಆದಾಯವೇ (ಸೆಕ್ಷನ್ 23(2)).",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "ಈ ಮೊತ್ತದಿಂದ ಬೇರೇನೂ ಕಳೆಯುವುದಿಲ್ಲ: ಸಾಲದ ಬಡ್ಡಿಯೂ ಇಲ್ಲ, ಪುರಸಭೆ ತೆರಿಗೆಯೂ ಇಲ್ಲ.",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "ಬಾರದ ಬಾಡಿಗೆಯನ್ನು ಇಲ್ಲಿ ಎಣಿಸಿ, ಅದು ನಿಯಮ 21ರಡಿ ಹಿಂದಿನ ವರ್ಷದ ಆದಾಯದಿಂದ ಹೊರಗಿಟ್ಟಿದ್ದರೆ ಮಾತ್ರ. ಆಗಲೇ ಅದಕ್ಕೆ ತೆರಿಗೆ ಬಿದ್ದಿದ್ದರೆ, ಮತ್ತೆ ಎಣಿಸಬೇಡಿ.",
    "Received":
        "ಬಂದದ್ದು",
    "Arrears and unpaid rent recovered":
        "ಬಾಕಿ ಮತ್ತು ವಸೂಲಾದ ಬಾರದ ಬಾಡಿಗೆ",
    "Section 23(3), no bills needed":
        "ಸೆಕ್ಷನ್ 23(3), ಬಿಲ್ ಬೇಕಿಲ್ಲ",
    "Taxed as income from house property":
        "ಮನೆ ಆಸ್ತಿಯಿಂದ ಆದಾಯವಾಗಿ ತೆರಿಗೆಗೆ ಒಳಪಡುವುದು",
    "Extra tax, new regime":
        "ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಹೊಸ ಪದ್ಧತಿ",
    "Extra tax, old regime":
        "ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಹಳೆಯ ಪದ್ಧತಿ",
    "Without this rent":
        "ಈ ಬಾಡಿಗೆ ಇಲ್ಲದೆ",
    "With this rent":
        "ಈ ಬಾಡಿಗೆಯೊಂದಿಗೆ",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 ಕಳೆಯಿರಿ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "ಮನೆ ಆಸ್ತಿಯಿಂದ ಆದಾಯವಾಗಿ ತೆರಿಗೆಗೆ ಒಳಪಡುವುದು: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "ತೆರಿಗೆ ವರ್ಷ $2ರಲ್ಲಿ $1 ಬಂದಿದೆ, $3 ಕಳೆದು (ಸೆಕ್ಷನ್ 23(3)). ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ: ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ $4, ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ $5."),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "ಈ ಬಾಡಿಗೆಯೊಂದಿಗೆ, ವರ್ಷದ ನಿಮ್ಮ ತೆರಿಗೆ ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ $1 ಕಡಿಮೆ."),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "ಈ ಬಾಡಿಗೆಯೊಂದಿಗೆ, ವರ್ಷದ ನಿಮ್ಮ ತೆರಿಗೆ ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ $1 ಕಡಿಮೆ."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 23 ಈ ಮೊತ್ತಕ್ಕೆ ಅದು ಬಂದ ತೆರಿಗೆ ವರ್ಷದಲ್ಲಿ ತೆರಿಗೆ ವಿಧಿಸುತ್ತದೆ, ಮನೆ ಆಸ್ತಿಯಿಂದ ಆದಾಯವಾಗಿ, ನೇರ $1 ಕಡಿತದ ನಂತರ."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 23 ಈ ಮೊತ್ತಕ್ಕೆ ಅದು ಬಂದ ತೆರಿಗೆ ವರ್ಷದಲ್ಲಿ ತೆರಿಗೆ ವಿಧಿಸುತ್ತದೆ, ಮನೆ ಆಸ್ತಿಯಿಂದ ಆದಾಯವಾಗಿ, ನೇರ $1 ಕಡಿತದ ನಂತರ. 2026-27ಕ್ಕಿಂತ ಹಿಂದಿನ ತೆರಿಗೆ ವರ್ಷಕ್ಕೆ ಇದೇ ನಿಯಮ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961ರ ಸೆಕ್ಷನ್ 25Aಯಲ್ಲಿದೆ."),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "ತೆರಿಗೆ ವರ್ಷ $1ರ ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಸೇರಿದೆ"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "ಇದರೊಂದಿಗೆ ತೆರಿಗೆ $1, ಇಲ್ಲದೆ $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "ತಡವಾಗಿ ಬಂದ ಬಾಡಿಗೆ $1, ತೆರಿಗೆ ವರ್ಷ $2: $4 ಕಳೆದು $3ಕ್ಕೆ ತೆರಿಗೆ. ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ $5 (ಹೊಸ ಪದ್ಧತಿ), $6 (ಹಳೆಯ ಪದ್ಧತಿ)."),
]
