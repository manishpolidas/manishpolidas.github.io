"""Kannada page hi/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.kn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ಕೈಗೆ ಬರುವ ಸಂಬಳ",
    title=f"ಇನ್-ಹ್ಯಾಂಡ್ ಸಂಬಳ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ವಾರ್ಷಿಕ CTC ನಮೂದಿಸಿ, PF, ವೃತ್ತಿ ತೆರಿಗೆ ಮತ್ತು ಆದಾಯ ತೆರಿಗೆ ಕಡಿತದ ನಂತರ ಪ್ರತಿ ತಿಂಗಳು ಬ್ಯಾಂಕ್ ಖಾತೆಗೆ ಎಷ್ಟು ಬರುತ್ತದೆ ಎಂದು ಎರಡೂ ತೆರಿಗೆ ಪದ್ಧತಿಗಳಲ್ಲಿ ನೋಡಿ.",
    blurb="ವಾರ್ಷಿಕ CTCಯಿಂದ ಪ್ರತಿ ತಿಂಗಳು ಕೈಗೆ ಬರುವ ಸಂಬಳ, ಎರಡೂ ತೆರಿಗೆ ಪದ್ಧತಿಗಳಲ್ಲಿ.",
    h1="ಇನ್-ಹ್ಯಾಂಡ್ ಸಂಬಳ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ನಿಮ್ಮ ವಾರ್ಷಿಕ CTC ನಮೂದಿಸಿ, PF, ವೃತ್ತಿ ತೆರಿಗೆ ಮತ್ತು ಆದಾಯ ತೆರಿಗೆ ಕಡಿತದ ನಂತರ ಪ್ರತಿ ತಿಂಗಳು ನಿಮ್ಮ ಬ್ಯಾಂಕ್ ಖಾತೆಗೆ ಎಷ್ಟು ಬರುತ್ತದೆ ಎಂದು ಹೊಸ ಮತ್ತು ಹಳೆಯ, ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ನೋಡಿ.",
    small="ನಿಮ್ಮ ತೆರಿಗೆಯನ್ನು ವರ್ಷದ ತೆರಿಗೆಯನ್ನು 12 ತಿಂಗಳುಗಳಿಗೆ ಸಮಾನವಾಗಿ ಹಂಚಿ, ಸ್ಥಿರ ಸಂಬಳದ ಮೇಲೆ ಮಾತ್ರ ಲೆಕ್ಕ ಹಾಕಲಾಗಿದೆ. ನೀವು ನಿವಾಸಿ, 60 ವರ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ ವಯಸ್ಸಿನವರು, ಮತ್ತು ಈ ಕೆಲಸ ಬಿಟ್ಟು ಬೇರೆ ಆದಾಯ ಇಲ್ಲ ಎಂದು ಭಾವಿಸಲಾಗಿದೆ. " + SHORT,
    secs=[("ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ", [
        "CTC ಎಂದರೆ ಕಂಪನಿ ವರ್ಷದಲ್ಲಿ ನಿಮಗಾಗಿ ಖರ್ಚು ಮಾಡುವ ಒಟ್ಟು ಮೊತ್ತ. ಇದರಲ್ಲಿ ಉದ್ಯೋಗದಾತರ PF ಮತ್ತು ಗ್ರಾಚ್ಯುಟಿಯೂ ಇರಬಹುದು, ಅವು ನಿಮ್ಮ ಕೈಗೆ ಬರುವುದಿಲ್ಲ.",
        "ಸ್ಥಿರ ಸಂಬಳದಿಂದ ನಿಮ್ಮ ಸ್ವಂತ PF, ವೃತ್ತಿ ತೆರಿಗೆ ಮತ್ತು ಆದಾಯ ತೆರಿಗೆ (TDS) ಕಳೆಯುತ್ತದೆ, ಉಳಿದದ್ದು ತಿಂಗಳ ಇನ್-ಹ್ಯಾಂಡ್ ಸಂಬಳ.",
        "ಬದಲಾಗುವ ಸಂಬಳವನ್ನು (ಬೋನಸ್, ಇನ್ಸೆಂಟಿವ್) ತಿಂಗಳ ಅಂಕಿಯಲ್ಲಿ ಎಣಿಸಿಲ್ಲ; ಅದು ಸಿಕ್ಕಾಗ ಹೆಚ್ಚುವರಿಯಾಗಿ ಬರುತ್ತದೆ.",
        "ಕೊನೆಯ ಮಾತು ನಿಮ್ಮ ಸಂಬಳ ಚೀಟಿಯದು (payslip): ಉದ್ಯೋಗದಾತರು ಕೆಲವು ತಿಂಗಳುಗಳಲ್ಲಿ ಹೆಚ್ಚು TDS ಕಡಿತ ಮಾಡಬಹುದು."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "ವೇರಿಯಬಲ್ ಸಂಬಳ, ಮೂಲ ಸಂಬಳ, PF, ಬಾಡಿಗೆ ಅಥವಾ ಹಳೆಯ ಪದ್ಧತಿ. ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಅನ್ವಯಿಸಿದರೆ ತೆರೆಯಿರಿ",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "ನನ್ನ ಸಂಬಳ ಚೀಟಿಯೊಂದಿಗೆ (payslip) ಹೋಲಿಸಿ",
})
