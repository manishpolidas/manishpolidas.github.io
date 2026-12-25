"""Bodo page brx/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="क्रिप्टो खाजना कैलकुलेटर",
    title=f"क्रिप्टो खाजना कैलकुलेटर: 30% खाजना, 1% TDS, बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="क्रिप्टोनि फाननाय लिर: मुनाफा फ्रोमबोआव 30% खाजना, दामल' खमो, लोकसाननि समायोजन गैया, 1% TDS नि क्रेडिट, आरो स्टेकिं, माइनिं, एयारड्रप आरो गिफ्ट।",
    blurb="क्रिप्टोनि मुनाफा फ्रोमबोआव 30%, लोकसाननि समायोजन गैया, 1% TDS नि क्रेडिट, स्टेकिं आरो गिफ्ट।",
    h1="क्रिप्टो खाजना कैलकुलेटर",
    lede="क्रिप्टो आरो गुबुन भार्चुएल डिजिटेल एसेट (VDA) नि मुनाफायाव सोजा 30% खाजना लागो, आरो बायनायनि दामल' खमो। मोनसे कइननि लोकसानआ "
         "गुबुन कइननि मुनाफानिफ्राय, एबा गुबुन जेबो आयनिफ्राय खमा। नोंथांनि फाननाय लिर आरो नाय बेसेबां खाजना लागो, माबे लोकसान खोमायो आरो बेसेबां TDS नि क्रेडिट मोनो।",
    small="क्रिप्टोखौ इनभेस्टमेन्ट होनना गनायनाय मोनसे थाग्रा मानसिनि थाखाय (मुनाफायाव 30%)। स्टेकिं, माइनिं आरो एयारड्रपखौ मोननाय साननि दामआव "
          "स्लेबनि दरनि आय होनना गनायनाय जादों; आइनआव बेनि गुबुन आइन गैया आरो CA आ माइनिंखौ बेपारनि आय होनना गनायनो हायो। 1% TDS आ गासै फाननायाव "
          "अनुमान; एक्सचेन्जफोरा हाबा फ्रोमबोआव गुबुनै खावो। " + SHORT,
    secs=[("क्रिप्टोआव खाजना माबोरै लागो", [
        "मुनाफायाव 30%: भार्चुएल डिजिटेल एसेट फाननायनि आयआव 30% खाजना (दफा 115BBH, गोदान आइनआवबो), लोगोसे 4% सेस (cess) आरो सारचार्ज (surcharge) लागोब्ला। "
        "बेयो स्लेबआव दाजाबा, बेनिखायनो ₹12 लाख सिमनि रिबेट (rebate) आ बेखौ खोबहोआ।",
        "दामल' खमो: मुनाफा = मोननाय बिखावनानै होनाय, बायनायनि फि दामआव दं। फाननायनि एक्सचेन्ज फि, गेस फि, इन्टारनेट आरो बिजुलि खमा।",
        "लोकसानआ खोमायो: जेबो हाबानि लोकसानआ गुबुन जेबो आयनिफ्राय, गुबुन क्रिप्टोनि मुनाफानिफ्रायबो खमा, आरो सिगांथिंबो थांआ। फाननाय फ्रोमबो गुबुन।",
        "फाननायाव 1% TDS: एक्सचेन्ज, एबा सोजा हाबायाव बायग्राया, फाननाय रांनि 1% खावो (दफा 194S, दासिम 393(1))। बेयो क्रेडिट, गुबुन खाजना नङा: "
        "बेयो नोंथांनि खाजनानिफ्राय खमो एबा रिफान्ड जायो।",
        "Schedule VDA आव दिन्थि: ITR-2 एबा ITR-3 फाइल खालाम। फाननाय फ्रोमबोनि तारिख, दाम, फाननाय रां आरो आय बुङोनांगौ। ITR-1 आरो ITR-4 हाबा मावा।"]),
          ("स्टेकिं, माइनिं, एयारड्रप आरो गिफ्ट", [
        "स्टेकिं, माइनिं आरो एयारड्रप: बेफोरनि गुबुन आइन गैया। सरासनस्रै मोननाय साननि दामआ स्लेबनि दरजों आय, आरो बेखौल' उनाव फानब्ला नोंथांनि दाम जायो। "
        "रांआ गेदेर जायोब्ला CA निफ्राय सों।",
        "क्रिप्टोनि गिफ्ट: सोनाबनिफ्राय मोननाय गिफ्टआव खाजना गैया। गुबुन मानसिनिफ्राय मोननाय क्रिप्टोखौ गुबुन सम्पत्ति (जेरै गहना एबा शेयार) होनना गनायो: बोसोराव "
        "बेफोरनि गासै ₹50,000 निख्रुइ बांसिन जायोब्ला गासैबो स्लेबनि दरजों खाजना गोनां। रांनि गिफ्टनि गावनि ₹50,000 नि सिमा दं।",
        "मोनसे कइनखौ गुबुनजों सोलायनाया बै साननि दामआव गिबि कइनखौ फाननाय।",
        "₹50,000 नि TDS सिमाया रेहाइ नङा: बेनि सायावल' एक्सचेन्जआ 1% खावनो जागायो। 30% खाजनाया मुनाफानि गिबि रांनिफ्रायनो लागो, नोंथां मोनसे सान एबा 10 बोसोर दोनबोब्लाबो।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "फाननाय, एबा गुबुन कइनजों सोलायनाय, एसेट फ्रोमबोनि मोनसे सारि।",
    "Add a sale": "फाननाय दाजाब", "Asset": "एसेट", "Bitcoin, an NFT or a token. Only for your own reference": "बिटकइन, मोनसे NFT एबा टकेन। नोंथांनि मिथिनायनि थाखायल'",
    "Bought for": "बायनाय रां", "What you paid for what you sold": "फाननायनि थाखाय नोंथां बेसेबां होदोंमोन",
    "Sold for": "फाननाय रां", "What you got, before the fee": "नोंथां बेसेबां मोनदों, फिनि सिगां",
    "Fee when buying": "बायनाय समनि फि", "Counts as part of the cost": "दामनि बाहागो होनना गनायो",
    "Fee when selling": "फाननाय समनि फि", "Not deductible: shown so you can see it is left out": "खमा: बेखौ नागारनाय दिन्थिनो ल'",
    "Staking, mining, airdrops and gifts": "स्टेकिं, माइनिं, एयारड्रप आरो गिफ्ट",
    "Staking, mining and airdrop income": "स्टेकिं, माइनिं आरो एयारड्रपनि आय",
    "The value in rupees on the day you got each reward, added up": "बोंगा फ्रोमबो मोननाय साननि रांआव दाम, दाजाबनानै",
    "Gifts of crypto from people who are not relatives": "सोनाब नङै मानसिनिफ्राय मोननाय क्रिप्टोनि गिफ्ट",
    "The value on the day, added up. Gifts from relatives are not taxed": "बै साननि दाम, दाजाबनानै। सोनाबनि गिफ्टआव खाजना गैया",
    "Only if you have them": "दंब्लाल'", "TDS already deducted": "सिगाङावनो खावनाय TDS",
    "TDS limit that applies to you": "नोंथांनि सायाव लागोनाय TDS सिमा", "₹50,000 a year (most people)": "बोसोराव ₹50,000 (गोबां मानसि)", "₹10,000 a year": "बोसोराव ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "बेपारनि आय गैयि मानसि आरो HUF, एबा ₹1 क'टि सिम टार्नअभार (पेसायाव ₹50 लाख) दंनायफोरनि थाखाय ₹50,000; बाकि गासैनि थाखाय ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS एबा नोंथांनि AIS आव दिन्थिनाय TDS", "Blank: 1% of your sales is estimated": "लांदां: नोंथांनि फाननायनि 1% अनुमान खालामो",
    "Your other income": "नोंथांनि गुबुन आय", "For the year, before the standard deduction. Blank if none": "बोसोरनि, स्टेन्डार्ड डिडाकसननि सिगां। गैयाब्ला लांदां",
    "Interest, rent after its 30% deduction, business profit": "सुद, 30% डिडाकसननि उनाव भारा, बेपारनि मुनाफा",
    "Your regime": "नोंथांनि बेबस्था", "60 and 80 change the old regime only": "60 आरो 80 नि बैसोआ गोजाम बेबस्थाखौल' सोलायो",
    "Deductions in the old regime": "गोजाम बेबस्थायाव डिडाकसनफोर", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D आरो गुबुनफोर। गोदान बेबस्थायाव सान खालामाखै", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D आरो गुबुनफोर (दासिम दफा 123 निफ्राय 154)। गोदान बेबस्थायाव सान खालामाखै",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "नोंथांनि मुनाफाफोरा माबे खाजना दराव फैयो मिथिनो। नोंथांखौ भारतनि थाग्रा होनना गनायनाय जादों।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "खाजना नायनो नोंथांनि क्रिप्टो फाननाय दाजाब।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "गिफ्टआव मोननाय क्रिप्टोखौ गुबुन सम्पत्ति होनना गनायो, जेरै गहना एबा शेयार: सोनाब नङै मानसिनिफ्राय बोसोराव ₹50,000 एबा खमआव खाजना गैया। रांनि गिफ्टनि गावनि "
        "₹50,000 नि सिमा दं। खाजना नायनो नोंथांनि हाबा, एबा स्टेकिं, माइनिं एबा एयारड्रपनि आय लिर।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "फाननाय फ्रोमबो दाजाब: नोंथां बेसेबां होदों आरो बेसेबां मोनदों। मोननैबो गैयि हाबाया जेबो दाजाबा। नोंथां स्टेकिं, माइनिं एबा एयारड्रपनि आयबो लिरनो हायो।",
    "Cost is what you paid. Nothing else is deducted": "दामआ नोंथांनि होनायल'। गुबुन जेबो खमा",
    "Gains that are taxed": "खाजना गोनां मुनाफा", "Every trade that made money, added up. A trade that lost counts as nil": "मुनाफा दंनाय हाबा फ्रोमबो, दाजाबनानै। लोकसान दंनाय हाबाखौ लाथि होनना गनायो",
    "Losses ignored": "नागारनाय लोकसान", "They can’t be set off against any gain or carried forward": "बेफोरा जेबो मुनाफानिफ्राय खमा आरो सिगांथिंबो थांआ",
    "Tax on the gains at 30%": "मुनाफायाव 30% खाजना", "Flat rate, no slab, no exemption, no rebate": "सोजा दर, स्लेब गैया, रेहाइ एबा rebate गैया",
    "Tax on staking, mining, airdrops and gifts": "स्टेकिं, माइनिं, एयारड्रप आरो गिफ्टआव खाजना",
    "Added to your other income and taxed at your slab rate": "नोंथांनि गुबुन आयआव दाजाबनानै नोंथांनि स्लेबनि दरजों खाजना",
    "Total extra tax": "गासै गुबुन खाजना",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "क्रिप्टो लोगो खाजना, बिखावनानै बेनि गैयि खाजना (सारचार्ज आरो 4% सेस लोगो)",
    "Less TDS deducted (from your statement)": "खमाय: खावनाय TDS (नोंथांनि स्टेटमेन्टनिफ्राय)", "Less 1% TDS (estimated)": "खमाय: 1% TDS (अनुमान)",
    "As shown in Form 26AS or your AIS": "Form 26AS एबा नोंथांनि AIS आव दिन्थिनाय बादि", "Refund due": "मोननो थानाय रिफान्ड",
    "Losses don’t offset gains.": "लोकसानआ मुनाफानिफ्राय खमा।", "No tax, and no relief.": "खाजनाबो गैया, रिलिफबो गैया।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>खाजनाबो गैया, रिलिफबो गैया।</b> क्रिप्टोनि लोकसानआ दरमाहा, शेयार एबा गुबुन क्रिप्टोनिफ्राय खमा, आरो सिगांथिंबो थांआ।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "क्रिप्टोनि लोकसानआ दरमाहा, शेयार एबा गुबुन क्रिप्टोनिफ्राय खमा, आरो सिगांथिंबो थांआ।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "फाननाय समाव होनाय फि खमा: बायनायनि दामल' सान खालामो। TDS आ फाननाय रांआव आरो 30% आ मुनाफायाव।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "हाबा खालामहोग्रा एक्सचेन्जआ 1% TDS खावो आरो बेयो Form 26AS आरो नोंथांनि AIS आव दिन्थियो। बेनिफ्राय अनजिमा ला; हाबा फ्रोमबोआव गुबुनै खावनो हायो, बेनिखायनो सायावनि अनुमानआ मोटामुटि।",
    "No tax on your crypto this year": "बे बोसोराव नोंथांनि क्रिप्टोआव खाजना गैया", "Taxed at your slab rate, not 30%.": "30% आव नङा, नोंथांनि स्लेबनि दरजों खाजना।",
    "Advance tax on the gain": "मुनाफायाव एडभान्स खाजना", "Which ITR form to file": "माबे ITR फर्म फाइल खालामनो",
    "Tax on more than one house": "मोनसेनिख्रुइ बांसिन नआव खाजना", "Home loan tax benefit": "न धारनिफ्राय खाजना फायदा",
    "A rate above 100% is not allowed here, so we used 100%.": "बेयाव 100% निख्रुइ बांसिन दर हाबा मावा, बेनिखायनो जों 100% लादों।",
    "Trade": "हाबा", "Tax at 30%": "30% आव खाजना", "Taxed gains": "खाजना गोनां मुनाफा",
    "Tax on gains": "मुनाफायाव खाजना", "Tax on staking, mining, airdrops, gifts": "स्टेकिं, माइनिं, एयारड्रप, गिफ्टआव खाजना", "TDS credit": "TDS क्रेडिट",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 आव फाननाय, बिखावनानै दाम $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "दाम: नोंथांनि होनाय $1 आरो बायनायनि फि $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "फाननाय रांनि 1%, बोसोराव फाननाया $1 निख्रुइ बांसिन जायोब्ला"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>लोकसानआ मुनाफानिफ्राय खमा।</b> गुबुन हाबायाव $2 खोमानायबो नोंथां $1 नि मुनाफायाव 30% होयो। लोकसान खमनो हायोब्ला नोंथां $3 होगोमोन; बे आइनआ नोंथांनो $4 नि जायो।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "गुबुन हाबायाव $2 खोमानायबो नोंथां $1 नि मुनाफायाव 30% होयो। लोकसान खमनो हायोब्ला नोंथां $3 होगोमोन; बे आइनआ नोंथांनो $4 नि जायो।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "फाननाय समाव होनाय फि, बेयाव $1, खमा: बायनायनि दामल' सान खालामो। TDS आ फाननाय रांआव आरो 30% आ मुनाफायाव।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "सोनाब नङै मानसिनिफ्राय क्रिप्टोआव मोननाय $1 नि गिफ्टफोरा बोसोराव ₹50,000 एबा खम, बेनिखायनो खाजना गैया। क्रिप्टोखौ गुबुन सम्पत्ति होनना गनायो: बोसोराव बिसोरनिफ्राय मोननाय गहना, "
     "शेयार एबा बेबादि गिफ्टखौ बे दाजाबनायाव दाजाब; रांनि गिफ्टनि गावनि ₹50,000 नि सिमा दं। सोनाबनि गिफ्टआव जेब्लाबो खाजना गैया।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "नोंथांनि क्रिप्टो आयआव खाजना: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "नोंथांनि क्रिप्टोआव खाजना: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 नि मुनाफायाव 30% खाजना$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 नि मुनाफायाव 30% खाजना$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", आरो नोंथांनि स्लेबनि दरजों $1 नि स्टेकिं, माइनिं, एयारड्रप एबा गिफ्टनि आयआव खाजना"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 नि TDS नि उनाव नोंथां $2 होयो।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 नि TDS आ खाजनानिख्रुइ बांसिन: $2 नि रिफान्ड मोननांगौ।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 नि थाखाय आंनि क्रिप्टो खाजना: $2 ($3 नि मुनाफायाव 30%)।"),
]
