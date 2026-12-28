"""Kannada page hi/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "ನಿಮ್ಮ ಉದ್ಯೋಗದಾತ TDS ಅನ್ನು ಬೇರೆ ರೀತಿಯಲ್ಲಿ ಕಡಿತ ಮಾಡಬಹುದು."

PAGE = dict(
    name="ಗ್ರಾಚ್ಯುಟಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"ಗ್ರಾಚ್ಯುಟಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ಕೆಲಸಕ್ಕೆ ಸೇರಿದ ದಿನಾಂಕ, ಕೊನೆಯ ಕೆಲಸದ ದಿನ ಮತ್ತು ಸಂಬಳವನ್ನು ನಮೂದಿಸಿ: ನಿಮ್ಮ ಗ್ರಾಚ್ಯುಟಿ ಎಷ್ಟು, ಅದರಲ್ಲಿ ಎಷ್ಟು ತೆರಿಗೆ-ಮುಕ್ತ ಮತ್ತು ಉಳಿದದ್ದರ ಮೇಲೆ ಎಷ್ಟು ತೆರಿಗೆ ಬೀಳುತ್ತದೆ.",
    blurb="ಕೆಲಸ ಬಿಡುವಾಗ ಸಿಗುವ ಗ್ರಾಚ್ಯುಟಿ, ಅದರ ತೆರಿಗೆ-ಮುಕ್ತ ಭಾಗ ಮತ್ತು ಉಳಿದದ್ದರ ಮೇಲಿನ ತೆರಿಗೆ.",
    h1="ಗ್ರಾಚ್ಯುಟಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ಕೆಲಸಕ್ಕೆ ಸೇರಿದ ದಿನಾಂಕ, ಕೊನೆಯ ಕೆಲಸದ ದಿನ ಮತ್ತು ಸಂಬಳವನ್ನು ನಮೂದಿಸಿ, ನಿಮ್ಮ ಗ್ರಾಚ್ಯುಟಿ ಎಷ್ಟು ಇರಬೇಕು, ನೀವು ಅದಕ್ಕೆ ಅರ್ಹರಾಗಿದ್ದೀರಾ, ಅದರಲ್ಲಿ ಎಷ್ಟು ತೆರಿಗೆ-ಮುಕ್ತ ಮತ್ತು ಉಳಿದದ್ದರ ಮೇಲೆ ಎಷ್ಟು ತೆರಿಗೆ ಬೀಳುತ್ತದೆ ಎಂದು ನೋಡಿ.",
    small=f"ತೆರಿಗೆ {Y}ರದ್ದು, ಮತ್ತು ಗ್ರಾಚ್ಯುಟಿಯ ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಭಾಗವನ್ನು ನೀವು ನಮೂದಿಸಿದ ಸಂಬಳದ ಮೇಲೆ ಸಂಬಳವೆಂದೇ ಸೇರಿಸಲಾಗಿದೆ. ತೆರಿಗೆ-ಮುಕ್ತ ಮಿತಿ ಮೂಲ ವೇತನ ಮತ್ತು ತುಟ್ಟಿಭತ್ಯೆಯಿಂದ (DA) ಬರುತ್ತದೆ. ಕಾನೂನಿನ ಮೊತ್ತ ಕಾರ್ಮಿಕ ಸಂಹಿತೆಗಳ (labour codes) ವೇತನದಿಂದ ಬರುತ್ತದೆ, ಅದು ಹೆಚ್ಚಿರಬಹುದು. " + SHORT,
    secs=[("ಗ್ರಾಚ್ಯುಟಿ ಹೇಗೆ ಲೆಕ್ಕವಾಗುತ್ತದೆ", [
        "ಕೆಲಸಕ್ಕೆ ಸೇರಿದ ದಿನಾಂಕದಿಂದ ಕೊನೆಯ ಕೆಲಸದ ದಿನದವರೆಗಿನ ಸೇವೆಯನ್ನು ಎಣಿಸಿ. ಆರು ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚಿನ ಅಪೂರ್ಣ ವರ್ಷವನ್ನು ಪೂರ್ತಿ ವರ್ಷ ಎಂದು ಎಣಿಸಲಾಗುತ್ತದೆ; ಆರು ತಿಂಗಳು ಅಥವಾ ಕಡಿಮೆ ಇದ್ದರೆ ಬಿಡಲಾಗುತ್ತದೆ.",
        "ಕೊನೆಯ ತಿಂಗಳ ವೇತನ: ಮೂಲ ವೇತನ ಮತ್ತು ತುಟ್ಟಿಭತ್ಯೆ (DA). ಕಾರ್ಮಿಕ ಸಂಹಿತೆಗಳಲ್ಲಿ, ಉಳಿದ ಭತ್ಯೆಗಳು (HRA, ವಿಶೇಷ ಭತ್ಯೆ ಇತ್ಯಾದಿ) ಒಟ್ಟು ಸಂಬಳದ ಅರ್ಧಕ್ಕಿಂತ ಹೆಚ್ಚಿದ್ದರೆ, ಹೆಚ್ಚಿನ ಭಾಗವನ್ನು ವೇತನಕ್ಕೆ ಮರಳಿ ಸೇರಿಸಲಾಗುತ್ತದೆ, ಆಗ ವೇತನ ಒಟ್ಟು ಸಂಬಳದ 50%ಕ್ಕಿಂತ ಕಡಿಮೆ ಆಗುವುದಿಲ್ಲ.",
        "ಸೂತ್ರ: ಪ್ರತಿ ವರ್ಷಕ್ಕೆ 15 ದಿನಗಳ ವೇತನ, ಅಂದರೆ ತಿಂಗಳ ವೇತನ × 15 ÷ 26 × ಸೇವೆಯ ವರ್ಷಗಳು. 26 ಎಂದರೆ ತಿಂಗಳ ಕೆಲಸದ ದಿನಗಳು.",
        "ಕಾನೂನಿನ ಗರಿಷ್ಠ ಮಿತಿ ₹20 ಲಕ್ಷ. ಉದ್ಯೋಗದಾತ ತಮ್ಮ ಇಚ್ಛೆಯಿಂದ ಹೆಚ್ಚು ಕೊಡಬಹುದು, ಆದರೆ ಇಡೀ ವೃತ್ತಿಜೀವನದಲ್ಲಿ ₹20 ಲಕ್ಷಕ್ಕಿಂತ ಮೇಲೆ ತೆರಿಗೆ ವಿನಾಯಿತಿ ಇಲ್ಲ."]),
          ("ಯಾರು ಅರ್ಹರು", [
        "ಹೆಚ್ಚಿನವರಿಗೆ ಸತತ ಐದು ವರ್ಷಗಳ ಸೇವೆ, ನೀವು ರಾಜೀನಾಮೆ ಕೊಟ್ಟಾಗ, ನಿವೃತ್ತರಾದಾಗ ಅಥವಾ ಕೆಲಸದಿಂದ ತೆಗೆದಾಗ.",
        "ನಿಗದಿತ ಅವಧಿಯ (fixed-term) ನೌಕರರು ಒಂದು ವರ್ಷದ ನಂತರ ಅರ್ಹರು: ಸಾಮಾಜಿಕ ಭದ್ರತಾ ಸಂಹಿತೆ, 2020 (21 ನವೆಂಬರ್ 2025ರಿಂದ ಜಾರಿ) ಅವರಿಗೆ ಮಾಡಿದ ಸೇವೆಯ ಅನುಪಾತದಲ್ಲಿ ಗ್ರಾಚ್ಯುಟಿ ಕೊಡುತ್ತದೆ.",
        "ಮರಣ ಅಥವಾ ಅಂಗವೈಕಲ್ಯದಲ್ಲಿ ಕನಿಷ್ಠ ಸೇವೆ ಬೇಕಿಲ್ಲ: ಗ್ರಾಚ್ಯುಟಿ ನಿಮಗೆ ಅಥವಾ ನಿಮ್ಮ ನಾಮನಿರ್ದೇಶಿತರಿಗೆ (nominee) ಸಿಗುತ್ತದೆ.",
        "ಗಂಭೀರ ದುರ್ನಡತೆಗಾಗಿ ಕೆಲಸದಿಂದ ವಜಾ ಮಾಡಿದರೆ ಗ್ರಾಚ್ಯುಟಿಯನ್ನು ಕಡಿಮೆ ಮಾಡಬಹುದು ಅಥವಾ ತಡೆಹಿಡಿಯಬಹುದು. ಇದು ಕಾನೂನಿನ ಪ್ರಶ್ನೆ; ವಕೀಲರನ್ನು ಕೇಳಿ."]),
          ("ತೆರಿಗೆ ಹೇಗೆ ಬೀಳುತ್ತದೆ", [
        "ಸರ್ಕಾರಿ ನೌಕರರು: ಪೂರ್ತಿ ಗ್ರಾಚ್ಯುಟಿ ತೆರಿಗೆ-ಮುಕ್ತ.",
        "ಗ್ರಾಚ್ಯುಟಿ ಕಾನೂನಿನ ವ್ಯಾಪ್ತಿಗೆ ಬರುವ ಖಾಸಗಿ ಉದ್ಯೋಗದಾತ: ಈ ಮೂರರಲ್ಲಿ ಯಾವುದು ಕಡಿಮೆಯೋ ಅದು ತೆರಿಗೆ-ಮುಕ್ತ: ₹20 ಲಕ್ಷ (ಇಡೀ ವೃತ್ತಿಜೀವನದಲ್ಲಿ), 15 ÷ 26 × ಕೊನೆಯ ತಿಂಗಳ ಮೂಲ ವೇತನ ಮತ್ತು DA × ವರ್ಷಗಳು, ಮತ್ತು ನಿಮಗೆ ಸಿಕ್ಕಿದ್ದು.",
        "ವ್ಯಾಪ್ತಿಗೆ ಬರದ ಖಾಸಗಿ ಉದ್ಯೋಗದಾತ: ₹20 ಲಕ್ಷ, ಹಿಂದಿನ 10 ತಿಂಗಳ ಸರಾಸರಿ ಮೂಲ ವೇತನ ಮತ್ತು DAಯ ಅರ್ಧ × ಪೂರ್ಣಗೊಳಿಸಿದ ವರ್ಷಗಳು, ಮತ್ತು ಸಿಕ್ಕಿದ್ದು, ಇವುಗಳಲ್ಲಿ ಯಾವುದು ಕಡಿಮೆಯೋ ಅದು.",
        "ತೆರಿಗೆ-ಮುಕ್ತ ಭಾಗ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 19ರ (ಹಳೆಯ ಸೆಕ್ಷನ್ 10(10)) ಅಡಿಯಲ್ಲಿ ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಸಂಬಳದಿಂದ ಕಳೆಯುತ್ತದೆ. ಉಳಿದದ್ದಕ್ಕೆ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ಸಂಬಳದಂತೆ ತೆರಿಗೆ. ಕೆಲಸದಲ್ಲಿದ್ದಾಗ ಸಿಕ್ಕ ಗ್ರಾಚ್ಯುಟಿ ಪೂರ್ತಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ."])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "ನಿಮ್ಮ ಕೆಲಸ",
    "Who is your employer": "ನಿಮ್ಮ ಉದ್ಯೋಗದಾತ ಯಾರು",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "ಅಂಗಡಿಗಳು, ಕಾರ್ಖಾನೆಗಳು, ಗಣಿಗಳು, ತೋಟಗಳು, ಬಂದರುಗಳು, ರೈಲ್ವೆ ಮತ್ತು 10 ಅಥವಾ ಹೆಚ್ಚು ನೌಕರರಿರುವ ಹೆಚ್ಚಿನ ಸಂಸ್ಥೆಗಳು ವ್ಯಾಪ್ತಿಗೆ ಬರುತ್ತವೆ. ಖಚಿತವಿಲ್ಲದಿದ್ದರೆ ಮೊದಲನೆಯದನ್ನು ಆರಿಸಿ.",
    "A private employer covered by the gratuity law": "ಗ್ರಾಚ್ಯುಟಿ ಕಾನೂನಿನ ವ್ಯಾಪ್ತಿಗೆ ಬರುವ ಖಾಸಗಿ ಉದ್ಯೋಗದಾತ",
    "A private employer not covered by it": "ಅದರ ವ್ಯಾಪ್ತಿಗೆ ಬರದ ಖಾಸಗಿ ಉದ್ಯೋಗದಾತ",
    "Government (central, state or local body)": "ಸರ್ಕಾರ (ಕೇಂದ್ರ, ರಾಜ್ಯ ಅಥವಾ ಸ್ಥಳೀಯ ಸಂಸ್ಥೆ)",
    "How your service ends": "ನಿಮ್ಮ ಸೇವೆ ಹೇಗೆ ಮುಗಿಯುತ್ತದೆ",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "ನೀವು ಇನ್ನೂ ಕೆಲಸದಲ್ಲಿದ್ದರೆ, ‘ನಿಮಗೆ ನಿಜವಾಗಿ ಸಿಕ್ಕಿದ್ದು’ ಅಡಿಯಲ್ಲಿ ಕೊಟ್ಟ ಗ್ರಾಚ್ಯುಟಿ ಮಾತ್ರ ಬೇಕು.",
    "Resignation, retirement or termination": "ರಾಜೀನಾಮೆ, ನಿವೃತ್ತಿ ಅಥವಾ ಕೆಲಸದಿಂದ ತೆಗೆದುಹಾಕುವಿಕೆ",
    "A fixed-term contract ends": "ನಿಗದಿತ ಅವಧಿಯ ಒಪ್ಪಂದ ಮುಗಿಯುತ್ತದೆ",
    "Death or disablement": "ಮರಣ ಅಥವಾ ಅಂಗವೈಕಲ್ಯ",
    "Still working (paid during the job)": "ಇನ್ನೂ ಕೆಲಸದಲ್ಲಿದ್ದೇನೆ (ಕೆಲಸದಲ್ಲಿರುವಾಗ ಕೊಟ್ಟದ್ದು)",
    "Date you joined": "ಕೆಲಸಕ್ಕೆ ಸೇರಿದ ದಿನಾಂಕ",
    "Your last working day": "ನಿಮ್ಮ ಕೊನೆಯ ಕೆಲಸದ ದಿನ",
    "The gratuity runs to the end of this day": "ಗ್ರಾಚ್ಯುಟಿ ಈ ದಿನದ ಕೊನೆಯವರೆಗೆ ಲೆಕ್ಕವಾಗುತ್ತದೆ",
    "Your pay each month": "ನಿಮ್ಮ ಪ್ರತಿ ತಿಂಗಳ ಸಂಬಳ",
    "Per month, in the last month you were paid": "ತಿಂಗಳಿಗೆ, ನಿಮಗೆ ಸಂಬಳ ಸಿಕ್ಕ ಕೊನೆಯ ತಿಂಗಳಲ್ಲಿ",
    "Dearness allowance": "ತುಟ್ಟಿಭತ್ಯೆ",
    "Per month, if your pay has it": "ತಿಂಗಳಿಗೆ, ನಿಮ್ಮ ಸಂಬಳದಲ್ಲಿ ಇದ್ದರೆ",
    "Total monthly pay, all allowances included": "ಒಟ್ಟು ತಿಂಗಳ ಸಂಬಳ, ಎಲ್ಲ ಭತ್ಯೆಗಳು ಸೇರಿ",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "ಮೂಲ ವೇತನ, DA, HRA, ವಿಶೇಷ ಭತ್ಯೆ, ಉದ್ಯೋಗದಾತರ PF ಮತ್ತು ಉಳಿದವು, ಯಾವುದೇ ಕಡಿತಕ್ಕೆ ಮೊದಲು. ಕೆಳಗಿನ 50% ನಿಯಮಕ್ಕೆ ಬಳಸಲಾಗುತ್ತದೆ.",
    "Apply the 50% rule of the labour codes": "ಕಾರ್ಮಿಕ ಸಂಹಿತೆಗಳ 50% ನಿಯಮ ಅನ್ವಯಿಸಿ",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "ಸಂಹಿತೆಗಳ ಪ್ರಕಾರ, ಗ್ರಾಚ್ಯುಟಿ ಲೆಕ್ಕ ಹಾಕುವಾಗ ಮೂಲ ವೇತನ ಮತ್ತು DA ನಿಮ್ಮ ಒಟ್ಟು ಸಂಬಳದ ಕನಿಷ್ಠ ಅರ್ಧ ಇರಬೇಕು. ಮೂಲ ವೇತನ ಮತ್ತು DA ಮಾತ್ರ ಬಳಸಲು ಗುರುತು ತೆಗೆಯಿರಿ.",
    "Average monthly basic and DA of the last 10 months": "ಹಿಂದಿನ 10 ತಿಂಗಳ ಸರಾಸರಿ ಮಾಸಿಕ ಮೂಲ ವೇತನ ಮತ್ತು DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "ಕಾನೂನಿನ ವ್ಯಾಪ್ತಿಗೆ ಬರದ ಉದ್ಯೋಗದಾತರಿಗೆ ಮಾತ್ರ. ಈ ತಿಂಗಳ ಮೂಲ ವೇತನ ಮತ್ತು DA ಬಳಸಲು ಖಾಲಿ ಬಿಡಿ.",
    "What you actually received, and earlier gratuity": "ನಿಮಗೆ ನಿಜವಾಗಿ ಸಿಕ್ಕಿದ್ದು, ಮತ್ತು ಹಿಂದಿನ ಗ್ರಾಚ್ಯುಟಿ",
    "Gratuity your employer paid or offered": "ನಿಮ್ಮ ಉದ್ಯೋಗದಾತ ಕೊಟ್ಟ ಅಥವಾ ಕೊಡಲು ಮುಂದಾದ ಗ್ರಾಚ್ಯುಟಿ",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "ಇಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕಿದ ಮೊತ್ತ ಬಳಸಲು ಖಾಲಿ ಬಿಡಿ. ಸರ್ಕಾರಿ ನೌಕರರು ಇದನ್ನು ನಮೂದಿಸಲೇಬೇಕು.",
    "Gratuity already treated as tax-free earlier in your career": "ವೃತ್ತಿಜೀವನದಲ್ಲಿ ಹಿಂದೆ ತೆರಿಗೆ-ಮುಕ್ತ ಎಂದು ಪರಿಗಣಿಸಿದ ಗ್ರಾಚ್ಯುಟಿ",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "ಹಿಂದಿನ ಉದ್ಯೋಗದಾತರಿಂದ. ₹20 ಲಕ್ಷದ ಮಿತಿ ನಿಮ್ಮ ಇಡೀ ವೃತ್ತಿಜೀವನಕ್ಕೆ.",
    "Your tax this year": "ಈ ವರ್ಷ ನಿಮ್ಮ ತೆರಿಗೆ",
    "Your other salary this year": "ಈ ವರ್ಷ ನಿಮ್ಮ ಇತರ ಸಂಬಳ",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "ಈ ತೆರಿಗೆ ವರ್ಷದಲ್ಲಿ ಎಲ್ಲ ಉದ್ಯೋಗದಾತರಿಂದ ಬಂದ ಒಟ್ಟು ಸಂಬಳ, ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್‌ಗೆ ಮೊದಲು, ಗ್ರಾಚ್ಯುಟಿ ಬಿಟ್ಟು. ನೀವು ಈಗಾಗಲೇ ಕೆಲಸ ಮಾಡಿದ ತಿಂಗಳುಗಳ ಸಂಬಳವನ್ನೂ ಸೇರಿಸಿ.",
    "Over 60 or 80 changes the old regime only": "60 ಅಥವಾ 80 ಮೀರಿದರೆ ಹಳೆಯ ಪದ್ಧತಿ ಮಾತ್ರ ಬದಲಾಗುತ್ತದೆ",
    "Other income and deductions": "ಇತರ ಆದಾಯ ಮತ್ತು ಕಡಿತಗಳು",
    "Interest, rent after 30%, and so on": "ಬಡ್ಡಿ, 30% ಕಳೆದ ನಂತರದ ಬಾಡಿಗೆ, ಇತ್ಯಾದಿ",
    "Deductions in the old regime": "ಹಳೆಯ ಪದ್ಧತಿಯ ಕಡಿತಗಳು",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D ಮತ್ತು ಉಳಿದವು; ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ಪರಿಗಣಿಸುವುದಿಲ್ಲ",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D ಮತ್ತು ಉಳಿದವು (ಈಗ ಸೆಕ್ಷನ್ 123ರಿಂದ 154); ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ಪರಿಗಣಿಸುವುದಿಲ್ಲ",  # R62 section numbers: add-only
    "Work out your full and final settlement": "ನಿಮ್ಮ ಫುಲ್ ಅಂಡ್ ಫೈನಲ್ ಸೆಟಲ್‌ಮೆಂಟ್ ಲೆಕ್ಕ ಹಾಕಿ",
    "Leave encashment calculator": "ರಜೆ ನಗದೀಕರಣ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ನಿಮ್ಮ ಗ್ರಾಚ್ಯುಟಿ ನೋಡಲು ಸೇರಿದ ದಿನಾಂಕ ಮತ್ತು ಕೊನೆಯ ದಿನವನ್ನು ನಮೂದಿಸಿ.",
    "Enter the date you joined and your last working day.": "ಕೆಲಸಕ್ಕೆ ಸೇರಿದ ದಿನಾಂಕ ಮತ್ತು ನಿಮ್ಮ ಕೊನೆಯ ಕೆಲಸದ ದಿನವನ್ನು ನಮೂದಿಸಿ.",
    "Now enter your last working day to see your gratuity.": "ಈಗ ನಿಮ್ಮ ಗ್ರಾಚ್ಯುಟಿ ನೋಡಲು ಕೊನೆಯ ಕೆಲಸದ ದಿನವನ್ನು ನಮೂದಿಸಿ.",
    "Your last working day must be on or after the day you joined.": "ನಿಮ್ಮ ಕೊನೆಯ ಕೆಲಸದ ದಿನ ಸೇರಿದ ದಿನ ಅಥವಾ ಅದರ ನಂತರ ಇರಬೇಕು.",
    "Enter your monthly basic pay.": "ನಿಮ್ಮ ಮಾಸಿಕ ಮೂಲ ವೇತನವನ್ನು ನಮೂದಿಸಿ.",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "ಕೆಲಸದಲ್ಲಿದ್ದಾಗ ನಿಮಗೆ ಕೊಟ್ಟ ಗ್ರಾಚ್ಯುಟಿಯನ್ನು ‘ನಿಮಗೆ ನಿಜವಾಗಿ ಸಿಕ್ಕಿದ್ದು’ ಅಡಿಯಲ್ಲಿ ನಮೂದಿಸಿ.",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "ನಿಮಗೆ ಕೊಟ್ಟ ಗ್ರಾಚ್ಯುಟಿಯನ್ನು ನಮೂದಿಸಿ. ಸರ್ಕಾರಿ ಗ್ರಾಚ್ಯುಟಿ ನಿಮ್ಮ ಸೇವಾ ನಿಯಮಗಳ ಪ್ರಕಾರ ಇರುತ್ತದೆ, ಆದ್ದರಿಂದ ಈ ಪುಟ ಅದನ್ನು ಲೆಕ್ಕ ಹಾಕಲಾಗದು.",
    "Gratuity paid": "ಕೊಟ್ಟ ಗ್ರಾಚ್ಯುಟಿ", "Gratuity received": "ಕೊಟ್ಟ ಗ್ರಾಚ್ಯುಟಿ",
    "Tax-free": "ತೆರಿಗೆ-ಮುಕ್ತ", "Taxable": "ತೆರಿಗೆಗೆ ಒಳಪಡುವುದು", "Extra tax this year": "ಈ ವರ್ಷದ ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ", "You keep": "ನಿಮಗೆ ಉಳಿಯುವುದು",
    "Your service": "ನಿಮ್ಮ ಸೇವೆ", "Years counted": "ಎಣಿಸಿದ ವರ್ಷಗಳು",
    "A part year over six months counts as a full year": "ಆರು ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚಿನ ಅಪೂರ್ಣ ವರ್ಷ ಪೂರ್ತಿ ವರ್ಷ ಎಂದು ಎಣಿಕೆ",
    "Completed years only": "ಪೂರ್ಣಗೊಳಿಸಿದ ವರ್ಷಗಳು ಮಾತ್ರ",
    "Monthly wages": "ಮಾಸಿಕ ವೇತನ", "Average monthly salary": "ಸರಾಸರಿ ಮಾಸಿಕ ಸಂಬಳ",
    "Last 10 months’ basic and DA": "ಹಿಂದಿನ 10 ತಿಂಗಳ ಮೂಲ ವೇತನ ಮತ್ತು DA",
    "Gratuity by the formula": "ಸೂತ್ರದ ಪ್ರಕಾರ ಗ್ರಾಚ್ಯುಟಿ",
    "Ceiling": "ಗರಿಷ್ಠ ಮಿತಿ", "The legal ceiling is ₹20 lakh": "ಕಾನೂನಿನ ಗರಿಷ್ಠ ಮಿತಿ ₹20 ಲಕ್ಷ",
    "You have not qualified yet": "ನೀವು ಇನ್ನೂ ಅರ್ಹರಾಗಿಲ್ಲ",
    "As above": "ಮೇಲಿನಂತೆ", "The amount you entered": "ನೀವು ನಮೂದಿಸಿದ ಮೊತ್ತ", "As you entered it": "ನೀವು ನಮೂದಿಸಿದಂತೆ",
    "Limit for tax-free": "ತೆರಿಗೆ-ಮುಕ್ತ ಮಿತಿ", "₹20 lakh over your career": "ನಿಮ್ಮ ವೃತ್ತಿಜೀವನದಲ್ಲಿ ₹20 ಲಕ್ಷ",
    "Tax-free formula amount": "ತೆರಿಗೆ-ಮುಕ್ತ ಸೂತ್ರದ ಮೊತ್ತ",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × ಮೂಲ ವೇತನ ಮತ್ತು DA × ವರ್ಷಗಳು",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × ಸರಾಸರಿ ಸಂಬಳ × ಪೂರ್ಣಗೊಳಿಸಿದ ವರ್ಷಗಳು",
    "Tax-free part": "ತೆರಿಗೆ-ಮುಕ್ತ ಭಾಗ",
    "The least of the limit, the formula amount and the amount paid": "ಮಿತಿ, ಸೂತ್ರದ ಮೊತ್ತ ಮತ್ತು ಕೊಟ್ಟ ಮೊತ್ತಗಳಲ್ಲಿ ಕಡಿಮೆಯದು",
    "Taxable part": "ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಭಾಗ", "Added to your salary": "ನಿಮ್ಮ ಸಂಬಳಕ್ಕೆ ಸೇರಿಸಲಾಗಿದೆ",
    "Extra tax": "ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ",
    "Tax with the gratuity less tax without it, cess included": "ಗ್ರಾಚ್ಯುಟಿ ಸಹಿತ ತೆರಿಗೆ ಮೈನಸ್ ಅದಿಲ್ಲದ ತೆರಿಗೆ, ಸೆಸ್ ಸೇರಿ",
    "Your gratuity": "ನಿಮ್ಮ ಗ್ರಾಚ್ಯುಟಿ", "Tax-free part plus taxable part": "ತೆರಿಗೆ-ಮುಕ್ತ ಭಾಗ ಮತ್ತು ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಭಾಗ ಸೇರಿ",
    "No gratuity is due yet": "ಇನ್ನೂ ಯಾವುದೇ ಗ್ರಾಚ್ಯುಟಿ ಬರಬೇಕಿಲ್ಲ",
    "Government employees pay no tax on gratuity, under both regimes.": "ಸರ್ಕಾರಿ ನೌಕರರು ಗ್ರಾಚ್ಯುಟಿ ಮೇಲೆ ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ತೆರಿಗೆ ಕಟ್ಟುವುದಿಲ್ಲ.",
    "Tax on it": "ಅದರ ಮೇಲಿನ ತೆರಿಗೆ", "All of it for government staff": "ಸರ್ಕಾರಿ ನೌಕರರಿಗೆ ಪೂರ್ತಿ",
    "None while you are still in the job": "ಕೆಲಸದಲ್ಲಿರುವವರೆಗೆ ಏನೂ ಇಲ್ಲ", "All of it, added to your salary": "ಪೂರ್ತಿ, ನಿಮ್ಮ ಸಂಬಳಕ್ಕೆ ಸೇರಿಸಲಾಗಿದೆ",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“ಕೆಲಸದಲ್ಲಿರುವಾಗ ಕೊಟ್ಟ ಗ್ರಾಚ್ಯುಟಿಗೆ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ.” ಆದ್ದರಿಂದ ಪೂರ್ತಿ ಮೊತ್ತಕ್ಕೆ ಸಂಬಳದಂತೆ ತೆರಿಗೆ.",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>ಇನ್ನೂ ಕೆಲಸದಲ್ಲಿದ್ದೀರಿ.</b> ಐದು ವರ್ಷಗಳ ಅರ್ಹತಾ ಸೇವೆ, 15 ದಿನಗಳ ಸೂತ್ರ ಮತ್ತು ₹20 ಲಕ್ಷದ ಮಿತಿ ಕೆಲಸ ಬಿಡುವಾಗಿನ ಗ್ರಾಚ್ಯುಟಿಗೆ ಅನ್ವಯಿಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಇಲ್ಲಿ ಬಳಸಿಲ್ಲ.",
    "Still in the job.": "ಇನ್ನೂ ಕೆಲಸದಲ್ಲಿದ್ದೀರಿ.",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "ಐದು ವರ್ಷಗಳ ಅರ್ಹತಾ ಸೇವೆ, 15 ದಿನಗಳ ಸೂತ್ರ ಮತ್ತು ₹20 ಲಕ್ಷದ ಮಿತಿ ಕೆಲಸ ಬಿಡುವಾಗಿನ ಗ್ರಾಚ್ಯುಟಿಗೆ ಅನ್ವಯಿಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಇಲ್ಲಿ ಬಳಸಿಲ್ಲ.",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>ನಿಗದಿತ ಅವಧಿಯ ಒಪ್ಪಂದ.</b> ಸಾಮಾಜಿಕ ಭದ್ರತಾ ಸಂಹಿತೆಯ ಪ್ರಕಾರ ಒಂದು ವರ್ಷದ ನಂತರ ನಿಮ್ಮ ಸೇವೆಯ ಅನುಪಾತದಲ್ಲಿ ಗ್ರಾಚ್ಯುಟಿ ಬರಬೇಕು.",
    "Fixed-term contract.": "ನಿಗದಿತ ಅವಧಿಯ ಒಪ್ಪಂದ.",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "ಸಾಮಾಜಿಕ ಭದ್ರತಾ ಸಂಹಿತೆಯ ಪ್ರಕಾರ ಒಂದು ವರ್ಷದ ನಂತರ ನಿಮ್ಮ ಸೇವೆಯ ಅನುಪಾತದಲ್ಲಿ ಗ್ರಾಚ್ಯುಟಿ ಬರಬೇಕು.",
    "The 50% rule.": "50% ನಿಯಮ.", "Ceiling.": "ಗರಿಷ್ಠ ಮಿತಿ.",
    "less than a day": "ಒಂದು ದಿನಕ್ಕಿಂತ ಕಡಿಮೆ",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 ವರ್ಷ"),
    (r"^(\d+) days?$", "$1 ದಿನ"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1ರಿಂದ $2ರವರೆಗೆ, ಕೊನೆಯ ದಿನ ಸೇರಿ"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "ತಿಂಗಳ ವೇತನ × 15 ÷ 26 × $1 ವರ್ಷ"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "ಸರಾಸರಿ ಮಾಸಿಕ ಸಂಬಳ × 15 ÷ 30 × $1 ಪೂರ್ಣಗೊಳಿಸಿದ ವರ್ಷ"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "ಮೂಲ ವೇತನ ಮತ್ತು DA $1 ನಿಮ್ಮ ಒಟ್ಟು ಸಂಬಳದ ಅರ್ಧಕ್ಕಿಂತ ಕಡಿಮೆ, ಆದ್ದರಿಂದ ವೇತನ $2ರ 50%"),
    (r"^You need (\d+) years of service for this kind of exit$", "ಈ ರೀತಿ ಸೇವೆ ಮುಗಿದರೆ $1 ವರ್ಷದ ಸೇವೆ ಬೇಕು"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "ವೃತ್ತಿಜೀವನದಲ್ಲಿ ₹20 ಲಕ್ಷ, ಹಿಂದೆ ಬಳಸಿದ $1 ಕಳೆದು"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "ನಿಮ್ಮ ಗ್ರಾಚ್ಯುಟಿ: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "ಈ ಗ್ರಾಚ್ಯುಟಿಯ ಪೂರ್ತಿ $1$2$3 ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "ನಿಮ್ಮ $1$2$3 ಗ್ರಾಚ್ಯುಟಿ ಪೂರ್ತಿ ತೆರಿಗೆ-ಮುಕ್ತ"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "ಕೆಲಸದಲ್ಲಿರುವಾಗ ಕೊಟ್ಟ ಗ್ರಾಚ್ಯುಟಿಗೆ ತೆರಿಗೆ-ಮುಕ್ತ ಭಾಗ ಇಲ್ಲ. ಇದು ನಿಮ್ಮ ಸಂಬಳಕ್ಕೆ ಸೇರುತ್ತದೆ, ಮತ್ತು ಇದರ ಮೇಲೆ ಸುಮಾರು $1 ತೆರಿಗೆ ಬೀಳುತ್ತದೆ."),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 ತೆರಿಗೆ-ಮುಕ್ತ ಮತ್ತು $2ಕ್ಕೆ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ, ಸುಮಾರು $3. ಎಣಿಸಿದ ಸೇವೆ: $4."),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "ಪೂರ್ತಿ ತೆರಿಗೆ-ಮುಕ್ತ. ಎಣಿಸಿದ ಸೇವೆ: $1."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "ನಿಮ್ಮ ಸೇವೆ $1, ಮತ್ತು ಈ ರೀತಿ ಸೇವೆ ಮುಗಿದರೆ $2 ವರ್ಷ ಬೇಕು. ಕೊನೆಯ ದಿನದವರೆಗೆ ಸೂತ್ರದ ಪ್ರಕಾರ $3 ಆಗುತ್ತಿತ್ತು. ನೀವು ಹತ್ತಿರದಲ್ಲಿದ್ದೀರಿ; ನಿಮ್ಮ ಸೇವೆಯನ್ನು ಐದು ವರ್ಷ ಎಂದು ಎಣಿಸುತ್ತಾರೆಯೇ ಎಂದು HR ಅವರನ್ನು ಕೇಳಿ."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "ನಿಮ್ಮ ಸೇವೆ $1, ಮತ್ತು ಈ ರೀತಿ ಸೇವೆ ಮುಗಿದರೆ $2 ವರ್ಷ ಬೇಕು. ಕೊನೆಯ ದಿನದವರೆಗೆ ಸೂತ್ರದ ಪ್ರಕಾರ $3 ಆಗುತ್ತಿತ್ತು."),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ತೆರಿಗೆ ಎಂದರೆ ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಭಾಗ ಸಹಿತ ಮತ್ತು ರಹಿತ ನಿಮ್ಮ $1ರ ತೆರಿಗೆಯ ವ್ಯತ್ಯಾಸ, $2 ಪದ್ಧತಿಯ ದರಗಳಲ್ಲಿ. " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ತೆರಿಗೆ ಎಂದರೆ ಇದು ಸಹಿತ ಮತ್ತು ರಹಿತ ನಿಮ್ಮ $1ರ ತೆರಿಗೆಯ ವ್ಯತ್ಯಾಸ, $2 ಪದ್ಧತಿಯ ದರಗಳಲ್ಲಿ. " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% ನಿಯಮ.</b> ನಿಮ್ಮ ಮೂಲ ವೇತನ ಮತ್ತು DA ಒಟ್ಟು ಸಂಬಳದ ಅರ್ಧಕ್ಕಿಂತ ಕಡಿಮೆ, ಆದ್ದರಿಂದ ಕಾರ್ಮಿಕ ಸಂಹಿತೆಗಳು ನಿಮ್ಮ ವೇತನವನ್ನು $1ಕ್ಕೆ ಏರಿಸುತ್ತವೆ. ಆದರೂ ತೆರಿಗೆ-ಮುಕ್ತ ಭಾಗವನ್ನು ಮೂಲ ವೇತನ ಮತ್ತು DA ($2) ಮಾತ್ರ ಬಳಸಿ ಎಣಿಸಲಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಗ್ರಾಚ್ಯುಟಿಯ $3 ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ."),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "ನಿಮ್ಮ ಮೂಲ ವೇತನ ಮತ್ತು DA ಒಟ್ಟು ಸಂಬಳದ ಅರ್ಧಕ್ಕಿಂತ ಕಡಿಮೆ, ಆದ್ದರಿಂದ ಕಾರ್ಮಿಕ ಸಂಹಿತೆಗಳು ನಿಮ್ಮ ವೇತನವನ್ನು $1ಕ್ಕೆ ಏರಿಸುತ್ತವೆ. ಆದರೂ ತೆರಿಗೆ-ಮುಕ್ತ ಭಾಗವನ್ನು ಮೂಲ ವೇತನ ಮತ್ತು DA ($2) ಮಾತ್ರ ಬಳಸಿ ಎಣಿಸಲಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಗ್ರಾಚ್ಯುಟಿಯ $3 ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ."),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>ಗರಿಷ್ಠ ಮಿತಿ.</b> ಸೂತ್ರದ ಪ್ರಕಾರ $1 ಆಗುತ್ತದೆ, ಆದರೆ ಕಾನೂನಿನಲ್ಲಿ ಗ್ರಾಚ್ಯುಟಿ ₹20 ಲಕ್ಷಕ್ಕೆ ಸೀಮಿತ. ಉದ್ಯೋಗದಾತ ಅದಕ್ಕಿಂತ ಹೆಚ್ಚು ಕೊಟ್ಟರೆ ಅದು ಅವರ ಇಚ್ಛೆ, ಮತ್ತು ಅದಕ್ಕೆ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ."),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "ಸೂತ್ರದ ಪ್ರಕಾರ $1 ಆಗುತ್ತದೆ, ಆದರೆ ಕಾನೂನಿನಲ್ಲಿ ಗ್ರಾಚ್ಯುಟಿ ₹20 ಲಕ್ಷಕ್ಕೆ ಸೀಮಿತ. ಉದ್ಯೋಗದಾತ ಅದಕ್ಕಿಂತ ಹೆಚ್ಚು ಕೊಟ್ಟರೆ ಅದು ಅವರ ಇಚ್ಛೆ, ಮತ್ತು ಅದಕ್ಕೆ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ."),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "ನನ್ನ ಗ್ರಾಚ್ಯುಟಿ $1 ಆಗುತ್ತದೆ, ಅದರಲ್ಲಿ $2 ತೆರಿಗೆ-ಮುಕ್ತ."),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "ಕೆಲಸದಲ್ಲಿರುವಾಗ ಸಿಕ್ಕ ನನ್ನ ಗ್ರಾಚ್ಯುಟಿ $1, ಪೂರ್ತಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>ಒಂದು ವರ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ ಇದ್ದರೆ ವಿಷಯ ಇತ್ಯರ್ಥವಾಗಿಲ್ಲ.</b> ನಿಗದಿತ ಅವಧಿ ಮುಗಿದಾಗ ಸೆಕ್ಷನ್ 53 ಐದು ವರ್ಷದ ಷರತ್ತನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ ಮತ್ತು ಒಂದು ವರ್ಷದ ಕನಿಷ್ಠ ಅವಧಿಯನ್ನು ಹೇಳುವುದಿಲ್ಲ. ಆದರೆ ಗ್ರಾಚ್ಯುಟಿ “ಒಂದು ವರ್ಷದ ನಿರಂತರ ಸೇವೆಯ ನಂತರ” ಶುರುವಾಗುತ್ತದೆ ಎಂದು ಸರ್ಕಾರದ ಪತ್ರಿಕಾ ಟಿಪ್ಪಣಿಗಳು ಹೇಳುತ್ತವೆ. ಉದ್ಯೋಗದಾತರು ನಿರಾಕರಿಸಬಹುದು; ಕಾರಣವನ್ನು ಬರಹದಲ್ಲಿ ಕೇಳಿ.",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "ಇದು ಕೊನೆಯ ದಿನಾಂಕದವರೆಗೆ ನಡೆದ ಲಿಖಿತ ಒಪ್ಪಂದಕ್ಕೆ. ನೀವು ಮೊದಲೇ ರಾಜೀನಾಮೆ ಕೊಟ್ಟಿದ್ದರೆ, ಐದು ವರ್ಷದ ಷರತ್ತು ಇನ್ನೂ ಅನ್ವಯಿಸಬಹುದು.",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "ಅಪೂರ್ಣ ವರ್ಷವನ್ನು ಹೇಗೆ ಎಣಿಸಬೇಕು ಎಂದು ಸಂಹಿತೆ ಸ್ಪಷ್ಟವಾಗಿ ಹೇಳುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಇದನ್ನು ಅಂದಾಜು ಎಂದು ಪರಿಗಣಿಸಿ. ಈ ಪುಟದಲ್ಲಿ ತೋರಿಸಿದ ತೆರಿಗೆ ಮುಖ್ಯ ಫಲಿತಾಂಶದ ಮೇಲೆ, ಈ ಅಂಕಿಯ ಮೇಲೆ ಅಲ್ಲ.",
    "Contract ended, death, still working, government job":
        "ಒಪ್ಪಂದ ಮುಗಿದಿದೆ, ಮರಣ, ಇನ್ನೂ ಕೆಲಸದಲ್ಲಿದ್ದೇನೆ, ಸರ್ಕಾರಿ ಕೆಲಸ",
    "DA and total pay. Can raise your gratuity":
        "DA ಮತ್ತು ಒಟ್ಟು ಸಂಬಳ. ಇದರಿಂದ ಗ್ರಾಚ್ಯುಟಿ ಹೆಚ್ಚಾಗಬಹುದು",
    "Salary, regime and age":
        "ಸಂಬಳ, ಪದ್ಧತಿ ಮತ್ತು ವಯಸ್ಸು",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "ಒಂದು ವರ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ ಇದ್ದರೆ ವಿಷಯ ಇತ್ಯರ್ಥವಾಗಿಲ್ಲ. ನಿಗದಿತ ಅವಧಿ ಮುಗಿದಾಗ ಸೆಕ್ಷನ್ 53 ಐದು ವರ್ಷದ ಷರತ್ತನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ ಮತ್ತು ಒಂದು ವರ್ಷದ ಕನಿಷ್ಠ ಅವಧಿಯನ್ನು ಹೇಳುವುದಿಲ್ಲ. ಆದರೆ ಗ್ರಾಚ್ಯುಟಿ “ಒಂದು ವರ್ಷದ ನಿರಂತರ ಸೇವೆಯ ನಂತರ” ಶುರುವಾಗುತ್ತದೆ ಎಂದು ಸರ್ಕಾರದ ಪತ್ರಿಕಾ ಟಿಪ್ಪಣಿಗಳು ಹೇಳುತ್ತವೆ. ಉದ್ಯೋಗದಾತರು ನಿರಾಕರಿಸಬಹುದು; ಕಾರಣವನ್ನು ಬರಹದಲ್ಲಿ ಕೇಳಿ.",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "ಸೇವೆಯ ನಿಖರ ಅವಧಿಯ ಪ್ರಕಾರ: ಸುಮಾರು $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ನಿಗದಿತ ಅವಧಿಯ ಒಪ್ಪಂದಕ್ಕೆ ಗ್ರಾಚ್ಯುಟಿಯನ್ನು “ಅನುಪಾತದ ಆಧಾರದ ಮೇಲೆ” ಕೊಡಬೇಕು ಎಂದು ಸಾಮಾಜಿಕ ಭದ್ರತಾ ಸಂಹಿತೆ, 2020 ಹೇಳುತ್ತದೆ: ನೀವು ಕೆಲಸ ಮಾಡಿದ ಸಮಯಕ್ಕೆ ತಕ್ಕಂತೆ. ನಿಖರವಾಗಿ $1 ಎಣಿಸಿದರೆ: $2 × 15 ÷ 26 × $3 ವರ್ಷ = $4$5."),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ಉದ್ಯೋಗಿ ಮೃತಪಟ್ಟಿದ್ದರೆ, ಗ್ರಾಚ್ಯುಟಿಯನ್ನು “ಅನುಪಾತದ ಆಧಾರದ ಮೇಲೆ” ಕೊಡಬೇಕು ಎಂದು ಸಾಮಾಜಿಕ ಭದ್ರತಾ ಸಂಹಿತೆ, 2020 ಹೇಳುತ್ತದೆ: ಕೆಲಸ ಮಾಡಿದ ಸಮಯಕ್ಕೆ ತಕ್ಕಂತೆ. ಅಂಗವೈಕಲ್ಯಕ್ಕೆ ಅದು ಹೀಗೆ ಹೇಳುವುದಿಲ್ಲ. ನಿಖರವಾಗಿ $1 ಎಣಿಸಿದರೆ: $2 × 15 ÷ 26 × $3 ವರ್ಷ = $4$5."),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", $1ರ ಗರಿಷ್ಠ ಮಿತಿಗೆ ಸೀಮಿತ"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "ಈ ಪುಟದ ಮುಖ್ಯ ಫಲಿತಾಂಶ $1 ತೋರಿಸುತ್ತದೆ, ಏಕೆಂದರೆ ಅದು ಪೂರ್ಣ ವರ್ಷಗಳನ್ನು ಮಾತ್ರ ಎಣಿಸುತ್ತದೆ."),
]
