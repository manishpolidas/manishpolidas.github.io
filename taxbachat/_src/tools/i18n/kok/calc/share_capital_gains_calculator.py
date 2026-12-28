"""Konkani page kok/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>वारसो वा भेट.</b> तुमचो खर्च म्हळ्यार आदल्या मालकान दिल्लें तें, आनी तांणी दवरिल्लो तेंप तुमचो म्हूण मेजतात (आयकर कायदो, 2025, कलम 73(1), तक्तो क्रमांक 1; कलम 2(101)(c) आनी 90(9)-(10); पोरनीं कलमां 49(1) आनी 2(42A)). 31 जानेवारी 2018 चो नेम आदल्या मालकाच्या विकतें घेतिल्ल्या तारखे प्रमाण लागता.")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on kok/<slug>/ only advance-tax-calculator has a Konkani page, so the other two go up a level.
_NEXT_HI = ("<b>फुडें कितें करचें:</b> <a href=\"../advance-tax-calculator/\">फायद्याचेर आगाव कर लागूं येता</a> · <a hreflang=\"en-IN\" href=\"../../which-itr-form/\">खंयचो ITR फॉर्म? (अल्प मुदतीचो फायदो, वा ₹1.25 लाखां वयलो दीर्घ मुदतीचो फायदो, आसल्यार सादारणपणान ITR-2)</a> · <a hreflang=\"en-IN\" href=\"../../capital-gains-statement-analyser/\">ब्रोकराचें स्टेटमेंट आसा?</a>")

PAGE = dict(
    name="शेअर भांडवली फायदो (capital gains) कॅल्क्युलेटर",
    title=f"शेअर भांडवली फायदो कॅल्क्युलेटर: STCG, LTCG, ₹1.25 लाखांची सूट, कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="विकिल्ले शेअर घालात: दर एका विक्रीचेर फायदो वा लुकसाण, अल्प मुदतीचो वा दीर्घ मुदतीचो, ₹1.25 लाखांची करमुक्त मर्यादा, 2018 चो खर्चाचो नेम आनी तुमच्या हेर उत्पन्नाच्या वयर लागपी कर.",
    blurb="विकिल्ल्या शेअरांचेर फायदो वा लुकसाण, अल्प मुदतीचो वा दीर्घ मुदतीचो, ₹1.25 लाखांची सूट आनी कर.",
    h1="शेअर भांडवली फायदो (capital gains) कॅल्क्युलेटर",
    lede="तुमी विकिल्ले शेअर घालात: केन्ना विकतें घेतले आनी केन्ना विकले, कितले, आनी दोनूय दर. तुमकां दर एका विक्रीचेर फायदो वा लुकसाण, तो अल्प मुदतीचो वा दीर्घ मुदतीचो, ताचो कितलो भाग करमुक्त, आनी तुमच्या हेर उत्पन्नाच्या वयर ताचेर कितलो कर लागता तें दिसतलें.",
    small="शेअर भारतीय एक्सचेंजार STT भरून विकले, तुमी ते गुंतवणूकदारा भशेन दवरतात, ट्रेडरा भशेन न्हय, आनी तुमची सगळी विक्री एकाच कर वर्सांत आसा अशें मानलां. दर 23 जुलय 2024 सावन जाल्ल्या विक्रे खातीर." + SHORT,
    secs=[("शेअरांचेर कर कसो काडटात", [
        "फायदो: विक्रीची रकम, वजा विकपाची ब्रोकरेज आनी हेर शुल्क, वजा शेअरांचो खर्च (विकतें घेवपाच्या शुल्का सयत). STT वजा जायना.",
        "कितले म्हयने दवरले: वळेरेंतले (listed) शेअर 12 म्हयन्यां परस चड दवरल्यार दीर्घ मुदतीचे, वळेरे भायले (unlisted) 24 म्हयन्यां परस चड. मुदतीच्या निमण्या दिसा केल्ली विक्री अजून अल्प मुदतीची.",
        "2018 चो नेम: 1 फेब्रुवारी 2018 आदीं विकतें घेतिल्ल्या वळेरेंतल्या शेअरांचो खर्च, तुमी दिल्लो दर आनी (31 जानेवारी 2018 चो दर आनी विक्रीचो दर हांतलो उणो) हांतलो जो चड तो मानतात.",
        "लुकसाणीचें समायोजन: अल्प मुदतीचें लुकसाण खंयच्याय फायद्यांतल्यान वजा जाता, दीर्घ मुदतीचें लुकसाण फकत दीर्घ मुदतीच्या फायद्यांतल्यान. उरिल्लें लुकसाण 8 वर्सां फुडें वता, रिटर्न वेळार भरला जाल्यार.",
        "₹1.25 लाखांची सूट: वळेरेंतल्या शेअरां आनी इक्विटी फंडांच्या दीर्घ मुदतीच्या फायद्याचे पयले ₹1,25,000 दर वर्सा करमुक्त. ही वर्साच्या सगळ्या विक्रे आनी फंडां खातीर एकूच मर्यादा.",
        "कर: वळेरेंतल्या शेअरांचो अल्प मुदतीचो फायदो 20%, दीर्घ मुदतीचो 12.5%. वळेरे भायल्या शेअरांचो अल्प मुदतीचो फायदो तुमच्या उत्पन्नांत जोडून स्लॅब दरान. मागीर अधिभार (surcharge), ह्या फायद्यांचेर 15% मेरेन मर्यादीत, आनी 4% उपकर (cess)."]),
          ("लक्षांत दवरात", [
        "₹1.25 लाख, 2018 चो नेम आनी अधिभाराची 15% मर्यादा पोरणी आनी नवी, दोनूय पद्दतींनी सारकीं. नव्या पद्दतींत 87A ची सूट (rebate) ह्या फायद्यांचो कर उणो करिना.",
        "निवासीचें हेर उत्पन्न मूळ सुटे मर्यादे परस उणें आसल्यार, उरिल्लो भाग पयलीं फायद्यांतल्यान वजा जाता.",
        "डिमॅट खात्यांतले शेअर ते विकतें घेतिल्ल्या क्रमानूच विकले अशें मानतात (पयलीं आयलें, पयलीं गेलें). जायत्या दिसांनी विकतें घेतिल्ले आसल्यार दर एका खेपेची वेगळी वळ घालात.",
        "वारसो वा भेट म्हूण मेळिल्ले शेअर: आदल्या मालकाचो खर्च आनी तांणी दवरिल्लो तेंप तुमचो म्हूण मेजतात.",
        "इंट्राडे आनी F&O वेव्हार धंद्याचें उत्पन्न, भांडवली फायदो न्हय. 2026-27 सावन कंपनीचो बायबॅक (buyback) लेगीत भांडवली फायदो: तो बायबॅकाच्या दराचेर विक्री म्हूण घालात."])])

W = {
    "Jan": "जानेवारी", "Feb": "फेब्रुवारी", "Mar": "मार्च", "Apr": "एप्रील", "Jun": "जून", "Jul": "जुलय", "Aug": "ऑगस्ट",
    "Sep": "सप्टेंबर", "Oct": "ऑक्टोबर", "Nov": "नोव्हेंबर", "Dec": "डिसेंबर",
    "the purchase date": "विकतें घेतिल्ली तारीक", "the sale date": "विकिल्ली तारीक", "the quantity": "संख्या",
    "the buy price": "विकतें घेतिल्लो दर", "the sell price": "विकिल्लो दर",
    "long-term, 12.5% over ₹1.25 lakh": "दीर्घ मुदतीचो, ₹1.25 लाखां वयर 12.5%", "short-term, 20%": "अल्प मुदतीचो, 20%",
    "long-term, 12.5%": "दीर्घ मुदतीचो, 12.5%", "short-term, slab rate": "अल्प मुदतीचो, स्लॅब दर",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "शेअर कशे मेळ्ळे",
    "Did you buy the shares you sold, or inherit them?": "विकिल्ले शेअर तुमी विकतें घेतिल्ले, वा वारशान मेळिल्ले?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>विकतें घेतिल्ले</b>: तुमची विकतें घेतिल्ली तारीक आनी दर घालात. <b>वारसो, भेट वा मृत्यूपत्रा वरवीं मेळिल्ले</b>: आदल्या मालकाची विकतें घेतिल्ली तारीक आनी खर्च घालात, कारण तांणी दवरिल्लो तेंप आनी खर्च तुमचो म्हूण मेजतात.",
    "Bought them": "विकतें घेतिल्ले", "Inherited, or got by gift or will": "वारसो, भेट वा मृत्यूपत्रा वरवीं मेळिल्ले",
    "Your sales": "तुमची विक्री", "Sale": "विक्री",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "विकिल्ल्या दर एका खरेदेची एक वळ. वेगवेगळ्या दिसांनी विकतें घेतिल्ले शेअर विकले? दर एका दिसाची एक वळ जोडात.",
    "Share name": "शेअराचें नांव", "Optional, to tell the sales apart": "पर्यायी, विक्री वेगळी वळखुपाक",
    "Kind of share": "शेअराचो प्रकार", "Listed share, bought and sold on an exchange": "वळेरेंतलो (listed) शेअर, एक्सचेंजार विकतें घेतिल्लो आनी विकिल्लो",
    "Listed share, STT not paid when you bought it": "वळेरेंतलो शेअर, विकतें घेतना STT भरूंक ना", "Unlisted share": "वळेरे भायलो (unlisted) शेअर",
    "Bought on": "विकतें घेतिल्ली तारीक", "Sold on": "विकिल्ली तारीक", "Quantity": "संख्या", "Number of shares sold": "विकिल्ल्या शेअरांची संख्या",
    "Buy price a share": "दर एका शेअराचो खरेदी दर", "₹, without charges. 0 for bonus shares.": "₹, शुल्का बगर. बोनस शेअरां खातीर 0.",
    "Sell price a share": "दर एका शेअराचो विक्री दर", "₹, without charges": "₹, शुल्का बगर",
    "Charges and the 2018 price": "शुल्क आनी 2018 चो दर",
    "Charges when buying": "विकतें घेतना शुल्क", "Brokerage, stamp duty, GST on them. Leave out STT.": "ब्रोकरेज, मुद्रांक शुल्क, तांचेर GST. STT धरूं नाकात.",
    "Charges when selling": "विकतना शुल्क", "Brokerage, DP charges, GST on them. Leave out STT.": "ब्रोकरेज, DP शुल्क, तांचेर GST. STT धरूं नाकात.",
    "Price on 31 January 2018 a share": "31 जानेवारी 2018 दिसा दर एका शेअराचो दर",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "फकत 1 फेब्रुवारी 2018 आदीं विकतें घेतिल्ल्या वळेरेंतल्या शेअरां खातीर: त्या दिसाचो सगळ्यांत ऊंच दर",
    "Add another sale": "आनीक एक विक्री जोडात",
    "Your income": "तुमचें उत्पन्न", "Your other taxable income this year": "ह्या वर्सा तुमचें हेर कर लागपी उत्पन्न",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "पगार, व्याज, भाडें आदी, वजावटी उपरांत, ह्या फायद्यां बगर. ना जाल्यार 0.",
    "Tax regime": "कर पद्दत",     "Where you live for tax": "करा खातीर तुमी खंयचे निवासी",
    "The rest of your year": "तुमच्या वर्साचो उरिल्लो भाग",
    "Other long-term gains on listed shares and equity funds this year": "ह्या वर्सा वळेरेंतल्या शेअरां आनी इक्विटी फंडांचो हेर दीर्घ मुदतीचो फायदो",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "हेर कडेन विकिल्ले. ₹1.25 लाखांची करमुक्त मर्यादा ह्या सगळ्यांनी वांटून घेतात.",
    "Other short-term gains on listed shares and equity funds this year": "ह्या वर्सा वळेरेंतल्या शेअरां आनी इक्विटी फंडांचो हेर अल्प मुदतीचो फायदो",
    "Taxed at 20%": "20% न कर",
    "Long-term capital losses brought forward": "आदल्या वर्सां वयल्यान फुडें हाडिल्लें दीर्घ मुदतीचें भांडवली लुकसाण",
    "From returns for the last 8 years, filed on time": "फाटल्या 8 वर्सांच्या वेळार भरिल्ल्या रिटर्नां वयल्यान",
    "Short-term capital losses brought forward": "आदल्या वर्सां वयल्यान फुडें हाडिल्लें अल्प मुदतीचें भांडवली लुकसाण",
    "Can meet any capital gain": "खंयच्याय भांडवली फायद्यांतल्यान वजा जावंक शकता",
    "Previous owner’s purchase date": "आदल्या मालकाची विकतें घेतिल्ली तारीक", "Previous owner’s cost a share": "आदल्या मालकाचो दर एका शेअराचो खर्च",
    "Previous owner’s charges when buying": "आदल्या मालकाचें विकतें घेतना शुल्क",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "फायदो आनी कर पळोवंक एक विक्री जोडात.",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "एक विक्री जोडात: विकतें घेतिल्ली आनी विकिल्ली तारीक, संख्या आनी दोनूय दर.",
    "No tax": "कर ना", "<em>No tax</em> on these sales": "ह्या विक्रेचेर <em>कर ना</em>",
    "Losses cancel the gains.": "लुकसाणीन फायदो सारको केलो.",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "हो फायदो वळेरेंतल्या शेअरां आनी इक्विटी फंडांचो दीर्घ मुदतीचो फायदो, वर्साच्या करमुक्त ₹1.25 लाखां भितर.",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "तुमचें हेर उत्पन्न इतलें उणें की उरिल्ली मूळ सूट वा सूट (rebate) कर धांपता.",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "वळेरेंतल्या शेअरां आनी इक्विटी फंडांचेर तुमचो दीर्घ मुदतीचो फायदो ₹1.25 लाखांच्या मुक्त मर्यादे भितर आसा.",
    "Held": "कितलो तेंप दवरले", "Taxed as": "कर कसो", "Cost": "खर्च", "Sale value less charges": "विक्रीची रकम, वजा शुल्क", "Gain or loss": "फायदो वा लुकसाण",
    "Short-term, listed shares (20%)": "अल्प मुदतीचो, वळेरेंतले शेअर (20%)", "Short-term, unlisted shares (your slab rate)": "अल्प मुदतीचो, वळेरे भायले शेअर (तुमचो स्लॅब दर)",
    "Long-term, listed shares": "दीर्घ मुदतीचो, वळेरेंतले शेअर", "Long-term, unlisted shares (12.5%)": "दीर्घ मुदतीचो, वळेरे भायले शेअर (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "दीर्घ मुदतीचो, ₹1.25 लाखां वयर 12.5%", "Short-term, 20%": "अल्प मुदतीचो, 20%",
    "Long-term, 12.5%": "दीर्घ मुदतीचो, 12.5%", "Short-term, slab rate": "अल्प मुदतीचो, स्लॅब दर",
    "Of which tax-free, up to ₹1.25 lakh a year": "हातूंत करमुक्त, वर्साक ₹1.25 लाखां मेरेन",
    "Your tax with these gains": "ह्या फायद्यां सयत तुमचो कर", "Your tax without them": "तांचे बगर तुमचो कर", "Extra tax": "चड कर",
    "Next steps:": "फुडें कितें करचें:", "Gains can mean advance tax": "फायद्याचेर आगाव कर लागूं येता",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "खंयचो ITR फॉर्म? (अल्प मुदतीचो फायदो, वा ₹1.25 लाखां वयलो दीर्घ मुदतीचो फायदो, आसल्यार सादारणपणान ITR-2)",
    "Got a broker statement?": "ब्रोकराचें स्टेटमेंट आसा?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "वारसो वा भेट.", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“शुल्क आनी 2018 चो दर” हातूंत 31 जानेवारी 2018 चो सगळ्यांत ऊंच दर घालात; तुमचो खर्च वाडूं येता, आनी फायदो उणो जाता.",
    "Other gains you entered": "तुमी घाल्लो हेर फायदो", "Losses set off": "लुकसाणीचें समायोजन",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "अल्प मुदतीचें लुकसाण खंयच्याय फायद्यांतल्यान वजा जाता, दीर्घ मुदतीचें लुकसाण फकत दीर्घ मुदतीच्या फायद्यांतल्यान. फुडें हाडिल्लें लुकसाणूय अशेंच चलता.",
    "Tax-free long-term gains on listed shares and equity funds": "वळेरेंतल्या शेअरां आनी इक्विटी फंडांचो करमुक्त दीर्घ मुदतीचो फायदो",
    "Tax on your income and these gains": "तुमचें उत्पन्न आनी ह्या फायद्यांचेर कर",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "स्लॅब, खाशेले दर, सूट (rebate), अधिभार (surcharge) आनी उपकर (cess), स्लॅब कॅल्क्युलेटराच्या त्याच हिशोबान",
    "Less tax without them": "वजा: तांचे बगर कर", "Your other income, and any other gains you entered": "तुमचें हेर उत्पन्न, आनी तुमी घाल्लो हेर खंयचोय फायदो",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (रोखे वेव्हार कर) फायद्यांतल्यान वजा जायना. अल्प मुदतीच्या फायद्या खातीर विक्रेचेर STT भरिल्लो आसूंक जाय; वळेरेंतल्या शेअरांच्या दीर्घ मुदतीच्या फायद्या खातीर खरेदेचेरूय, सरकारान अधिसूचीत केल्ल्यो सुटी सोडून. दर 23 जुलय 2024 सावन जाल्ल्या विक्रे खातीर.",
    "Bought": "विकतें घेतलें", "Sold": "विकलें",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "विक्री $1"),
    (r"^Trade (\d+)$", "वेव्हार $1"),
    (r"^Table: (.+) \(scrollable\)$", "तक्तो: $1 (स्क्रोल करात)"),
    (r"^1 month$", "1 म्हयनो"),
    (r"^(\d+) months?$", "$1 म्हयने"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 आनी $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 आनी $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "विक्री $1 अजून मेजूंक ना: $2 घालात."),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "विक्री $1: विक्रीची तारीक खरेदेच्या तारखे आदीं आसा. दोनूय तारखो तपासात."),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "विक्री $1 23 जुलय 2024 आदलो, जेन्ना आतांचे भांडवली फायद्याचे दर सुरू जाले. हो कॅल्क्युलेटर त्या तारखेर वा ते उपरांत जाल्ल्या विक्रे खातीर."),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "तुमची विक्री वेगवेगळ्या कर वर्सांनी आसा ($1). दर एका वर्साची आपली ₹1.25 लाखांची सूट आनी स्लॅब आसात, देखून एका फावटीं एका वर्साची विक्री घालात."),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "ह्या विक्रेचेर कर: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> चें लुकसाण, देखून कर ना"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "हो तुमच्या $2 च्या फायद्याचो $1."),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 चें लुकसाण 8 वर्सां फुडें वता, तुमी निमण्या तारखे मेरेन रिटर्न भरल्यार."),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "ही विक्री कर वर्स $1 उपरांतची; आंकडे $2 च्या स्लॅबां प्रमाण."),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>विक्री $1 1 फेब्रुवारी 2018 आदीं विकतें घेतिल्ली.</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "विक्री $1 1 फेब्रुवारी 2018 आदीं विकतें घेतिल्ली."),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>विक्री $1:</b> $2"),
    (r"^Sale (\d+):$", "विक्री $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 जानेवारी 2018 च्या मोलाक लागून खर्च $1 वयल्यान वाडून $2 जाला."),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>विक्री $1 दीर्घ मुदतीची जावंक $2 दीस उणे.</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "विक्री $1 दीर्घ मुदतीची जावंक $2 दीस उणे."),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 दिसा वा ते उपरांत विकले आसते जाल्यार फायद्याचेर 20% बदला 12.5% कर लागतो."),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; खर्च $2. $3 दवरले: $4."),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 विक्री$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 शुल्क = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", वजा $1 शुल्क"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 जानेवारी 2018 खातीर वाडून $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "दीर्घ मुदतीचो $1, अल्प मुदतीचो $2. हे त्याच मर्यादांनी मेजतात."),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "वर्साचे पयले $1 (आयकर कायदो, 2025 चें कलम 198; आदीं 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 त म्हज्या शेअर विक्रेचेर कर: $3 च्या फायद्याचेर $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "लिस्टेड मानलां",
    "Regime and residence":
        "पद्दत आनी निवास",
    "New, resident":
        "नवी, निवासी",
    "Inherited, a gift?":
        "वारसान मेळ्ळां, वा भेट?",
})
