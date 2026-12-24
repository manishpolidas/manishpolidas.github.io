"""Kannada page hi/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ಕ್ರಿಪ್ಟೋ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    title=f"ಕ್ರಿಪ್ಟೋ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್: 30% ತೆರಿಗೆ, 1% TDS, ಕನ್ನಡದಲ್ಲಿ, {Y} | {C.SITE_NAME}",
    desc="ನಿಮ್ಮ ಕ್ರಿಪ್ಟೋ ಮಾರಾಟಗಳನ್ನು ನಮೂದಿಸಿ: ಪ್ರತಿ ಲಾಭದ ಮೇಲೆ 30% ತೆರಿಗೆ, ಖರೀದಿ ವೆಚ್ಚ ಮಾತ್ರ ಕಳೆಯುತ್ತದೆ, ನಷ್ಟದ ಹೊಂದಾಣಿಕೆ ಇಲ್ಲ, 1% TDS ಕ್ರೆಡಿಟ್, ಮತ್ತು ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್, ಏರ್‌ಡ್ರಾಪ್ ಮತ್ತು ಉಡುಗೊರೆಗಳು.",
    blurb="ಪ್ರತಿ ಕ್ರಿಪ್ಟೋ ಲಾಭದ ಮೇಲೆ 30%, ನಷ್ಟದ ಹೊಂದಾಣಿಕೆ ಇಲ್ಲ, 1% TDS ಕ್ರೆಡಿಟ್, ಸ್ಟೇಕಿಂಗ್ ಮತ್ತು ಉಡುಗೊರೆಗಳು.",
    h1="ಕ್ರಿಪ್ಟೋ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    lede="ಕ್ರಿಪ್ಟೋ ಮತ್ತು ಇತರ ವರ್ಚುವಲ್ ಡಿಜಿಟಲ್ ಆಸ್ತಿಗಳ (VDA) ಲಾಭದ ಮೇಲೆ ನೇರವಾಗಿ 30% ತೆರಿಗೆ ಬೀಳುತ್ತದೆ, ಮತ್ತು ಖರೀದಿ ವೆಚ್ಚ ಮಾತ್ರ ಕಳೆಯುತ್ತದೆ. ಒಂದು ಕಾಯಿನ್‌ನ ನಷ್ಟವನ್ನು ಇನ್ನೊಂದು ಕಾಯಿನ್‌ನ ಲಾಭದಿಂದ ಅಥವಾ ಬೇರೆ ಆದಾಯದಿಂದ ಕಳೆಯಲಾಗದು. ನಿಮ್ಮ ಮಾರಾಟಗಳನ್ನು ನಮೂದಿಸಿ, ಎಷ್ಟು ತೆರಿಗೆ ಬೀಳುತ್ತದೆ, ಯಾವ ನಷ್ಟ ವ್ಯರ್ಥವಾಗುತ್ತದೆ ಮತ್ತು ಎಷ್ಟು TDS ಕ್ರೆಡಿಟ್ ಸಿಗುತ್ತದೆ ಎಂದು ನೋಡಿ.",
    small="ಕ್ರಿಪ್ಟೋವನ್ನು ಹೂಡಿಕೆ ಎಂದು ಪರಿಗಣಿಸುವ ನಿವಾಸಿ ವ್ಯಕ್ತಿಗಾಗಿ (ಲಾಭದ ಮೇಲೆ 30%). ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್ ಮತ್ತು ಏರ್‌ಡ್ರಾಪ್ ಅನ್ನು ಸಿಕ್ಕ ದಿನದ ಬೆಲೆಯಲ್ಲಿ ಸ್ಲ್ಯಾಬ್ ದರದ ಆದಾಯ ಎಂದು ಪರಿಗಣಿಸಲಾಗಿದೆ; ಕಾನೂನಿನಲ್ಲಿ ಇದಕ್ಕೆ ಪ್ರತ್ಯೇಕ ನಿಯಮ ಇಲ್ಲ, ಮತ್ತು CA ಒಬ್ಬರು ಮೈನಿಂಗ್ ಅನ್ನು ವ್ಯಾಪಾರ ಆದಾಯ ಎಂದು ಪರಿಗಣಿಸಬಹುದು. 1% TDS ಒಟ್ಟು ಮಾರಾಟದ ಮೇಲೆ ಅಂದಾಜು; ಎಕ್ಸ್‌ಚೇಂಜ್‌ಗಳು ಪ್ರತಿ ವ್ಯವಹಾರಕ್ಕೆ ಬೇರೆಬೇರೆಯಾಗಿ ಕಡಿತ ಮಾಡುತ್ತವೆ. " + SHORT,
    secs=[("ಕ್ರಿಪ್ಟೋ ಮೇಲೆ ತೆರಿಗೆ ಹೇಗೆ ಬೀಳುತ್ತದೆ", [
        "ಲಾಭದ ಮೇಲೆ 30%: ವರ್ಚುವಲ್ ಡಿಜಿಟಲ್ ಆಸ್ತಿ ಮಾರಾಟದ ಆದಾಯದ ಮೇಲೆ 30% ತೆರಿಗೆ (ಸೆಕ್ಷನ್ 115BBH, ಹೊಸ ಕಾಯ್ದೆಯಲ್ಲೂ), ಜೊತೆಗೆ 4% ಸೆಸ್ (cess) ಮತ್ತು ಅನ್ವಯಿಸಿದರೆ ಸರ್‌ಚಾರ್ಜ್ (surcharge). ಇದು ಸ್ಲ್ಯಾಬ್‌ಗೆ ಸೇರುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ₹12 ಲಕ್ಷದವರೆಗಿನ ರಿಬೇಟ್ (rebate) ಇದಕ್ಕೆ ಅನ್ವಯಿಸುವುದಿಲ್ಲ.",
        "ವೆಚ್ಚ ಮಾತ್ರ ಕಳೆಯುತ್ತದೆ: ಲಾಭ = ಸಿಕ್ಕಿದ್ದು ಮೈನಸ್ ಕೊಟ್ಟಿದ್ದು, ಖರೀದಿ ಶುಲ್ಕ ವೆಚ್ಚದಲ್ಲಿ ಸೇರಿದೆ. ಮಾರಾಟದ ಎಕ್ಸ್‌ಚೇಂಜ್ ಶುಲ್ಕ, ಗ್ಯಾಸ್ ಶುಲ್ಕ, ಇಂಟರ್ನೆಟ್ ಮತ್ತು ವಿದ್ಯುತ್ ಕಳೆಯುವುದಿಲ್ಲ.",
        "ನಷ್ಟ ವ್ಯರ್ಥವಾಗುತ್ತದೆ: ಯಾವುದೇ ವ್ಯವಹಾರದ ನಷ್ಟವನ್ನು ಬೇರೆ ಆದಾಯದಿಂದ, ಇನ್ನೊಂದು ಕ್ರಿಪ್ಟೋ ಲಾಭದಿಂದಲೂ, ಕಳೆಯಲಾಗದು, ಮತ್ತು ಮುಂದಿನ ವರ್ಷಕ್ಕೂ ಒಯ್ಯಲಾಗದು. ಪ್ರತಿ ಮಾರಾಟ ಪ್ರತ್ಯೇಕ.",
        "ಮಾರಾಟದ ಮೇಲೆ 1% TDS: ಎಕ್ಸ್‌ಚೇಂಜ್, ಅಥವಾ ನೇರ ವ್ಯವಹಾರದಲ್ಲಿ ಖರೀದಿದಾರ, ಮಾರಾಟ ಮೊತ್ತದ 1% ಕಡಿತ ಮಾಡುತ್ತಾರೆ (ಸೆಕ್ಷನ್ 194S, ಈಗ 393(1)). ಇದು ಕ್ರೆಡಿಟ್, ಪ್ರತ್ಯೇಕ ತೆರಿಗೆ ಅಲ್ಲ: ಇದು ನಿಮ್ಮ ತೆರಿಗೆಯಿಂದ ಕಳೆಯುತ್ತದೆ ಅಥವಾ ರಿಫಂಡ್ ಆಗುತ್ತದೆ.",
        "Schedule VDAಯಲ್ಲಿ ತೋರಿಸಿ: ITR-2 ಅಥವಾ ITR-3 ಸಲ್ಲಿಸಿ. ಪ್ರತಿ ಮಾರಾಟದ ದಿನಾಂಕಗಳು, ವೆಚ್ಚ, ಮಾರಾಟ ಮೊತ್ತ ಮತ್ತು ಆದಾಯವನ್ನು ತಿಳಿಸಬೇಕು. ITR-1 ಮತ್ತು ITR-4 ಸಾಲದು."]),
          ("ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್, ಏರ್‌ಡ್ರಾಪ್ ಮತ್ತು ಉಡುಗೊರೆಗಳು", [
        "ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್ ಮತ್ತು ಏರ್‌ಡ್ರಾಪ್: ಇವಕ್ಕೆ ಪ್ರತ್ಯೇಕ ನಿಯಮ ಇಲ್ಲ. ಸಿಕ್ಕ ದಿನದ ಬೆಲೆ ಸ್ಲ್ಯಾಬ್ ದರದ ಆದಾಯ, ಮತ್ತು ನಂತರ ಮಾರಿದಾಗ ಅದೇ ನಿಮ್ಮ ವೆಚ್ಚ ಎಂಬುದು ಸಾಮಾನ್ಯ ಅಭಿಪ್ರಾಯ. ಮೊತ್ತ ದೊಡ್ಡದಿದ್ದರೆ CA ಅವರನ್ನು ಕೇಳಿ.",
        "ಕ್ರಿಪ್ಟೋ ಉಡುಗೊರೆಗಳು: ಸಂಬಂಧಿಕರಿಂದ ಬಂದ ಉಡುಗೊರೆಗಳಿಗೆ ತೆರಿಗೆ ಇಲ್ಲ. ಬೇರೆಯವರಿಂದ ಬಂದ ಕ್ರಿಪ್ಟೋವನ್ನು ಇತರ ಆಸ್ತಿ (ಆಭರಣ ಅಥವಾ ಷೇರುಗಳಂತೆ) ಎಂದು ಎಣಿಸಲಾಗುತ್ತದೆ: ವರ್ಷದಲ್ಲಿ ಇವುಗಳ ಒಟ್ಟು ₹50,000 ಮೀರಿದರೆ ಪೂರ್ತಿ ಮೊತ್ತಕ್ಕೆ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆ. ಹಣದ ಉಡುಗೊರೆಗಳಿಗೆ ತಮ್ಮದೇ ₹50,000 ಮಿತಿ ಇದೆ.",
        "ಒಂದು ಕಾಯಿನ್ ಅನ್ನು ಇನ್ನೊಂದಕ್ಕೆ ಬದಲಿಸುವುದು ಆ ದಿನದ ಬೆಲೆಯಲ್ಲಿ ಮೊದಲ ಕಾಯಿನ್‌ನ ಮಾರಾಟವೇ.",
        "₹50,000ರ TDS ಮಿತಿ ವಿನಾಯಿತಿ ಅಲ್ಲ: ಅದನ್ನು ಮೀರಿದ ಮೇಲೆಯೇ ಎಕ್ಸ್‌ಚೇಂಜ್ 1% ಕಡಿತ ಶುರು ಮಾಡುತ್ತದೆ. 30% ತೆರಿಗೆ ಲಾಭದ ಮೊದಲ ರೂಪಾಯಿಯಿಂದಲೇ ಬೀಳುತ್ತದೆ, ನೀವು ಒಂದು ದಿನ ಇಟ್ಟಿರಲಿ ಅಥವಾ ಹತ್ತು ವರ್ಷ."])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "ನೀವು ಮಾರಿದ ಅಥವಾ ಇನ್ನೊಂದು ಕಾಯಿನ್‌ಗೆ ಬದಲಿಸಿದ ಪ್ರತಿ ಆಸ್ತಿಗೆ ಒಂದು ಸಾಲು.",
    "Add a sale": "ಮಾರಾಟ ಸೇರಿಸಿ", "Asset": "ಆಸ್ತಿ", "Bitcoin, an NFT or a token. Only for your own reference": "Bitcoin, NFT ಅಥವಾ ಟೋಕನ್. ನಿಮ್ಮ ಗುರುತಿಗಾಗಿ ಮಾತ್ರ",
    "Bought for": "ಖರೀದಿ ಬೆಲೆ", "What you paid for what you sold": "ಮಾರಿದ್ದಕ್ಕೆ ನೀವು ಕೊಟ್ಟದ್ದು",
    "Sold for": "ಮಾರಾಟ ಬೆಲೆ", "What you got, before the fee": "ನಿಮಗೆ ಸಿಕ್ಕಿದ್ದು, ಶುಲ್ಕಕ್ಕೆ ಮೊದಲು",
    "Fee when buying": "ಖರೀದಿಸುವಾಗಿನ ಶುಲ್ಕ", "Counts as part of the cost": "ವೆಚ್ಚದ ಭಾಗವಾಗಿ ಎಣಿಕೆ",
    "Fee when selling": "ಮಾರುವಾಗಿನ ಶುಲ್ಕ", "Not deductible: shown so you can see it is left out": "ಕಳೆಯಲಾಗದು: ಅದು ಬಿಟ್ಟುಹೋಗಿದೆ ಎಂದು ನೀವು ನೋಡಲು ತೋರಿಸಲಾಗಿದೆ",
    "Staking, mining, airdrops and gifts": "ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್, ಏರ್‌ಡ್ರಾಪ್ ಮತ್ತು ಉಡುಗೊರೆಗಳು",
    "Staking, mining and airdrop income": "ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್ ಮತ್ತು ಏರ್‌ಡ್ರಾಪ್ ಆದಾಯ",
    "The value in rupees on the day you got each reward, added up": "ಪ್ರತಿ ಬಹುಮಾನ ಸಿಕ್ಕ ದಿನದ ರೂಪಾಯಿ ಮೌಲ್ಯ, ಎಲ್ಲ ಸೇರಿಸಿ",
    "Gifts of crypto from people who are not relatives": "ಸಂಬಂಧಿಕರಲ್ಲದವರಿಂದ ಬಂದ ಕ್ರಿಪ್ಟೋ ಉಡುಗೊರೆಗಳು",
    "The value on the day, added up. Gifts from relatives are not taxed": "ಆ ದಿನದ ಮೌಲ್ಯ, ಎಲ್ಲ ಸೇರಿಸಿ. ಸಂಬಂಧಿಕರಿಂದ ಬಂದ ಉಡುಗೊರೆಗಳಿಗೆ ತೆರಿಗೆ ಇಲ್ಲ",
    "Only if you have them": "ಇದ್ದರೆ ಮಾತ್ರ", "TDS already deducted": "ಈಗಾಗಲೇ ಕಡಿತವಾದ TDS",
    "TDS limit that applies to you": "ನಿಮಗೆ ಅನ್ವಯಿಸುವ TDS ಮಿತಿ", "₹50,000 a year (most people)": "ವರ್ಷಕ್ಕೆ ₹50,000 (ಹೆಚ್ಚಿನವರಿಗೆ)", "₹10,000 a year": "ವರ್ಷಕ್ಕೆ ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "ವ್ಯಾಪಾರ ಆದಾಯ ಇಲ್ಲದ, ಅಥವಾ ₹1 ಕೋಟಿವರೆಗಿನ ವ್ಯಾಪಾರ ವಹಿವಾಟು (ವೃತ್ತಿ ₹50 ಲಕ್ಷ) ಇರುವ ವ್ಯಕ್ತಿಗಳು ಮತ್ತು HUFಗಳಿಗೆ ₹50,000; ಇತರರಿಗೆ ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS ಅಥವಾ ನಿಮ್ಮ AISನಲ್ಲಿ ತೋರಿಸಿದ TDS", "Blank: 1% of your sales is estimated": "ಖಾಲಿ: ನಿಮ್ಮ ಮಾರಾಟದ 1% ಅಂದಾಜು ಮಾಡಲಾಗುತ್ತದೆ",
    "Your other income": "ನಿಮ್ಮ ಇತರ ಆದಾಯ", "For the year, before the standard deduction. Blank if none": "ವರ್ಷಕ್ಕೆ, ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್‌ಗೆ ಮೊದಲು. ಇಲ್ಲದಿದ್ದರೆ ಖಾಲಿ",
    "Interest, rent after its 30% deduction, business profit": "ಬಡ್ಡಿ, 30% ಕಡಿತದ ನಂತರದ ಬಾಡಿಗೆ, ವ್ಯಾಪಾರ ಲಾಭ",
    "Your regime": "ನಿಮ್ಮ ತೆರಿಗೆ ಪದ್ಧತಿ", "60 and 80 change the old regime only": "60 ಮತ್ತು 80 ಹಳೆಯ ಪದ್ಧತಿಯನ್ನು ಮಾತ್ರ ಬದಲಿಸುತ್ತವೆ",
    "Deductions in the old regime": "ಹಳೆಯ ಪದ್ಧತಿಯ ಕಡಿತಗಳು", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D ಮತ್ತು ಉಳಿದವು. ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ಪರಿಗಣಿಸುವುದಿಲ್ಲ", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D ಮತ್ತು ಉಳಿದವು (ಈಗ ಸೆಕ್ಷನ್ 123ರಿಂದ 154). ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ಪರಿಗಣಿಸುವುದಿಲ್ಲ",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "ನಿಮ್ಮ ಲಾಭಗಳಿಗೆ ಅನ್ವಯಿಸುವ ತೆರಿಗೆ ದರ ತಿಳಿಯಲು ಬಳಸಲಾಗುತ್ತದೆ. ನೀವು ಭಾರತದ ನಿವಾಸಿ ಎಂದು ಪರಿಗಣಿಸಲಾಗಿದೆ.",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "ತೆರಿಗೆ ನೋಡಲು ನಿಮ್ಮ ಕ್ರಿಪ್ಟೋ ಮಾರಾಟಗಳನ್ನು ಸೇರಿಸಿ.",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "ಉಡುಗೊರೆಯಾಗಿ ಬಂದ ಕ್ರಿಪ್ಟೋವನ್ನು ಆಭರಣ ಅಥವಾ ಷೇರುಗಳಂತೆ ಇತರ ಆಸ್ತಿ ಎಂದು ಎಣಿಸಲಾಗುತ್ತದೆ: ಸಂಬಂಧಿಕರಲ್ಲದವರಿಂದ ವರ್ಷದಲ್ಲಿ ಬಂದ ₹50,000 ಅಥವಾ ಕಡಿಮೆ ಮೊತ್ತಕ್ಕೆ ತೆರಿಗೆ ಇಲ್ಲ. ಹಣದ ಉಡುಗೊರೆಗಳಿಗೆ ತಮ್ಮದೇ ₹50,000 ಮಿತಿ ಇದೆ. ತೆರಿಗೆ ನೋಡಲು ನಿಮ್ಮ ವ್ಯವಹಾರಗಳನ್ನು, ಅಥವಾ ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್ ಅಥವಾ ಏರ್‌ಡ್ರಾಪ್ ಆದಾಯವನ್ನು ಸೇರಿಸಿ.",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "ಪ್ರತಿ ಮಾರಾಟವನ್ನು ಸೇರಿಸಿ: ನೀವು ಕೊಟ್ಟದ್ದು ಮತ್ತು ನಿಮಗೆ ಸಿಕ್ಕಿದ್ದು. ಎರಡೂ ಇಲ್ಲದ ವ್ಯವಹಾರ ಏನನ್ನೂ ಸೇರಿಸುವುದಿಲ್ಲ. ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್ ಅಥವಾ ಏರ್‌ಡ್ರಾಪ್ ಆದಾಯವನ್ನೂ ನಮೂದಿಸಬಹುದು.",
    "Cost is what you paid. Nothing else is deducted": "ವೆಚ್ಚ ಎಂದರೆ ನೀವು ಕೊಟ್ಟದ್ದು. ಬೇರೇನೂ ಕಳೆಯುವುದಿಲ್ಲ",
    "Gains that are taxed": "ತೆರಿಗೆ ಬೀಳುವ ಲಾಭಗಳು", "Every trade that made money, added up. A trade that lost counts as nil": "ಹಣ ಗಳಿಸಿದ ಪ್ರತಿ ವ್ಯವಹಾರ, ಎಲ್ಲ ಸೇರಿಸಿ. ನಷ್ಟವಾದ ವ್ಯವಹಾರ ಸೊನ್ನೆ ಎಂದು ಎಣಿಕೆ",
    "Losses ignored": "ಪರಿಗಣಿಸದ ನಷ್ಟಗಳು", "They can’t be set off against any gain or carried forward": "ಇವನ್ನು ಯಾವುದೇ ಲಾಭದ ವಿರುದ್ಧ ಹೊಂದಿಸಲಾಗದು ಅಥವಾ ಮುಂದಕ್ಕೆ ಒಯ್ಯಲಾಗದು",
    "Tax on the gains at 30%": "ಲಾಭಗಳ ಮೇಲೆ 30% ತೆರಿಗೆ", "Flat rate, no slab, no exemption, no rebate": "ಸ್ಥಿರ ದರ, ಸ್ಲ್ಯಾಬ್ ಇಲ್ಲ, ವಿನಾಯಿತಿ ಇಲ್ಲ, ರಿಬೇಟ್ ಇಲ್ಲ",
    "Tax on staking, mining, airdrops and gifts": "ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್, ಏರ್‌ಡ್ರಾಪ್ ಮತ್ತು ಉಡುಗೊರೆಗಳ ಮೇಲಿನ ತೆರಿಗೆ",
    "Added to your other income and taxed at your slab rate": "ನಿಮ್ಮ ಇತರ ಆದಾಯಕ್ಕೆ ಸೇರಿಸಿ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆ",
    "Total extra tax": "ಒಟ್ಟು ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "ಕ್ರಿಪ್ಟೋ ಸೇರಿಸಿದ ತೆರಿಗೆ ಮೈನಸ್ ಕ್ರಿಪ್ಟೋ ಇಲ್ಲದ ತೆರಿಗೆ (ಸರ್‌ಚಾರ್ಜ್ ಮತ್ತು 4% ಸೆಸ್ ಸೇರಿ)",
    "Less TDS deducted (from your statement)": "ಕಡಿತವಾದ TDS ಕಳೆಯಿರಿ (ನಿಮ್ಮ ಸ್ಟೇಟ್‌ಮೆಂಟ್‌ನಿಂದ)", "Less 1% TDS (estimated)": "1% TDS ಕಳೆಯಿರಿ (ಅಂದಾಜು)",
    "As shown in Form 26AS or your AIS": "Form 26AS ಅಥವಾ ನಿಮ್ಮ AISನಲ್ಲಿ ತೋರಿಸಿದಂತೆ", "Refund due": "ಬರಬೇಕಾದ ರಿಫಂಡ್",
    "Losses don’t offset gains.": "ನಷ್ಟಗಳು ಲಾಭಗಳಿಂದ ಕಳೆಯುವುದಿಲ್ಲ.", "No tax, and no relief.": "ತೆರಿಗೆ ಇಲ್ಲ, ಮತ್ತು ಯಾವುದೇ ರಿಯಾಯಿತಿಯೂ ಇಲ್ಲ.",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>ತೆರಿಗೆ ಇಲ್ಲ, ಮತ್ತು ಯಾವುದೇ ರಿಯಾಯಿತಿಯೂ ಇಲ್ಲ.</b> ಕ್ರಿಪ್ಟೋ ನಷ್ಟವನ್ನು ಸಂಬಳ, ಷೇರುಗಳು ಅಥವಾ ಇತರ ಕ್ರಿಪ್ಟೋದ ವಿರುದ್ಧ ಹೊಂದಿಸಲಾಗದು, ಮತ್ತು ಮುಂದಕ್ಕೆ ಒಯ್ಯಲಾಗದು.",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "ಕ್ರಿಪ್ಟೋ ನಷ್ಟವನ್ನು ಸಂಬಳ, ಷೇರುಗಳು ಅಥವಾ ಇತರ ಕ್ರಿಪ್ಟೋದ ವಿರುದ್ಧ ಹೊಂದಿಸಲಾಗದು, ಮತ್ತು ಮುಂದಕ್ಕೆ ಒಯ್ಯಲಾಗದು.",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "ಮಾರುವಾಗ ನೀವು ಕೊಟ್ಟ ಶುಲ್ಕ ಕಳೆಯುವುದಿಲ್ಲ: ಖರೀದಿ ವೆಚ್ಚ ಮಾತ್ರ ಎಣಿಕೆಗೆ ಬರುತ್ತದೆ. TDS ಮಾರಾಟ ಮೊತ್ತದ ಮೇಲೆ ಮತ್ತು 30% ಲಾಭದ ಮೇಲೆ.",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "ವ್ಯವಹಾರ ನಡೆಸುವ ಎಕ್ಸ್‌ಚೇಂಜ್ 1% TDS ಕಡಿತ ಮಾಡಿ ಅದನ್ನು Form 26AS ಮತ್ತು ನಿಮ್ಮ AISನಲ್ಲಿ ತೋರಿಸುತ್ತದೆ. ಅಲ್ಲಿನ ಅಂಕಿಯನ್ನು ಬಳಸಿ; ಪ್ರತಿ ವ್ಯವಹಾರಕ್ಕೆ ಬೇರೆಯಾಗಿ ಕಡಿತವಾಗಬಹುದು, ಆದ್ದರಿಂದ ಮೇಲಿನ ಅಂದಾಜು ಸ್ಥೂಲ.",
    "No tax on your crypto this year": "ಈ ವರ್ಷ ನಿಮ್ಮ ಕ್ರಿಪ್ಟೋ ಮೇಲೆ ತೆರಿಗೆ ಇಲ್ಲ", "Taxed at your slab rate, not 30%.": "30% ಅಲ್ಲ, ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆ.",
    "Advance tax on the gain": "ಲಾಭದ ಮೇಲೆ ಮುಂಗಡ ತೆರಿಗೆ", "Which ITR form to file": "ಯಾವ ITR ಫಾರ್ಮ್ ಸಲ್ಲಿಸಬೇಕು",
    "Tax on more than one house": "ಒಂದಕ್ಕಿಂತ ಹೆಚ್ಚು ಮನೆಗಳ ಮೇಲೆ ತೆರಿಗೆ", "Home loan tax benefit": "ಗೃಹ ಸಾಲದ ತೆರಿಗೆ ಲಾಭ",
    "A rate above 100% is not allowed here, so we used 100%.": "ಇಲ್ಲಿ 100%ಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ದರ ಅನುಮತಿಸುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ 100% ಬಳಸಿದ್ದೇವೆ.",
    "Trade": "ವ್ಯವಹಾರ", "Tax at 30%": "30% ತೆರಿಗೆ", "Taxed gains": "ತೆರಿಗೆ ಬೀಳುವ ಲಾಭಗಳು",
    "Tax on gains": "ಲಾಭಗಳ ಮೇಲಿನ ತೆರಿಗೆ", "Tax on staking, mining, airdrops, gifts": "ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್, ಏರ್‌ಡ್ರಾಪ್, ಉಡುಗೊರೆಗಳ ಮೇಲಿನ ತೆರಿಗೆ", "TDS credit": "TDS ಕ್ರೆಡಿಟ್",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2ಕ್ಕೆ ಮಾರಾಟ, ವೆಚ್ಚ $3 ಕಳೆದು"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "ವೆಚ್ಚ: ನೀವು ಕೊಟ್ಟ $1 ಮತ್ತು ಖರೀದಿ ಶುಲ್ಕ $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "ಮಾರಾಟ ಮೊತ್ತದ 1%, ವರ್ಷದಲ್ಲಿ ಮಾರಾಟ $1 ಮೀರಿದಾಗ"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>ನಷ್ಟಗಳು ಲಾಭಗಳಿಂದ ಕಳೆಯುವುದಿಲ್ಲ.</b> ಇತರ ವ್ಯವಹಾರಗಳಲ್ಲಿ $2 ಕಳೆದುಕೊಂಡಿದ್ದರೂ ನೀವು $1 ಲಾಭದ ಮೇಲೆ 30% ಕಟ್ಟುತ್ತೀರಿ. ನಷ್ಟವನ್ನು ಹೊಂದಿಸಲು ಸಾಧ್ಯವಿದ್ದಿದ್ದರೆ ನೀವು $3 ಕಟ್ಟುತ್ತಿದ್ದಿರಿ; ಈ ನಿಯಮದಿಂದ ನಿಮಗೆ $4 ಹೆಚ್ಚು ಖರ್ಚು."),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "ಇತರ ವ್ಯವಹಾರಗಳಲ್ಲಿ $2 ಕಳೆದುಕೊಂಡಿದ್ದರೂ ನೀವು $1 ಲಾಭದ ಮೇಲೆ 30% ಕಟ್ಟುತ್ತೀರಿ. ನಷ್ಟವನ್ನು ಹೊಂದಿಸಲು ಸಾಧ್ಯವಿದ್ದಿದ್ದರೆ ನೀವು $3 ಕಟ್ಟುತ್ತಿದ್ದಿರಿ; ಈ ನಿಯಮದಿಂದ ನಿಮಗೆ $4 ಹೆಚ್ಚು ಖರ್ಚು."),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "ಮಾರುವಾಗ ನೀವು ಕೊಟ್ಟ ಶುಲ್ಕ, ಇಲ್ಲಿ $1, ಕಳೆಯುವುದಿಲ್ಲ: ಖರೀದಿ ವೆಚ್ಚ ಮಾತ್ರ ಎಣಿಕೆಗೆ ಬರುತ್ತದೆ. TDS ಮಾರಾಟ ಮೊತ್ತದ ಮೇಲೆ ಮತ್ತು 30% ಲಾಭದ ಮೇಲೆ."),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "ಸಂಬಂಧಿಕರಲ್ಲದವರಿಂದ ಕ್ರಿಪ್ಟೋ ರೂಪದಲ್ಲಿ ಬಂದ $1 ಉಡುಗೊರೆಗಳು ವರ್ಷದಲ್ಲಿ ₹50,000 ಅಥವಾ ಕಡಿಮೆ, ಆದ್ದರಿಂದ ತೆರಿಗೆ ಇಲ್ಲ. ಕ್ರಿಪ್ಟೋವನ್ನು ಇತರ ಆಸ್ತಿ ಎಂದು ಎಣಿಸಲಾಗುತ್ತದೆ: ವರ್ಷದಲ್ಲಿ ಅವರಿಂದ ಬಂದ ಆಭರಣ, ಷೇರುಗಳು ಅಥವಾ ಅಂಥ ಉಡುಗೊರೆಗಳನ್ನು ಈ ಮೊತ್ತಕ್ಕೆ ಸೇರಿಸಿ; ಹಣದ ಉಡುಗೊರೆಗಳಿಗೆ ತಮ್ಮದೇ ₹50,000 ಮಿತಿ ಇದೆ. ಸಂಬಂಧಿಕರ ಉಡುಗೊರೆಗಳಿಗೆ ಎಂದೂ ತೆರಿಗೆ ಇಲ್ಲ."),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "ನಿಮ್ಮ ಕ್ರಿಪ್ಟೋ ಆದಾಯದ ಮೇಲೆ ತೆರಿಗೆ: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "ನಿಮ್ಮ ಕ್ರಿಪ್ಟೋ ಮೇಲೆ ತೆರಿಗೆ: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 ಲಾಭದ ಮೇಲೆ 30% ತೆರಿಗೆ$2. $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 ಲಾಭದ ಮೇಲೆ 30% ತೆರಿಗೆ$2."),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", ಜೊತೆಗೆ ಸ್ಟೇಕಿಂಗ್, ಮೈನಿಂಗ್, ಏರ್‌ಡ್ರಾಪ್ ಅಥವಾ ಉಡುಗೊರೆಗಳ $1 ಆದಾಯದ ಮೇಲೆ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆ"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 TDS ನಂತರ ನೀವು $2 ಕಟ್ಟಬೇಕು."),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 TDS ತೆರಿಗೆಗಿಂತ ಹೆಚ್ಚು: $2 ರಿಫಂಡ್ ನಿರೀಕ್ಷಿಸಿ."),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1ಕ್ಕೆ ನನ್ನ ಕ್ರಿಪ್ಟೋ ತೆರಿಗೆ: $2 ($3 ಲಾಭದ ಮೇಲೆ 30%)."),
]
