"""Bodo page brx/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>आयदा एबा गिफ्ट।</b> नोंथांनि दामआ सिगांनि गिरिया होनाय दाम, आरो बिसोरनि दोननाय समखौ नोंथांनि होनना गनायो "
           "(आय खाजना आइन, 2025, दफा 73(1), टेबुल सारि 1; दफा 2(101)(c) आरो 90(9)-(10); गोजाम दफा 49(1) आरो 2(42A))। "
           "31 जानुवारी 2018 नि आइनआ सिगांनि गिरिनि बायनाय तारिखनिफ्राय लागो।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Bodo page, so the other two go up a level.
_NEXT_HI = ('<b>उनाव मा मावगोन:</b> <a href="../advance-tax-calculator/">मुनाफायाव एडभान्स खाजना लागोनो हायो</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">माबे ITR फर्म? (गुसु समनि मुनाफा, एबा ₹1.25 लाखनिख्रुइ बांसिन गोलाव समनि मुनाफा दंब्ला सरासनस्रै ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">ब्रोकारनि स्टेटमेन्ट दंमा?</a>')

PAGE = dict(
    name="शेयार केपिटेल गेइन (capital gains) कैलकुलेटर",
    title=f"शेयार केपिटेल गेइन कैलकुलेटर: STCG, LTCG, ₹1.25 लाखनि रेहाइ, बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="फाननाय शेयार लिर: फाननाय फ्रोमबोआव मुनाफा एबा लोकसान, गुसु समनि एबा गोलाव समनि, ₹1.25 लाखनि खाजना-गैयि सिमा, 2018 नि दामनि आइन "
         "आरो नोंथांनि गुबुन आयनि सायाव लागोनाय खाजना।",
    blurb="फाननाय शेयारआव मुनाफा एबा लोकसान, गुसु समनि एबा गोलाव समनि, ₹1.25 लाखनि रेहाइ आरो खाजना।",
    h1="शेयार केपिटेल गेइन (capital gains) कैलकुलेटर",
    lede="नोंथांनि फाननाय शेयार लिर: माब्ला बायदों आरो माब्ला फानदों, बेसेबां, आरो मोननै दाम। नोंथां फाननाय फ्रोमबोआव मुनाफा एबा लोकसान मोनगोन, बेयो गुसु समनि एबा "
         "गोलाव समनि, बेनि बेसेबां बाहागो खाजना-गैयि, आरो नोंथांनि गुबुन आयनि सायाव बेयाव बेसेबां खाजना लागो।",
    small="गनायनाय जादों शेयारफोरखौ भारतनि एक्सचेन्जआव STT होनानै फानदों, नोंथां बेफोरखौ इनभेस्टार बादि दोनो, ट्रेडार बादि नङा, आरो नोंथांनि गासै "
          "फाननाया मोनसे खाजना बोसोरावल'। दरफोरा 23 जुलाइ 2024 निफ्राय जानाय फाननायनि थाखाय। " + SHORT,
    secs=[("शेयारआव खाजना माबोरै दिहुनो", [
        "मुनाफा: फाननाय रां, बिखावनानै फाननायनि ब्रोकारेज आरो गुबुन फि, बिखावनानै शेयारनि दाम (बायनायनि फि लोगो)। STT खमाया।",
        "बेसेबां दान दोनदों: लिस्टेड (listed) शेयार 12 दाननिख्रुइ बांसिन दोनब्ला गोलाव समनि, लिस्टेड नङै (unlisted) 24 दाननिख्रुइ बांसिन। "
        "समनि जोबथा सानाव फाननायाबो दासिमबो गुसु समनि।",
        "2018 नि आइन: 1 फेब्रुवारी 2018 नि सिगां बायनाय लिस्टेड शेयारनि दाम, नोंथांनि होनाय दाम आरो (31 जानुवारी 2018 नि दाम आरो फाननाय दामनि गेजेराव खम) "
        "नि गेजेराव जेबे बांसिन, बेखौ मानि लायो।",
        "लोकसान समायोजन: गुसु समनि लोकसानआ जेबो मुनाफानिफ्राय खमो, गोलाव समनि लोकसानआ गोलाव समनि मुनाफानिफ्रायल'। बाकि लोकसानआ 8 बोसोर सिगांथिं थांगोन, रिटार्न समाव फाइल खालामनाय जायोब्ला।",
        "₹1.25 लाखनि रेहाइ: लिस्टेड शेयार आरो इक्विटि फान्डनि गोलाव समनि मुनाफानि गिबि ₹1,25,000 बोसोरफ्रोम खाजना-गैयि। बेयो बोसोरनि गासै फाननाय आरो फान्डनि थाखाय मोनसेल' सिमा।",
        "खाजना: लिस्टेड शेयारनि गुसु समनि मुनाफा 20%, गोलाव समनि 12.5%। लिस्टेड नङै शेयारनि गुसु समनि मुनाफा नोंथांनि आयआव दाजाबनानै स्लेबनि दरजों। "
        "बेनि उनाव सारचार्ज (surcharge), बे मुनाफाफोराव 15% सिम सिमा थानाय, आरो 4% सेस (cess)।"]),
          ("गोसो होनानै नाय", [
        "₹1.25 लाख, 2018 नि आइन आरो सारचार्जनि 15% सिमाया गोजाम आरो गोदान, मोननै बेबस्थायावबो मोनफानल'। गोदान बेबस्थायाव 87A नि रिबेट (rebate) आ "
        "बे मुनाफानि खाजना खमाया।",
        "थाग्रानि गुबुन आया बेसिक रेहाइ सिमानिख्रुइ खम जायोब्ला, थानाय बाहागोआ गिबियाव मुनाफानिफ्राय खमो।",
        "डिमेट एकाउन्टनि शेयारफोरखौ बायनाय सारि बादिल' फाननाय होनना गनायो (गिबियाव फैनाय, गिबियाव थांनाय)। गोबां सानाव बायब्ला खेप फ्रोमबोनि गुबुन सारि लिर।",
        "आयदा एबा गिफ्टआव मोननाय शेयार: सिगांनि गिरिनि दाम आरो बिसोरनि दोननाय समखौ नोंथांनि होनना गनायो।",
        "इन्ट्राडे आरो F&O नि हाबाफोरा बेपारनि आय, केपिटेल गेइन नङा। 2026-27 निफ्राय कम्पानिनि बायबेक (buyback) बो केपिटेल गेइन: बेखौ बायबेकनि दामाव फाननाय बादि लिर।"])])

W = {
    "Jan": "जानुवारी", "Feb": "फेब्रुवारी", "Mar": "मार्स", "Apr": "एप्रिल", "Jun": "जुन", "Jul": "जुलाइ", "Aug": "आगस्ट",
    "Sep": "सेप्टेम्बर", "Oct": "अक्टोबर", "Nov": "नभेम्बर", "Dec": "डिसेम्बर",
    "the purchase date": "बायनाय तारिख", "the sale date": "फाननाय तारिख", "the quantity": "अनजिमा",
    "the buy price": "बायनाय दाम", "the sell price": "फाननाय दाम",
    "long-term, 12.5% over ₹1.25 lakh": "गोलाव समनि, ₹1.25 लाखनिख्रुइ बांसिनआव 12.5%", "short-term, 20%": "गुसु समनि, 20%",
    "long-term, 12.5%": "गोलाव समनि, 12.5%", "short-term, slab rate": "गुसु समनि, स्लेबनि दर",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "शेयार माबोरै मोनदों",
    "Did you buy the shares you sold, or inherit them?": "फाननाय शेयारखौ नोंथां बायदोंमोन, एबा आयदायाव मोनदोंमोन?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>बायदोंमोन</b>: नोंथांनि बायनाय तारिख आरो दाम लिर। <b>आयदा, गिफ्ट एबा उइलनिफ्राय मोनदों</b>: सिगांनि गिरिनि बायनाय तारिख आरो दाम लिर, "
        "मानोना बिसोरनि दोननाय सम आरो दामखौ नोंथांनि होनना गनायो।",
    "Bought them": "बायदोंमोन", "Inherited, or got by gift or will": "आयदा, गिफ्ट एबा उइलनिफ्राय मोनदों",
    "Your sales": "नोंथांनि फाननाय", "Sale": "फाननाय",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "फाननाय बायनाय फ्रोमबोनि मोनसे सारि। गुबुन गुबुन सानाव बायनाय शेयार फानदोंमा? सान फ्रोमबोनि मोनसे सारि दाजाब।",
    "Share name": "शेयारनि मुं", "Optional, to tell the sales apart": "नांगौ नङा, फाननायखौ गुबुनै मिथिनो",
    "Kind of share": "शेयारनि रोखोम", "Listed share, bought and sold on an exchange": "लिस्टेड (listed) शेयार, एक्सचेन्जआव बायनाय आरो फाननाय",
    "Listed share, STT not paid when you bought it": "लिस्टेड शेयार, बायनाय समाव STT होआखै", "Unlisted share": "लिस्टेड नङै (unlisted) शेयार",
    "Bought on": "बायनाय तारिख", "Sold on": "फाननाय तारिख", "Quantity": "अनजिमा", "Number of shares sold": "फाननाय शेयारनि अनजिमा",
    "Buy price a share": "शेयार फ्रोमबोनि बायनाय दाम", "₹, without charges. 0 for bonus shares.": "₹, फि गैयि। बनास शेयारनि थाखाय 0।",
    "Sell price a share": "शेयार फ्रोमबोनि फाननाय दाम", "₹, without charges": "₹, फि गैयि",
    "Charges and the 2018 price": "फि आरो 2018 नि दाम",
    "Charges when buying": "बायनाय समनि फि", "Brokerage, stamp duty, GST on them. Leave out STT.": "ब्रोकारेज, स्टाम्प फि, बेफोराव GST। STT दाजाबनो नाङा।",
    "Charges when selling": "फाननाय समनि फि", "Brokerage, DP charges, GST on them. Leave out STT.": "ब्रोकारेज, DP फि, बेफोराव GST। STT दाजाबनो नाङा।",
    "Price on 31 January 2018 a share": "31 जानुवारी 2018 आव शेयार फ्रोमबोनि दाम",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "1 फेब्रुवारी 2018 नि सिगां बायनाय लिस्टेड शेयारनि थाखायल': बै साननि गासैनिख्रुइ गोजौ दाम",
    "Add another sale": "गुबुन मोनसे फाननाय दाजाब",
    "Your income": "नोंथांनि आय", "Your other taxable income this year": "बे बोसोराव नोंथांनि गुबुन खाजना गोनां आय",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "दरमाहा, सुद, भारा बादि, डिडाकसननि उनाव, बे मुनाफाफोर गैयि। गैयाब्ला 0।",
    "Tax regime": "खाजना बेबस्था",     "Where you live for tax": "खाजनानि थाखाय नोंथां बबेनि थाग्रा",
    "The rest of your year": "नोंथांनि बोसोरनि बाकि बाहागो",
    "Other long-term gains on listed shares and equity funds this year": "बे बोसोराव लिस्टेड शेयार आरो इक्विटि फान्डनि गुबुन गोलाव समनि मुनाफा",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "गुबुन जायगायाव फाननाय। ₹1.25 लाखनि खाजना-गैयि सिमाया बे गासैफोराव रानजायो।",
    "Other short-term gains on listed shares and equity funds this year": "बे बोसोराव लिस्टेड शेयार आरो इक्विटि फान्डनि गुबुन गुसु समनि मुनाफा",
    "Taxed at 20%": "20% आव खाजना",
    "Long-term capital losses brought forward": "सिगांनि बोसोरनिफ्राय लाबोनाय गोलाव समनि केपिटेल लोकसान",
    "From returns for the last 8 years, filed on time": "जोबथा 8 बोसोरनि समाव फाइल खालामनाय रिटार्ननिफ्राय",
    "Short-term capital losses brought forward": "सिगांनि बोसोरनिफ्राय लाबोनाय गुसु समनि केपिटेल लोकसान",
    "Can meet any capital gain": "जेबो केपिटेल गेइननिफ्राय खमनो हायो",
    "Previous owner’s purchase date": "सिगांनि गिरिनि बायनाय तारिख", "Previous owner’s cost a share": "सिगांनि गिरिनि शेयार फ्रोमबोनि दाम",
    "Previous owner’s charges when buying": "सिगांनि गिरिया बायनाय समनि फि",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "मुनाफा आरो खाजना नायनो मोनसे फाननाय दाजाब।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "मोनसे फाननाय दाजाब: बायनाय आरो फाननाय तारिख, अनजिमा आरो मोननै दाम।",
    "No tax": "खाजना गैया", "<em>No tax</em> on these sales": "बे फाननायाव <em>खाजना गैया</em>",
    "Losses cancel the gains.": "लोकसानआ मुनाफाखौ समान खालामबाय।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "बे मुनाफाफोरा लिस्टेड शेयार आरो इक्विटि फान्डनि गोलाव समनि मुनाफा, बोसोरनि ₹1.25 लाखनि सिङाव जायखौ खाजना-गैयि।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "नोंथांनि गुबुन आया बेसेबां खम जे थानाय बेसिक रेहाइ एबा रिबेट (rebate) आ खाजनाखौ खोबहो।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "लिस्टेड शेयार आरो इक्विटि फान्डआव नोंथांनि गोलाव समनि मुनाफा ₹1.25 लाखनि रेहाइ सिमानि सिङाव दं।",
    "Held": "बेसेबां दोनदों", "Taxed as": "खाजना माबोरै", "Cost": "दाम", "Sale value less charges": "फाननाय रां, बिखावनानै फि", "Gain or loss": "मुनाफा एबा लोकसान",
    "Short-term, listed shares (20%)": "गुसु समनि, लिस्टेड शेयार (20%)", "Short-term, unlisted shares (your slab rate)": "गुसु समनि, लिस्टेड नङै शेयार (नोंथांनि स्लेबनि दर)",
    "Long-term, listed shares": "गोलाव समनि, लिस्टेड शेयार", "Long-term, unlisted shares (12.5%)": "गोलाव समनि, लिस्टेड नङै शेयार (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "गोलाव समनि, ₹1.25 लाखनिख्रुइ बांसिनआव 12.5%", "Short-term, 20%": "गुसु समनि, 20%",
    "Long-term, 12.5%": "गोलाव समनि, 12.5%", "Short-term, slab rate": "गुसु समनि, स्लेबनि दर",
    "Of which tax-free, up to ₹1.25 lakh a year": "बेनिफ्राय खाजना-गैयि, बोसोराव ₹1.25 लाख सिम",
    "Your tax with these gains": "बे मुनाफाफोर लोगो नोंथांनि खाजना", "Your tax without them": "बेफोर गैयि नोंथांनि खाजना", "Extra tax": "गुबुन खाजना",
    "Next steps:": "उनाव मा मावगोन:", "Gains can mean advance tax": "मुनाफायाव एडभान्स खाजना लागोनो हायो",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "माबे ITR फर्म? (गुसु समनि मुनाफा, एबा ₹1.25 लाखनिख्रुइ बांसिन गोलाव समनि मुनाफा दंब्ला सरासनस्रै ITR-2)",
    "Got a broker statement?": "ब्रोकारनि स्टेटमेन्ट दंमा?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "आयदा एबा गिफ्ट।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“फि आरो 2018 नि दाम” आव 31 जानुवारी 2018 नि गासैनिख्रुइ गोजौ दाम लिर; नोंथांनि दामआ बांनो हायो, जायनिफ्राय मुनाफा खमो।",
    "Other gains you entered": "नोंथांनि लिरनाय गुबुन मुनाफा", "Losses set off": "लोकसाननि समायोजन",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "गुसु समनि लोकसानआ जेबो मुनाफानिफ्राय खमो, गोलाव समनि लोकसानआ गोलाव समनि मुनाफानिफ्रायल'। सिगांथिं लाबोनाय लोकसानफोराबो बेबादिल' हाबा मावो।",
    "Tax-free long-term gains on listed shares and equity funds": "लिस्टेड शेयार आरो इक्विटि फान्डनि खाजना-गैयि गोलाव समनि मुनाफा",
    "Tax on your income and these gains": "नोंथांनि आय आरो बे मुनाफाफोराव खाजना",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "स्लेब, गुबुन दर, रिबेट (rebate), सारचार्ज (surcharge) आरो सेस (cess), स्लेब कैलकुलेटरनि बेखौल' हिसाबै",
    "Less tax without them": "खमाय: बेफोर गैयि खाजना", "Your other income, and any other gains you entered": "नोंथांनि गुबुन आय, आरो नोंथांनि लिरनाय गुबुन मुनाफा",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (सिकुरिटि लेनदेन खाजना) मुनाफानिफ्राय खमाया। गुसु समनि मुनाफानि थाखाय फाननायाव STT होनांगौ; लिस्टेड शेयारनि गोलाव समनि मुनाफानि थाखाय "
        "बायनायावबो, सरकारआ फोरमायनाय रेहाइफोरखौ बादे। दरफोरा 23 जुलाइ 2024 निफ्राय जानाय फाननायनि थाखाय।",
    "Bought": "बायनाय", "Sold": "फाननाय",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "फाननाय $1"),
    (r"^Trade (\d+)$", "हाबा $1"),
    (r"^Table: (.+) \(scrollable\)$", "टेबुल: $1 (स्क्र'ल खालाम)"),
    (r"^1 month$", "1 दान"),
    (r"^(\d+) months?$", "$1 दान"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 आरो $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 आरो $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "फाननाय $1 दासिम सान खालामाखै: $2 लिर।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "फाननाय $1: फाननाय तारिखआ बायनाय तारिखनि सिगांनि। मोननै तारिखखौबो नायसं।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "फाननाय $1 आ 23 जुलाइ 2024 नि सिगांनि, जेब्ला दिनैनि केपिटेल गेइननि दरफोर जागायदोंमोन। बे कैलकुलेटरआ बै तारिखआव एबा बेनि उनावनि फाननायनि थाखाय।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "नोंथांनि फाननाया गुबुन गुबुन खाजना बोसोराव ($1)। बोसोरफ्रोमनि गावनि ₹1.25 लाखनि रेहाइ आरो स्लेब दं, बेनिखायनो खेबसेयाव मोनसे बोसोरनि फाननायल' लिर।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "बे फाननायाव खाजना: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> नि लोकसान, बेनिखायनो खाजना गैया"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "बेयो नोंथांनि $2 नि मुनाफानि $1।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 नि लोकसानआ 8 बोसोर सिगांथिं थांगोन, नोंथां जोबथा तारिख सिम रिटार्न फाइल खालामोब्ला।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "बे फाननाया खाजना बोसोर $1 नि उनावनि; अनजिमाफोरा $2 नि स्लेबनिफ्राय।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>फाननाय $1 खौ 1 फेब्रुवारी 2018 नि सिगां बायदोंमोन।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "फाननाय $1 खौ 1 फेब्रुवारी 2018 नि सिगां बायदोंमोन।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>फाननाय $1:</b> $2"),
    (r"^Sale (\d+):$", "फाननाय $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 जानुवारी 2018 नि दामनि थाखाय दामआ $1 निफ्राय बांनानै $2 जाबाय।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>फाननाय $1 गोलाव समनि जानायनिफ्राय $2 सान उनाव दं।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "फाननाय $1 गोलाव समनि जानायनिफ्राय $2 सान उनाव दं।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 आव एबा बेनि उनाव फानब्ला, मुनाफायाव 20% नि सलाव 12.5% खाजना लागोमोन।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; दाम $2। $3 दोनदों: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 फाननाय$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 फि = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", बिखावनानै $1 फि"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 जानुवारी 2018 नि थाखाय बांनानै $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "गोलाव समनि $1, गुसु समनि $2। बेफोरखौ बेखौल' सिमायाव सान खालामो।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "बोसोरनि गिबि $1 (आय खाजना आइन, 2025 नि दफा 198; सिगां 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 आव आंनि शेयार फाननायाव खाजना: $3 नि मुनाफायाव $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "लिस्टेड होनना हमनाय",
    "Regime and residence":
        "बेबस्था आरो थाग्रा",
    "New, resident":
        "गोदान, थाग्रा (resident)",
    "Inherited, a gift?":
        "वारिसै मोननाय, एबा बिसान?",
})
