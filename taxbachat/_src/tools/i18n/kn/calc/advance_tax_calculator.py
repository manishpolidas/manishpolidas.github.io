"""Kannada page hi/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ಮುಂಗಡ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"ಮುಂಗಡ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ವರ್ಷದ ತೆರಿಗೆಯನ್ನು ನಮೂದಿಸಿ, ಮುಂಗಡ ತೆರಿಗೆಯ (advance tax) ಪ್ರತಿ ಕಂತನ್ನು ಯಾವಾಗ, ಎಷ್ಟು ಕಟ್ಟಬೇಕು ಮತ್ತು ತಡವಾದರೆ 234C ಬಡ್ಡಿ ಎಷ್ಟಾಗುತ್ತದೆ ಎಂದು ನೋಡಿ.",
    blurb="ಮುಂಗಡ ತೆರಿಗೆಯ ಪ್ರತಿ ಕಂತು, ಅದರ ದಿನಾಂಕ ಮತ್ತು ತಡವಾದರೆ ಬಡ್ಡಿ.",
    h1="ಮುಂಗಡ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ವರ್ಷದ ನಿಮ್ಮ ತೆರಿಗೆಯನ್ನು ನಮೂದಿಸಿ, ಅಥವಾ ಆದಾಯದಿಂದ ಲೆಕ್ಕ ಹಾಕಿ; ಮುಂಗಡ ತೆರಿಗೆಯ ಪ್ರತಿ ಕಂತನ್ನು ಯಾವಾಗ, ಎಷ್ಟು ಕಟ್ಟಬೇಕು, ಇಲ್ಲಿಯವರೆಗೆ ಎಷ್ಟು ಕಟ್ಟಿದ್ದೀರಿ ಮತ್ತು ತಡವಾದರೆ ಬಡ್ಡಿ ಎಷ್ಟಾಗುತ್ತದೆ ಎಂದು ನೋಡಿ.",
    small="ವರ್ಷದ ತೆರಿಗೆಯ ನಿಮ್ಮ ಅಂದಾಜು ಸರಿಯಾಗಿದೆ ಎಂದು ಭಾವಿಸಲಾಗಿದೆ; ಆದಾಯ ಬದಲಾದರೆ ಮತ್ತೆ ಲೆಕ್ಕ ಹಾಕಿ ಮುಂದಿನ ಕಂತನ್ನು ಬದಲಿಸಿ. " + SHORT,
    secs=[("ಕಂತುಗಳು ಮತ್ತು ದಿನಾಂಕಗಳು", [
        "TDS ಮತ್ತು TCS ನಂತರ ವರ್ಷದ ತೆರಿಗೆ ₹10,000 ಅಥವಾ ಅದಕ್ಕಿಂತ ಹೆಚ್ಚು ಆಗುವವರು ಮುಂಗಡ ತೆರಿಗೆ ಕಟ್ಟಬೇಕು.",
        "ಕಂತುಗಳು 15 ಜೂನ್ (15%), 15 ಸೆಪ್ಟೆಂಬರ್ (45%), 15 ಡಿಸೆಂಬರ್ (75%) ಮತ್ತು 15 ಮಾರ್ಚ್ (100%) ಒಳಗೆ.",
        "ವ್ಯಾಪಾರದ ಆದಾಯ ಇಲ್ಲದ 60 ವರ್ಷ ಅಥವಾ ಮೇಲ್ಪಟ್ಟ ನಿವಾಸಿಗಳು ಮುಂಗಡ ತೆರಿಗೆ ಕಟ್ಟಬೇಕಿಲ್ಲ.",
        "ಅಂದಾಜು (presumptive) ಆದಾಯ ಇರುವವರು ಪೂರ್ತಿ ಮುಂಗಡ ತೆರಿಗೆಯನ್ನು 15 ಮಾರ್ಚ್ ಒಳಗೆ ಒಂದೇ ಸಲ ಕಟ್ಟಬಹುದು."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "ಆದಾಯ ತೆರಿಗೆ ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಇ-ಪೇ ಟ್ಯಾಕ್ಸ್ (e-Pay Tax) ತೆರೆಯಿರಿ.",
    "Pay, then keep the challan: you enter it in your return.":
        "ಕಟ್ಟಿ, ನಂತರ ಚಲನ್ ಇಟ್ಟುಕೊಳ್ಳಿ: ಅದನ್ನು ನಿಮ್ಮ ರಿಟರ್ನ್‌ನಲ್ಲಿ ನಮೂದಿಸುತ್ತೀರಿ.",
    "300, self-assessment tax":
        "300, ಸ್ವ-ನಿರ್ಧಾರಣಾ ತೆರಿಗೆ (self-assessment tax)",
    "100, advance tax":
        "100, ಮುಂಗಡ ತೆರಿಗೆ (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 ಕಟ್ಟುವುದು ಹೇಗೆ"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "ಚಲನ್ ITNS 280N, ತೆರಿಗೆ ವರ್ಷ $1 ಮತ್ತು ಮೈನರ್ ಹೆಡ್ (minor head) $2 ಆರಿಸಿ."),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "ಚಲನ್ ITNS 280N, ತೆರಿಗೆ ವರ್ಷ $1 ಮತ್ತು ಮೈನರ್ ಹೆಡ್ (minor head) $2 ಆರಿಸಿ. ಬಡ್ಡಿ $3 ಸೇರಿಸಿ: ಒಟ್ಟು $4."),
]
