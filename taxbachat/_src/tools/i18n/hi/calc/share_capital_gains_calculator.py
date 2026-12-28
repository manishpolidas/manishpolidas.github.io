"""Hindi page hi/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>विरासत या तोहफ़ा।</b> आपकी लागत वह है जो पिछले मालिक ने दी थी, और उनके रखने का समय आपका गिना जाता है "
           "(आयकर अधिनियम, 2025, धारा 73(1), तालिका क्रम 1; धाराएँ 2(101)(c) और 90(9)-(10); पुरानी धाराएँ 49(1) और 2(42A))। "
           "31 जनवरी 2018 का नियम पिछले मालिक की ख़रीद की तारीख़ से लगता है।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Hindi page, so the other two go up a level.
_NEXT_HI = ('<b>आगे क्या करें:</b> <a href="../advance-tax-calculator/">लाभ पर अग्रिम कर लग सकता है</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">कौन सा ITR फ़ॉर्म? (अल्पकालिक लाभ, या ₹1.25 लाख से ऊपर का दीर्घकालिक लाभ, हो तो आम तौर पर ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">ब्रोकर का स्टेटमेंट है?</a>')

PAGE = dict(
    name="शेयर पूँजीगत लाभ (capital gains) कैलकुलेटर",
    title=f"शेयर पूँजीगत लाभ कैलकुलेटर: STCG, LTCG, ₹1.25 लाख की छूट, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="बेचे गए शेयर डालें: हर बिक्री पर लाभ या घाटा, अल्पकालिक या दीर्घकालिक, ₹1.25 लाख की कर-मुक्त सीमा, 2018 की लागत का नियम "
         "और आपकी दूसरी आय के ऊपर लगने वाला कर।",
    blurb="बेचे गए शेयरों पर लाभ या घाटा, अल्पकालिक या दीर्घकालिक, ₹1.25 लाख की छूट और कर।",
    h1="शेयर पूँजीगत लाभ (capital gains) कैलकुलेटर",
    lede="अपने बेचे हुए शेयर डालें: कब ख़रीदे और कब बेचे, कितने, और दोनों दाम। आपको हर बिक्री पर लाभ या घाटा मिलेगा, वह अल्पकालिक है या "
         "दीर्घकालिक, उसका कितना हिस्सा कर-मुक्त है, और आपकी दूसरी आय के ऊपर उस पर कितना कर लगता है।",
    small="मानकर चला गया है कि शेयर भारतीय एक्सचेंज पर STT भरकर बेचे गए, आप उन्हें निवेशक की तरह रखते हैं, ट्रेडर की तरह नहीं, और आपकी सारी "
          "बिक्री एक ही कर वर्ष में है। दरें 23 जुलाई 2024 से हुई बिक्री के लिए हैं। " + SHORT,
    secs=[("शेयरों पर कर कैसे निकलता है", [
        "लाभ: बिक्री की रकम, घटा बेचने की ब्रोकरेज और दूसरे शुल्क, घटा शेयरों की लागत (ख़रीदने के शुल्क समेत)। STT नहीं घटता।",
        "कितने महीने रखे: सूचीबद्ध (listed) शेयर 12 महीने से ज़्यादा रखें तो दीर्घकालिक, असूचीबद्ध (unlisted) 24 महीने से ज़्यादा। "
        "अवधि के ठीक आख़िरी दिन की बिक्री अभी भी अल्पकालिक है।",
        "2018 का नियम: 1 फ़रवरी 2018 से पहले ख़रीदे सूचीबद्ध शेयरों की लागत, आपके दिए दाम और (31 जनवरी 2018 के दाम और बिक्री के दाम में से कम) "
        "में से जो ज़्यादा हो, वह मानी जाती है।",
        "घाटा समायोजन: अल्पकालिक घाटा किसी भी लाभ से घटता है, दीर्घकालिक घाटा सिर्फ़ दीर्घकालिक लाभ से। बचा घाटा 8 साल आगे जाता है, अगर रिटर्न समय पर भरा हो।",
        "₹1.25 लाख की छूट: सूचीबद्ध शेयरों और इक्विटी फ़ंड के दीर्घकालिक लाभ के पहले ₹1,25,000 हर साल कर-मुक्त हैं। यह साल भर की सारी बिक्री और फ़ंड के लिए एक ही सीमा है।",
        "कर: सूचीबद्ध शेयरों का अल्पकालिक लाभ 20%, दीर्घकालिक 12.5%। असूचीबद्ध शेयरों का अल्पकालिक लाभ आपकी आय में जुड़कर स्लैब दर पर। "
        "फिर अधिभार (surcharge), इन लाभों पर 15% तक सीमित, और 4% उपकर (cess)।"]),
          ("ध्यान रखें", [
        "₹1.25 लाख, 2018 का नियम और अधिभार की 15% सीमा पुरानी और नई, दोनों व्यवस्थाओं में एक जैसे हैं। नई व्यवस्था में 87A की छूट (rebate) "
        "इन लाभों का कर नहीं घटाती।",
        "निवासी की दूसरी आय मूल छूट सीमा से कम हो, तो बचा हिस्सा पहले लाभ से घटता है।",
        "डीमैट खाते के शेयर उसी क्रम में बिके माने जाते हैं जिसमें ख़रीदे गए (पहले आया, पहले गया)। कई दिन ख़रीदे हों तो हर खेप की अलग पंक्ति डालें।",
        "विरासत या तोहफ़े में मिले शेयर: पिछले मालिक की लागत और उनके रखने का समय आपका गिना जाता है।",
        "इंट्राडे और F&O के सौदे कारोबार की आय हैं, पूँजीगत लाभ नहीं। 2026-27 से कंपनी का बायबैक (buyback) भी पूँजीगत लाभ है: उसे बायबैक के दाम पर बिक्री की तरह डालें।"])])

W = {
    "Jan": "जनवरी", "Feb": "फ़रवरी", "Mar": "मार्च", "Apr": "अप्रैल", "Jun": "जून", "Jul": "जुलाई", "Aug": "अगस्त",
    "Sep": "सितंबर", "Oct": "अक्टूबर", "Nov": "नवंबर", "Dec": "दिसंबर",
    "the purchase date": "ख़रीद की तारीख़", "the sale date": "बिक्री की तारीख़", "the quantity": "संख्या",
    "the buy price": "ख़रीद का दाम", "the sell price": "बिक्री का दाम",
    "long-term, 12.5% over ₹1.25 lakh": "दीर्घकालिक, ₹1.25 लाख से ऊपर 12.5%", "short-term, 20%": "अल्पकालिक, 20%",
    "long-term, 12.5%": "दीर्घकालिक, 12.5%", "short-term, slab rate": "अल्पकालिक, स्लैब दर",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "शेयर कैसे मिले",
    "Did you buy the shares you sold, or inherit them?": "बेचे गए शेयर आपने ख़रीदे थे, या विरासत में मिले?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>ख़रीदे थे</b>: अपनी ख़रीद की तारीख़ और दाम डालें। <b>विरासत, तोहफ़े या वसीयत से मिले</b>: पिछले मालिक की ख़रीद की तारीख़ और लागत डालें, "
        "क्योंकि उनके रखने का समय और लागत आपके गिने जाते हैं।",
    "Bought them": "ख़रीदे थे", "Inherited, or got by gift or will": "विरासत, तोहफ़े या वसीयत से मिले",
    "Your sales": "आपकी बिक्री", "Sale": "बिक्री",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "बेची गई हर ख़रीद की एक पंक्ति। अलग-अलग दिन ख़रीदे शेयर बेचे? हर दिन की एक पंक्ति जोड़ें।",
    "Share name": "शेयर का नाम", "Optional, to tell the sales apart": "वैकल्पिक, बिक्री को अलग पहचानने के लिए",
    "Kind of share": "शेयर की किस्म", "Listed share, bought and sold on an exchange": "सूचीबद्ध (listed) शेयर, एक्सचेंज पर ख़रीदा और बेचा",
    "Listed share, STT not paid when you bought it": "सूचीबद्ध शेयर, ख़रीदते समय STT नहीं भरा", "Unlisted share": "असूचीबद्ध (unlisted) शेयर",
    "Bought on": "ख़रीदने की तारीख़", "Sold on": "बेचने की तारीख़", "Quantity": "संख्या", "Number of shares sold": "बेचे गए शेयरों की संख्या",
    "Buy price a share": "हर शेयर का ख़रीद दाम", "₹, without charges. 0 for bonus shares.": "₹, शुल्क के बिना। बोनस शेयरों के लिए 0।",
    "Sell price a share": "हर शेयर का बिक्री दाम", "₹, without charges": "₹, शुल्क के बिना",
    "Charges and the 2018 price": "शुल्क और 2018 का दाम",
    "Charges when buying": "ख़रीदते समय के शुल्क", "Brokerage, stamp duty, GST on them. Leave out STT.": "ब्रोकरेज, स्टांप शुल्क, उन पर GST। STT न जोड़ें।",
    "Charges when selling": "बेचते समय के शुल्क", "Brokerage, DP charges, GST on them. Leave out STT.": "ब्रोकरेज, DP शुल्क, उन पर GST। STT न जोड़ें।",
    "Price on 31 January 2018 a share": "31 जनवरी 2018 को हर शेयर का दाम",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "सिर्फ़ 1 फ़रवरी 2018 से पहले ख़रीदे सूचीबद्ध शेयरों के लिए: उस दिन का सबसे ऊँचा दाम",
    "Add another sale": "एक और बिक्री जोड़ें",
    "Your income": "आपकी आय", "Your other taxable income this year": "इस साल आपकी दूसरी कर योग्य आय",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "वेतन, ब्याज, किराया वग़ैरह, कटौतियों के बाद, इन लाभों के बिना। न हो तो 0।",
    "Tax regime": "कर व्यवस्था",     "Where you live for tax": "कर के लिए आप कहाँ के निवासी हैं",
    "The rest of your year": "आपके साल का बाक़ी हिस्सा",
    "Other long-term gains on listed shares and equity funds this year": "इस साल सूचीबद्ध शेयरों और इक्विटी फ़ंड के दूसरे दीर्घकालिक लाभ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "कहीं और बेचे गए। ₹1.25 लाख की कर-मुक्त सीमा इन सब में बँटती है।",
    "Other short-term gains on listed shares and equity funds this year": "इस साल सूचीबद्ध शेयरों और इक्विटी फ़ंड के दूसरे अल्पकालिक लाभ",
    "Taxed at 20%": "20% पर कर",
    "Long-term capital losses brought forward": "पिछले सालों से आगे लाया गया दीर्घकालिक पूँजीगत घाटा",
    "From returns for the last 8 years, filed on time": "पिछले 8 साल के समय पर भरे रिटर्न से",
    "Short-term capital losses brought forward": "पिछले सालों से आगे लाया गया अल्पकालिक पूँजीगत घाटा",
    "Can meet any capital gain": "किसी भी पूँजीगत लाभ से घट सकता है",
    "Previous owner’s purchase date": "पिछले मालिक की ख़रीद की तारीख़", "Previous owner’s cost a share": "पिछले मालिक की हर शेयर की लागत",
    "Previous owner’s charges when buying": "पिछले मालिक के ख़रीदते समय के शुल्क",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "लाभ और कर देखने के लिए एक बिक्री जोड़ें।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "एक बिक्री जोड़ें: ख़रीदने और बेचने की तारीख़ें, संख्या और दोनों दाम।",
    "No tax": "कोई कर नहीं", "<em>No tax</em> on these sales": "इस बिक्री पर <em>कोई कर नहीं</em>",
    "Losses cancel the gains.": "घाटे ने लाभ को बराबर कर दिया।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "ये लाभ सूचीबद्ध शेयरों और इक्विटी फ़ंड के दीर्घकालिक लाभ हैं, साल के ₹1.25 लाख के भीतर जो कर-मुक्त हैं।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "आपकी दूसरी आय इतनी कम है कि बची मूल छूट या छूट (rebate) कर को ढक लेती है।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "सूचीबद्ध शेयरों और इक्विटी फ़ंड पर आपके दीर्घकालिक लाभ ₹1.25 लाख की मुक्त सीमा के भीतर हैं।",
    "Held": "कितना रखा", "Taxed as": "कर किस तरह", "Cost": "लागत", "Sale value less charges": "बिक्री की रकम, घटा शुल्क", "Gain or loss": "लाभ या घाटा",
    "Short-term, listed shares (20%)": "अल्पकालिक, सूचीबद्ध शेयर (20%)", "Short-term, unlisted shares (your slab rate)": "अल्पकालिक, असूचीबद्ध शेयर (आपकी स्लैब दर)",
    "Long-term, listed shares": "दीर्घकालिक, सूचीबद्ध शेयर", "Long-term, unlisted shares (12.5%)": "दीर्घकालिक, असूचीबद्ध शेयर (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "दीर्घकालिक, ₹1.25 लाख से ऊपर 12.5%", "Short-term, 20%": "अल्पकालिक, 20%",
    "Long-term, 12.5%": "दीर्घकालिक, 12.5%", "Short-term, slab rate": "अल्पकालिक, स्लैब दर",
    "Of which tax-free, up to ₹1.25 lakh a year": "इसमें कर-मुक्त, साल में ₹1.25 लाख तक",
    "Your tax with these gains": "इन लाभों के साथ आपका कर", "Your tax without them": "इनके बिना आपका कर", "Extra tax": "अतिरिक्त कर",
    "Next steps:": "आगे क्या करें:", "Gains can mean advance tax": "लाभ पर अग्रिम कर लग सकता है",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "कौन सा ITR फ़ॉर्म? (अल्पकालिक लाभ, या ₹1.25 लाख से ऊपर का दीर्घकालिक लाभ, हो तो आम तौर पर ITR-2)",
    "Got a broker statement?": "ब्रोकर का स्टेटमेंट है?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "विरासत या तोहफ़ा।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“शुल्क और 2018 का दाम” में 31 जनवरी 2018 का सबसे ऊँचा दाम डालें; आपकी लागत बढ़ सकती है, जिससे लाभ घटता है।",
    "Other gains you entered": "आपके डाले दूसरे लाभ", "Losses set off": "घाटे का समायोजन",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "अल्पकालिक घाटा किसी भी लाभ से घटता है, दीर्घकालिक घाटा सिर्फ़ दीर्घकालिक लाभ से। आगे लाए गए घाटे भी ऐसे ही चलते हैं।",
    "Tax-free long-term gains on listed shares and equity funds": "सूचीबद्ध शेयरों और इक्विटी फ़ंड के कर-मुक्त दीर्घकालिक लाभ",
    "Tax on your income and these gains": "आपकी आय और इन लाभों पर कर",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "स्लैब, विशेष दरें, छूट (rebate), अधिभार (surcharge) और उपकर (cess), स्लैब कैलकुलेटर वाले उसी हिसाब से",
    "Less tax without them": "घटा: इनके बिना कर", "Your other income, and any other gains you entered": "आपकी दूसरी आय, और आपके डाले कोई दूसरे लाभ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (प्रतिभूति लेनदेन कर) लाभ से नहीं घटता। अल्पकालिक लाभ के लिए बिक्री पर STT भरा होना चाहिए; सूचीबद्ध शेयरों के दीर्घकालिक लाभ के लिए "
        "ख़रीद पर भी, सरकार की अधिसूचित छूटों को छोड़कर। दरें 23 जुलाई 2024 से हुई बिक्री के लिए हैं।",
    "Bought": "ख़रीदा", "Sold": "बेचा",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "बिक्री $1"),
    (r"^Trade (\d+)$", "सौदा $1"),
    (r"^Table: (.+) \(scrollable\)$", "तालिका: $1 (स्क्रॉल करें)"),
    (r"^1 month$", "1 महीना"),
    (r"^(\d+) months?$", "$1 महीने"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 और $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 और $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "बिक्री $1 अभी नहीं गिनी गई: $2 डालें।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "बिक्री $1: बिक्री की तारीख़ ख़रीद की तारीख़ से पहले है। दोनों तारीख़ें जाँचें।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "बिक्री $1 23 जुलाई 2024 से पहले की है, जब आज की पूँजीगत लाभ दरें शुरू हुईं। यह कैलकुलेटर उस तारीख़ को या उसके बाद की बिक्री के लिए है।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "आपकी बिक्री अलग-अलग कर वर्षों में है ($1)। हर साल की अपनी ₹1.25 लाख की छूट और स्लैब हैं, इसलिए एक बार में एक साल की बिक्री डालें।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "इस बिक्री पर कर: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> का घाटा, इसलिए कोई कर नहीं"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "यह आपके $2 के लाभ का $1 है।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 का घाटा 8 साल आगे जाता है, अगर आप अंतिम तारीख़ तक रिटर्न भरें।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "यह बिक्री कर वर्ष $1 के बाद की है; आँकड़े $2 के स्लैब से हैं।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>बिक्री $1 1 फ़रवरी 2018 से पहले ख़रीदी गई थी।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "बिक्री $1 1 फ़रवरी 2018 से पहले ख़रीदी गई थी।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>बिक्री $1:</b> $2"),
    (r"^Sale (\d+):$", "बिक्री $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 जनवरी 2018 के मूल्य की वजह से लागत $1 से बढ़कर $2 हो गई है।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>बिक्री $1 दीर्घकालिक होने से $2 दिन पीछे है।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "बिक्री $1 दीर्घकालिक होने से $2 दिन पीछे है।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 को या उसके बाद बेचते, तो लाभ पर 20% की जगह 12.5% कर लगता।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; लागत $2। $3 रखे: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 बिक्री$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 शुल्क = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", घटा $1 शुल्क"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 जनवरी 2018 के लिए बढ़कर $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "दीर्घकालिक $1, अल्पकालिक $2। ये उन्हीं सीमाओं में गिने जाते हैं।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "साल के पहले $1 (आयकर अधिनियम, 2025 की धारा 198; पहले 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 में मेरी शेयर बिक्री पर कर: $3 के लाभ पर $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "लिस्टेड माना गया",
    "Regime and residence":
        "व्यवस्था और निवास",
    "New, resident":
        "नई, निवासी",
    "Inherited, a gift?":
        "विरासत में मिला, या उपहार?",
})
