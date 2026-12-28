"""Sanskrit page sa/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>दायः उपहारः वा।</b> भवतः क्रयमूल्यं तत् यत् पूर्वस्वामी दत्तवान्, तस्य धारणकालः च भवतः गण्यते "
           "(आयकर-अधिनियमः, 2025, धारा 73(1), तालिकाक्रमः 1; धाराः 2(101)(c) 90(9)-(10) च; पुरातन्यः धाराः 49(1) 2(42A) च)। "
           "31 जनवरी 2018 नियमः पूर्वस्वामिनः क्रयतिथितः प्रवर्तते।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Sanskrit page, so the other two go up a level.
_NEXT_HI = ('<b>अग्रे किं करणीयम्:</b> <a href="../advance-tax-calculator/">लाभे अग्रिमकरः भवितुम् अर्हति</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">कतमं ITR प्रपत्रम्? (अल्पकालिकलाभः, ₹1.25 लक्षात् अधिकः दीर्घकालिकलाभः वा अस्ति चेत् प्रायः ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">दलालस्य विवरणम् अस्ति?</a>')

PAGE = dict(
    name="शेयर-मूलधनलाभ-(capital gains)-गणकम्",
    title=f"शेयर-मूलधनलाभगणकम्: STCG, LTCG, ₹1.25 लक्षं करमुक्तम्, संस्कृते, {Y} | {C.SITE_NAME}",
    desc="विक्रीतानि शेयर-पत्राणि लिखतु: प्रत्येकविक्रये लाभः हानिः वा, अल्पकालिकः दीर्घकालिकः वा, ₹1.25 लक्षं करमुक्तसीमा, 2018 मूल्यनियमः, "
         "भवतः अन्यायस्य उपरि भवन् करः च।",
    blurb="विक्रीतेषु शेयर-पत्रेषु लाभः हानिः वा, अल्पकालिकः दीर्घकालिकः वा, ₹1.25 लक्षं करमुक्तं, करः च।",
    h1="शेयर-मूलधनलाभ-(capital gains)-गणकम्",
    lede="स्वविक्रीतानि शेयर-पत्राणि लिखतु: कदा क्रीतानि कदा विक्रीतानि, कति, उभे मूल्ये च। भवान् प्रत्येकविक्रये लाभं हानिं वा, सः अल्पकालिकः "
         "दीर्घकालिकः वा, तस्य कियान् भागः करमुक्तः, भवतः अन्यायस्य उपरि तस्मिन् कियान् करः भवति च द्रक्ष्यति।",
    small="कल्पितं यत् शेयर-पत्राणि भारतीयविनिमयकेन्द्रे STT दत्त्वा विक्रीतानि, भवान् तानि निवेशकवत् धारयति न व्यापारिवत्, भवतः सर्वः "
          "विक्रयः एकस्मिन् एव करवर्षे। दराः 23 जुलाई 2024 तः जातविक्रयाय। " + SHORT,
    secs=[("शेयर-पत्रेषु करः कथं गण्यते", [
        "लाभः: विक्रयधनं, न्यूनं विक्रयदलाली अन्यशुल्कानि च, न्यूनं शेयर-पत्राणां क्रयमूल्यम् (क्रयशुल्कसहितम्)। STT न न्यूनीभवति।",
        "कति मासान् धृतानि: सूचीबद्धानि (listed) शेयर-पत्राणि 12 मासेभ्यः अधिकं धृतानि चेत् दीर्घकालिकानि, असूचीबद्धानि (unlisted) 24 मासेभ्यः अधिकम्। "
        "अवधेः अन्तिमदिने एव विक्रयः अद्यापि अल्पकालिकः।",
        "2018 नियमः: 1 फरवरी 2018 तः पूर्वं क्रीतानां सूचीबद्धशेयर-पत्राणां क्रयमूल्यं, भवता दत्तं मूल्यं (31 जनवरी 2018 मूल्यं विक्रयमूल्यं च तयोः न्यूनम्) च "
        "तयोः यत् अधिकं, तत् मन्यते।",
        "हानिसमायोजनम्: अल्पकालिकहानिः कस्मात् अपि लाभात् न्यूनीभवति, दीर्घकालिकहानिः केवलं दीर्घकालिकलाभात्। अवशिष्टा हानिः 8 वर्षाणि अग्रे गच्छति, यदि विवरणपत्रं समये पूरितम्।",
        "₹1.25 लक्षं करमुक्तम्: सूचीबद्धशेयर-पत्राणाम् इक्विटी-निधीनां च दीर्घकालिकलाभस्य प्रथमाः ₹1,25,000 प्रतिवर्षं करमुक्ताः। एषा वर्षस्य सर्वविक्रयाणां निधीनां च एका एव सीमा।",
        "करः: सूचीबद्धशेयर-पत्राणाम् अल्पकालिकलाभः 20%, दीर्घकालिकः 12.5%। असूचीबद्धशेयर-पत्राणाम् अल्पकालिकलाभः भवतः आये योजयित्वा स्लैब-दरेण। "
        "ततः अधिभारः (surcharge), एषु लाभेषु 15% पर्यन्तं सीमितः, 4% उपकरः (cess) च।"]),
          ("अवधेयम्", [
        "₹1.25 लक्षं, 2018 नियमः, अधिभारस्य 15% सीमा च पुरातन-नूतनयोः उभयोः व्यवस्थयोः समानाः। नूतनव्यवस्थायां 87A करलाघवम् (rebate) "
        "एषां लाभानां करं न न्यूनीकरोति।",
        "निवासिनः अन्यायः मूलमुक्तसीमायाः न्यूनः चेत्, अवशिष्टः भागः प्रथमं लाभात् न्यूनीभवति।",
        "डीमैट-खातस्य शेयर-पत्राणि तस्मिन् एव क्रमे विक्रीतानि मन्यन्ते यस्मिन् क्रीतानि (प्रथमम् आगतं, प्रथमं गतम्)। अनेकदिनेषु क्रीतानि चेत् प्रत्येकसमूहस्य पृथक् पङ्क्तिं लिखतु।",
        "दायेन उपहारेण वा प्राप्तानि शेयर-पत्राणि: पूर्वस्वामिनः क्रयमूल्यं तस्य धारणकालः च भवतः गण्यते।",
        "इंट्राडे F&O च व्यवहाराः व्यापारायः, न मूलधनलाभः। 2026-27 तः संस्थायाः पुनःक्रयः (buyback) अपि मूलधनलाभः: तं पुनःक्रयमूल्ये विक्रयवत् लिखतु।"])])

W = {
    "Jan": "जनवरी", "Feb": "फरवरी", "Mar": "मार्च", "Apr": "अप्रैल", "Jun": "जून", "Jul": "जुलाई", "Aug": "अगस्त",
    "Sep": "सितंबर", "Oct": "अक्टूबर", "Nov": "नवंबर", "Dec": "दिसंबर",
    "the purchase date": "क्रयतिथिः", "the sale date": "विक्रयतिथिः", "the quantity": "सङ्ख्या",
    "the buy price": "क्रयमूल्यम्", "the sell price": "विक्रयमूल्यम्",
    "long-term, 12.5% over ₹1.25 lakh": "दीर्घकालिकम्, ₹1.25 लक्षात् उपरि 12.5%", "short-term, 20%": "अल्पकालिकम्, 20%",
    "long-term, 12.5%": "दीर्घकालिकम्, 12.5%", "short-term, slab rate": "अल्पकालिकम्, स्लैब-दरः",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "शेयर-पत्राणि कथं प्राप्तानि",
    "Did you buy the shares you sold, or inherit them?": "विक्रीतानि शेयर-पत्राणि भवता क्रीतानि आसन्, दायेन वा प्राप्तानि?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>क्रीतानि</b>: स्वक्रयतिथिं मूल्यं च लिखतु। <b>दायेन, उपहारेण, इच्छापत्रेण वा प्राप्तानि</b>: पूर्वस्वामिनः क्रयतिथिं क्रयमूल्यं च लिखतु, "
        "यतः तस्य धारणकालः क्रयमूल्यं च भवतः गण्येते।",
    "Bought them": "क्रीतानि", "Inherited, or got by gift or will": "दायेन, उपहारेण, इच्छापत्रेण वा प्राप्तानि",
    "Your sales": "भवतः विक्रयाः", "Sale": "विक्रयः",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "विक्रीतस्य प्रत्येकक्रयस्य एका पङ्क्तिः। भिन्नदिनेषु क्रीतानि शेयर-पत्राणि विक्रीतानि? प्रत्येकदिनस्य एकां पङ्क्तिं योजयतु।",
    "Share name": "शेयर-नाम", "Optional, to tell the sales apart": "वैकल्पिकम्, विक्रयं पृथक् अभिज्ञातुम्",
    "Kind of share": "शेयर-प्रकारः", "Listed share, bought and sold on an exchange": "सूचीबद्धं (listed) शेयर, विनिमयकेन्द्रे क्रीतं विक्रीतं च",
    "Listed share, STT not paid when you bought it": "सूचीबद्धं शेयर, क्रयसमये STT न दत्तम्", "Unlisted share": "असूचीबद्धं (unlisted) शेयर",
    "Bought on": "क्रयतिथिः", "Sold on": "विक्रयतिथिः", "Quantity": "सङ्ख्या", "Number of shares sold": "विक्रीतानां शेयर-पत्राणां सङ्ख्या",
    "Buy price a share": "प्रतिशेयरं क्रयमूल्यम्", "₹, without charges. 0 for bonus shares.": "₹, शुल्कं विना। बोनस-शेयर-पत्रेभ्यः 0।",
    "Sell price a share": "प्रतिशेयरं विक्रयमूल्यम्", "₹, without charges": "₹, शुल्कं विना",
    "Charges and the 2018 price": "शुल्कानि 2018 मूल्यं च",
    "Charges when buying": "क्रयसमये शुल्कानि", "Brokerage, stamp duty, GST on them. Leave out STT.": "दलाली, मुद्राङ्कशुल्कं, तेषु GST। STT न योजयतु।",
    "Charges when selling": "विक्रयसमये शुल्कानि", "Brokerage, DP charges, GST on them. Leave out STT.": "दलाली, DP शुल्कं, तेषु GST। STT न योजयतु।",
    "Price on 31 January 2018 a share": "31 जनवरी 2018 दिनाङ्के प्रतिशेयरं मूल्यम्",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "केवलं 1 फरवरी 2018 तः पूर्वं क्रीतेभ्यः सूचीबद्धशेयर-पत्रेभ्यः: तस्य दिनस्य उच्चतमं मूल्यम्",
    "Add another sale": "अन्यं विक्रयं योजयतु",
    "Your income": "भवतः आयः", "Your other taxable income this year": "अस्मिन् वर्षे भवतः अन्यः करयोग्यः आयः",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "वेतनं, व्याजः, भाटकम् इत्यादि, कर्तनानन्तरम्, एतान् लाभान् विना। नास्ति चेत् 0।",
    "Tax regime": "करव्यवस्था",     "Where you live for tax": "कराय भवान् कुत्रत्यः निवासी",
    "The rest of your year": "भवतः वर्षस्य अवशिष्टः भागः",
    "Other long-term gains on listed shares and equity funds this year": "अस्मिन् वर्षे सूचीबद्धशेयर-इक्विटी-निधीनाम् अन्ये दीर्घकालिकलाभाः",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "अन्यत्र विक्रीताः। ₹1.25 लक्षं करमुक्तसीमा एषु सर्वेषु विभज्यते।",
    "Other short-term gains on listed shares and equity funds this year": "अस्मिन् वर्षे सूचीबद्धशेयर-इक्विटी-निधीनाम् अन्ये अल्पकालिकलाभाः",
    "Taxed at 20%": "20% करः",
    "Long-term capital losses brought forward": "पूर्ववर्षेभ्यः अग्रे आनीता दीर्घकालिकमूलधनहानिः",
    "From returns for the last 8 years, filed on time": "गताष्टवर्षाणां समये पूरितविवरणपत्रेभ्यः",
    "Short-term capital losses brought forward": "पूर्ववर्षेभ्यः अग्रे आनीता अल्पकालिकमूलधनहानिः",
    "Can meet any capital gain": "कस्मात् अपि मूलधनलाभात् न्यूनीभवितुम् अर्हति",
    "Previous owner’s purchase date": "पूर्वस्वामिनः क्रयतिथिः", "Previous owner’s cost a share": "पूर्वस्वामिनः प्रतिशेयरं क्रयमूल्यम्",
    "Previous owner’s charges when buying": "पूर्वस्वामिनः क्रयसमये शुल्कानि",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "लाभं करं च द्रष्टुम् एकं विक्रयं योजयतु।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "एकं विक्रयं योजयतु: क्रय-विक्रय-तिथी, सङ्ख्या, उभे मूल्ये च।",
    "No tax": "करः नास्ति", "<em>No tax</em> on these sales": "अस्मिन् विक्रये <em>करः नास्ति</em>",
    "Losses cancel the gains.": "हानिः लाभं समम् अकरोत्।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "एते लाभाः सूचीबद्धशेयर-इक्विटी-निधीनां दीर्घकालिकलाभाः, वर्षस्य ₹1.25 लक्षस्य अन्तः ये करमुक्ताः।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "भवतः अन्यायः एतावान् न्यूनः यत् अवशिष्टा मूलमुक्तिः करलाघवं (rebate) वा करम् आच्छादयति।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "सूचीबद्धशेयर-इक्विटी-निधिषु भवतः दीर्घकालिकलाभाः ₹1.25 लक्षं मुक्तसीमायाः अन्तः।",
    "Held": "कियत् धृतम्", "Taxed as": "करः कथम्", "Cost": "क्रयमूल्यम्", "Sale value less charges": "विक्रयधनं, न्यूनं शुल्कानि", "Gain or loss": "लाभः हानिः वा",
    "Short-term, listed shares (20%)": "अल्पकालिकः, सूचीबद्धशेयर (20%)", "Short-term, unlisted shares (your slab rate)": "अल्पकालिकः, असूचीबद्धशेयर (भवतः स्लैब-दरः)",
    "Long-term, listed shares": "दीर्घकालिकः, सूचीबद्धशेयर", "Long-term, unlisted shares (12.5%)": "दीर्घकालिकः, असूचीबद्धशेयर (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "दीर्घकालिकम्, ₹1.25 लक्षात् उपरि 12.5%", "Short-term, 20%": "अल्पकालिकम्, 20%",
    "Long-term, 12.5%": "दीर्घकालिकम्, 12.5%", "Short-term, slab rate": "अल्पकालिकम्, स्लैब-दरः",
    "Of which tax-free, up to ₹1.25 lakh a year": "अस्मिन् करमुक्तम्, वर्षे ₹1.25 लक्षपर्यन्तम्",
    "Your tax with these gains": "एतैः लाभैः सह भवतः करः", "Your tax without them": "एतान् विना भवतः करः", "Extra tax": "अतिरिक्तः करः",
    "Next steps:": "अग्रे किं करणीयम्:", "Gains can mean advance tax": "लाभे अग्रिमकरः भवितुम् अर्हति",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "कतमं ITR प्रपत्रम्? (अल्पकालिकलाभः, ₹1.25 लक्षात् अधिकः दीर्घकालिकलाभः वा अस्ति चेत् प्रायः ITR-2)",
    "Got a broker statement?": "दलालस्य विवरणम् अस्ति?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "दायः उपहारः वा।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“शुल्कानि 2018 मूल्यं च” इत्यत्र 31 जनवरी 2018 उच्चतमं मूल्यं लिखतु; भवतः क्रयमूल्यं वर्धितुम् अर्हति, येन लाभः न्यूनीभवति।",
    "Other gains you entered": "भवता लिखिताः अन्ये लाभाः", "Losses set off": "हानिसमायोजनम्",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "अल्पकालिकहानिः कस्मात् अपि लाभात् न्यूनीभवति, दीर्घकालिकहानिः केवलं दीर्घकालिकलाभात्। अग्रे आनीताः हानयः अपि एवम् एव चलन्ति।",
    "Tax-free long-term gains on listed shares and equity funds": "सूचीबद्धशेयर-इक्विटी-निधीनां करमुक्ताः दीर्घकालिकलाभाः",
    "Tax on your income and these gains": "भवतः आये एषु लाभेषु च करः",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "स्लैब, विशेषदराः, करलाघवम् (rebate), अधिभारः (surcharge), उपकरः (cess) च, स्लैब-गणकस्य तया एव गणनया",
    "Less tax without them": "न्यूनम्: एतान् विना करः", "Your other income, and any other gains you entered": "भवतः अन्यायः, भवता लिखिताः अन्ये लाभाः च",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (प्रतिभूतिव्यवहारकरः) लाभात् न न्यूनीभवति। अल्पकालिकलाभाय विक्रये STT दत्तं भवेत्; सूचीबद्धशेयर-पत्राणां दीर्घकालिकलाभाय "
        "क्रये अपि, सर्वकारेण अधिसूचिताः मुक्तीः विहाय। दराः 23 जुलाई 2024 तः जातविक्रयाय।",
    "Bought": "क्रीतम्", "Sold": "विक्रीतम्",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "विक्रयः $1"),
    (r"^Trade (\d+)$", "व्यवहारः $1"),
    (r"^Table: (.+) \(scrollable\)$", "तालिका: $1 (स्क्रॉल करोतु)"),
    (r"^1 month$", "1 मासः"),
    (r"^(\d+) months?$", "$1 मासाः"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 $2 च"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 $2 च"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "विक्रयः $1 अद्यापि न गणितः: $2 लिखतु।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "विक्रयः $1: विक्रयतिथिः क्रयतिथेः पूर्वम्। उभे तिथी परीक्षताम्।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "विक्रयः $1 23 जुलाई 2024 तः पूर्वतनः, यदा अद्यतनाः मूलधनलाभदराः आरब्धाः। एतत् गणकं तस्यां तिथौ तदनन्तरं वा विक्रयाय।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "भवतः विक्रयाः भिन्नेषु करवर्षेषु ($1)। प्रत्येकवर्षस्य स्वकीयं ₹1.25 लक्षं करमुक्तं स्लैब च, अतः एकवारम् एकस्य वर्षस्य विक्रयान् लिखतु।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "अस्मिन् विक्रये करः: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> हानिः, अतः करः नास्ति"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "एषः भवतः $2 लाभस्य $1।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 हानिः 8 वर्षाणि अग्रे गच्छति, यदि भवान् अन्तिमतिथिपर्यन्तं विवरणपत्रं पूरयति।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "अयं विक्रयः करवर्षात् $1 अनन्तरम्; अङ्काः $2 स्लैब-तः।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>विक्रयः $1 1 फरवरी 2018 तः पूर्वं क्रीतः आसीत्।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "विक्रयः $1 1 फरवरी 2018 तः पूर्वं क्रीतः आसीत्।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>विक्रयः $1:</b> $2"),
    (r"^Sale (\d+):$", "विक्रयः $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 जनवरी 2018 मूल्यकारणात् क्रयमूल्यं $1 तः वर्धित्वा $2 जातम्।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>विक्रयः $1 दीर्घकालिकत्वात् $2 दिनानि पृष्ठतः।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "विक्रयः $1 दीर्घकालिकत्वात् $2 दिनानि पृष्ठतः।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 दिनाङ्के तदनन्तरं वा विक्रीणीत चेत्, लाभे 20% स्थाने 12.5% करः अभविष्यत्।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; क्रयमूल्यम् $2। $3 धृतम्: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 विक्रयः$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 शुल्कम् = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", न्यूनं $1 शुल्कम्"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 जनवरी 2018 कृते वर्धित्वा $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "दीर्घकालिकः $1, अल्पकालिकः $2। एते तासु एव सीमासु गण्यन्ते।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "वर्षस्य प्रथमाः $1 (आयकर-अधिनियम, 2025 इत्यस्य धारा 198; पूर्वं 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 मध्ये मम शेयर-विक्रये करः: $3 लाभे $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "लिस्टेड इति मतम्",
    "Regime and residence":
        "व्यवस्था निवासः च",
    "New, resident":
        "नूतना, निवासी",
    "Inherited, a gift?":
        "उत्तराधिकारेण प्राप्तम्, उपहारः वा?",
})
