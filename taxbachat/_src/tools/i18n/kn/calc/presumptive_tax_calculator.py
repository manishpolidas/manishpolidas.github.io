"""Kannada page hi/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ಅಂದಾಜು ತೆರಿಗೆ (presumptive tax) ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"ಅಂದಾಜು ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್: 44AD, 44ADA, 44AE, ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ಸಣ್ಣ ವ್ಯಾಪಾರ, ವೃತ್ತಿ ಅಥವಾ ಸರಕು ವಾಹನಗಳ ಸ್ವೀಕೃತಿಗಳನ್ನು ನಮೂದಿಸಿ: 44AD, 44ADA ಅಥವಾ 44AE ಅಡಿಯಲ್ಲಿ ಪರಿಗಣಿಸುವ ಲಾಭ, ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ತೆರಿಗೆ ಮತ್ತು ನಿಜವಾದ ಲಾಭದೊಂದಿಗೆ ಹೋಲಿಕೆ.",
    blurb="44AD, 44ADA ಅಥವಾ 44AE ಅಡಿಯಲ್ಲಿ ಪರಿಗಣಿಸುವ ಲಾಭ ಮತ್ತು ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ತೆರಿಗೆ.",
    h1="ಅಂದಾಜು ತೆರಿಗೆ (presumptive tax) ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ಸಣ್ಣ ವ್ಯಾಪಾರಿಗಳು, ಪಟ್ಟಿಯಲ್ಲಿರುವ ವೃತ್ತಿಪರರು ಮತ್ತು 10ರವರೆಗೆ ಸರಕು ವಾಹನಗಳ ಮಾಲೀಕರು ಲೆಕ್ಕಪುಸ್ತಕ ಇಡುವ ಬದಲು ತಮ್ಮ ಸ್ವೀಕೃತಿಗಳ ನಿಗದಿತ ಭಾಗದ ಮೇಲೆ ತೆರಿಗೆ ಕಟ್ಟಬಹುದು. ನಿಮ್ಮ ಸ್ವೀಕೃತಿಗಳನ್ನು ನಮೂದಿಸಿ, ಕಾನೂನು ಎಷ್ಟು ಲಾಭ ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ, ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ನಿಮ್ಮ ತೆರಿಗೆ ಎಷ್ಟು, ಮತ್ತು ನಿಜವಾದ ಲಾಭ ಘೋಷಿಸಿದರೆ ಕಡಿಮೆ ತೆರಿಗೆ ಬೀಳುತ್ತದೆಯೇ ಎಂದು ನೋಡಿ.",
    small=f"ಒಬ್ಬ ವ್ಯಕ್ತಿಗಾಗಿ (individual), ತೆರಿಗೆ ವರ್ಷ {Y}ರ ಸ್ವೀಕೃತಿಗಳೊಂದಿಗೆ. ವ್ಯಾಪಾರದ ನಷ್ಟವನ್ನು ಸಂಬಳದಿಂದ ಕಳೆದಿಲ್ಲ. " + SHORT,
    secs=[("ಅಂದಾಜು ತೆರಿಗೆ ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ", [
        "ಲೆಕ್ಕಪುಸ್ತಕದಿಂದ ಲಾಭ ಲೆಕ್ಕ ಹಾಕುವ ಬದಲು ನೀವು ಸ್ವೀಕೃತಿಗಳ ನಿಗದಿತ ಭಾಗವನ್ನು ಲಾಭವೆಂದು ಘೋಷಿಸುತ್ತೀರಿ: ವ್ಯಾಪಾರದಲ್ಲಿ 6% ಅಥವಾ 8%, ವೃತ್ತಿಯಲ್ಲಿ 50%, ಅಥವಾ ಪ್ರತಿ ಸರಕು ವಾಹನಕ್ಕೆ ಪ್ರತಿ ತಿಂಗಳು ನಿಗದಿತ ಮೊತ್ತ. ಖರ್ಚು ಮತ್ತು ಸವಕಳಿ (depreciation) ಈಗಾಗಲೇ ಪರಿಗಣಿಸಲ್ಪಟ್ಟಿವೆ.",
        "ವ್ಯಾಪಾರ: ಬ್ಯಾಂಕ್, UPI ಅಥವಾ ಕಾರ್ಡ್ ಮೂಲಕ ಬಂದ ಮೊತ್ತದ 6% ಮತ್ತು ಉಳಿದದ್ದರ (ನಗದು) 8%. ಮಿತಿ ₹2 ಕೋಟಿ, ಅಥವಾ ನಗದು 5% ಅಥವಾ ಕಡಿಮೆ ಇದ್ದರೆ ₹3 ಕೋಟಿ.",
        "ವೃತ್ತಿ (ವೈದ್ಯರು, ವಕೀಲರು, ಎಂಜಿನಿಯರ್‌ಗಳು, ಆರ್ಕಿಟೆಕ್ಟ್‌ಗಳು, ಅಕೌಂಟೆಂಟ್‌ಗಳು ಇತ್ಯಾದಿ): ಸ್ವೀಕೃತಿಗಳ 50%. ಮಿತಿ ₹50 ಲಕ್ಷ, ಅಥವಾ ನಗದು 5% ಅಥವಾ ಕಡಿಮೆ ಇದ್ದರೆ ₹75 ಲಕ್ಷ.",
        "ಸರಕು ವಾಹನಗಳು: 12,000 ಕೆಜಿಗಿಂತ ಭಾರದ ವಾಹನಕ್ಕೆ ಪ್ರತಿ ಟನ್‌ಗೆ ಪ್ರತಿ ತಿಂಗಳು ₹1,000, ಉಳಿದ ಪ್ರತಿ ವಾಹನಕ್ಕೆ ಪ್ರತಿ ತಿಂಗಳು ₹7,500. ವರ್ಷದಲ್ಲಿ ಯಾವಾಗಲೂ 10ಕ್ಕಿಂತ ಹೆಚ್ಚು ಇರಬಾರದು.",
        "ಈ ಲಾಭ ನಿಮ್ಮ ಸಂಬಳ ಮತ್ತು ಇತರ ಆದಾಯಕ್ಕೆ ಸೇರಿ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ. ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರಲ್ಲಿ ಮೂರೂ ಯೋಜನೆಗಳು ಈಗ ಸೆಕ್ಷನ್ 58ರಲ್ಲಿವೆ."]),
          ("ಗಮನದಲ್ಲಿಡಿ", [
        "ವ್ಯಾಪಾರ ಅಥವಾ ವೃತ್ತಿಯ ಮೇಲೆ ಅಂದಾಜು ತೆರಿಗೆ ಕಟ್ಟುವವರು ಪೂರ್ತಿ ಮುಂಗಡ ತೆರಿಗೆಯನ್ನು 15 ಮಾರ್ಚ್ 2027ರೊಳಗೆ ಒಂದೇ ಸಲ ಕಟ್ಟಬಹುದು; ಸರಕು ವಾಹನಗಳವರು ನಾಲ್ಕು ಕಂತುಗಳಲ್ಲಿ ಕಟ್ಟುತ್ತಾರೆ.",
        "ಪರಿಗಣಿಸಿದ ಲಾಭಕ್ಕಿಂತ ಕಡಿಮೆ ಘೋಷಿಸಿ, ಒಟ್ಟು ಆದಾಯ ಮೂಲ ವಿನಾಯಿತಿ ಮಿತಿಗಿಂತ ಹೆಚ್ಚಿದ್ದರೆ, ಲೆಕ್ಕಪುಸ್ತಕ ಮತ್ತು ತೆರಿಗೆ ಆಡಿಟ್ (tax audit) ಕಡ್ಡಾಯ (ಸೆಕ್ಷನ್ 58(3)).",
        "ವ್ಯಾಪಾರ ಆದಾಯ ಇದ್ದರೆ, ಸಮಯಕ್ಕೆ ಸಲ್ಲಿಸಿದ ರಿಟರ್ನ್‌ನಲ್ಲಿ ಹಳೆಯದನ್ನು ಆರಿಸದಿದ್ದರೆ ನೀವು ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿರುತ್ತೀರಿ; ಹೊಸದಕ್ಕೆ ಮರಳುವುದು ಒಮ್ಮೆ ಮಾತ್ರ ಸಾಧ್ಯ.",
        "ಅನಿವಾಸಿಗಳು (non-resident) ವ್ಯಾಪಾರ ಮತ್ತು ವೃತ್ತಿಯ ಯೋಜನೆಯನ್ನು ಬಳಸಲಾಗದು; LLP ಮತ್ತು ಕಂಪನಿಗಳೂ ಬಳಸಲಾಗದು."])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "ಪರಿಗಣಿಸಿದ ಲಾಭ", "your actual profit": "ನಿಮ್ಮ ನಿಜವಾದ ಲಾಭ",
    "not change your tax": "ನಿಮ್ಮ ತೆರಿಗೆ ಬದಲಾಗುವುದಿಲ್ಲ", "5% or less": "5% ಅಥವಾ ಕಡಿಮೆ", "more than 5%": "5%ಕ್ಕಿಂತ ಹೆಚ್ಚು",
    "business": "ವ್ಯಾಪಾರ", "profession": "ವೃತ್ತಿಯ", "goods vehicles": "ಸರಕು ವಾಹನಗಳ", ", salary": ", ಸಂಬಳ", ", other income": ", ಇತರ ಆದಾಯ",
}

E = {
    # shared by the three pages
    "Tax with cess": "ಸೆಸ್ ಸಹಿತ ತೆರಿಗೆ", "new regime": "ಹೊಸ ಪದ್ಧತಿ", "old regime": "ಹಳೆಯ ಪದ್ಧತಿ",
    "Step": "ಹಂತ", "How": "ಹೇಗೆ", "Share": "ಪಾಲು", "All of it": "ಪೂರ್ತಿ", "Advance tax": "ಮುಂಗಡ ತೆರಿಗೆ",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "ನಿಮ್ಮ ಕೆಲಸ", "What you do": "ನೀವು ಏನು ಮಾಡುತ್ತೀರಿ",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "ವೃತ್ತಿ: ವೈದ್ಯರು, ವಕೀಲರು, ಎಂಜಿನಿಯರ್‌ಗಳು, ಆರ್ಕಿಟೆಕ್ಟ್‌ಗಳು, ಅಕೌಂಟೆಂಟ್‌ಗಳು, ತಾಂತ್ರಿಕ ಸಲಹೆಗಾರರು, ಒಳಾಂಗಣ ವಿನ್ಯಾಸಕರು, IT ವೃತ್ತಿಪರರು, ಚಲನಚಿತ್ರ ಕಲಾವಿದರು, ಕಂಪನಿ ಕಾರ್ಯದರ್ಶಿಗಳು",
    "Business": "ವ್ಯಾಪಾರ", "Profession": "ವೃತ್ತಿ", "Vehicles": "ವಾಹನಗಳು",
    "Receipts for tax year 2026-27": "ತೆರಿಗೆ ವರ್ಷ 2026-27ರ ಸ್ವೀಕೃತಿಗಳು",
    "Received by bank, UPI or card": "ಬ್ಯಾಂಕ್, UPI ಅಥವಾ ಕಾರ್ಡ್ ಮೂಲಕ ಬಂದದ್ದು",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "ಬ್ಯಾಂಕ್ ವರ್ಗಾವಣೆ, UPI, ಕಾರ್ಡ್ ಮತ್ತು ಅಕೌಂಟ್-ಪೇಯೀ ಚೆಕ್‌ಗಳು, ವರ್ಷದಲ್ಲಿ ಅಥವಾ ರಿಟರ್ನ್‌ನ ಕೊನೆಯ ದಿನಾಂಕದೊಳಗೆ ಬಂದವು",
    "Received in cash": "ನಗದಾಗಿ ಬಂದದ್ದು",
    "Cash, and cheques or drafts that aren’t account payee": "ನಗದು, ಮತ್ತು ಅಕೌಂಟ್-ಪೇಯೀ ಅಲ್ಲದ ಚೆಕ್ ಅಥವಾ ಡ್ರಾಫ್ಟ್‌ಗಳು",
    "Your goods vehicles": "ನಿಮ್ಮ ಸರಕು ವಾಹನಗಳು",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ನೀವು ಹೊಂದಿರುವ, ಬಾಡಿಗೆಗೆ ಅಥವಾ ಗುತ್ತಿಗೆಗೆ ಕೊಡುವ ಟ್ರಕ್‌ಗಳು, ಟೆಂಪೋಗಳು ಮತ್ತು ಇತರ ಸರಕು ವಾಹನಗಳು. ಟ್ಯಾಕ್ಸಿ ಅಥವಾ ಬಸ್ ಅಲ್ಲ.",
    "Vehicle": "ವಾಹನ", "Type": "ಬಗೆ", "Weight": "ತೂಕ", "Profit taken": "ಪರಿಗಣಿಸಿದ ಲಾಭ",
    "Gross vehicle weight on the registration certificate": "ನೋಂದಣಿ ಪ್ರಮಾಣಪತ್ರದಲ್ಲಿನ ಒಟ್ಟು ವಾಹನ ತೂಕ",
    "Over 12,000 kg": "12,000 ಕೆಜಿಗಿಂತ ಹೆಚ್ಚು", "12,000 kg or less": "12,000 ಕೆಜಿ ಅಥವಾ ಕಡಿಮೆ",
    "Gross vehicle weight in tonnes": "ಒಟ್ಟು ವಾಹನ ತೂಕ ಟನ್‌ಗಳಲ್ಲಿ",
    "Heavy vehicles only, for example 16.2": "ಭಾರೀ ವಾಹನಗಳಿಗೆ ಮಾತ್ರ, ಉದಾಹರಣೆಗೆ 16.2",
    "Months you owned it in 2026-27": "2026-27ರಲ್ಲಿ ನಿಮ್ಮ ಬಳಿ ಇದ್ದ ತಿಂಗಳುಗಳು",
    "A part of a month counts as a whole month": "ತಿಂಗಳ ಒಂದು ಭಾಗವನ್ನೂ ಪೂರ್ತಿ ತಿಂಗಳು ಎಂದು ಎಣಿಸಲಾಗುತ್ತದೆ",
    "Add a vehicle": "ವಾಹನ ಸೇರಿಸಿ",
    "Your actual profit": "ನಿಮ್ಮ ನಿಜವಾದ ಲಾಭ",
    "Profit from your books, if you keep them": "ನೀವು ಲೆಕ್ಕಪುಸ್ತಕ ಇಟ್ಟಿದ್ದರೆ, ಅದರಿಂದ ಲಾಭ",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "ಸ್ವೀಕೃತಿಗಳಿಂದ ನಿಜವಾದ ವ್ಯಾಪಾರ ಖರ್ಚು ಕಳೆದು. ನಷ್ಟ ಋಣ ಸಂಖ್ಯೆ. ಗೊತ್ತಿಲ್ಲದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ",
    "Your other income, deductions and tax paid": "ನಿಮ್ಮ ಇತರ ಆದಾಯ, ಕಡಿತಗಳು ಮತ್ತು ಕಟ್ಟಿದ ತೆರಿಗೆ",
    "Salary for the year": "ವರ್ಷದ ಸಂಬಳ",
    "Gross salary, before the standard deduction": "ಒಟ್ಟು ಸಂಬಳ, ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್‌ಗೆ ಮೊದಲು",
    "Interest, rent after its 30% deduction, and the rest": "ಬಡ್ಡಿ, 30% ಕಡಿತದ ನಂತರದ ಬಾಡಿಗೆ, ಮತ್ತು ಉಳಿದವು",
    "Deductions, old regime only": "ಕಡಿತಗಳು, ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಮಾತ್ರ",
    "80C, 80D and the rest": "80C, 80D ಮತ್ತು ಉಳಿದವು",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D ಮತ್ತು ಉಳಿದವು (ಈಗ ಸೆಕ್ಷನ್ 123ರಿಂದ 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "ಈಗಾಗಲೇ ಕಟ್ಟಿದ TDS ಮತ್ತು ಮುಂಗಡ ತೆರಿಗೆ",
    "From your AIS or Form 26AS": "ನಿಮ್ಮ AIS ಅಥವಾ Form 26ASನಿಂದ",
    "Do you need a tax audit?": "ನಿಮಗೆ ತೆರಿಗೆ ಆಡಿಟ್ ಬೇಕೇ?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "ಪ್ರತಿ ಸರಕು ವಾಹನವನ್ನು ಸೇರಿಸಿ: ಅದರ ಬಗೆ, ತೂಕ ಮತ್ತು 2026-27ರಲ್ಲಿ ನಿಮ್ಮ ಬಳಿ ಇದ್ದ ತಿಂಗಳುಗಳು.",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27ರ ನಿಮ್ಮ ವಹಿವಾಟನ್ನು ನಮೂದಿಸಿ: ಬ್ಯಾಂಕ್, UPI ಅಥವಾ ಕಾರ್ಡ್ ಮೂಲಕ ಮತ್ತು ನಗದಾಗಿ ಬಂದದ್ದು.",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27ರ ನಿಮ್ಮ ಶುಲ್ಕದ ಆದಾಯವನ್ನು ನಮೂದಿಸಿ: ಬ್ಯಾಂಕ್, UPI ಅಥವಾ ಕಾರ್ಡ್ ಮೂಲಕ ಮತ್ತು ನಗದಾಗಿ ಬಂದದ್ದು.",
    "Limit for presumptive tax": "ಅಂದಾಜು ತೆರಿಗೆ: ಮಿತಿ", "Presumptive profit": "ಪರಿಗಣಿಸಿದ ಲಾಭ", "No turnover limit for goods vehicles": "ಸರಕು ವಾಹನಗಳಿಗೆ ವಹಿವಾಟಿನ ಮಿತಿ ಇಲ್ಲ",
    "Up to 12 tonnes": "12 ಟನ್‌ವರೆಗೆ", "Up to 10 vehicles at any time.": "ಯಾವ ಸಮಯದಲ್ಲೂ 10 ವಾಹನಗಳವರೆಗೆ.",
    "Not a heavy vehicle.": "ಭಾರೀ ವಾಹನ ಅಲ್ಲ.",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 ಟನ್ ಅಥವಾ ಕಡಿಮೆ ಒಟ್ಟು ತೂಕದ ವಾಹನವನ್ನು ತಿಂಗಳಿಗೆ ₹7,500 ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಅದನ್ನೇ ಬಳಸಲಾಗಿದೆ.",
    "A year has 12 months, so months above 12 are left out.": "ವರ್ಷದಲ್ಲಿ 12 ತಿಂಗಳು, ಆದ್ದರಿಂದ 12ಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ತಿಂಗಳುಗಳನ್ನು ಬಿಡಲಾಗಿದೆ.",
    "Turnover": "ವಹಿವಾಟು", "Gross receipts": "ಒಟ್ಟು ಸ್ವೀಕೃತಿಗಳು",
    "6% of what came in by bank, UPI or card": "ಬ್ಯಾಂಕ್, UPI ಅಥವಾ ಕಾರ್ಡ್ ಮೂಲಕ ಬಂದದ್ದರ 6%",
    "8% of what came in cash": "ನಗದಾಗಿ ಬಂದದ್ದರ 8%", "The two added together": "ಎರಡೂ ಸೇರಿ",
    "Presumptive tax isn’t open to you": "ಅಂದಾಜು ತೆರಿಗೆ ನಿಮಗೆ ಲಭ್ಯವಿಲ್ಲ",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "ವ್ಯಾಪಾರ ಅಥವಾ ವೃತ್ತಿಯ ಯೋಜನೆಗಳು ನಿವಾಸಿಗಳಿಗೆ ಮಾತ್ರ; ಅನಿವಾಸಿಗಳು ಲೆಕ್ಕಪುಸ್ತಕದ ನಿಜವಾದ ಲಾಭದ ಮೇಲೆ ತೆರಿಗೆ ಕಟ್ಟುತ್ತಾರೆ.",
    "Keep books instead.": "ಬದಲಿಗೆ ಲೆಕ್ಕಪುಸ್ತಕ ಇಡಿ.",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "ನಿಮ್ಮ ಲಾಭ ನಿಮ್ಮ ಲೆಕ್ಕಪತ್ರಗಳು ತೋರಿಸುವಷ್ಟು. ತೆರಿಗೆ ಆಡಿಟ್ ಕೂಡ ಬೇಕೇ ಎಂದು CA ಅವರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "ನಿಮ್ಮ ಲಾಭ ನಿಮ್ಮ ಲೆಕ್ಕಪತ್ರಗಳು ತೋರಿಸುವಷ್ಟು. ನಿಮ್ಮ ವಹಿವಾಟು ₹1 ಕೋಟಿಗಿಂತ ಹೆಚ್ಚಿದ್ದರೆ, ಅಥವಾ ನಗದು ಸ್ವೀಕೃತಿ ಮತ್ತು ಪಾವತಿಗಳು ಪ್ರತಿಯೊಂದೂ 5% ಅಥವಾ ಕಡಿಮೆ ಇದ್ದಾಗ ₹10 ಕೋಟಿಗಿಂತ ಹೆಚ್ಚಿದ್ದರೆ ತೆರಿಗೆ ಆಡಿಟ್ ಬೇಕು: ತೆರಿಗೆ ಆಡಿಟ್ ಪರಿಶೀಲಕದಲ್ಲಿ ನೋಡಿ.",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "ನಿಮ್ಮ ಲಾಭ ನಿಮ್ಮ ಲೆಕ್ಕಪತ್ರಗಳು ತೋರಿಸುವಷ್ಟು, ಮತ್ತು ₹50 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ಸ್ವೀಕೃತಿಗಳೊಂದಿಗೆ ನಿಮಗೆ ತೆರಿಗೆ ಆಡಿಟ್ ಬೇಕು.",
    "Enter your actual profit to see the tax on it.": "ನಿಜವಾದ ಲಾಭದ ಮೇಲಿನ ತೆರಿಗೆ ನೋಡಲು ಅದನ್ನು ನಮೂದಿಸಿ.",
    "TDS and advance tax paid": "ಕಟ್ಟಿದ TDS ಮತ್ತು ಮುಂಗಡ ತೆರಿಗೆ", "Advance tax still to pay": "ಇನ್ನೂ ಕಟ್ಟಬೇಕಾದ ಮುಂಗಡ ತೆರಿಗೆ",
    "Tax still to pay, no advance tax needed": "ಇನ್ನೂ ಕಟ್ಟಬೇಕಾದ ತೆರಿಗೆ, ಮುಂಗಡ ತೆರಿಗೆ ಬೇಕಿಲ್ಲ",
    "Less TDS and advance tax paid": "ಕಟ್ಟಿದ TDS ಮತ್ತು ಮುಂಗಡ ತೆರಿಗೆ ಕಳೆದು",
    "Advance tax to pay": "ಕಟ್ಟಬೇಕಾದ ಮುಂಗಡ ತೆರಿಗೆ", "Left to pay with your return": "ರಿಟರ್ನ್ ಜೊತೆ ಕಟ್ಟಲು ಉಳಿದದ್ದು",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "ಅಂದಾಜು ತೆರಿಗೆಯಲ್ಲಿ 15 ಮಾರ್ಚ್ 2027ರೊಳಗೆ ಕಟ್ಟಬೇಕಿತ್ತು; ಕೊರತೆಗೆ ಬಡ್ಡಿ ಬೀಳಬಹುದು",
    "All by 15 March 2027 on presumptive tax": "ಅಂದಾಜು ತೆರಿಗೆಯಲ್ಲಿ ಎಲ್ಲವೂ 15 ಮಾರ್ಚ್ 2027ರೊಳಗೆ",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 ಜೂನ್, ಸೆಪ್ಟೆಂಬರ್, ಡಿಸೆಂಬರ್ ಮತ್ತು ಮಾರ್ಚ್‌ನೊಳಗೆ 15%, 45%, 75% ಮತ್ತು 100%",
    "Under ₹10,000, so no advance tax": "₹10,000ಕ್ಕಿಂತ ಕಡಿಮೆ, ಆದ್ದರಿಂದ ಮುಂಗಡ ತೆರಿಗೆ ಇಲ್ಲ",
    "TDS is more than the tax": "TDS ತೆರಿಗೆಗಿಂತ ಹೆಚ್ಚು",
    "The old regime costs less.": "ಹಳೆಯ ಪದ್ಧತಿ ಅಗ್ಗ.",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "ವ್ಯಾಪಾರ ಆದಾಯ ಇದ್ದರೆ, ಕೊನೆಯ ದಿನಾಂಕದೊಳಗೆ ಸಲ್ಲಿಸಿದ ರಿಟರ್ನ್‌ನಲ್ಲಿ ಹಳೆಯ ಪದ್ಧತಿ ಆರಿಸದಿದ್ದರೆ ನೀವು ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿರುತ್ತೀರಿ (ಹಳೆಯ ನಿಯಮಗಳಲ್ಲಿ Form 10-IEA; ಈಗ ಆಯ್ಕೆ ರಿಟರ್ನ್‌ನಲ್ಲೇ), ಮತ್ತು ಹೊಸ ಪದ್ಧತಿಗೆ ಒಮ್ಮೆ ಮಾತ್ರ ಮರಳಬಹುದು.",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "ತಡವಾಗಿ ಕಟ್ಟಿದ ಮುಂಗಡ ತೆರಿಗೆಗೆ 1% ಬಡ್ಡಿ; 31 ಮಾರ್ಚ್ ನಂತರ ನೀವು ಕಟ್ಟುವವರೆಗೆ ತಿಂಗಳಿಗೆ 1%.",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "ವಾಹನ $1"),
    (r"^Vehicle (\d+), heavy$", "ವಾಹನ $1, ಭಾರೀ"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "ವಾಹನ $1, ಭಾರೀ, $2 ಟನ್"),
    (r"^Vehicle (\d+), not heavy$", "ವಾಹನ $1, ಭಾರೀ ಅಲ್ಲ"),
    (r"^([\d.]+) tonnes$", "$1 ಟನ್"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 ಟನ್ × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "ವಾಹನ $1 $2ರಲ್ಲಿ ಎಷ್ಟು ತಿಂಗಳು ನಿಮ್ಮ ಬಳಿ ಇತ್ತು ಎಂದು ನಮೂದಿಸಿ."),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "ವಾಹನ $1ರ ಒಟ್ಟು ತೂಕವನ್ನು ಟನ್‌ಗಳಲ್ಲಿ ನಮೂದಿಸಿ."),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "ವರ್ಷದ ಪ್ರತಿ ಸಮಯದಲ್ಲೂ 10 ಅಥವಾ ಕಡಿಮೆ ವಾಹನಗಳಿರುವವರಿಗೆ ಮಾತ್ರ ಈ ಯೋಜನೆ. ಒಂದೇ ಸಮಯದಲ್ಲಿ ಎಂದೂ 10ಕ್ಕಿಂತ ಹೆಚ್ಚು ಇರದಿದ್ದರೆ ಈ $1 ವಾಹನಗಳು ಸರಿ."),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "ನೀವು $1 ಸರಕು ವಾಹನಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿದ್ದೀರಿ. ವರ್ಷದ ಯಾವ ಸಮಯದಲ್ಲೂ 10 ಅಥವಾ ಕಡಿಮೆ ವಾಹನಗಳಿರುವವರಿಗೆ ಮಾತ್ರ ಈ ಯೋಜನೆ, ಆದ್ದರಿಂದ ಒಂದೇ ಸಮಯದಲ್ಲಿ 10ಕ್ಕಿಂತ ಹೆಚ್ಚು ಇದ್ದರೆ ಇದು ಲಭ್ಯವಿಲ್ಲ."),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "ಇದರಲ್ಲಿ ನಗದು $1, ಅಂದರೆ $2, ಆದ್ದರಿಂದ ಮಿತಿ $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1ರ 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "ನಿಮ್ಮ ವಹಿವಾಟು $1, ಇದು $2 ಮಿತಿಗಿಂತ ಹೆಚ್ಚು."),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "ನಿಮ್ಮ ವಹಿವಾಟು $1, ಇದು $2 ಮಿತಿಗಿಂತ ಹೆಚ್ಚು; 5%ಕ್ಕಿಂತ ಹೆಚ್ಚು ಮೊತ್ತ ನಗದಾಗಿ ಬಂದದ್ದರಿಂದ ಈ ಮಿತಿ ಅನ್ವಯಿಸುತ್ತದೆ."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "ನಿಮ್ಮ ಸ್ವೀಕೃತಿಗಳು $1, ಇದು $2 ಮಿತಿಗಿಂತ ಹೆಚ್ಚು."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "ನಿಮ್ಮ ಸ್ವೀಕೃತಿಗಳು $1, ಇದು $2 ಮಿತಿಗಿಂತ ಹೆಚ್ಚು; 5%ಕ್ಕಿಂತ ಹೆಚ್ಚು ಮೊತ್ತ ನಗದಾಗಿ ಬಂದದ್ದರಿಂದ ಈ ಮಿತಿ ಅನ್ವಯಿಸುತ್ತದೆ."),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1ಕ್ಕೆ ಅಂದಾಜು ತೆರಿಗೆ (presumptive tax) ನನಗೆ ಲಭ್ಯವಿಲ್ಲ."),
    (r"^Your tax: <em>" + A + r"</em>$", "ನಿಮ್ಮ ತೆರಿಗೆ: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "ನಿಮ್ಮ ತೆರಿಗೆ: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 ಮೇಲೆ, $3 ಪದ್ಧತಿಯಲ್ಲಿ, ಇದು $5 ಪದ್ಧತಿಗಿಂತ $4 ಕಡಿಮೆ."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 ಮೇಲೆ, ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ಸಮಾನ."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 ಮೇಲೆ. ಯಾವ ಪದ್ಧತಿಯಲ್ಲೂ ತೆರಿಗೆ ಇಲ್ಲ."),
    (r"^Tax, (new|old) regime$", "ತೆರಿಗೆ, $1 ಪದ್ಧತಿ"),
    (r"^Tax in the (new|old) regime$", "$1 ಪದ್ಧತಿಯಲ್ಲಿ ತೆರಿಗೆ"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "ನಿಮ್ಮ $1 ಲಾಭ$2$3, ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ"),
    (r"^Your books show less: " + A + r"\.$", "ನಿಮ್ಮ ಲೆಕ್ಕಪತ್ರಗಳು ಕಡಿಮೆ ತೋರಿಸುತ್ತವೆ: $1."),
    (r"^cut your tax by " + A + r"$", "ನಿಮ್ಮ ತೆರಿಗೆ $1 ಕಡಿಮೆಯಾಗುತ್ತದೆ"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "ನೀವು ಲೆಕ್ಕಪುಸ್ತಕ ಇಡಬೇಕಾಗುತ್ತದೆ ಮತ್ತು ತೆರಿಗೆ ಆಡಿಟ್ (tax audit) ಮಾಡಿಸಬೇಕಾಗುತ್ತದೆ, ಏಕೆಂದರೆ ನಿಮ್ಮ ಒಟ್ಟು ಆದಾಯ $1, ಇದು $2 ಮೂಲ ವಿನಾಯಿತಿ ಮಿತಿಗಿಂತ ಹೆಚ್ಚು (ಸೆಕ್ಷನ್ 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "ನೀವು ಲೆಕ್ಕಪುಸ್ತಕ ಇಡಬೇಕಾಗುತ್ತದೆ; ಆಡಿಟ್ ಬೇಕಿಲ್ಲ, ಏಕೆಂದರೆ ನಿಮ್ಮ ಒಟ್ಟು ಆದಾಯ $1 ಮೂಲ ವಿನಾಯಿತಿ ಮಿತಿಯೊಳಗಿದೆ"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 ಬದಲು ಇದನ್ನು ಘೋಷಿಸಿದರೆ $2, ಆದರೆ $3. ಹಿಂದಿನ ಐದು ವರ್ಷಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ವರ್ಷ ನೀವು ಈ ಯೋಜನೆ ಬಳಸಿದ್ದರೆ, ಮುಂದಿನ ಐದು ವರ್ಷಗಳೂ ಇದನ್ನು ಬಳಸಲಾಗದು."),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 ಬದಲು ಇದನ್ನು ಘೋಷಿಸಿದರೆ $2, ಆದರೆ $3."),
    (r"^Your books show more: " + A + r"\.$", "ನಿಮ್ಮ ಲೆಕ್ಕಪತ್ರಗಳು ಹೆಚ್ಚು ತೋರಿಸುತ್ತವೆ: $1."),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "ನೀವು ನಿಜವಾಗಿ ಎಷ್ಟೇ ಗಳಿಸಿದರೂ ಯೋಜನೆ $1 ಅನ್ನು ನಿಮ್ಮ ಲಾಭ ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ; ನೀವು ಬಯಸಿದರೆ ಹೆಚ್ಚು ಘೋಷಿಸಬಹುದು."),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 ಒಳಗೆ: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 ಒಳಗೆ"),
    (r"^(\d+%) in all$", "ಒಟ್ಟು $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 ಒಳಗೆ"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "ತಡ: ಕೊನೆಯ ದಿನಾಂಕ ಕಳೆದಿದೆ, ಮತ್ತು ತಡವಾದ ರಿಟರ್ನ್ ಅನ್ನು $1ರವರೆಗೆ ₹1,000 ಶುಲ್ಕದೊಂದಿಗೆ, ಅಥವಾ ಆದಾಯ ₹5 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚಿದ್ದರೆ ₹5,000 ಶುಲ್ಕದೊಂದಿಗೆ ಸಲ್ಲಿಸಬಹುದು"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "ನೀವು ಕನಿಷ್ಠ $1 ಘೋಷಿಸುವವರೆಗೆ ಲೆಕ್ಕಪುಸ್ತಕ ಅಥವಾ ಆಡಿಟ್ ಬೇಕಿಲ್ಲ. $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "ಲೆಕ್ಕಪುಸ್ತಕ ಅಥವಾ ಆಡಿಟ್ ಬೇಕಿಲ್ಲ. $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "ನಿಮ್ಮ ಒಟ್ಟು ಆದಾಯ $1 ವರೆಗೆ ಇದ್ದು, ಅಲ್ಪಾವಧಿ ಬಂಡವಾಳ ಲಾಭ ಇಲ್ಲದಿದ್ದರೆ, ಎರಡಕ್ಕಿಂತ ಹೆಚ್ಚು ಮನೆಗಳಿಲ್ಲದಿದ್ದರೆ ಮತ್ತು ಕೃಷಿ ಆದಾಯ $2ಕ್ಕಿಂತ ಹೆಚ್ಚಿಲ್ಲದಿದ್ದರೆ ITR-4 (ಸುಗಮ್) ಸಲ್ಲಿಸಿ (ಉಳಿದ ಷರತ್ತುಗಳನ್ನು $3ITR ಫಾರ್ಮ್ ಹುಡುಕಾಟ$4 ಪರಿಶೀಲಿಸುತ್ತದೆ); ಇಲ್ಲದಿದ್ದರೆ ITR-3, $5."),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚು ವಹಿವಾಟು: ನಿಮಗೆ GST ನೋಂದಣಿ ಬೇಕೇ ಎಂದು $1GST ನೋಂದಣಿ ಪರಿಶೀಲಕ$2ದಲ್ಲಿ ನೋಡಿ."),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 ಲಕ್ಷಕ್ಕಿಂತ ಹೆಚ್ಚು ವಹಿವಾಟು: ಮಣಿಪುರ, ಮಿಜೋರಾಂ, ನಾಗಾಲ್ಯಾಂಡ್ ಮತ್ತು ತ್ರಿಪುರಾದಲ್ಲಿ ಸೇವೆ ಒದಗಿಸುವ ವ್ಯಾಪಾರಕ್ಕೆ ₹10 ಲಕ್ಷದಿಂದಲೇ GST ನೋಂದಣಿ ಬೇಕು; $1GST ನೋಂದಣಿ ಪರಿಶೀಲಕ$2ದಲ್ಲಿ ನೋಡಿ."),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1ಕ್ಕೆ ನನ್ನ ಪರಿಗಣಿತ ಲಾಭ $2. ನನ್ನ ಆದಾಯ ತೆರಿಗೆ: $4 ಪದ್ಧತಿಯಲ್ಲಿ $3."),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "ನನ್ನ ಆದಾಯ ತೆರಿಗೆ: $2 ಪದ್ಧತಿಯಲ್ಲಿ $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "ಅಂಗಡಿ, ವಹಿವಾಟು, ವರ್ಕ್‌ಶಾಪ್, ತಿಂಡಿ ಅಂಗಡಿ ಅಥವಾ ಗುತ್ತಿಗೆ ಕೆಲಸ: ವ್ಯಾಪಾರ ಆರಿಸಿ. ನಿಮ್ಮ ಸ್ವಂತ ಟ್ರಕ್ ಅಥವಾ ಟೆಂಪೋ: ವಾಹನಗಳು ಆರಿಸಿ.",
})
