"""Maithili page mai/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>विरासत वा उपहार।</b> अहाँक लागत ओ अछि जे पछिला मालिक देने छलाह, आ हुनकर रखबाक समय अहाँक गनल जाइत अछि (आयकर अधिनियम, 2025, धारा 73(1), तालिका क्रम 1; धारा 2(101)(c) आ 90(9)-(10); पुरान धारा 49(1) आ 2(42A))। 31 जनवरी 2018 क नियम पछिला मालिकक खरीदक तारीखसँ लगैत अछि।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on mai/<slug>/ only advance-tax-calculator has a Maithili page, so the other two go up a level.
_NEXT_HI = ("<b>आगाँ की करी:</b> <a href=\"../advance-tax-calculator/\">लाभ पर अग्रिम कर लागि सकैत अछि</a> · <a hreflang=\"en-IN\" href=\"../../which-itr-form/\">कोन ITR फॉर्म? (अल्पकालीन लाभ, वा ₹1.25 लाखसँ ऊपरक दीर्घकालीन लाभ, हो तँ सामान्यतः ITR-2)</a> · <a hreflang=\"en-IN\" href=\"../../capital-gains-statement-analyser/\">ब्रोकरक स्टेटमेंट अछि?</a>")

PAGE = dict(
    name="शेयर पूँजीगत लाभ (capital gains) कैलकुलेटर",
    title=f"शेयर पूँजीगत लाभ कैलकुलेटर: STCG, LTCG, ₹1.25 लाखक छूट, मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="बेचल शेयर भरू: प्रत्येक बिक्री पर लाभ वा घाटा, अल्पकालीन वा दीर्घकालीन, ₹1.25 लाखक कर-मुक्त सीमा, 2018 क लागतक नियम आ अहाँक आन आयक ऊपर लागय बला कर।",
    blurb="बेचल शेयर पर लाभ वा घाटा, अल्पकालीन वा दीर्घकालीन, ₹1.25 लाखक छूट आ कर।",
    h1="शेयर पूँजीगत लाभ (capital gains) कैलकुलेटर",
    lede="अपन बेचल शेयर भरू: कहिया कीनल आ कहिया बेचल, कतेक, आ दुनू दाम। अहाँकेँ प्रत्येक बिक्री पर लाभ वा घाटा भेटत, ओ अल्पकालीन अछि वा दीर्घकालीन, ओकर कतेक भाग कर-मुक्त अछि, आ अहाँक आन आयक ऊपर ओहि पर कतेक कर लगैत अछि।",
    small="मानि क' चलल गेल अछि जे शेयर भारतीय एक्सचेंज पर STT भरि क' बेचल गेल, अहाँ ओकरा निवेशक जकाँ राखैत छी, ट्रेडर जकाँ नहि, आ अहाँक सभटा बिक्री एके कर वर्षमे अछि। दर 23 जुलाई 2024 सँ भेल बिक्री लेल अछि। " + SHORT,
    secs=[("शेयर पर कर कोना निकलैत अछि", [
        "लाभ: बिक्रीक रकम, घटाउ बेचबाक ब्रोकरेज आ आन शुल्क, घटाउ शेयरक लागत (कीनबाक शुल्क सहित)। STT नहि घटैत अछि।",
        "कतेक मास राखल: सूचीबद्ध (listed) शेयर 12 माससँ बेसी राखी तँ दीर्घकालीन, असूचीबद्ध (unlisted) 24 माससँ बेसी। अवधिक ठीक अंतिम दिनक बिक्री एखनो अल्पकालीन अछि।",
        "2018 क नियम: 1 फरवरी 2018 सँ पहिने कीनल सूचीबद्ध शेयरक लागत, अहाँक देल दाम आ (31 जनवरी 2018 क दाम आ बिक्रीक दाममेसँ कम) मेसँ जे बेसी हो, से मानल जाइत अछि।",
        "घाटा समायोजन: अल्पकालीन घाटा कोनो लाभसँ घटैत अछि, दीर्घकालीन घाटा मात्र दीर्घकालीन लाभसँ। बाँचल घाटा 8 साल आगाँ जाइत अछि, जँ रिटर्न समय पर भरल गेल हो।",
        "₹1.25 लाखक छूट: सूचीबद्ध शेयर आ इक्विटी फंडक दीर्घकालीन लाभक पहिल ₹1,25,000 सभ साल कर-मुक्त अछि। ई साल भरिक सभटा बिक्री आ फंड लेल एके सीमा अछि।",
        "कर: सूचीबद्ध शेयरक अल्पकालीन लाभ 20%, दीर्घकालीन 12.5%। असूचीबद्ध शेयरक अल्पकालीन लाभ अहाँक आयमे जुड़ि क' स्लैब दर पर। फेर अधिभार (surcharge), एहि लाभ पर 15% धरि सीमित, आ 4% उपकर (cess)।"]),
          ("ध्यान राखू", [
        "₹1.25 लाख, 2018 क नियम आ अधिभारक 15% सीमा पुरान आ नव, दुनू व्यवस्थामे एके रंग अछि। नव व्यवस्थामे 87A क छूट (rebate) एहि लाभक कर नहि घटबैत अछि।",
        "निवासीक आन आय मूल छूट सीमासँ कम हो, तँ बाँचल भाग पहिने लाभसँ घटैत अछि।",
        "डीमैट खाताक शेयर ओही क्रममे बिकल मानल जाइत अछि जाहिमे कीनल गेल (पहिने आयल, पहिने गेल)। कतेक दिन कीनने होइ तँ प्रत्येक खेपक अलग पंक्ति भरू।",
        "विरासत वा उपहारमे भेटल शेयर: पछिला मालिकक लागत आ हुनकर रखबाक समय अहाँक गनल जाइत अछि।",
        "इंट्राडे आ F&O क सौदा कारोबारक आय अछि, पूँजीगत लाभ नहि। 2026-27 सँ कंपनीक बायबैक (buyback) सेहो पूँजीगत लाभ अछि: ओकरा बायबैकक दाम पर बिक्री जकाँ भरू।"])])

W = {
    "Jan": "जनवरी", "Feb": "फरवरी", "Mar": "मार्च", "Apr": "अप्रैल", "Jun": "जून", "Jul": "जुलाई", "Aug": "अगस्त",
    "Sep": "सितम्बर", "Oct": "अक्टूबर", "Nov": "नवम्बर", "Dec": "दिसम्बर",
    "the purchase date": "खरीदक तारीख", "the sale date": "बिक्रीक तारीख", "the quantity": "संख्या",
    "the buy price": "खरीदक दाम", "the sell price": "बिक्रीक दाम",
    "long-term, 12.5% over ₹1.25 lakh": "दीर्घकालीन, ₹1.25 लाखसँ ऊपर 12.5%", "short-term, 20%": "अल्पकालीन, 20%",
    "long-term, 12.5%": "दीर्घकालीन, 12.5%", "short-term, slab rate": "अल्पकालीन, स्लैब दर",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "शेयर कोना भेटल",
    "Did you buy the shares you sold, or inherit them?": "बेचल शेयर अहाँ कीनने छलहुँ, वा विरासतमे भेटल?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>कीनने छलहुँ</b>: अपन खरीदक तारीख आ दाम भरू। <b>विरासत, उपहार वा वसीयतसँ भेटल</b>: पछिला मालिकक खरीदक तारीख आ लागत भरू, किएक तँ हुनकर रखबाक समय आ लागत अहाँक गनल जाइत अछि।",
    "Bought them": "कीनने छलहुँ", "Inherited, or got by gift or will": "विरासत, उपहार वा वसीयतसँ भेटल",
    "Your sales": "अहाँक बिक्री", "Sale": "बिक्री",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "बेचल प्रत्येक खरीदक एक पंक्ति। अलग-अलग दिन कीनल शेयर बेचलहुँ? प्रत्येक दिनक एक पंक्ति जोड़ू।",
    "Share name": "शेयरक नाम", "Optional, to tell the sales apart": "वैकल्पिक, बिक्री केँ अलग चिन्हबाक लेल",
    "Kind of share": "शेयरक किस्म", "Listed share, bought and sold on an exchange": "सूचीबद्ध (listed) शेयर, एक्सचेंज पर कीनल आ बेचल",
    "Listed share, STT not paid when you bought it": "सूचीबद्ध शेयर, कीनैत काल STT नहि भरल", "Unlisted share": "असूचीबद्ध (unlisted) शेयर",
    "Bought on": "कीनबाक तारीख", "Sold on": "बेचबाक तारीख", "Quantity": "संख्या", "Number of shares sold": "बेचल शेयरक संख्या",
    "Buy price a share": "प्रत्येक शेयरक खरीद दाम", "₹, without charges. 0 for bonus shares.": "₹, शुल्कक बिना। बोनस शेयर लेल 0।",
    "Sell price a share": "प्रत्येक शेयरक बिक्री दाम", "₹, without charges": "₹, शुल्कक बिना",
    "Charges and the 2018 price": "शुल्क आ 2018 क दाम",
    "Charges when buying": "कीनैत कालक शुल्क", "Brokerage, stamp duty, GST on them. Leave out STT.": "ब्रोकरेज, स्टांप शुल्क, ओहि पर GST। STT नहि जोड़ू।",
    "Charges when selling": "बेचैत कालक शुल्क", "Brokerage, DP charges, GST on them. Leave out STT.": "ब्रोकरेज, DP शुल्क, ओहि पर GST। STT नहि जोड़ू।",
    "Price on 31 January 2018 a share": "31 जनवरी 2018 केँ प्रत्येक शेयरक दाम",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "मात्र 1 फरवरी 2018 सँ पहिने कीनल सूचीबद्ध शेयर लेल: ओहि दिनक सबसँ ऊँच दाम",
    "Add another sale": "एक आर बिक्री जोड़ू",
    "Your income": "अहाँक आय", "Your other taxable income this year": "एहि साल अहाँक आन करयोग्य आय",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "दरमाहा, सूद, भाड़ा आदि, कटौतीक बाद, एहि लाभक बिना। नहि हो तँ 0।",
    "Tax regime": "कर व्यवस्था",     "Where you live for tax": "करक लेल अहाँ कतयक निवासी छी",
    "The rest of your year": "अहाँक सालक बाँकी भाग",
    "Other long-term gains on listed shares and equity funds this year": "एहि साल सूचीबद्ध शेयर आ इक्विटी फंडक आन दीर्घकालीन लाभ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "कतहु आन ठाम बेचल। ₹1.25 लाखक कर-मुक्त सीमा एहि सभमे बँटैत अछि।",
    "Other short-term gains on listed shares and equity funds this year": "एहि साल सूचीबद्ध शेयर आ इक्विटी फंडक आन अल्पकालीन लाभ",
    "Taxed at 20%": "20% पर कर",
    "Long-term capital losses brought forward": "पछिला सालसँ आगाँ आनल दीर्घकालीन पूँजीगत घाटा",
    "From returns for the last 8 years, filed on time": "पछिला 8 सालक समय पर भरल रिटर्नसँ",
    "Short-term capital losses brought forward": "पछिला सालसँ आगाँ आनल अल्पकालीन पूँजीगत घाटा",
    "Can meet any capital gain": "कोनो पूँजीगत लाभसँ घटि सकैत अछि",
    "Previous owner’s purchase date": "पछिला मालिकक खरीदक तारीख", "Previous owner’s cost a share": "पछिला मालिकक प्रत्येक शेयरक लागत",
    "Previous owner’s charges when buying": "पछिला मालिकक कीनैत कालक शुल्क",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "लाभ आ कर देखबाक लेल एक बिक्री जोड़ू।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "एक बिक्री जोड़ू: कीनबा आ बेचबाक तारीख, संख्या आ दुनू दाम।",
    "No tax": "कोनो कर नहि", "<em>No tax</em> on these sales": "एहि बिक्री पर <em>कोनो कर नहि</em>",
    "Losses cancel the gains.": "घाटा लाभ केँ बराबर क' देलक।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "ई लाभ सूचीबद्ध शेयर आ इक्विटी फंडक दीर्घकालीन लाभ अछि, सालक ₹1.25 लाखक भीतर जे कर-मुक्त अछि।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "अहाँक आन आय एतेक कम अछि जे बाँचल मूल छूट वा छूट (rebate) कर केँ झाँपि लैत अछि।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "सूचीबद्ध शेयर आ इक्विटी फंड पर अहाँक दीर्घकालीन लाभ ₹1.25 लाखक मुक्त सीमाक भीतर अछि।",
    "Held": "कतेक दिन राखल", "Taxed as": "कर कोन तरहेँ", "Cost": "लागत", "Sale value less charges": "बिक्रीक रकम, घटाउ शुल्क", "Gain or loss": "लाभ वा घाटा",
    "Short-term, listed shares (20%)": "अल्पकालीन, सूचीबद्ध शेयर (20%)", "Short-term, unlisted shares (your slab rate)": "अल्पकालीन, असूचीबद्ध शेयर (अहाँक स्लैब दर)",
    "Long-term, listed shares": "दीर्घकालीन, सूचीबद्ध शेयर", "Long-term, unlisted shares (12.5%)": "दीर्घकालीन, असूचीबद्ध शेयर (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "दीर्घकालीन, ₹1.25 लाखसँ ऊपर 12.5%", "Short-term, 20%": "अल्पकालीन, 20%",
    "Long-term, 12.5%": "दीर्घकालीन, 12.5%", "Short-term, slab rate": "अल्पकालीन, स्लैब दर",
    "Of which tax-free, up to ₹1.25 lakh a year": "एहिमे कर-मुक्त, सालमे ₹1.25 लाख धरि",
    "Your tax with these gains": "एहि लाभक संग अहाँक कर", "Your tax without them": "एकर बिना अहाँक कर", "Extra tax": "अतिरिक्त कर",
    "Next steps:": "आगाँ की करी:", "Gains can mean advance tax": "लाभ पर अग्रिम कर लागि सकैत अछि",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "कोन ITR फॉर्म? (अल्पकालीन लाभ, वा ₹1.25 लाखसँ ऊपरक दीर्घकालीन लाभ, हो तँ सामान्यतः ITR-2)",
    "Got a broker statement?": "ब्रोकरक स्टेटमेंट अछि?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "विरासत वा उपहार।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“शुल्क आ 2018 क दाम” मे 31 जनवरी 2018 क सबसँ ऊँच दाम भरू; अहाँक लागत बढ़ि सकैत अछि, जाहिसँ लाभ घटैत अछि।",
    "Other gains you entered": "अहाँक भरल आन लाभ", "Losses set off": "घाटाक समायोजन",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "अल्पकालीन घाटा कोनो लाभसँ घटैत अछि, दीर्घकालीन घाटा मात्र दीर्घकालीन लाभसँ। आगाँ आनल घाटा सेहो एहिना चलैत अछि।",
    "Tax-free long-term gains on listed shares and equity funds": "सूचीबद्ध शेयर आ इक्विटी फंडक कर-मुक्त दीर्घकालीन लाभ",
    "Tax on your income and these gains": "अहाँक आय आ एहि लाभ पर कर",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "स्लैब, विशेष दर, छूट (rebate), अधिभार (surcharge) आ उपकर (cess), स्लैब कैलकुलेटर बला ओही हिसाबसँ",
    "Less tax without them": "घटाउ: एकर बिना कर", "Your other income, and any other gains you entered": "अहाँक आन आय, आ अहाँक भरल कोनो आन लाभ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (प्रतिभूति लेनदेन कर) लाभसँ नहि घटैत अछि। अल्पकालीन लाभक लेल बिक्री पर STT भरल होबाक चाही; सूचीबद्ध शेयरक दीर्घकालीन लाभक लेल खरीद पर सेहो, सरकारक अधिसूचित छूट केँ छोड़ि क'। दर 23 जुलाई 2024 सँ भेल बिक्री लेल अछि।",
    "Bought": "कीनल", "Sold": "बेचल",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "बिक्री $1"),
    (r"^Trade (\d+)$", "सौदा $1"),
    (r"^Table: (.+) \(scrollable\)$", "तालिका: $1 (स्क्रॉल करू)"),
    (r"^1 month$", "1 मास"),
    (r"^(\d+) months?$", "$1 मास"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 आ $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 आ $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "बिक्री $1 एखन नहि गनल गेल: $2 भरू।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "बिक्री $1: बिक्रीक तारीख खरीदक तारीखसँ पहिने अछि। दुनू तारीख जाँचू।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "बिक्री $1 23 जुलाई 2024 सँ पहिनेक अछि, जखन आजुक पूँजीगत लाभ दर शुरू भेल। ई कैलकुलेटर ओहि तारीख केँ वा ओकर बादक बिक्री लेल अछि।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "अहाँक बिक्री अलग-अलग कर वर्षमे अछि ($1)। प्रत्येक सालक अपन ₹1.25 लाखक छूट आ स्लैब अछि, तेँ एक बेरमे एक सालक बिक्री भरू।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "एहि बिक्री पर कर: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> क घाटा, तेँ कोनो कर नहि"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "ई अहाँक $2 क लाभक $1 अछि।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 क घाटा 8 साल आगाँ जाइत अछि, जँ अहाँ अंतिम तारीख धरि रिटर्न भरी।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "ई बिक्री कर वर्ष $1 क बादक अछि; आँकड़ा $2 क स्लैबसँ अछि।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>बिक्री $1 1 फरवरी 2018 सँ पहिने कीनल गेल छल।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "बिक्री $1 1 फरवरी 2018 सँ पहिने कीनल गेल छल।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>बिक्री $1:</b> $2"),
    (r"^Sale (\d+):$", "बिक्री $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 जनवरी 2018 क मूल्यक कारणे लागत $1 सँ बढ़ि क' $2 भ' गेल अछि।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>बिक्री $1 दीर्घकालीन होबासँ $2 दिन पाछाँ अछि।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "बिक्री $1 दीर्घकालीन होबासँ $2 दिन पाछाँ अछि।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 केँ वा ओकर बाद बेचितहुँ, तँ लाभ पर 20% क बदला 12.5% कर लगैत।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; लागत $2। $3 राखल: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 बिक्री$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 शुल्क = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", घटाउ $1 शुल्क"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 जनवरी 2018 लेल बढ़ि क' $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "दीर्घकालीन $1, अल्पकालीन $2। ई ओही सीमामे गनल जाइत अछि।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "सालक पहिल $1 (आयकर अधिनियम, 2025 क धारा 198; पहिने 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 मे हमर शेयर बिक्री पर कर: $3 क लाभ पर $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "लिस्टेड मानल गेल",
    "Regime and residence":
        "व्यवस्था आ निवास",
    "New, resident":
        "नव, निवासी",
    "Inherited, a gift?":
        "विरासतमे भेटल, वा उपहार?",
})
