"""Dogri page doi/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>विरासत जां तोहफा।</b> तुंदी लागत ओह् ऐ जेह्ड़ा पिछले मालिक नै दित्ती ही, ते उंदे रक्खने दा समां तुंदा गिनेआ जंदा ऐ "
           "(इन्कम टैक्स अधिनियम, 2025, धारा 73(1), तालिका क्रम 1; धारां 2(101)(c) ते 90(9)-(10); परानी धारां 49(1) ते 2(42A))। "
           "31 जनवरी 2018 दा नियम पिछले मालिक दी खरीद दी तरीक थमां लगदा ऐ।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on doi/<slug>/ only advance-tax-calculator has a Dogri page, so the other two go up a level.
_NEXT_HI = ('<b>अग्गें केह् करो:</b> <a href="../advance-tax-calculator/">लाभ पर अग्रिम टैक्स लग्गी सकदा ऐ</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">केह्ड़ा ITR फॉर्म? (अल्पकालिक लाभ, जां ₹1.25 लाख शा उप्पर दा दीर्घकालिक लाभ, होऐ तां आमतौर पर ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">ब्रोकर दा स्टेटमेंट ऐ?</a>')

PAGE = dict(
    name="शेयर पूंजीगत लाभ (capital gains) कैलकुलेटर",
    title=f"शेयर पूंजीगत लाभ कैलकुलेटर: STCG, LTCG, ₹1.25 लाख दी छूट, डोगरी च, {Y} | {C.SITE_NAME}",
    desc="बेचे गे शेयर पाओ: हर बिक्री पर लाभ जां घाटा, अल्पकालिक जां दीर्घकालिक, ₹1.25 लाख दी टैक्स-मुक्त सीमा, 2018 दी लागत दा नियम "
         "ते तुंदी दूई आमदनी दे उप्पर लग्गने आह्ला टैक्स।",
    blurb="बेचे गे शेयरें पर लाभ जां घाटा, अल्पकालिक जां दीर्घकालिक, ₹1.25 लाख दी छूट ते टैक्स।",
    h1="शेयर पूंजीगत लाभ (capital gains) कैलकुलेटर",
    lede="अपने बेचे होए शेयर पाओ: कदूं खरीदे ते कदूं बेचे, किन्ने, ते दौनें दाम। तुसें गी हर बिक्री पर लाभ जां घाटा मिलग, ओह् अल्पकालिक ऐ जां "
         "दीर्घकालिक, उसदा किन्ना हिस्सा टैक्स-मुक्त ऐ, ते तुंदी दूई आमदनी दे उप्पर उस पर किन्ना टैक्स लगदा ऐ।",
    small="मन्नियै चलेआ गेआ ऐ जे शेयर भारतीय एक्सचेंज पर STT भरियै बेचे गे, तुस उनेंगी निवेशक आंह्गर रखदे ओ, ट्रेडर आंह्गर नेईं, ते तुंदी सारी "
          "बिक्री इक गै टैक्स साल च ऐ। दरां 23 जुलाई 2024 थमां होई बिक्री आस्तै न। " + SHORT,
    secs=[("शेयरें पर टैक्स कियां निकलदा ऐ", [
        "लाभ: बिक्री दी रकम, घटा बेचने दी ब्रोकरेज ते दूए शुल्क, घटा शेयरें दी लागत (खरीदने दे शुल्क समेत)। STT नेईं घटदा।",
        "किन्ने म्हीने रक्खे: सूचीबद्ध (listed) शेयर 12 म्हीने शा मता रक्खो तां दीर्घकालिक, असूचीबद्ध (unlisted) 24 म्हीने शा मता। "
        "अवधि दे ठीक आखरी दिन दी बिक्री अजें बी अल्पकालिक ऐ।",
        "2018 दा नियम: 1 फरवरी 2018 शा पैह्लें खरीदे सूचीबद्ध शेयरें दी लागत, तुंदे दित्ते दाम ते (31 जनवरी 2018 दे दाम ते बिक्री दे दाम च शा घट्ट) "
        "च थमां जेह्ड़ा मता होऐ, ओह् मन्नी जंदी ऐ।",
        "घाटा समायोजन: अल्पकालिक घाटा कुसै बी लाभ थमां घटदा ऐ, दीर्घकालिक घाटा सिर्फ दीर्घकालिक लाभ थमां। बचेआ घाटा 8 साल अग्गें जंदा ऐ, जेकर रिटर्न बेल्लै सिर भरेआ होऐ।",
        "₹1.25 लाख दी छूट: सूचीबद्ध शेयरें ते इक्विटी फंड दे दीर्घकालिक लाभ दे पैह्लें ₹1,25,000 हर साल टैक्स-मुक्त न। एह् साल भर दी सारी बिक्री ते फंड आस्तै इक गै सीमा ऐ।",
        "टैक्स: सूचीबद्ध शेयरें दा अल्पकालिक लाभ 20%, दीर्घकालिक 12.5%। असूचीबद्ध शेयरें दा अल्पकालिक लाभ तुंदी आमदनी च जुड़ियै स्लैब दर पर। "
        "फ्ही अधिभार (surcharge), इनें लाभें पर 15% तगर सीमित, ते 4% उपकर (cess)।"]),
          ("ध्यान रक्खो", [
        "₹1.25 लाख, 2018 दा नियम ते अधिभार दी 15% सीमा परानी ते नमीं, दौनें व्यवस्थाएं च इक जियां न। नमीं व्यवस्था च 87A दी छूट (rebate) "
        "इनें लाभें दा टैक्स नेईं घटांदी।",
        "निवासी दी दूई आमदनी मूल छूट सीमा शा घट्ट होऐ, तां बचेआ हिस्सा पैह्लें लाभ थमां घटदा ऐ।",
        "डीमैट खाते दे शेयर उस्सै क्रम च बिके मन्ने जंदे न जिस च खरीदे गे (पैह्लें आया, पैह्लें गेआ)। कई दिन खरीदे होन तां हर खेप दी बक्खरा पंक्ति पाओ।",
        "विरासत जां तोहफे च मिले शेयर: पिछले मालिक दी लागत ते उंदे रक्खने दा समां तुंदा गिनेआ जंदा ऐ।",
        "इंट्राडे ते F&O दे सौदे कारोबार दी आमदनी न, पूंजीगत लाभ नेईं। 2026-27 थमां कंपनी दा बायबैक (buyback) बी पूंजीगत लाभ ऐ: उसगी बायबैक दे दाम पर बिक्री आंह्गर पाओ।"])])

W = {
    "Jan": "जनवरी", "Feb": "फरवरी", "Mar": "मार्च", "Apr": "अप्रैल", "Jun": "जून", "Jul": "जुलाई", "Aug": "अगस्त",
    "Sep": "सितंबर", "Oct": "अक्टूबर", "Nov": "नवंबर", "Dec": "दिसंबर",
    "the purchase date": "खरीद दी तरीक", "the sale date": "बिक्री दी तरीक", "the quantity": "संख्या",
    "the buy price": "खरीद दा दाम", "the sell price": "बिक्री दा दाम",
    "long-term, 12.5% over ₹1.25 lakh": "दीर्घकालिक, ₹1.25 लाख शा उप्पर 12.5%", "short-term, 20%": "अल्पकालिक, 20%",
    "long-term, 12.5%": "दीर्घकालिक, 12.5%", "short-term, slab rate": "अल्पकालिक, स्लैब दर",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "शेयर कियां मिले",
    "Did you buy the shares you sold, or inherit them?": "बेचे गे शेयर तुसें खरीदे हे, जां विरासत च मिले?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>खरीदे हे</b>: अपनी खरीद दी तरीक ते दाम पाओ। <b>विरासत, तोहफे जां वसीयत थमां मिले</b>: पिछले मालिक दी खरीद दी तरीक ते लागत पाओ, "
        "कीजे उंदे रक्खने दा समां ते लागत तुंदे गिने जंदे न।",
    "Bought them": "खरीदे हे", "Inherited, or got by gift or will": "विरासत, तोहफे जां वसीयत थमां मिले",
    "Your sales": "तुंदी बिक्री", "Sale": "बिक्री",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "बेची गेई हर खरीद दी इक पंक्ति। बक्खरा-बक्खरा दिन खरीदे शेयर बेचे? हर दिन दी इक पंक्ति जोड़ो।",
    "Share name": "शेयर दा नाम", "Optional, to tell the sales apart": "वैकल्पिक, बिक्री गी बक्खरा पहचानने आस्तै",
    "Kind of share": "शेयर दी किस्म", "Listed share, bought and sold on an exchange": "सूचीबद्ध (listed) शेयर, एक्सचेंज पर खरीदेआ ते बेचेआ",
    "Listed share, STT not paid when you bought it": "सूचीबद्ध शेयर, खरीददे समां STT नेईं भरेआ", "Unlisted share": "असूचीबद्ध (unlisted) शेयर",
    "Bought on": "खरीदने दी तरीक", "Sold on": "बेचने दी तरीक", "Quantity": "संख्या", "Number of shares sold": "बेचे गे शेयरें दी संख्या",
    "Buy price a share": "हर शेयर दा खरीद दाम", "₹, without charges. 0 for bonus shares.": "₹, शुल्क दे बिना। बोनस शेयरें आस्तै 0।",
    "Sell price a share": "हर शेयर दा बिक्री दाम", "₹, without charges": "₹, शुल्क दे बिना",
    "Charges and the 2018 price": "शुल्क ते 2018 दा दाम",
    "Charges when buying": "खरीददे समां दे शुल्क", "Brokerage, stamp duty, GST on them. Leave out STT.": "ब्रोकरेज, स्टांप शुल्क, उनें पर GST। STT नेईं जोड़ो।",
    "Charges when selling": "बेचदे समां दे शुल्क", "Brokerage, DP charges, GST on them. Leave out STT.": "ब्रोकरेज, DP शुल्क, उनें पर GST। STT नेईं जोड़ो।",
    "Price on 31 January 2018 a share": "31 जनवरी 2018 गी हर शेयर दा दाम",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "सिर्फ 1 फरवरी 2018 शा पैह्लें खरीदे सूचीबद्ध शेयरें आस्तै: उस दिन दा सारें शा उच्चा दाम",
    "Add another sale": "इक ते बिक्री जोड़ो",
    "Your income": "तुंदी आमदनी", "Your other taxable income this year": "इस साल तुंदी दूई टैक्स जोग आमदनी",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "तनखाह, ब्याज, कराया वगैरह, कटौतियें दे बाद, इनें लाभें दे बिना। नेईं होऐ तां 0।",
    "Tax regime": "टैक्स व्यवस्था",     "Where you live for tax": "टैक्स आस्तै तुस कुत्थें दे निवासी ओ",
    "The rest of your year": "तुंदे साल दा बाकी हिस्सा",
    "Other long-term gains on listed shares and equity funds this year": "इस साल सूचीबद्ध शेयरें ते इक्विटी फंड दे दूए दीर्घकालिक लाभ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "कुतै ते बेचे गे। ₹1.25 लाख दी टैक्स-मुक्त सीमा इनें सब च बंडदी ऐ।",
    "Other short-term gains on listed shares and equity funds this year": "इस साल सूचीबद्ध शेयरें ते इक्विटी फंड दे दूए अल्पकालिक लाभ",
    "Taxed at 20%": "20% पर टैक्स",
    "Long-term capital losses brought forward": "पिछले सालें थमां अग्गें लाया गेआ दीर्घकालिक पूंजीगत घाटा",
    "From returns for the last 8 years, filed on time": "पिछले 8 साल दे बेल्लै सिर भरे रिटर्न थमां",
    "Short-term capital losses brought forward": "पिछले सालें थमां अग्गें लाया गेआ अल्पकालिक पूंजीगत घाटा",
    "Can meet any capital gain": "कुसै बी पूंजीगत लाभ थमां घटी सकदा ऐ",
    "Previous owner’s purchase date": "पिछले मालिक दी खरीद दी तरीक", "Previous owner’s cost a share": "पिछले मालिक दी हर शेयर दी लागत",
    "Previous owner’s charges when buying": "पिछले मालिक दे खरीददे समां दे शुल्क",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "लाभ ते टैक्स दिक्खने आस्तै इक बिक्री जोड़ो।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "इक बिक्री जोड़ो: खरीदने ते बेचने दी तरीकां, संख्या ते दौनें दाम।",
    "No tax": "कोई टैक्स नेईं", "<em>No tax</em> on these sales": "इस बिक्री पर <em>कोई टैक्स नेईं</em>",
    "Losses cancel the gains.": "घाटे नै लाभ गी बराबर करी दित्ता।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "एह् लाभ सूचीबद्ध शेयरें ते इक्विटी फंड दे दीर्घकालिक लाभ न, साल दे ₹1.25 लाख दे अंदर जेह्ड़ा टैक्स-मुक्त न।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "तुंदी दूई आमदनी इन्नी घट्ट ऐ जे बची मूल छूट जां छूट (rebate) टैक्स गी ढकी लैंदी ऐ।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "सूचीबद्ध शेयरें ते इक्विटी फंड पर तुंदे दीर्घकालिक लाभ ₹1.25 लाख दी मुक्त सीमा दे अंदर न।",
    "Held": "किन्ना रक्खेआ", "Taxed as": "टैक्स केह्ड़े चाल्ली", "Cost": "लागत", "Sale value less charges": "बिक्री दी रकम, घटा शुल्क", "Gain or loss": "लाभ जां घाटा",
    "Short-term, listed shares (20%)": "अल्पकालिक, सूचीबद्ध शेयर (20%)", "Short-term, unlisted shares (your slab rate)": "अल्पकालिक, असूचीबद्ध शेयर (तुंदी स्लैब दर)",
    "Long-term, listed shares": "दीर्घकालिक, सूचीबद्ध शेयर", "Long-term, unlisted shares (12.5%)": "दीर्घकालिक, असूचीबद्ध शेयर (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "दीर्घकालिक, ₹1.25 लाख शा उप्पर 12.5%", "Short-term, 20%": "अल्पकालिक, 20%",
    "Long-term, 12.5%": "दीर्घकालिक, 12.5%", "Short-term, slab rate": "अल्पकालिक, स्लैब दर",
    "Of which tax-free, up to ₹1.25 lakh a year": "इस च टैक्स-मुक्त, साल च ₹1.25 लाख तगर",
    "Your tax with these gains": "इनें लाभें कन्नै तुंदा टैक्स", "Your tax without them": "इंदे बिना तुंदा टैक्स", "Extra tax": "अतिरिक्त टैक्स",
    "Next steps:": "अग्गें केह् करो:", "Gains can mean advance tax": "लाभ पर अग्रिम टैक्स लग्गी सकदा ऐ",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "केह्ड़ा ITR फॉर्म? (अल्पकालिक लाभ, जां ₹1.25 लाख शा उप्पर दा दीर्घकालिक लाभ, होऐ तां आमतौर पर ITR-2)",
    "Got a broker statement?": "ब्रोकर दा स्टेटमेंट ऐ?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "विरासत जां तोहफा।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“शुल्क ते 2018 दा दाम” च 31 जनवरी 2018 दा सारें शा उच्चा दाम पाओ; तुंदी लागत बधी सकदी ऐ, जिस कन्नै लाभ घटदा ऐ।",
    "Other gains you entered": "तुंदे पाए दूए लाभ", "Losses set off": "घाटे दा समायोजन",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "अल्पकालिक घाटा कुसै बी लाभ थमां घटदा ऐ, दीर्घकालिक घाटा सिर्फ दीर्घकालिक लाभ थमां। अग्गें लाए गे घाटे बी ऐसे गै चलदे न।",
    "Tax-free long-term gains on listed shares and equity funds": "सूचीबद्ध शेयरें ते इक्विटी फंड दे टैक्स-मुक्त दीर्घकालिक लाभ",
    "Tax on your income and these gains": "तुंदी आमदनी ते इनें लाभें पर टैक्स",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "स्लैब, विशेष दरां, छूट (rebate), अधिभार (surcharge) ते उपकर (cess), स्लैब कैलकुलेटर आह्ले उस्सै हिसाब थमां",
    "Less tax without them": "घटा: इंदे बिना टैक्स", "Your other income, and any other gains you entered": "तुंदी दूई आमदनी, ते तुंदे पाए कोई दूए लाभ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (प्रतिभूति लेनदेन टैक्स) लाभ थमां नेईं घटदा। अल्पकालिक लाभ आस्तै बिक्री पर STT भरेआ होना चाहिदा; सूचीबद्ध शेयरें दे दीर्घकालिक लाभ आस्तै "
        "खरीद पर बी, सरकार दी अधिसूचित छूटें गी छोड़ियै। दरां 23 जुलाई 2024 थमां होई बिक्री आस्तै न।",
    "Bought": "खरीदेआ", "Sold": "बेचेआ",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "बिक्री $1"),
    (r"^Trade (\d+)$", "सौदा $1"),
    (r"^Table: (.+) \(scrollable\)$", "तालिका: $1 (स्क्रॉल करो)"),
    (r"^1 month$", "1 म्हीना"),
    (r"^(\d+) months?$", "$1 म्हीने"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 ते $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 ते $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "बिक्री $1 अजें नेईं गिनी गेई: $2 पाओ।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "बिक्री $1: बिक्री दी तरीक खरीद दी तरीक शा पैह्लें ऐ। दौनें तरीकां जांचो।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "बिक्री $1 23 जुलाई 2024 शा पैह्लें कीती ऐ, जदूं अज्ज दी पूंजीगत लाभ दरां शुरू होइयां। एह् कैलकुलेटर उस तरीक गी जां उसदे बाद दी बिक्री आस्तै ऐ।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "तुंदी बिक्री बक्खरा-बक्खरा टैक्स सालें च ऐ ($1)। हर साल दी अपनी ₹1.25 लाख दी छूट ते स्लैब न, इस करी इक बारी च इक साल दी बिक्री पाओ।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "इस बिक्री पर टैक्स: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> दा घाटा, इस करी कोई टैक्स नेईं"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "एह् तुंदे $2 दे लाभ दा $1 ऐ।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 दा घाटा 8 साल अग्गें जंदा ऐ, जेकर तुस आखरी तरीक तगर रिटर्न भरो।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "एह् बिक्री टैक्स साल $1 दे बाद कीती ऐ; आंकड़े $2 दे स्लैब थमां न।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>बिक्री $1 1 फरवरी 2018 शा पैह्लें खरीदी गेई ही।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "बिक्री $1 1 फरवरी 2018 शा पैह्लें खरीदी गेई ही।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>बिक्री $1:</b> $2"),
    (r"^Sale (\d+):$", "बिक्री $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 जनवरी 2018 दे मूल्य दी वजह थमां लागत $1 थमां बधियै $2 होई गेई ऐ।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>बिक्री $1 दीर्घकालिक होने थमां $2 दिन पिच्छें ऐ।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "बिक्री $1 दीर्घकालिक होने थमां $2 दिन पिच्छें ऐ।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 गी जां उसदे बाद बेचदे, तां लाभ पर 20% दी थाह्र 12.5% टैक्स लगदा।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; लागत $2। $3 रक्खे: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 बिक्री$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 शुल्क = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", घटा $1 शुल्क"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 जनवरी 2018 आस्तै बधियै $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "दीर्घकालिक $1, अल्पकालिक $2। एह् उनें गै सीमाएं च गिने जंदे न।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "साल दे पैह्लें $1 (इन्कम टैक्स अधिनियम, 2025 दी धारा 198; पैह्लें 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 च मेरी शेयर बिक्री पर टैक्स: $3 दे लाभ पर $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "लिस्टेड मन्नेआ गेआ",
    "Regime and residence":
        "व्यवस्था ते निवास",
    "New, resident":
        "नमीं, निवासी",
    "Inherited, a gift?":
        "विरासत च मिलेआ, जां तोहफा?",
})
