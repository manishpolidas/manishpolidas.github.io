"""Kannada page hi/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ಬಾಡಿಗೆ ಆದಾಯದ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"ಬಾಡಿಗೆ ಆದಾಯದ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್: 30% ಕಡಿತ, ಬಡ್ಡಿ, TDS, ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆಯ ಬಾಡಿಗೆ ಮತ್ತು ಖರ್ಚುಗಳನ್ನು ನಮೂದಿಸಿ: ಮನೆಯಿಂದ ಆದಾಯ ಅಥವಾ ನಷ್ಟ, 30% ಕಡಿತ, ಆಸ್ತಿ ತೆರಿಗೆ, ಸಾಲದ ಬಡ್ಡಿ, ಬಾಡಿಗೆದಾರರ TDS ಮತ್ತು ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ ತೆರಿಗೆ.",
    blurb="ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆಯ ತೆರಿಗೆ: 30% ಕಡಿತ, ಆಸ್ತಿ ತೆರಿಗೆ, ಸಾಲದ ಬಡ್ಡಿ, ನಷ್ಟ, ಸಹ-ಮಾಲೀಕರು ಮತ್ತು TDS, ಎರಡೂ ಪದ್ಧತಿಗಳಲ್ಲಿ.",
    h1="ಬಾಡಿಗೆ ಆದಾಯದ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆಯ ಬಾಡಿಗೆ ಮತ್ತು ಅದರ ಮೇಲಿನ ನಿಮ್ಮ ಖರ್ಚುಗಳನ್ನು ನಮೂದಿಸಿ. ಮನೆ ಆಸ್ತಿಯಿಂದ ಆದಾಯ ಅಥವಾ ನಷ್ಟ, ನಷ್ಟದ ಎಷ್ಟು ಭಾಗ ಈಗ ಉಪಯೋಗಕ್ಕೆ ಬರುತ್ತದೆ, ನಿಮ್ಮ ಬಾಡಿಗೆದಾರ ಎಷ್ಟು TDS ಕಡಿತ ಮಾಡಬಹುದು, ಮತ್ತು ಹಳೆಯ ಮತ್ತು ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ನಿಮ್ಮ ತೆರಿಗೆ ಕಾಣುತ್ತದೆ.",
    small="ಬಾಡಿಗೆಯನ್ನು ಮನೆ ಆಸ್ತಿಯ ಆದಾಯ ಎಂದು ಪರಿಗಣಿಸಲಾಗಿದೆ. ಮನೆ ವಾಸದ ಮನೆ, ನೀವು ಕಡಿಮೆ ತಿಂಗಳು ನಮೂದಿಸದಿದ್ದರೆ ಪೂರ್ತಿ ತೆರಿಗೆ ವರ್ಷ ಬಾಡಿಗೆಗಿತ್ತು, ಮನೆ ನಿಮ್ಮದು, ಮತ್ತು 2% ಅಥವಾ 10% TDS ಬಾಡಿಗೆದಾರರ ಬಗೆಯ ಮೇಲೆ ಅವಲಂಬಿತ ಎಂದು ಭಾವಿಸಲಾಗಿದೆ. ವಿದೇಶದಲ್ಲಿ ಕಟ್ಟಿದ ಬಡ್ಡಿ, ಮನೆಯ ವ್ಯಾಪಾರ ಬಳಕೆ ಮತ್ತು ವಸ್ತು ರೂಪದ ಬಾಡಿಗೆ ಸೇರಿಲ್ಲ. " + SHORT,
    secs=[("ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ", [
        "ವಾರ್ಷಿಕ ಮೌಲ್ಯ (annual value): ಮನೆಗೆ ಸಿಗಬಹುದಾದ ಬಾಡಿಗೆ ಮತ್ತು ನಿಮಗೆ ಸಿಗುವ ಬಾಡಿಗೆ, ಇವುಗಳಲ್ಲಿ ಯಾವುದು ಹೆಚ್ಚೋ ಅದು. ವರ್ಷದ ಕೆಲವು ಭಾಗ ಮನೆ ಖಾಲಿ ಇದ್ದು ಬಾಡಿಗೆ ಸಿಗಬಹುದಾದದ್ದಕ್ಕಿಂತ ಕಡಿಮೆ ಇದ್ದರೆ, ಸಿಕ್ಕ ಬಾಡಿಗೆಯೇ.",
        "ಆಸ್ತಿ ತೆರಿಗೆ ಕಳೆಯಿರಿ: ವರ್ಷದಲ್ಲಿ ನೀವು ಕಟ್ಟಿದ ಪುರಸಭೆ ತೆರಿಗೆ ಕಳೆಯುತ್ತದೆ. ಬಾಡಿಗೆದಾರ ಕಟ್ಟಿದ ತೆರಿಗೆ ಅಲ್ಲ.",
        "30% ಕಳೆಯಿರಿ: ಉಳಿದ ಭಾಗದ 30%, ದುರಸ್ತಿ ಮತ್ತು ನಿರ್ವಹಣೆಗಾಗಿ. ಯಾವುದೇ ಬಿಲ್ ಬೇಕಿಲ್ಲ.",
        "ಬಡ್ಡಿ ಕಳೆಯಿರಿ: ಮನೆ ಸಾಲದ ಪೂರ್ತಿ ಬಡ್ಡಿ, ಯಾವುದೇ ಮಿತಿ ಇಲ್ಲ. ಮನೆ ಪೂರ್ಣಗೊಳ್ಳುವ ಮೊದಲಿನ ಬಡ್ಡಿ ಐದು ಭಾಗಗಳಲ್ಲಿ ಬರುತ್ತದೆ.",
        "ಉಳಿದದ್ದಕ್ಕೆ ತೆರಿಗೆ: ಲಾಭ ನಿಮ್ಮ ಇತರ ಆದಾಯಕ್ಕೆ ಸೇರುತ್ತದೆ. ನಷ್ಟ ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ₹2 ಲಕ್ಷದವರೆಗೆ ಕಳೆಯುತ್ತದೆ, ಹೊಸದರಲ್ಲಿ ಇಲ್ಲವೇ ಇಲ್ಲ."]),
          ("ಗಮನದಲ್ಲಿಡಿ", [
        "30%ರಲ್ಲೇ ದುರಸ್ತಿ, ಬಾಡಿಗೆ ವಸೂಲಿ ಮತ್ತು ನಿರ್ವಹಣೆಯ ಎಲ್ಲ ಖರ್ಚು ಸೇರಿದೆ; ದುರಸ್ತಿಯನ್ನು ಬೇರೆಯಾಗಿ ಕಳೆಯಬೇಡಿ.",
        "TDS ಕಡಿತವಾಗಿದ್ದರೂ ಪೂರ್ತಿ ಬಾಡಿಗೆ ತೋರಿಸಿ, ನಂತರ Form 26ASನಿಂದ TDS ಕ್ರೆಡಿಟ್ ಪಡೆಯಿರಿ.",
        "ವ್ಯಕ್ತಿ ಅಥವಾ HUF ಬಾಡಿಗೆದಾರ ಬಾಡಿಗೆ ತಿಂಗಳಿಗೆ ₹50,000ಕ್ಕಿಂತ ಹೆಚ್ಚಿದ್ದರೆ 2% ಕಡಿತ ಮಾಡುತ್ತಾರೆ; ಕಂಪನಿ ಅಥವಾ ಫರ್ಮ್ ಕಟ್ಟಡಕ್ಕೆ 10% (ಸೆಕ್ಷನ್ 393).",
        "ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ಬಾಡಿಗೆ ಮನೆಯ ನಷ್ಟ ನಿಮ್ಮ ಸಂಬಳದ ತೆರಿಗೆಯನ್ನು ಕಡಿಮೆ ಮಾಡುವುದಿಲ್ಲ ಮತ್ತು ಶಾಶ್ವತವಾಗಿ ಹೋಗುತ್ತದೆ. ನಷ್ಟ ದೊಡ್ಡದಿದ್ದರೆ ಎರಡೂ ಪದ್ಧತಿಗಳನ್ನು ಹೋಲಿಸಿ.",
        "ಪತ್ರದಲ್ಲಿ (deed) ಪಾಲುಗಳನ್ನು ಬರೆದಿದ್ದು ಪ್ರತಿಯೊಬ್ಬರೂ ತಮ್ಮ ಹಣದಿಂದ ಕಟ್ಟಿದ್ದರೆ, ಸಹ-ಮಾಲೀಕರು ತಮ್ಮ ತಮ್ಮ ಪಾಲನ್ನು ತೋರಿಸುತ್ತಾರೆ."])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "ಬಾಡಿಗೆ", "Rent you get each month": "ಪ್ರತಿ ತಿಂಗಳು ನಿಮಗೆ ಬರುವ ಬಾಡಿಗೆ", "From your tenant, before any TDS they cut": "ನಿಮ್ಮ ಬಾಡಿಗೆದಾರರಿಂದ, ಅವರು ಯಾವುದೇ TDS ಕಡಿತ ಮಾಡುವ ಮೊದಲು",
    "Months the home was let out": "ಮನೆ ಬಾಡಿಗೆಗಿದ್ದ ತಿಂಗಳುಗಳು",
    "Blank means all 12. Fewer means it stood empty for part of the year": "ಖಾಲಿ ಎಂದರೆ ಎಲ್ಲ 12. ಕಡಿಮೆ ಎಂದರೆ ವರ್ಷದ ಕೆಲವು ಭಾಗ ಖಾಲಿ ಇತ್ತು",
    "Rent it could fetch each month": "ಪ್ರತಿ ತಿಂಗಳು ಸಿಗಬಹುದಾದ ಬಾಡಿಗೆ",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "ನಿಮಗೆ ಸಿಗುವ ಬಾಡಿಗೆಗಿಂತ ಹೆಚ್ಚಿದ್ದರೆ ಮಾತ್ರ, ಉದಾಹರಣೆಗೆ ಮಾರುಕಟ್ಟೆಗಿಂತ ಕಡಿಮೆ ಬಾಡಿಗೆ. ಖಾಲಿ: ನಿಮಗೆ ಸಿಗುವ ಬಾಡಿಗೆ",
    "Rent you could not recover this year": "ಈ ವರ್ಷ ವಸೂಲಾಗದ ಬಾಡಿಗೆ",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "ಬಾಡಿಗೆದಾರ ಎಂದೂ ಕಟ್ಟದ, ನೀವು ವಸೂಲಿಗೆ ಪ್ರಯತ್ನಿಸಿದ ಬಾಡಿಗೆ. ಕೆಳಗಿನ ನಿಯಮಗಳನ್ನು ನೋಡಿ",
    "Your share of the home, %": "ಮನೆಯಲ್ಲಿ ನಿಮ್ಮ ಪಾಲು, %",
    "Co-owners each report their own share. Blank means you own all of it": "ಸಹ-ಮಾಲೀಕರು ತಮ್ಮ ತಮ್ಮ ಪಾಲನ್ನು ತೋರಿಸುತ್ತಾರೆ. ಖಾಲಿ ಎಂದರೆ ಪೂರ್ತಿ ನಿಮ್ಮದು",
    "What you pay": "ನೀವು ಕಟ್ಟುವುದು", "Property tax you paid this year": "ಈ ವರ್ಷ ನೀವು ಕಟ್ಟಿದ ಆಸ್ತಿ ತೆರಿಗೆ",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "ಪುರಸಭೆಗೆ ತೆರಿಗೆ, ಈ ತೆರಿಗೆ ವರ್ಷದಲ್ಲಿ ನೀವು ಕಟ್ಟಿದ್ದು, ಯಾವ ವರ್ಷದ್ದಾದರೂ",
    "Home-loan interest for the year": "ವರ್ಷದ ಗೃಹ ಸಾಲದ ಬಡ್ಡಿ",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "ಇಡೀ ಮನೆಗೆ; ನಿಮ್ಮ ಪಾಲನ್ನು ಲೆಕ್ಕ ಹಾಕಲಾಗುತ್ತದೆ. ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆಗೆ ಮಿತಿ ಇಲ್ಲ",
    "Interest paid before the home was finished": "ಮನೆ ಪೂರ್ಣಗೊಳ್ಳುವ ಮೊದಲು ಕಟ್ಟಿದ ಬಡ್ಡಿ",
    "Home finished this year: part 1 of 5": "ಈ ವರ್ಷ ಪೂರ್ಣಗೊಂಡ ಮನೆ: 5ರಲ್ಲಿ ಭಾಗ 1", "Finished last year: part 2 of 5": "ಕಳೆದ ವರ್ಷ ಪೂರ್ಣಗೊಂಡಿದೆ: 5ರಲ್ಲಿ ಭಾಗ 2",
    "Finished 2 years ago: part 3 of 5": "2 ವರ್ಷ ಹಿಂದೆ ಪೂರ್ಣಗೊಂಡಿದೆ: 5ರಲ್ಲಿ ಭಾಗ 3", "Finished 3 years ago: part 4 of 5": "3 ವರ್ಷ ಹಿಂದೆ ಪೂರ್ಣಗೊಂಡಿದೆ: 5ರಲ್ಲಿ ಭಾಗ 4",
    "Finished 4 years ago: part 5 of 5": "4 ವರ್ಷ ಹಿಂದೆ ಪೂರ್ಣಗೊಂಡಿದೆ: 5ರಲ್ಲಿ ಭಾಗ 5",
    "It is claimed in five equal parts from the year the home is finished": "ಮನೆ ಪೂರ್ಣಗೊಂಡ ವರ್ಷದಿಂದ ಐದು ಸಮಾನ ಭಾಗಗಳಲ್ಲಿ ಕ್ಲೈಮ್ ಮಾಡಲಾಗುತ್ತದೆ",
    "Total interest paid before it was finished": "ಪೂರ್ಣಗೊಳ್ಳುವ ಮೊದಲು ಕಟ್ಟಿದ ಒಟ್ಟು ಬಡ್ಡಿ", "All of it, from your lender’s certificates": "ಎಲ್ಲವೂ, ನಿಮ್ಮ ಸಾಲದಾತರ ಪ್ರಮಾಣಪತ್ರಗಳಿಂದ",
    "House property loss brought forward": "ಹಿಂದಿನಿಂದ ಬಂದ ಮನೆ ಆಸ್ತಿ ನಷ್ಟ",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "ಹಿಂದಿನ ತೆರಿಗೆ ವರ್ಷಗಳಿಂದ, 8 ವರ್ಷಗಳವರೆಗೆ; ಮೊದಲು ಈ ವರ್ಷದ ಬಾಡಿಗೆಯ ವಿರುದ್ಧ ಬಳಸಲಾಗುತ್ತದೆ",
    "Your tenant": "ನಿಮ್ಮ ಬಾಡಿಗೆದಾರ", "Who pays you rent": "ನಿಮಗೆ ಬಾಡಿಗೆ ಕೊಡುವವರು ಯಾರು", "An individual or HUF": "ವ್ಯಕ್ತಿ ಅಥವಾ HUF",
    "A company, firm or audited business": "ಕಂಪನಿ, ಫರ್ಮ್ ಅಥವಾ ಆಡಿಟ್ ಆಗುವ ವ್ಯಾಪಾರ", "Decides the TDS rate, if any": "TDS ದರವನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ, ಇದ್ದರೆ",
    "Your other income, to work out the tax": "ತೆರಿಗೆ ಲೆಕ್ಕ ಹಾಕಲು ನಿಮ್ಮ ಇತರ ಆದಾಯ", "Other income a year": "ವರ್ಷದ ಇತರ ಆದಾಯ",
    "Old-regime deductions": "ಹಳೆಯ ಪದ್ಧತಿಯ ಕಡಿತಗಳು",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS ಮತ್ತು ಉಳಿದವು, ಹಳೆಯ ಪದ್ಧತಿಗೆ ಮಾತ್ರ",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS ಮತ್ತು ಉಳಿದವು (ಈಗ ಸೆಕ್ಷನ್ 123ರಿಂದ 154), ಹಳೆಯ ಪದ್ಧತಿಗೆ ಮಾತ್ರ",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "ಪ್ರತಿ ತಿಂಗಳು ನಿಮಗೆ ಬರುವ ಬಾಡಿಗೆಯನ್ನು ನಮೂದಿಸಿ.",
    "Your share should be more than 0% and at most 100%.": "ನಿಮ್ಮ ಪಾಲು 0%ಕ್ಕಿಂತ ಹೆಚ್ಚು ಮತ್ತು ಗರಿಷ್ಠ 100% ಇರಬೇಕು.",
    "Months let out should be between 0 and 12.": "ಬಾಡಿಗೆಗಿದ್ದ ತಿಂಗಳುಗಳು 0 ಮತ್ತು 12ರ ನಡುವೆ ಇರಬೇಕು.",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "ಮನೆಯಿಂದ ನಿಮ್ಮ ಆದಾಯ ನೋಡಲು ನಿಮಗೆ ಬರುವ ತಿಂಗಳ ಬಾಡಿಗೆಯನ್ನು, ಅಥವಾ ನೀವು ಕಟ್ಟುವ ಬಡ್ಡಿ ಮತ್ತು ಆಸ್ತಿ ತೆರಿಗೆಯನ್ನು ನಮೂದಿಸಿ.",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "ವಸೂಲಾಗದ ಬಾಡಿಗೆ ಬಾಡಿಗೆಗಿದ್ದ ತಿಂಗಳುಗಳ ಬಾಡಿಗೆಗಿಂತ ಹೆಚ್ಚಿದೆ. ಎರಡೂ ಅಂಕಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ನಷ್ಟ ನಿಮ್ಮ ಇತರ ಆದಾಯವನ್ನು ಕಡಿಮೆ ಮಾಡಲಾಗದು, ಆದ್ದರಿಂದ ಅಲ್ಲಿ ನಿಮ್ಮ ತೆರಿಗೆ ಬದಲಾಗುವುದಿಲ್ಲ.",
    "Vacancy relief.": "ಖಾಲಿ ಅವಧಿಯ ರಿಯಾಯಿತಿ.", "The annual value is the higher figure.": "ವಾರ್ಷಿಕ ಮೌಲ್ಯ ಹೆಚ್ಚಿನ ಅಂಕಿ.",
    "Your tenant should cut tax.": "ನಿಮ್ಮ ಬಾಡಿಗೆದಾರ ತೆರಿಗೆ ಕಡಿತ ಮಾಡಬೇಕು.",
    "Annual value": "ವಾರ್ಷಿಕ ಮೌಲ್ಯ", "Annual value, your share": "ವಾರ್ಷಿಕ ಮೌಲ್ಯ, ನಿಮ್ಮ ಪಾಲು",
    "Less property tax you paid": "ನೀವು ಕಟ್ಟಿದ ಆಸ್ತಿ ತೆರಿಗೆ ಕಳೆಯಿರಿ", "Less 30% standard deduction": "30% ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ ಕಳೆಯಿರಿ",
    "Less home-loan interest": "ಗೃಹ ಸಾಲದ ಬಡ್ಡಿ ಕಳೆಯಿರಿ", "Less loss brought forward": "ಹಿಂದಿನಿಂದ ಬಂದ ನಷ್ಟ ಕಳೆಯಿರಿ",
    "Loss from house property": "ಮನೆ ಆಸ್ತಿಯಿಂದ ನಷ್ಟ", "Income or loss from house property": "ಮನೆ ಆಸ್ತಿಯಿಂದ ಆದಾಯ ಅಥವಾ ನಷ್ಟ",
    "Carried forward, old regime": "ಮುಂದಕ್ಕೆ ಒಯ್ದದ್ದು, ಹಳೆಯ ಪದ್ಧತಿ",
    "Earlier loss still to carry forward": "ಇನ್ನೂ ಮುಂದಕ್ಕೆ ಒಯ್ಯಬೇಕಾದ ಹಿಂದಿನ ನಷ್ಟ", "New regime tax": "ಹೊಸ ಪದ್ಧತಿಯ ತೆರಿಗೆ",
    "TDS your tenant may cut": "ನಿಮ್ಮ ಬಾಡಿಗೆದಾರ ಕಡಿತ ಮಾಡಬಹುದಾದ TDS",
    "Rent for the year": "ವರ್ಷದ ಬಾಡಿಗೆ", "Less rent you couldn’t recover": "ವಸೂಲಾಗದ ಬಾಡಿಗೆ ಕಳೆಯಿರಿ",
    "Left out if the tenant defaulted and you took the steps the rules ask": "ಬಾಡಿಗೆದಾರ ಕಟ್ಟದೆ ಇದ್ದು ನಿಯಮಗಳು ಹೇಳುವ ಕ್ರಮಗಳನ್ನು ನೀವು ತೆಗೆದುಕೊಂಡಿದ್ದರೆ ಬಿಡಲಾಗುತ್ತದೆ",
    "Rent it could fetch": "ಸಿಗಬಹುದಾದ ಬಾಡಿಗೆ",
    "Empty part of the year and the rent is lower, so the rent received": "ವರ್ಷದ ಕೆಲವು ಭಾಗ ಖಾಲಿ ಮತ್ತು ಬಾಡಿಗೆ ಕಡಿಮೆ, ಆದ್ದರಿಂದ ಸಿಕ್ಕ ಬಾಡಿಗೆ",
    "The higher of the rent it could fetch and the rent received": "ಸಿಗಬಹುದಾದ ಬಾಡಿಗೆ ಮತ್ತು ಸಿಕ್ಕ ಬಾಡಿಗೆಗಳಲ್ಲಿ ಹೆಚ್ಚಿನದು",
    "Your share": "ನಿಮ್ಮ ಪಾಲು", "Less property tax paid": "ಕಟ್ಟಿದ ಆಸ್ತಿ ತೆರಿಗೆ ಕಳೆಯಿರಿ",
    "Tax you paid to the local body in the year": "ವರ್ಷದಲ್ಲಿ ಸ್ಥಳೀಯ ಸಂಸ್ಥೆಗೆ ನೀವು ಕಟ್ಟಿದ ತೆರಿಗೆ",
    "Tax you paid to the local body in the year, your share": "ವರ್ಷದಲ್ಲಿ ಸ್ಥಳೀಯ ಸಂಸ್ಥೆಗೆ ನೀವು ಕಟ್ಟಿದ ತೆರಿಗೆ, ನಿಮ್ಮ ಪಾಲು",
    "Net annual value": "ನಿವ್ವಳ ವಾರ್ಷಿಕ ಮೌಲ್ಯ", "Less 30%": "30% ಕಳೆಯಿರಿ", "A flat allowance for repairs; no bills needed": "ದುರಸ್ತಿಗಾಗಿ ನಿಗದಿತ ಕಡಿತ; ಬಿಲ್ ಬೇಕಿಲ್ಲ",
    "Less interest": "ಬಡ್ಡಿ ಕಳೆಯಿರಿ", "In full for a let-out home": "ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆಗೆ ಪೂರ್ತಿ", "In full for a let-out home, your share": "ಬಾಡಿಗೆಗೆ ಕೊಟ್ಟ ಮನೆಗೆ ಪೂರ್ತಿ, ನಿಮ್ಮ ಪಾಲು",
    "Less pre-construction interest": "ನಿರ್ಮಾಣಕ್ಕೆ ಮೊದಲಿನ ಬಡ್ಡಿ ಕಳೆಯಿರಿ",
    "Set off against house property income only": "ಮನೆ ಆಸ್ತಿಯ ಆದಾಯದ ವಿರುದ್ಧ ಮಾತ್ರ ಹೊಂದಿಸಲಾಗುತ್ತದೆ", "A minus sign is a loss": "ಋಣ ಸಂಖ್ಯೆ ಎಂದರೆ ನಷ್ಟ",
    "Set off this year, old regime": "ಈ ವರ್ಷ ಹೊಂದಿಸಿದ್ದು, ಹಳೆಯ ಪದ್ಧತಿ", "Up to ₹2 lakh against other income (section 109)": "ಇತರ ಆದಾಯದ ವಿರುದ್ಧ ₹2 ಲಕ್ಷದವರೆಗೆ (ಸೆಕ್ಷನ್ 109)",
    "Carried forward": "ಮುಂದಕ್ಕೆ ಒಯ್ದದ್ದು", "Up to 8 years, against house property income (section 110)": "8 ವರ್ಷಗಳವರೆಗೆ, ಮನೆ ಆಸ್ತಿಯ ಆದಾಯದ ವಿರುದ್ಧ (ಸೆಕ್ಷನ್ 110)",
    "Old regime tax without the house": "ಮನೆ ಇಲ್ಲದೆ ಹಳೆಯ ಪದ್ಧತಿಯ ತೆರಿಗೆ", "New regime tax without the house": "ಮನೆ ಇಲ್ಲದೆ ಹೊಸ ಪದ್ಧತಿಯ ತೆರಿಗೆ",
    "A loss can’t reduce other income": "ನಷ್ಟ ಇತರ ಆದಾಯವನ್ನು ಕಡಿಮೆ ಮಾಡಲಾಗದು",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "ನಿಮ್ಮ ಸ್ವಂತ ಅಂಗಡಿ ಅಥವಾ ಕಚೇರಿಯ ಬಾಡಿಗೆಯೂ ಮನೆ ಆಸ್ತಿಯ ಆದಾಯವೇ, ನೀವೇ ಅಲ್ಲಿಂದ ವ್ಯಾಪಾರ ನಡೆಸದಿದ್ದರೆ.",
    "To use the old regime a salaried person must file by the due date.":
        "ಹಳೆಯ ಪದ್ಧತಿ ಬಳಸಲು ಸಂಬಳದಾರರು ಕೊನೆಯ ದಿನಾಂಕದೊಳಗೆ ಸಲ್ಲಿಸಬೇಕು.",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "ಪತ್ರದಲ್ಲಿ ಪಾಲುಗಳು ಇದ್ದು ಪ್ರತಿಯೊಬ್ಬರೂ ತಮ್ಮ ಹಣದಿಂದ ಕಟ್ಟಿದ್ದರೆ, ಸಹ-ಮಾಲೀಕರು ತಮ್ಮ ತಮ್ಮ ಪಾಲನ್ನು ತೋರಿಸುತ್ತಾರೆ.",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS ಎಂದರೆ ಮುಂಚಿತವಾಗಿ ಕಟ್ಟಿದ ತೆರಿಗೆ: ಇದು ನಿಮ್ಮ ತೆರಿಗೆಯ ವಿರುದ್ಧ ಜಮೆಯಾಗುತ್ತದೆ ಮತ್ತು Form 26AS ಮತ್ತು ನಿಮ್ಮ AISನಲ್ಲಿ ಕಾಣುತ್ತದೆ. ಇದನ್ನು ಪೂರ್ತಿ ಬಾಡಿಗೆಯ ಮೇಲೆ ಕಡಿತ ಮಾಡಲಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಸಹ-ಮಾಲೀಕರಿದ್ದರೆ ನಿಮ್ಮಲ್ಲಿ ಹಂಚಿಕೆಯಾಗುತ್ತದೆ.",
    "Old regime": "ಹಳೆಯ ಪದ್ಧತಿ", "New regime": "ಹೊಸ ಪದ್ಧತಿ", "House saves": "ಮನೆಯಿಂದ ಉಳಿತಾಯ", "House adds": "ಮನೆಯಿಂದ ಹೆಚ್ಚಳ",
    "Loss set off": "ಹೊಂದಿಸಿದ ನಷ್ಟ", "Loss used": "ಬಳಸಿದ ನಷ್ಟ",
    "Item": "ಅಂಶ", "Amount": "ಮೊತ್ತ", "Property tax": "ಆಸ್ತಿ ತೆರಿಗೆ", "30% deduction": "30% ಕಡಿತ", "Annual value (your share)": "ವಾರ್ಷಿಕ ಮೌಲ್ಯ (ನಿಮ್ಮ ಪಾಲು)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "ಈ ಮನೆಯಿಂದ ನಿಮ್ಮ ಆದಾಯ: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "ಈ ಮನೆಯಿಂದ ನಿಮ್ಮ ನಷ್ಟ: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "ಈ ಮನೆಯ ಮೇಲೆ ತೆರಿಗೆಗೆ ಒಳಪಡುವುದು ಏನೂ ಇಲ್ಲ: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "ಇದು ಎಷ್ಟು ತೆರಿಗೆ ಸೇರಿಸುತ್ತದೆ ಎಂದು ನೋಡಲು ನಿಮ್ಮ ಸಂಬಳ ಅಥವಾ ಇತರ ಆದಾಯವನ್ನು ಸೇರಿಸಿ. 30% ಕಡಿತ ಮತ್ತು ಬಡ್ಡಿಯ ನಂತರ ಮನೆಯಿಂದ $1."),
    (r"^a loss of " + A + r"$", "$1 ನಷ್ಟ"),
    (r"^income of " + A + r"$", "$1 ಆದಾಯ"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಇದು ನಿಮ್ಮ ತೆರಿಗೆಯನ್ನು $1 ಕಡಿಮೆ ಮಾಡುತ್ತದೆ, ಏಕೆಂದರೆ ನಷ್ಟದ ₹2 ಲಕ್ಷದವರೆಗೆ ನಿಮ್ಮ ಇತರ ಆದಾಯದಿಂದ ಕಳೆಯುತ್ತದೆ."),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಇದು ನಿಮ್ಮ ತೆರಿಗೆಯನ್ನು ಕಡಿಮೆ ಮಾಡುವುದಿಲ್ಲ, ಅದು ನಷ್ಟ ಸಹಿತ ಅಥವಾ ರಹಿತ $1."),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "ಇದು ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ನಿಮ್ಮ ತೆರಿಗೆಗೆ $1 ಮತ್ತು ಹೊಸದರಲ್ಲಿ $2 ಸೇರಿಸುತ್ತದೆ."),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 ಪದ್ಧತಿಯಲ್ಲಿ ನೀವು ಒಟ್ಟು $1 ಕಟ್ಟುತ್ತೀರಿ$3."),
    (r"^, " + A + r" less than in the other$", ", ಇನ್ನೊಂದಕ್ಕಿಂತ $1 ಕಡಿಮೆ"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 ನಷ್ಟ.</b> ಹಳೆಯ ಪದ್ಧತಿ: ಈ ವರ್ಷ $2 ನಿಮ್ಮ ಇತರ ಆದಾಯದಿಂದ ಕಳೆಯುತ್ತದೆ$3. ಹೊಸ ಪದ್ಧತಿ: ಇದರ ಯಾವ ಭಾಗವೂ ನಿಮ್ಮ ಇತರ ಆದಾಯವನ್ನು ಕಡಿಮೆ ಮಾಡಲಾಗದು, ಮತ್ತು ಕಾಯ್ದೆ ಇದನ್ನು ಬಳಸಿ ಮುಗಿದಿದೆ ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಏನನ್ನೂ ಮುಂದಕ್ಕೆ ಒಯ್ಯುವುದಿಲ್ಲ ಎಂದು ಯೋಜಿಸಿ."),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " ಮತ್ತು $1 ಮನೆ ಆಸ್ತಿಯ ಆದಾಯದ ವಿರುದ್ಧ ಮಾತ್ರ ಹೊಂದಿಸಲು 8 ವರ್ಷ ಮುಂದಕ್ಕೆ ಹೋಗುತ್ತದೆ"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " ಮತ್ತು $1 ಮನೆ ಆಸ್ತಿಯ ಆದಾಯದ ವಿರುದ್ಧ ಮಾತ್ರ ಹೊಂದಿಸಲು 8 ವರ್ಷ ಮುಂದಕ್ಕೆ ಹೋಗುತ್ತದೆ"),
    (r"^A loss of " + A + r"\.$", "$1 ನಷ್ಟ."),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>ಖಾಲಿ ಅವಧಿಯ ರಿಯಾಯಿತಿ.</b> ಮನೆ $1 ತಿಂಗಳು ಖಾಲಿ ಇತ್ತು ಮತ್ತು ಬಾಡಿಗೆ ಸಿಗಬಹುದಾದದ್ದಕ್ಕಿಂತ ಕಡಿಮೆ ಇತ್ತು, ಆದ್ದರಿಂದ ವಾರ್ಷಿಕ ಮೌಲ್ಯ ನಿಮಗೆ ಸಿಕ್ಕ $2, ಮನೆ ಗಳಿಸಬಹುದಾಗಿದ್ದ $3 ಅಲ್ಲ."),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>ವಾರ್ಷಿಕ ಮೌಲ್ಯ ಹೆಚ್ಚಿನ ಅಂಕಿ.</b> ಮನೆಗೆ $1 ಸಿಗಬಹುದಿತ್ತು, ನಿಮಗೆ ಸಿಕ್ಕ $2ಕ್ಕಿಂತ ಹೆಚ್ಚು, ಮತ್ತು ಖಾಲಿ ಅವಧಿಯ ರಿಯಾಯಿತಿ ಮನೆ ವರ್ಷದ ಕೆಲವು ಭಾಗ ಖಾಲಿ ಇದ್ದರೆ ಮಾತ್ರ ಸಿಗುತ್ತದೆ."),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>ನಿಮ್ಮ ಬಾಡಿಗೆದಾರ ತೆರಿಗೆ ಕಡಿತ ಮಾಡಬೇಕು.</b> ತಿಂಗಳಿಗೆ ₹50,000ಕ್ಕಿಂತ ಹೆಚ್ಚು ಬಾಡಿಗೆ: $2 ದರದಲ್ಲಿ ಸುಮಾರು $1, ಇದರ ಕ್ರೆಡಿಟ್ ಅನ್ನು ನೀವು ನಿಮ್ಮ ರಿಟರ್ನ್‌ನಲ್ಲಿ ಪಡೆಯುತ್ತೀರಿ."),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "ತಿಂಗಳಿಗೆ ₹50,000ಕ್ಕಿಂತ ಹೆಚ್ಚು ಬಾಡಿಗೆ: $2 ದರದಲ್ಲಿ ಸುಮಾರು $1, ಇದರ ಕ್ರೆಡಿಟ್ ಅನ್ನು ನೀವು ನಿಮ್ಮ ರಿಟರ್ನ್‌ನಲ್ಲಿ ಪಡೆಯುತ್ತೀರಿ."),
    (r"^Less pre-construction interest, part (\d) of 5$", "ಕಳೆಯಿರಿ: ನಿರ್ಮಾಣಕ್ಕೆ ಮೊದಲಿನ ಬಡ್ಡಿ, 5ರಲ್ಲಿ ಭಾಗ $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 ತಿಂಗಳು"),
    (r"^([\d.]+%) of the annual value$", "ವಾರ್ಷಿಕ ಮೌಲ್ಯದ $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; ಬಾಡಿಗೆ ತಿಂಗಳಿಗೆ ₹50,000ಕ್ಕಿಂತ ಹೆಚ್ಚು"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% ಕಡಿತ ಮತ್ತು ಬಡ್ಡಿಯ ನಂತರ ಈ ವರ್ಷ ಬಾಡಿಗೆ ಮನೆಯಿಂದ ನನ್ನ ಆದಾಯ $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "ತಡವಾಗಿ ಸಲ್ಲಿಸಿದ ಮಾತ್ರಕ್ಕೆ ಮನೆಯ ನಷ್ಟ ರದ್ದಾಗುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 121 ಅದನ್ನು ಪಟ್ಟಿ ಮಾಡಿಲ್ಲ). ಆದರೆ ತಡವಾಗಿ ಸಲ್ಲಿಸುವ ಸಂಬಳದಾರರಿಗೆ ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ತೆರಿಗೆ ಹಾಕಲಾಗುತ್ತದೆ; ಅಲ್ಲಿ ನಷ್ಟ ಮುಂದಕ್ಕೆ ಹೋಗುವುದಿಲ್ಲ ಎಂದು ಈ ಪುಟ ಪರಿಗಣಿಸುತ್ತದೆ.",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>ಹಿಂದಿನ ನಷ್ಟ ಎಲ್ಲಿಂದ ಬಂತು ಎಂದು ನೋಡಿ.</b> ನೀವು ವಾಸಿಸುವ ಮನೆಯ ಸಾಲದ ಬಡ್ಡಿಯಿಂದ ಆದ ನಷ್ಟವನ್ನು ಹೊಸ ಪದ್ಧತಿ ಅನುಮತಿಸುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 202(2)(b)). ನಿಮ್ಮದು ಹಾಗಿದ್ದರೆ, ಹೊಸ ಪದ್ಧತಿಯ ತೆರಿಗೆ ಇಲ್ಲಿ ತೋರಿಸಿದ್ದಕ್ಕಿಂತ ಹೆಚ್ಚಾಗುತ್ತದೆ.",
    "Empty months, co-owners or unpaid rent":
        "ಖಾಲಿ ತಿಂಗಳುಗಳು, ಸಹ-ಮಾಲೀಕರು ಅಥವಾ ಸಿಗದ ಬಾಡಿಗೆ",
    "Also a rent below the market":
        "ಮಾರುಕಟ್ಟೆಗಿಂತ ಕಡಿಮೆ ಬಾಡಿಗೆ ಕೂಡ",
    "Earlier interest or loss":
        "ಹಿಂದಿನ ಬಡ್ಡಿ ಅಥವಾ ನಷ್ಟ",
    "Before it was finished":
        "ಮನೆ ಪೂರ್ಣಗೊಳ್ಳುವ ಮೊದಲಿನದು",
    "Matters above ₹50,000 a month":
        "ತಿಂಗಳಿಗೆ ₹50,000ಕ್ಕಿಂತ ಹೆಚ್ಚಿದ್ದರೆ ಮುಖ್ಯ",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "ಹಿಂದಿನ ನಷ್ಟ ಎಲ್ಲಿಂದ ಬಂತು ಎಂದು ನೋಡಿ. ನೀವು ವಾಸಿಸುವ ಮನೆಯ ಸಾಲದ ಬಡ್ಡಿಯಿಂದ ಆದ ನಷ್ಟವನ್ನು ಹೊಸ ಪದ್ಧತಿ ಅನುಮತಿಸುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 202(2)(b)). ನಿಮ್ಮದು ಹಾಗಿದ್ದರೆ, ಹೊಸ ಪದ್ಧತಿಯ ತೆರಿಗೆ ಇಲ್ಲಿ ತೋರಿಸಿದ್ದಕ್ಕಿಂತ ಹೆಚ್ಚಾಗುತ್ತದೆ.",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>ಇನ್ನೊಂದು ವ್ಯಾಖ್ಯಾನ.</b> ಬಾಡಿಗೆ “ಹಾಗೆ ಖಾಲಿ ಇದ್ದ ಕಾರಣ” ಕಡಿಮೆಯಾದಾಗ ಸೆಕ್ಷನ್ 21(2) ಈ ರಿಯಾಯಿತಿ ಕೊಡುತ್ತದೆ. ಖಾಲಿ ತಿಂಗಳುಗಳಿಲ್ಲದಿದ್ದರೂ ನಿಮ್ಮ ಬಾಡಿಗೆ $1ಕ್ಕಿಂತ ಕಡಿಮೆ ಇರುತ್ತಿತ್ತು, ಆದ್ದರಿಂದ ಖಾಲಿ ಇದ್ದದ್ದು ಕಾರಣವಲ್ಲ ಎಂದು ಅಧಿಕಾರಿ ಹೇಳಿ $2 ಅನ್ನು ವಾರ್ಷಿಕ ಮೌಲ್ಯವಾಗಿ ತೆಗೆದುಕೊಳ್ಳಬಹುದು. ಈ ಪುಟ ನಿಮಗೆ ಸಿಕ್ಕ ಬಾಡಿಗೆಯನ್ನು ಬಳಸುತ್ತದೆ; $3ಖಾಲಿ ಮನೆ ಮತ್ತು ಸಿಗದ ಬಾಡಿಗೆ ಪರಿಶೀಲಕ</a> ಎರಡನ್ನೂ ತೋರಿಸುತ್ತದೆ."),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "ಇನ್ನೊಂದು ವ್ಯಾಖ್ಯಾನ. ಬಾಡಿಗೆ “ಹಾಗೆ ಖಾಲಿ ಇದ್ದ ಕಾರಣ” ಕಡಿಮೆಯಾದಾಗ ಸೆಕ್ಷನ್ 21(2) ಈ ರಿಯಾಯಿತಿ ಕೊಡುತ್ತದೆ. ಖಾಲಿ ತಿಂಗಳುಗಳಿಲ್ಲದಿದ್ದರೂ ನಿಮ್ಮ ಬಾಡಿಗೆ $1ಕ್ಕಿಂತ ಕಡಿಮೆ ಇರುತ್ತಿತ್ತು, ಆದ್ದರಿಂದ ಖಾಲಿ ಇದ್ದದ್ದು ಕಾರಣವಲ್ಲ ಎಂದು ಅಧಿಕಾರಿ ಹೇಳಿ $2 ಅನ್ನು ವಾರ್ಷಿಕ ಮೌಲ್ಯವಾಗಿ ತೆಗೆದುಕೊಳ್ಳಬಹುದು. ಈ ಪುಟ ನಿಮಗೆ ಸಿಕ್ಕ ಬಾಡಿಗೆಯನ್ನು ಬಳಸುತ್ತದೆ; ಖಾಲಿ ಮನೆ ಮತ್ತು ಸಿಗದ ಬಾಡಿಗೆ ಪರಿಶೀಲಕ ಎರಡನ್ನೂ ತೋರಿಸುತ್ತದೆ."),
]
