"""Nepali page hi/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>पैतृक सम्पत्ति वा उपहार।</b> तपाईंको लागत अघिल्लो मालिकले तिरेको रकम हो, र उहाँले राखेको समय तपाईंको गनिन्छ "
           "(आयकर ऐन, 2025, धारा 73(1), तालिका क्रम 1; धाराहरू 2(101)(c) र 90(9)-(10); पुराना धारा 49(1) र 2(42A))। "
           "31 जनवरी 2018 को नियम अघिल्लो मालिकले किनेको मितिबाट लाग्छ।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Nepali page, so the other two go up a level.
_NEXT_HI = ('<b>अब के गर्ने:</b> <a href="../advance-tax-calculator/">लाभमा अग्रिम कर लाग्न सक्छ</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">कुन ITR फारम? (अल्पकालीन लाभ, वा ₹1.25 लाखभन्दा माथिको दीर्घकालीन लाभ छ भने प्रायः ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">ब्रोकरको विवरण छ?</a>')

PAGE = dict(
    name="सेयर पुँजीगत लाभ (capital gains) क्याल्कुलेटर",
    title=f"सेयर पुँजीगत लाभ क्याल्कुलेटर: STCG, LTCG, ₹1.25 लाखको छुट, नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="बेचेका सेयर हाल्नुहोस्: हरेक बिक्रीमा लाभ वा घाटा, अल्पकालीन वा दीर्घकालीन, ₹1.25 लाखको करमुक्त सीमा, 2018 को लागतको नियम "
         "र तपाईंको अन्य आयमाथि लाग्ने कर।",
    blurb="बेचेका सेयरमा लाभ वा घाटा, अल्पकालीन वा दीर्घकालीन, ₹1.25 लाखको छुट र कर।",
    h1="सेयर पुँजीगत लाभ (capital gains) क्याल्कुलेटर",
    lede="आफूले बेचेका सेयर हाल्नुहोस्: कहिले किन्नुभयो र कहिले बेच्नुभयो, कति, र दुवै मूल्य। तपाईंले हरेक बिक्रीमा लाभ वा घाटा, त्यो अल्पकालीन हो कि "
         "दीर्घकालीन, त्यसको कति भाग करमुक्त छ, र तपाईंको अन्य आयमाथि त्यसमा कति कर लाग्छ भन्ने देख्नुहुनेछ।",
    small="सेयर भारतीय एक्सचेन्जमा STT तिरेर बेचिएका हुन्, तपाईं तिनलाई ट्रेडरजस्तो होइन लगानीकर्ताजस्तो राख्नुहुन्छ, र तपाईंका सबै "
          "बिक्री एउटै कर वर्षमा छन् भन्ने मानिएको छ। दरहरू 23 जुलाई 2024 देखि भएका बिक्रीका लागि हुन्। " + SHORT,
    secs=[("सेयरमा कर कसरी निकालिन्छ", [
        "लाभ: बिक्री रकम, घटाउ बेच्दाको ब्रोकरेज र अन्य शुल्क, घटाउ सेयरको लागत (किन्दाको शुल्कसहित)। STT घट्दैन।",
        "कति महिना राखियो: सूचीकृत (listed) सेयर 12 महिनाभन्दा बढी राखे दीर्घकालीन, असूचीकृत (unlisted) 24 महिनाभन्दा बढी। "
        "अवधिको ठ्याक्कै अन्तिम दिनको बिक्री अझै अल्पकालीन हुन्छ।",
        "2018 को नियम: 1 फेब्रुअरी 2018 अघि किनेका सूचीकृत सेयरको लागत, तपाईंले तिरेको मूल्य र (31 जनवरी 2018 को मूल्य र बिक्री मूल्यमध्ये कम) "
        "मध्ये जुन बढी हुन्छ, त्यही मानिन्छ।",
        "घाटा मिलान: अल्पकालीन घाटा जुनसुकै लाभबाट घट्छ, दीर्घकालीन घाटा दीर्घकालीन लाभबाट मात्र। बाँकी घाटा 8 वर्षसम्म अगाडि सर्छ, यदि रिटर्न समयमै भरिएको छ भने।",
        "₹1.25 लाखको छुट: सूचीकृत सेयर र इक्विटी फन्डको दीर्घकालीन लाभको पहिलो ₹1,25,000 हरेक वर्ष करमुक्त हुन्छ। यो वर्षभरिका सबै बिक्री र फन्डका लागि एउटै सीमा हो।",
        "कर: सूचीकृत सेयरको अल्पकालीन लाभ 20%, दीर्घकालीन 12.5%। असूचीकृत सेयरको अल्पकालीन लाभ तपाईंको आयमा जोडिएर स्ल्याब दरमा। "
        "अनि अधिभार (surcharge), यी लाभमा 15% सम्म सीमित, र 4% उपकर (cess)।"]),
          ("ध्यान दिनुहोस्", [
        "₹1.25 लाख, 2018 को नियम र अधिभारको 15% सीमा पुरानो र नयाँ, दुवै व्यवस्थामा उस्तै छन्। नयाँ व्यवस्थामा 87A को छुट (rebate) ले "
        "यी लाभको कर घटाउँदैन।",
        "बासिन्दाको अन्य आय आधारभूत छुट सीमाभन्दा कम छ भने, बाँकी भाग पहिले लाभबाट घट्छ।",
        "डिम्याट खाताका सेयर किनेकै क्रममा बेचिएको मानिन्छ (पहिले आयो, पहिले गयो)। धेरै दिन किन्नुभएको भए हरेक खेपको छुट्टै पङ्क्ति हाल्नुहोस्।",
        "पैतृक वा उपहारमा पाएका सेयर: अघिल्लो मालिकको लागत र उहाँले राखेको समय तपाईंको गनिन्छ।",
        "इन्ट्राडे र F&O का सौदा व्यवसायको आय हुन्, पुँजीगत लाभ होइनन्। 2026-27 देखि कम्पनीको बायब्याक (buyback) पनि पुँजीगत लाभ हो: त्यसलाई बायब्याकको मूल्यमा बिक्रीजस्तै हाल्नुहोस्।"])])

W = {
    "Jan": "जनवरी", "Feb": "फेब्रुअरी", "Mar": "मार्च", "Apr": "अप्रिल", "Jun": "जुन", "Jul": "जुलाई", "Aug": "अगस्ट",
    "Sep": "सेप्टेम्बर", "Oct": "अक्टोबर", "Nov": "नोभेम्बर", "Dec": "डिसेम्बर",
    "the purchase date": "खरिद मिति", "the sale date": "बिक्री मिति", "the quantity": "सङ्ख्या",
    "the buy price": "खरिद मूल्य", "the sell price": "बिक्री मूल्य",
    "long-term, 12.5% over ₹1.25 lakh": "दीर्घकालीन, ₹1.25 लाखभन्दा माथि 12.5%", "short-term, 20%": "अल्पकालीन, 20%",
    "long-term, 12.5%": "दीर्घकालीन, 12.5%", "short-term, slab rate": "अल्पकालीन, स्ल्याब दर",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "सेयर कसरी पाइयो",
    "Did you buy the shares you sold, or inherit them?": "बेचेका सेयर तपाईंले किन्नुभएको थियो, कि पैतृक रूपमा पाउनुभयो?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>किनेको थियो</b>: आफ्नो खरिद मिति र मूल्य हाल्नुहोस्। <b>पैतृक, उपहार वा इच्छापत्रबाट पाएको</b>: अघिल्लो मालिकको खरिद मिति र लागत हाल्नुहोस्, "
        "किनकि उहाँले राखेको समय र लागत तपाईंको गनिन्छ।",
    "Bought them": "किनेको थियो", "Inherited, or got by gift or will": "पैतृक, उपहार वा इच्छापत्रबाट पाएको",
    "Your sales": "तपाईंको बिक्री", "Sale": "बिक्री",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "बेचिएको हरेक खरिदको एउटा पङ्क्ति। फरक-फरक दिन किनेका सेयर बेच्नुभयो? हरेक दिनको एउटा पङ्क्ति थप्नुहोस्।",
    "Share name": "सेयरको नाम", "Optional, to tell the sales apart": "ऐच्छिक, बिक्री छुट्याएर चिन्न",
    "Kind of share": "सेयरको किसिम", "Listed share, bought and sold on an exchange": "सूचीकृत (listed) सेयर, एक्सचेन्जमा किनेको र बेचेको",
    "Listed share, STT not paid when you bought it": "सूचीकृत सेयर, किन्दा STT तिरिएन", "Unlisted share": "असूचीकृत (unlisted) सेयर",
    "Bought on": "किनेको मिति", "Sold on": "बेचेको मिति", "Quantity": "सङ्ख्या", "Number of shares sold": "बेचेका सेयरको सङ्ख्या",
    "Buy price a share": "हरेक सेयरको खरिद मूल्य", "₹, without charges. 0 for bonus shares.": "₹, शुल्कबिना। बोनस सेयरका लागि 0।",
    "Sell price a share": "हरेक सेयरको बिक्री मूल्य", "₹, without charges": "₹, शुल्कबिना",
    "Charges and the 2018 price": "शुल्क र 2018 को मूल्य",
    "Charges when buying": "किन्दाका शुल्क", "Brokerage, stamp duty, GST on them. Leave out STT.": "ब्रोकरेज, स्टाम्प शुल्क, तिनमा GST। STT नजोड्नुहोस्।",
    "Charges when selling": "बेच्दाका शुल्क", "Brokerage, DP charges, GST on them. Leave out STT.": "ब्रोकरेज, DP शुल्क, तिनमा GST। STT नजोड्नुहोस्।",
    "Price on 31 January 2018 a share": "31 जनवरी 2018 मा हरेक सेयरको मूल्य",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "1 फेब्रुअरी 2018 अघि किनेका सूचीकृत सेयरका लागि मात्र: त्यो दिनको सबैभन्दा उच्च मूल्य",
    "Add another sale": "अर्को बिक्री थप्नुहोस्",
    "Your income": "तपाईंको आय", "Your other taxable income this year": "यस वर्ष तपाईंको अन्य करयोग्य आय",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "तलब, ब्याज, भाडा आदि, कटौतीपछि, यी लाभबिना। छैन भने 0।",
    "Tax regime": "कर व्यवस्था",     "Where you live for tax": "करका लागि तपाईं कहाँको बासिन्दा हुनुहुन्छ",
    "The rest of your year": "तपाईंको वर्षको बाँकी भाग",
    "Other long-term gains on listed shares and equity funds this year": "यस वर्ष सूचीकृत सेयर र इक्विटी फन्डका अन्य दीर्घकालीन लाभ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "अन्यत्र बेचिएका। ₹1.25 लाखको करमुक्त सीमा यी सबैमा बाँडिन्छ।",
    "Other short-term gains on listed shares and equity funds this year": "यस वर्ष सूचीकृत सेयर र इक्विटी फन्डका अन्य अल्पकालीन लाभ",
    "Taxed at 20%": "20% मा कर",
    "Long-term capital losses brought forward": "अघिल्ला वर्षबाट अगाडि ल्याइएको दीर्घकालीन पुँजीगत घाटा",
    "From returns for the last 8 years, filed on time": "पछिल्ला 8 वर्षका समयमै भरिएका रिटर्नबाट",
    "Short-term capital losses brought forward": "अघिल्ला वर्षबाट अगाडि ल्याइएको अल्पकालीन पुँजीगत घाटा",
    "Can meet any capital gain": "जुनसुकै पुँजीगत लाभबाट घट्न सक्छ",
    "Previous owner’s purchase date": "अघिल्लो मालिकको खरिद मिति", "Previous owner’s cost a share": "अघिल्लो मालिकको हरेक सेयरको लागत",
    "Previous owner’s charges when buying": "अघिल्लो मालिकले किन्दाका शुल्क",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "लाभ र कर हेर्न एउटा बिक्री थप्नुहोस्।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "एउटा बिक्री थप्नुहोस्: किनेको र बेचेको मिति, सङ्ख्या र दुवै मूल्य।",
    "No tax": "कुनै कर छैन", "<em>No tax</em> on these sales": "यो बिक्रीमा <em>कुनै कर छैन</em>",
    "Losses cancel the gains.": "घाटाले लाभलाई बराबर गरिदियो।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "यी लाभ सूचीकृत सेयर र इक्विटी फन्डका दीर्घकालीन लाभ हुन्, वर्षको ₹1.25 लाखभित्र, जुन करमुक्त हुन्छ।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "तपाईंको अन्य आय यति कम छ कि बाँकी आधारभूत छुट वा छुट (rebate) ले कर ढाक्छ।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "सूचीकृत सेयर र इक्विटी फन्डमा तपाईंका दीर्घकालीन लाभ ₹1.25 लाखको मुक्त सीमाभित्र छन्।",
    "Held": "कति समय राखियो", "Taxed as": "कर कुन किसिमले", "Cost": "लागत", "Sale value less charges": "बिक्री रकम, घटाउ शुल्क", "Gain or loss": "लाभ वा घाटा",
    "Short-term, listed shares (20%)": "अल्पकालीन, सूचीकृत सेयर (20%)", "Short-term, unlisted shares (your slab rate)": "अल्पकालीन, असूचीकृत सेयर (तपाईंको स्ल्याब दर)",
    "Long-term, listed shares": "दीर्घकालीन, सूचीकृत सेयर", "Long-term, unlisted shares (12.5%)": "दीर्घकालीन, असूचीकृत सेयर (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "दीर्घकालीन, ₹1.25 लाखभन्दा माथि 12.5%", "Short-term, 20%": "अल्पकालीन, 20%",
    "Long-term, 12.5%": "दीर्घकालीन, 12.5%", "Short-term, slab rate": "अल्पकालीन, स्ल्याब दर",
    "Of which tax-free, up to ₹1.25 lakh a year": "यसमध्ये करमुक्त, वर्षमा ₹1.25 लाखसम्म",
    "Your tax with these gains": "यी लाभसहित तपाईंको कर", "Your tax without them": "यिनबिना तपाईंको कर", "Extra tax": "थप कर",
    "Next steps:": "अब के गर्ने:", "Gains can mean advance tax": "लाभमा अग्रिम कर लाग्न सक्छ",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "कुन ITR फारम? (अल्पकालीन लाभ, वा ₹1.25 लाखभन्दा माथिको दीर्घकालीन लाभ छ भने प्रायः ITR-2)",
    "Got a broker statement?": "ब्रोकरको विवरण छ?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "पैतृक सम्पत्ति वा उपहार।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“शुल्क र 2018 को मूल्य” मा 31 जनवरी 2018 को सबैभन्दा उच्च मूल्य हाल्नुहोस्; तपाईंको लागत बढ्न सक्छ, जसले लाभ घटाउँछ।",
    "Other gains you entered": "तपाईंले हालेका अन्य लाभ", "Losses set off": "घाटाको मिलान",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "अल्पकालीन घाटा जुनसुकै लाभबाट घट्छ, दीर्घकालीन घाटा दीर्घकालीन लाभबाट मात्र। अगाडि ल्याइएका घाटा पनि यसरी नै चल्छन्।",
    "Tax-free long-term gains on listed shares and equity funds": "सूचीकृत सेयर र इक्विटी फन्डका करमुक्त दीर्घकालीन लाभ",
    "Tax on your income and these gains": "तपाईंको आय र यी लाभमा कर",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "स्ल्याब, विशेष दर, छुट (rebate), अधिभार (surcharge) र उपकर (cess), स्ल्याब क्याल्कुलेटरकै हिसाबअनुसार",
    "Less tax without them": "घटाउ: यिनबिनाको कर", "Your other income, and any other gains you entered": "तपाईंको अन्य आय, र तपाईंले हालेका अन्य लाभ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (धितोपत्र कारोबार कर) लाभबाट घट्दैन। अल्पकालीन लाभका लागि बिक्रीमा STT तिरिएको हुनुपर्छ; सूचीकृत सेयरको दीर्घकालीन लाभका लागि "
        "खरिदमा पनि, सरकारले अधिसूचित गरेका छुटबाहेक। दरहरू 23 जुलाई 2024 देखि भएका बिक्रीका लागि हुन्।",
    "Bought": "किनेको", "Sold": "बेचेको",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "बिक्री $1"),
    (r"^Trade (\d+)$", "सौदा $1"),
    (r"^Table: (.+) \(scrollable\)$", "तालिका: $1 (स्क्रोल गर्नुहोस्)"),
    (r"^1 month$", "1 महिना"),
    (r"^(\d+) months?$", "$1 महिना"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 र $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 र $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "बिक्री $1 अझै गनिएको छैन: $2 हाल्नुहोस्।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "बिक्री $1: बिक्री मिति खरिद मितिभन्दा अघिको छ। दुवै मिति जाँच्नुहोस्।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "बिक्री $1 23 जुलाई 2024 अघिको हो, जब आजका पुँजीगत लाभ दर सुरु भए। यो क्याल्कुलेटर त्यो मिति वा त्यसपछिका बिक्रीका लागि हो।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "तपाईंका बिक्री फरक-फरक कर वर्षमा छन् ($1)। हरेक वर्षको आफ्नै ₹1.25 लाखको छुट र स्ल्याब हुन्छ, त्यसैले एक पटकमा एक वर्षका बिक्री हाल्नुहोस्।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "यो बिक्रीमा कर: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> को घाटा, त्यसैले कुनै कर छैन"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "यो तपाईंको $2 को लाभको $1 हो।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 को घाटा 8 वर्षसम्म अगाडि सर्छ, यदि तपाईं अन्तिम मितिसम्म रिटर्न भर्नुहुन्छ भने।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "यो बिक्री कर वर्ष $1 पछिको हो; अङ्कहरू $2 को स्ल्याबबाट हुन्।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>बिक्री $1 1 फेब्रुअरी 2018 अघि किनिएको थियो।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "बिक्री $1 1 फेब्रुअरी 2018 अघि किनिएको थियो।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>बिक्री $1:</b> $2"),
    (r"^Sale (\d+):$", "बिक्री $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 जनवरी 2018 को मूल्यका कारण लागत $1 बाट बढेर $2 भएको छ।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>बिक्री $1 दीर्घकालीन हुन $2 दिन पछाडि छ।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "बिक्री $1 दीर्घकालीन हुन $2 दिन पछाडि छ।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 मा वा त्यसपछि बेचेको भए, लाभमा 20% को सट्टा 12.5% कर लाग्थ्यो।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; लागत $2। $3 राखियो: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 बिक्री$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 शुल्क = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", घटाउ $1 शुल्क"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 जनवरी 2018 का लागि बढेर $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "दीर्घकालीन $1, अल्पकालीन $2। यी उही सीमामा गनिन्छन्।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "वर्षको पहिलो $1 (आयकर ऐन, 2025 को धारा 198; पहिले 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 मा मेरो सेयर बिक्रीमा कर: $3 को लाभमा $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "लिस्टेड मानिएको",
    "Regime and residence":
        "व्यवस्था र बसोबास",
    "New, resident":
        "नयाँ, बासिन्दा",
    "Inherited, a gift?":
        "अंशमा पाएको, वा उपहार?",
})
