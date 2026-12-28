"""Marathi page mr/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>वारसा किंवा भेट.</b> तुमची खरेदी किंमत म्हणजे आधीच्या मालकाने दिलेली किंमत, आणि त्यांनी ठेवलेला काळ तुमचा धरला जातो "
           "(आयकर कायदा, 2025, कलम 73(1), तक्ता क्रम 1; कलमे 2(101)(c) आणि 90(9)-(10); जुनी कलमे 49(1) आणि 2(42A)). "
           "31 जानेवारी 2018 चा नियम आधीच्या मालकाच्या खरेदीच्या तारखेपासून लागू होतो.")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Marathi page, so the other two go up a level.
_NEXT_HI = ('<b>पुढे काय करावे:</b> <a href="../advance-tax-calculator/">नफ्यावर आगाऊ कर लागू शकतो</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">कोणता ITR फॉर्म? (अल्पकालीन नफा, किंवा ₹1.25 लाखांपेक्षा जास्त दीर्घकालीन नफा असेल तर सहसा ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">ब्रोकरचे स्टेटमेंट आहे?</a>')

PAGE = dict(
    name="शेअर्सवरील भांडवली नफा (capital gains) कॅल्क्युलेटर",
    title=f"शेअर्सवरील भांडवली नफा कॅल्क्युलेटर: STCG, LTCG, ₹1.25 लाखांची सूट, मराठीत, {Y} | {C.SITE_NAME}",
    desc="विकलेले शेअर्स भरा: प्रत्येक विक्रीवर नफा किंवा तोटा, अल्पकालीन किंवा दीर्घकालीन, ₹1.25 लाखांची करमुक्त मर्यादा, 2018 च्या खरेदी किमतीचा नियम "
         "आणि तुमच्या इतर उत्पन्नाच्या वर लागणारा कर.",
    blurb="विकलेल्या शेअर्सवर नफा किंवा तोटा, अल्पकालीन किंवा दीर्घकालीन, ₹1.25 लाखांची सूट आणि कर.",
    h1="शेअर्सवरील भांडवली नफा (capital gains) कॅल्क्युलेटर",
    lede="तुम्ही विकलेले शेअर्स भरा: केव्हा खरेदी केले आणि केव्हा विकले, किती, आणि दोन्ही भाव. तुम्हाला प्रत्येक विक्रीवर नफा किंवा तोटा मिळेल, तो अल्पकालीन आहे की "
         "दीर्घकालीन, त्याचा किती भाग करमुक्त आहे, आणि तुमच्या इतर उत्पन्नाच्या वर त्यावर किती कर लागतो.",
    small="शेअर्स भारतीय एक्सचेंजवर STT भरून विकले, तुम्ही ते ट्रेडर म्हणून नव्हे तर गुंतवणूकदार म्हणून ठेवता, आणि तुमची सर्व "
          "विक्री एकाच कर वर्षात आहे, असे गृहीत धरले आहे. दर 23 जुलै 2024 पासून झालेल्या विक्रीसाठी आहेत. " + SHORT,
    secs=[("शेअर्सवरील कर कसा काढला जातो", [
        "नफा: विक्रीची रक्कम, वजा विक्रीचे ब्रोकरेज आणि इतर शुल्क, वजा शेअर्सची खरेदी किंमत (खरेदीच्या शुल्कासह). STT वजा होत नाही.",
        "किती महिने ठेवले: सूचीबद्ध (listed) शेअर्स 12 महिन्यांपेक्षा जास्त ठेवले तर दीर्घकालीन, असूचीबद्ध (unlisted) 24 महिन्यांपेक्षा जास्त. "
        "कालावधीच्या अगदी शेवटच्या दिवशी केलेली विक्री अजूनही अल्पकालीन आहे.",
        "2018 चा नियम: 1 फेब्रुवारी 2018 पूर्वी खरेदी केलेल्या सूचीबद्ध शेअर्सची खरेदी किंमत, तुम्ही दिलेला भाव आणि (31 जानेवारी 2018 चा भाव आणि विक्रीचा भाव यांपैकी कमी) "
        "यांपैकी जो जास्त असेल तो धरला जातो.",
        "तोटा समायोजन: अल्पकालीन तोटा कोणत्याही नफ्यातून वजा होतो, दीर्घकालीन तोटा फक्त दीर्घकालीन नफ्यातून. उरलेला तोटा 8 वर्षे पुढे जातो, जर रिटर्न वेळेवर भरले असेल.",
        "₹1.25 लाखांची सूट: सूचीबद्ध शेअर्स आणि इक्विटी फंडांच्या दीर्घकालीन नफ्याचे पहिले ₹1,25,000 दरवर्षी करमुक्त आहेत. ही वर्षभरातील सर्व विक्री आणि फंडांसाठी एकच मर्यादा आहे.",
        "कर: सूचीबद्ध शेअर्सचा अल्पकालीन नफा 20%, दीर्घकालीन 12.5%. असूचीबद्ध शेअर्सचा अल्पकालीन नफा तुमच्या उत्पन्नात जोडून स्लॅब दराने. "
        "मग अधिभार (surcharge), या नफ्यावर 15% पर्यंत मर्यादित, आणि 4% उपकर (cess)."]),
          ("लक्षात ठेवा", [
        "₹1.25 लाख, 2018 चा नियम आणि अधिभाराची 15% मर्यादा जुन्या आणि नवीन, दोन्ही करप्रणालींमध्ये सारख्याच आहेत. नवीन करप्रणालीत 87A ची सूट (rebate) "
        "या नफ्यावरील कर कमी करत नाही.",
        "रहिवाशाचे इतर उत्पन्न मूळ सूट मर्यादेपेक्षा कमी असेल, तर उरलेला भाग आधी नफ्यातून वजा होतो.",
        "डीमॅट खात्यातील शेअर्स ज्या क्रमाने खरेदी केले त्याच क्रमाने विकले असे मानले जाते (आधी आले, आधी गेले). अनेक दिवशी खरेदी केले असतील तर प्रत्येक खेपेची वेगळी ओळ भरा.",
        "वारसा किंवा भेट म्हणून मिळालेले शेअर्स: आधीच्या मालकाची खरेदी किंमत आणि त्यांनी ठेवलेला काळ तुमचा धरला जातो.",
        "इंट्राडे आणि F&O चे व्यवहार व्यवसायाचे उत्पन्न आहेत, भांडवली नफा नाही. 2026-27 पासून कंपनीचा बायबॅक (buyback) देखील भांडवली नफा आहे: तो बायबॅकच्या भावाने विक्रीप्रमाणे भरा."])])

W = {
    "Jan": "जानेवारी", "Feb": "फेब्रुवारी", "Mar": "मार्च", "Apr": "एप्रिल", "Jun": "जून", "Jul": "जुलै", "Aug": "ऑगस्ट",
    "Sep": "सप्टेंबर", "Oct": "ऑक्टोबर", "Nov": "नोव्हेंबर", "Dec": "डिसेंबर",
    "the purchase date": "खरेदीची तारीख", "the sale date": "विक्रीची तारीख", "the quantity": "संख्या",
    "the buy price": "खरेदीचा भाव", "the sell price": "विक्रीचा भाव",
    "long-term, 12.5% over ₹1.25 lakh": "दीर्घकालीन, ₹1.25 लाखांपेक्षा जास्त 12.5%", "short-term, 20%": "अल्पकालीन, 20%",
    "long-term, 12.5%": "दीर्घकालीन, 12.5%", "short-term, slab rate": "अल्पकालीन, स्लॅब दर",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "शेअर्स कसे मिळाले",
    "Did you buy the shares you sold, or inherit them?": "विकलेले शेअर्स तुम्ही खरेदी केले होते, की वारशाने मिळाले?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>खरेदी केले होते</b>: तुमची खरेदीची तारीख आणि भाव भरा. <b>वारसा, भेट किंवा मृत्युपत्राने मिळाले</b>: आधीच्या मालकाची खरेदीची तारीख आणि खरेदी किंमत भरा, "
        "कारण त्यांनी ठेवलेला काळ आणि खरेदी किंमत तुमची धरली जाते.",
    "Bought them": "खरेदी केले होते", "Inherited, or got by gift or will": "वारसा, भेट किंवा मृत्युपत्राने मिळाले",
    "Your sales": "तुमची विक्री", "Sale": "विक्री",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "विकलेल्या प्रत्येक खरेदीसाठी एक ओळ. वेगवेगळ्या दिवशी खरेदी केलेले शेअर्स विकले? प्रत्येक दिवसासाठी एक ओळ जोडा.",
    "Share name": "शेअरचे नाव", "Optional, to tell the sales apart": "ऐच्छिक, विक्री वेगळी ओळखण्यासाठी",
    "Kind of share": "शेअरचा प्रकार", "Listed share, bought and sold on an exchange": "सूचीबद्ध (listed) शेअर, एक्सचेंजवर खरेदी आणि विक्री केलेला",
    "Listed share, STT not paid when you bought it": "सूचीबद्ध शेअर, खरेदी करताना STT भरलेला नाही", "Unlisted share": "असूचीबद्ध (unlisted) शेअर",
    "Bought on": "खरेदी केल्याची तारीख", "Sold on": "विकल्याची तारीख", "Quantity": "संख्या", "Number of shares sold": "विकलेल्या शेअर्सची संख्या",
    "Buy price a share": "प्रत्येक शेअरचा खरेदी भाव", "₹, without charges. 0 for bonus shares.": "₹, शुल्काशिवाय. बोनस शेअर्ससाठी 0.",
    "Sell price a share": "प्रत्येक शेअरचा विक्री भाव", "₹, without charges": "₹, शुल्काशिवाय",
    "Charges and the 2018 price": "शुल्क आणि 2018 चा भाव",
    "Charges when buying": "खरेदी करतानाचे शुल्क", "Brokerage, stamp duty, GST on them. Leave out STT.": "ब्रोकरेज, मुद्रांक शुल्क, त्यावरील GST. STT जोडू नका.",
    "Charges when selling": "विकतानाचे शुल्क", "Brokerage, DP charges, GST on them. Leave out STT.": "ब्रोकरेज, DP शुल्क, त्यावरील GST. STT जोडू नका.",
    "Price on 31 January 2018 a share": "31 जानेवारी 2018 रोजी प्रत्येक शेअरचा भाव",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "फक्त 1 फेब्रुवारी 2018 पूर्वी खरेदी केलेल्या सूचीबद्ध शेअर्ससाठी: त्या दिवसाचा सर्वोच्च भाव",
    "Add another sale": "आणखी एक विक्री जोडा",
    "Your income": "तुमचे उत्पन्न", "Your other taxable income this year": "या वर्षीचे तुमचे इतर करपात्र उत्पन्न",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "पगार, व्याज, भाडे इत्यादी, वजावटींनंतर, हा नफा सोडून. नसल्यास 0.",
    "Tax regime": "करप्रणाली",     "Where you live for tax": "करासाठी तुम्ही कुठले रहिवासी आहात",
    "The rest of your year": "तुमच्या वर्षातील इतर गोष्टी",
    "Other long-term gains on listed shares and equity funds this year": "या वर्षीचा सूचीबद्ध शेअर्स आणि इक्विटी फंडांवरील इतर दीर्घकालीन नफा",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "इतरत्र विकलेले. ₹1.25 लाखांची करमुक्त मर्यादा या सर्वांमध्ये वाटली जाते.",
    "Other short-term gains on listed shares and equity funds this year": "या वर्षीचा सूचीबद्ध शेअर्स आणि इक्विटी फंडांवरील इतर अल्पकालीन नफा",
    "Taxed at 20%": "20% दराने कर",
    "Long-term capital losses brought forward": "मागील वर्षांतून पुढे आणलेला दीर्घकालीन भांडवली तोटा",
    "From returns for the last 8 years, filed on time": "मागील 8 वर्षांच्या वेळेवर भरलेल्या रिटर्नमधून",
    "Short-term capital losses brought forward": "मागील वर्षांतून पुढे आणलेला अल्पकालीन भांडवली तोटा",
    "Can meet any capital gain": "कोणत्याही भांडवली नफ्यातून वजा होऊ शकतो",
    "Previous owner’s purchase date": "आधीच्या मालकाची खरेदीची तारीख", "Previous owner’s cost a share": "आधीच्या मालकाची प्रत्येक शेअरची खरेदी किंमत",
    "Previous owner’s charges when buying": "आधीच्या मालकाचे खरेदी करतानाचे शुल्क",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "नफा आणि कर पाहण्यासाठी एक विक्री जोडा.",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "एक विक्री जोडा: खरेदी आणि विक्रीच्या तारखा, संख्या आणि दोन्ही भाव.",
    "No tax": "कोणताही कर नाही", "<em>No tax</em> on these sales": "या विक्रीवर <em>कोणताही कर नाही</em>",
    "Losses cancel the gains.": "तोट्याने नफा बरोबर केला.",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "हा नफा सूचीबद्ध शेअर्स आणि इक्विटी फंडांवरील दीर्घकालीन नफा आहे, वर्षाच्या ₹1.25 लाखांच्या आत जो करमुक्त आहे.",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "तुमचे इतर उत्पन्न इतके कमी आहे की उरलेली मूळ सूट किंवा सूट (rebate) कराला पुरते.",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "सूचीबद्ध शेअर्स आणि इक्विटी फंडांवरील तुमचा दीर्घकालीन नफा ₹1.25 लाखांच्या मुक्त मर्यादेत आहे.",
    "Held": "किती काळ ठेवले", "Taxed as": "कर कसा", "Cost": "खरेदी किंमत", "Sale value less charges": "विक्रीची रक्कम, वजा शुल्क", "Gain or loss": "नफा किंवा तोटा",
    "Short-term, listed shares (20%)": "अल्पकालीन, सूचीबद्ध शेअर्स (20%)", "Short-term, unlisted shares (your slab rate)": "अल्पकालीन, असूचीबद्ध शेअर्स (तुमचा स्लॅब दर)",
    "Long-term, listed shares": "दीर्घकालीन, सूचीबद्ध शेअर्स", "Long-term, unlisted shares (12.5%)": "दीर्घकालीन, असूचीबद्ध शेअर्स (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "दीर्घकालीन, ₹1.25 लाखांपेक्षा जास्त 12.5%", "Short-term, 20%": "अल्पकालीन, 20%",
    "Long-term, 12.5%": "दीर्घकालीन, 12.5%", "Short-term, slab rate": "अल्पकालीन, स्लॅब दर",
    "Of which tax-free, up to ₹1.25 lakh a year": "यापैकी करमुक्त, वर्षाला ₹1.25 लाखांपर्यंत",
    "Your tax with these gains": "या नफ्यासह तुमचा कर", "Your tax without them": "याशिवाय तुमचा कर", "Extra tax": "जादा कर",
    "Next steps:": "पुढे काय करावे:", "Gains can mean advance tax": "नफ्यावर आगाऊ कर लागू शकतो",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "कोणता ITR फॉर्म? (अल्पकालीन नफा, किंवा ₹1.25 लाखांपेक्षा जास्त दीर्घकालीन नफा असेल तर सहसा ITR-2)",
    "Got a broker statement?": "ब्रोकरचे स्टेटमेंट आहे?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "वारसा किंवा भेट.", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“शुल्क आणि 2018 चा भाव” मध्ये 31 जानेवारी 2018 चा सर्वोच्च भाव भरा; तुमची खरेदी किंमत वाढू शकते, ज्यामुळे नफा कमी होतो.",
    "Other gains you entered": "तुम्ही भरलेला इतर नफा", "Losses set off": "तोट्याचे समायोजन",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "अल्पकालीन तोटा कोणत्याही नफ्यातून वजा होतो, दीर्घकालीन तोटा फक्त दीर्घकालीन नफ्यातून. पुढे आणलेले तोटेही असेच चालतात.",
    "Tax-free long-term gains on listed shares and equity funds": "सूचीबद्ध शेअर्स आणि इक्विटी फंडांवरील करमुक्त दीर्घकालीन नफा",
    "Tax on your income and these gains": "तुमचे उत्पन्न आणि या नफ्यावर कर",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "स्लॅब, विशेष दर, सूट (rebate), अधिभार (surcharge) आणि उपकर (cess), स्लॅब कॅल्क्युलेटरच्याच हिशोबाने",
    "Less tax without them": "वजा: याशिवायचा कर", "Your other income, and any other gains you entered": "तुमचे इतर उत्पन्न, आणि तुम्ही भरलेला इतर कोणताही नफा",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (रोखे व्यवहार कर) नफ्यातून वजा होत नाही. अल्पकालीन नफ्यासाठी विक्रीवर STT भरलेला असला पाहिजे; सूचीबद्ध शेअर्सच्या दीर्घकालीन नफ्यासाठी "
        "खरेदीवरही, सरकारने अधिसूचित केलेल्या सवलती वगळता. दर 23 जुलै 2024 पासून झालेल्या विक्रीसाठी आहेत.",
    "Bought": "खरेदी केले", "Sold": "विकले",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "विक्री $1"),
    (r"^Trade (\d+)$", "व्यवहार $1"),
    (r"^Table: (.+) \(scrollable\)$", "तक्ता: $1 (स्क्रोल करा)"),
    (r"^1 month$", "1 महिना"),
    (r"^(\d+) months?$", "$1 महिने"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 आणि $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 आणि $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "विक्री $1 अजून धरलेली नाही: $2 भरा."),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "विक्री $1: विक्रीची तारीख खरेदीच्या तारखेपूर्वीची आहे. दोन्ही तारखा तपासा."),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "विक्री $1 23 जुलै 2024 पूर्वीची आहे, जेव्हा आजचे भांडवली नफ्याचे दर सुरू झाले. हा कॅल्क्युलेटर त्या तारखेला किंवा त्यानंतरच्या विक्रीसाठी आहे."),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "तुमची विक्री वेगवेगळ्या कर वर्षांत आहे ($1). प्रत्येक वर्षाची स्वतःची ₹1.25 लाखांची सूट आणि स्लॅब असतात, म्हणून एका वेळी एका वर्षाची विक्री भरा."),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "या विक्रीवर कर: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> चा तोटा, म्हणून कोणताही कर नाही"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "हे तुमच्या $2 च्या नफ्याच्या $1 आहे."),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 चा तोटा 8 वर्षे पुढे जातो, जर तुम्ही शेवटच्या तारखेपर्यंत रिटर्न भरले."),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "ही विक्री कर वर्ष $1 नंतरची आहे; आकडे $2 च्या स्लॅबनुसार आहेत."),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>विक्री $1 1 फेब्रुवारी 2018 पूर्वी खरेदी केली होती.</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "विक्री $1 1 फेब्रुवारी 2018 पूर्वी खरेदी केली होती."),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>विक्री $1:</b> $2"),
    (r"^Sale (\d+):$", "विक्री $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 जानेवारी 2018 च्या मूल्यामुळे खरेदी किंमत $1 वरून वाढून $2 झाली आहे."),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>विक्री $1 दीर्घकालीन होण्यापासून $2 दिवस मागे आहे.</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "विक्री $1 दीर्घकालीन होण्यापासून $2 दिवस मागे आहे."),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 रोजी किंवा त्यानंतर विकले असते, तर नफ्यावर 20% ऐवजी 12.5% कर लागला असता."),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; खरेदी किंमत $2. $3 ठेवले: $4."),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 विक्री$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 शुल्क = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", वजा $1 शुल्क"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 जानेवारी 2018 साठी वाढून $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "दीर्घकालीन $1, अल्पकालीन $2. हे त्याच मर्यादांमध्ये धरले जातात."),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "वर्षाचे पहिले $1 (आयकर कायदा, 2025 चे कलम 198; आधी 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 मध्ये माझ्या शेअर विक्रीवर कर: $3 च्या नफ्यावर $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "लिस्टेड धरले आहे",
    "Regime and residence":
        "करप्रणाली आणि निवास",
    "New, resident":
        "नवीन, निवासी",
    "Inherited, a gift?":
        "वारशाने मिळाले, की भेट?",
})
