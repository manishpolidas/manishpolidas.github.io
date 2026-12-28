"""Kannada page hi/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"HRA ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ಮನೆ ಬಾಡಿಗೆ ಭತ್ಯೆಯ (HRA) ತೆರಿಗೆ-ಮುಕ್ತ ಭಾಗವನ್ನು ಲೆಕ್ಕ ಹಾಕಿ: ಮೂರು ಮಿತಿಗಳಲ್ಲಿ ಯಾವುದು ಕಡಿಮೆಯೋ ಅದು, ಮತ್ತು ಹಳೆಯ ಮತ್ತು ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ಅದರ ಪರಿಣಾಮ.",
    blurb="ಮನೆ ಬಾಡಿಗೆ ಭತ್ಯೆಯ (HRA) ತೆರಿಗೆ-ಮುಕ್ತ ಭಾಗ, ಮತ್ತು ಅದರಿಂದ ಎಷ್ಟು ತೆರಿಗೆ ಉಳಿಯುತ್ತದೆ.",
    h1="HRA ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ಮೂಲ ವೇತನ, HRA ಮತ್ತು ಬಾಡಿಗೆಯನ್ನು ನಮೂದಿಸಿ, ನಿಮ್ಮ ಮನೆ ಬಾಡಿಗೆ ಭತ್ಯೆಯ ಎಷ್ಟು ಭಾಗ ತೆರಿಗೆ-ಮುಕ್ತ ಮತ್ತು ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಅದರಿಂದ ಎಷ್ಟು ತೆರಿಗೆ ಉಳಿಯುತ್ತದೆ ಎಂದು ನೋಡಿ.",
    small="ಸಂಬಳ, HRA ಮತ್ತು ಬಾಡಿಗೆ ನೀವು ಕೊಟ್ಟ ತಿಂಗಳುಗಳಲ್ಲಿ ಸಮಾನವಾಗಿ ಹಂಚಿಕೆಯಾಗಿವೆ, ಮತ್ತು ನೀವು ನಿವಾಸಿ ಎಂದು ಭಾವಿಸಲಾಗಿದೆ. " + SHORT,
    secs=[("ಮೂರು ಮಿತಿಗಳು", [
        "ತೆರಿಗೆ-ಮುಕ್ತ HRA ಈ ಮೂರರಲ್ಲಿ ಯಾವುದು ಕಡಿಮೆಯೋ ಅದು: ನಿಮಗೆ ಸಿಕ್ಕ HRA; ಬಾಡಿಗೆ ಮೈನಸ್ ಮೂಲ ವೇತನ ಮತ್ತು DAಯ 10%; ಮತ್ತು ಮೂಲ ವೇತನ ಮತ್ತು DAಯ 50% (ಮುಂಬೈ, ದೆಹಲಿ, ಕೋಲ್ಕತ್ತಾ, ಚೆನ್ನೈ, ಬೆಂಗಳೂರು, ಹೈದರಾಬಾದ್, ಪುಣೆ, ಅಹಮದಾಬಾದ್‌ನಲ್ಲಿ) ಅಥವಾ 40% (ಬೇರೆ ಕಡೆ).",
        "HRAಯ ಈ ವಿನಾಯಿತಿ ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಮಾತ್ರ ಸಿಗುತ್ತದೆ.",
        "ವರ್ಷಕ್ಕೆ ₹1 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚು ಬಾಡಿಗೆ ಇದ್ದರೆ ಉದ್ಯೋಗದಾತರಿಗೆ ಮನೆ ಮಾಲೀಕರ PAN ಕೊಡಬೇಕು.",
        "ಬಾಡಿಗೆ ಒಪ್ಪಂದ (rent agreement) ಮತ್ತು ಬಾಡಿಗೆ ರಸೀದಿಗಳು ಅಥವಾ ಬ್ಯಾಂಕ್ ದಾಖಲೆಗಳನ್ನು ಜೋಪಾನವಾಗಿ ಇಟ್ಟುಕೊಳ್ಳಿ."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "ಹಳೆಯ ಮತ್ತು ಹೊಸ ಪದ್ಧತಿ ಹೋಲಿಸಿ",
    "Needs your gross salary":
        "ನಿಮ್ಮ ಒಟ್ಟು ಸಂಬಳ ಬೇಕು",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, ಬದಲಾದ ಅಥವಾ ವರ್ಷದ ಸ್ವಲ್ಪ ಭಾಗದ ಬಾಡಿಗೆ, ಮತ್ತು ಮನೆ ಮಾಲೀಕರು ಯಾರು, ಪುರಾವೆಗಳ ಪಟ್ಟಿಗಾಗಿ",
})
