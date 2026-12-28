"""Kannada page hi/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 ಮಾರ್ಚ್‌ಗೆ ಮೊದಲು ತೆರಿಗೆ ಉಳಿತಾಯ",
    title=f"31 ಮಾರ್ಚ್‌ಗೆ ಮೊದಲು 80C ಮತ್ತು ತೆರಿಗೆ ಉಳಿತಾಯ, ಕನ್ನಡದಲ್ಲಿ | {C.SITE_NAME}",
    desc="80C, 80D ಮತ್ತು NPSನಲ್ಲಿ ಇನ್ನೂ ಎಷ್ಟು ಅವಕಾಶ ಉಳಿದಿದೆ, ತುಂಬದಿದ್ದರೆ ಎಷ್ಟು ತೆರಿಗೆ ಹೋಗುತ್ತದೆ, ಮತ್ತು ತುಂಬುವುದು ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಲಾಭದಾಯಕವೇ ಎಂದು ನೋಡಿ.",
    blurb="80C, 80D ಮತ್ತು NPSನಲ್ಲಿ ಉಳಿದ ಅವಕಾಶ, ಮತ್ತು ತುಂಬದಿದ್ದರೆ ತೆರಿಗೆ ನಷ್ಟ.",
    h1="31 ಮಾರ್ಚ್‌ಗೆ ಮೊದಲಿನ ತೆರಿಗೆ ಉಳಿತಾಯ (80C ಸಹಿತ)",
    lede=f"ತೆರಿಗೆ ವರ್ಷ {Y}ಕ್ಕೆ ನೀವು ಈಗಾಗಲೇ ಹೂಡಿರುವುದನ್ನು ನಮೂದಿಸಿ. ಈ ಪುಟ ಪ್ರತಿ ಮಿತಿಯಲ್ಲಿ ಉಳಿದ ಅವಕಾಶ, ಪ್ರತಿ ಖಾಲಿ ಜಾಗದಿಂದ ಆಗುವ ತೆರಿಗೆ ನಷ್ಟ, ಮತ್ತು ಇವನ್ನು ತುಂಬಿದರೆ ಹಳೆಯ ಪದ್ಧತಿ ನಿಜವಾಗಿಯೂ ಲಾಭದಾಯಕವಾಗುತ್ತದೆಯೇ ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ.",
    small=f"ಸಂಬಳದ ಆದಾಯ ಇರುವ ನಿವಾಸಿ ವ್ಯಕ್ತಿಗಾಗಿ, ತೆರಿಗೆ ವರ್ಷ {Y}. ಎಣಿಕೆ ನಿಮ್ಮ ಸಾಧನದ ದಿನಾಂಕದಿಂದ ಆಗುತ್ತದೆ. " + SHORT,
    secs=[("ಗಮನದಲ್ಲಿಡಿ", [
        "80C ಮಿತಿ ₹1.5 ಲಕ್ಷ ಮತ್ತು ಅದರಲ್ಲಿ EPF, PPF, ELSS, ಜೀವ ವಿಮೆ, ಮಕ್ಕಳ ಟ್ಯೂಷನ್ ಶುಲ್ಕ ಮತ್ತು ಗೃಹ ಸಾಲದ ಅಸಲು ಎಣಿಕೆಯಾಗುತ್ತವೆ. 80D ಮತ್ತು NPSನ ಅವಕಾಶ ಬೇರೆ.",
        "ಈ ಎಲ್ಲ ಕಡಿತಗಳು ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಮಾತ್ರ ಸಿಗುತ್ತವೆ. ಹೊಸ ಪದ್ಧತಿ ಅಗ್ಗವಾಗಿದ್ದರೆ ಕೇವಲ ತೆರಿಗೆ ಉಳಿಸಲು ಹೂಡಿಕೆ ಮಾಡುವುದರಿಂದ ಲಾಭವಿಲ್ಲ.",
        "ನೀವು ತಾಳಲಾಗದ ಲಾಕ್-ಇನ್ ಇರುವ ಹೂಡಿಕೆಯನ್ನು ಕೇವಲ ತೆರಿಗೆಗಾಗಿ ಮಾಡಬೇಡಿ."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, ಗೃಹ ಸಾಲ, ಆರೋಗ್ಯ ಪ್ರೀಮಿಯಂ, NPS, ವಯಸ್ಸು. ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಉತ್ತರವನ್ನು ಬದಲಿಸಬಹುದು",
})
