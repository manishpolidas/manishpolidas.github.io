"""Kannada page hi/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ಆದಾಯ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"ಆದಾಯ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ಸಂಬಳ ಮತ್ತು ಇತರ ಆದಾಯವನ್ನು ನಮೂದಿಸಿ: ಹಳೆಯ ಮತ್ತು ಹೊಸ, ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ನಿಮ್ಮ ತೆರಿಗೆ, ಯಾವುದು ಅಗ್ಗ ಮತ್ತು TDS ನಂತರ ಇನ್ನೂ ಎಷ್ಟು ಕಟ್ಟಬೇಕು.",
    blurb="ಎಲ್ಲ ರೀತಿಯ ಆದಾಯದಿಂದ ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ನಿಮ್ಮ ತೆರಿಗೆ, ಮತ್ತು ಇನ್ನೂ ಎಷ್ಟು ಕಟ್ಟಬೇಕು.",
    h1="ಆದಾಯ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ನಿಮ್ಮ ಸಂಬಳ ಮತ್ತು ಉಳಿದ ಆದಾಯವನ್ನು ನಮೂದಿಸಿ, ವರ್ಷದ ತೆರಿಗೆಯನ್ನು ಹೊಸ ಮತ್ತು ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಅಕ್ಕಪಕ್ಕ ನೋಡಿ: ಯಾವುದು ಅಗ್ಗ, ಏಕೆ, ಮತ್ತು TDS ನಂತರ ಇನ್ನೂ ಎಷ್ಟು ಕಟ್ಟಬೇಕು. 2023-24ರಿಂದ 2026-27ರವರೆಗೆ.",
    small="ಒಬ್ಬ ವ್ಯಕ್ತಿಗಾಗಿ, ಪೂರ್ತಿ ವರ್ಷದ ಅಂಕಿಗಳೊಂದಿಗೆ. ಬಂಡವಾಳ ಲಾಭಗಳು ಈ ವರ್ಷದ ನಷ್ಟಗಳನ್ನು ಕಳೆದ ನಂತರದವು. ತಡವಾಗಿ ಸಲ್ಲಿಸಿದ ಬಡ್ಡಿ, ಮುಂದಕ್ಕೆ ಒಯ್ದ ನಷ್ಟಗಳು ಮತ್ತು ಕೃಷಿ ಆದಾಯ ಸೇರಿಲ್ಲ. " + SHORT,
    secs=[("ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ", [
        "ನೀವು ನಮೂದಿಸಿದ ಅಂಕಿಗಳಿಂದ ತೆರಿಗೆಯನ್ನು ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಬೇರೆಬೇರೆಯಾಗಿ ಲೆಕ್ಕ ಹಾಕಲಾಗುತ್ತದೆ, ಮತ್ತು ಯಾವುದರಲ್ಲಿ ಕಡಿಮೆಯೋ ಅದು ಮೇಲೆ ಕಾಣುತ್ತದೆ.",
        "ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ₹75,000 ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ ಮತ್ತು ₹12 ಲಕ್ಷದವರೆಗಿನ ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಆದಾಯಕ್ಕೆ ರಿಬೇಟ್ (rebate) ಸಿಗುತ್ತದೆ; HRA ಮತ್ತು 80Cಯಂತಹ ಹೆಚ್ಚಿನ ಕಡಿತಗಳು ಸಿಗುವುದಿಲ್ಲ.",
        "ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ HRA, 80C, 80D ಮತ್ತು ಗೃಹ ಸಾಲದ ಬಡ್ಡಿಯಂತಹ ಕಡಿತಗಳು ಸಿಗುತ್ತವೆ.",
        "ಕೆಳಗಿನ ಲೆಕ್ಕದಲ್ಲಿ ಪ್ರತಿ ಹಂತವೂ ಕಾಣುತ್ತದೆ, ಆದ್ದರಿಂದ ನೀವು ನಿಮ್ಮ Form 16 ಜೊತೆ ಹೋಲಿಸಬಹುದು."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "ಉದ್ಯೋಗದಾತರು 12 ತಿಂಗಳಿಗೆ ಹಂಚಿದರೆ, ತಿಂಗಳಿಗೆ ಸುಮಾರು ಇಷ್ಟು TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "ಉದ್ಯೋಗದಾತರು 12 ತಿಂಗಳಿಗೆ ಹಂಚಿದರೆ, ತಿಂಗಳಿಗೆ ಸುಮಾರು ಇಷ್ಟು TDS (ಮತ್ತು ಹಳೆಯ ಪದ್ಧತಿ ಬೇಕೆಂದು ನೀವು ಅವರಿಗೆ ತಿಳಿಸಿದ್ದೀರಿ)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "ನಿಮಗೆ 60 ಅಥವಾ ಹೆಚ್ಚು ವಯಸ್ಸಾಗಿದ್ದರೆ, ನೀವು ಅನಿವಾಸಿಯಾಗಿದ್ದರೆ, ಅಥವಾ ಬೇರೆ ವರ್ಷ ಬೇಕಿದ್ದರೆ ತೆರೆಯಿರಿ",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "ನಿಮ್ಮ ಷೇರು ಮಾರಾಟಗಳಿಂದ ಲೆಕ್ಕ ಹಾಕಿ",
    "Use this in the income tax calculator":
        "ಇದನ್ನು ಆದಾಯ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ನಲ್ಲಿ ಬಳಸಿ",
    "Filled in from the other calculator.":
        "ಇನ್ನೊಂದು ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ನಿಂದ ತುಂಬಲಾಗಿದೆ.",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "ಈ ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಮೊದಲೇ ಒಂದು ಅಂಕಿ ಇತ್ತು, ಆದ್ದರಿಂದ ಅದನ್ನು ಹಾಗೆಯೇ ಬಿಟ್ಟಿದ್ದೇವೆ. ಈ ಲಾಭವನ್ನು ನೀವೇ ಸೇರಿಸಿ:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 ಮರಳಿ ಪಡೆಯಲು $1ರೊಳಗೆ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿ."),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "ಇನ್ನೇನೂ ಕಟ್ಟಬೇಕಿಲ್ಲ. $1ರೊಳಗೆ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿ."),
]
