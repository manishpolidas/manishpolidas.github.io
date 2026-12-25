"""Bodo page brx/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "लाख")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP खाजना कैलकुलेटर",
    title=f"SWP खाजना कैलकुलेटर: फान्डनिफ्राय दानफ्रोम बोखावनायाव खाजना | {C.SITE_NAME}",
    desc="म्युचुएल फान्डनिफ्राय दानफ्रोम बोखावनायाव (SWP) मुनाफायाव ल' खाजना लागो। बोसोरफ्रोमनि मुनाफा, खाजना आरो आखायाव थानाय रां "
         "नाय, FD जों रुजुनाय लोगो।",
    blurb="SWP नि बोखावनाय फ्रोमबोआव मुनाफा, गुसु समनि एबा गोलाव समनि, खाजना आरो बोसोरफ्रोम आखायाव थानाय रां, FD जों रुजुनाय लोगो।",
    h1="SWP खाजना कैलकुलेटर",
    lede="सिस्टेमेटिक उइथड्र'येल प्लेन (SWP) आव गासै बोखावनायाव नङा, बेनि सिङाव थानाय मुनाफायाव ल' खाजना लागो। लाखिनाय रां, दानफ्रोमनि "
         "बोखावनाय आरो मोनसे अनुमान रिटार्न लिर, आरो बोसोर-बोसोर मुनाफा, खाजना आरो आखायाव फैनाय रां नाय, प्लेन जोबनाय एबा रां जोबनाय "
         "सिम।",
    small=f"रिटार्नआ नोंथांनि अनुमान। सैथो फान्डनि NAV सानफ्रोम सोलायो, बेनिखायनो बोखावनाय फ्रोमबोनि मुनाफा आरो खाजना गुबुन जागोन। {Y} नि उननि बोसोरफोरखौ "
          f"{Y} नि दरजों सान खालामनाय जादों, आरो नोंथांनि गुबुन आयखौ बोसोरफ्रोम मोनफानल' होनना गनायनाय जादों। एग्जिट ल'ड आरो STT बेयाव गैया। " + SHORT,
    secs=[("SWP आव खाजना माबोरै लागो", [
        "बोखावनाय फ्रोमबोआ मोनसे फाननाय (redemption): नोंथांनो रां होनो फान्डआ बै साननि NAV आव नांगौ युनिट फानो। युनिट × NAV "
        "= नोंथांनि मोननाय रां।",
        "गासैनिख्रुइ गोजाम युनिटफोर गिबियाव फानजायो, बेनि ओंथि जायखौ गिबियाव बायदों, बेखौ गिबियाव फानो (आय खाजना आइन, 2025 नि दफा 67(7)(c))। SIP आव "
        "किस्ति फ्रोमबोआ गुबुन खेप।",
        "बोखावनाय फ्रोमबोआव फानजानाय युनिटनि दामआ नोंथांनि गावनि रां जाय फिन फैदों; बेयाव खाजना गैया। बाकि बाहागोआल' केपिटेल गेइन "
        "(capital gain)।",
        "इक्विटि-मुखि फान्ड: 12 दाननिख्रुइ बांसिन दोननाय युनिट गोलाव समनि। गुबुन हाइब्रिड फान्ड: 24 दाननिख्रुइ बांसिन। 1 एप्रिल 2023 "
        "निफ्राय बायनाय डेब्ट फान्ड युनिट: बेसेबां समबो दोनब्ला, गुसु समनि (दफा 76)।",
        f"बोसोरनि गासै मुनाफा दाजाबनानै नोंथांनि गुबुन आयनि सायाव खाजना लागो: इक्विटि फान्डआव गुसु समनि मुनाफा {_ST}, गोलाव समनि मुनाफा बोसोराव "
        f"{_EX} निख्रुइ बांसिनआव {_LT}; गुबुन हाइब्रिड फान्डआव नोंथांनि स्लेबनि दर एबा {_LT}; डेब्ट फान्डआव नोंथांनि स्लेबनि दर।"]),
          ("SWP आव खाजना मानो खम लागोनो हायो", [
        "गिबियावनि बोखावनायाव गोबां बाहागो नोंथांनि गावनि रां: युनिटफोरा खम बांखांब्ला बोखावनाय फ्रोमबोनि गेदेर बाहागोआ फानजानाय युनिटनि "
        "दाम, जायाव खाजना गैया।",
        f"{_EX} नि सिमाया गोटै बोसोरनि: इक्विटि फान्ड आरो लिस्टेड शेयारआव गोलाव समनि मुनाफा, दाजाबनानै, बोसोराव {_EX} सिम खाजना-गैयि। "
        "12 बोखावनायाव रानजानानै मोनसे फिसा SWP आ बेनि सिङाव थानो हायो।",
        "FD नि गासै सुदआ बोसोरफ्रोम नोंथांनि स्लेबनि दरजों खाजना गोनां, नोंथां बोखावब्लाबो एबा बोखावाब्लाबो। SWP आव बोखावनाय रांनि मुनाफायाव ल' खाजना लागो।",
        f"इक्विटि फान्डनि गिबि 12 दान दामि: 12 दान एबा खम दोननाय युनिटनि मुनाफायाव {_ST} खाजना। इनभेस्टमेन्टनि 12 दाननि उनाव SWP जागायब्ला "
        "बेनिफ्राय रेहाइ मोनो।"]),
          ("बेयाव मा गैया", [
        "सैथो NAV सानफ्रोम सोलायो; बेयाव रिटार्नआ नोंथांनि अनुमान आरो बोसोरफ्रोम मोनफानल'।",
        f"{Y} नि उननि खाजना आइन दासिम मिथिया; उननि बोसोरफोरखौ {Y} नि स्लेब आरो दरजों सान खालामनाय जादों।",
        "एग्जिट ल'ड, STT आरो स्टाम्प फि, आरो सिगांनि बोसोरनिफ्राय लाबोनाय लोकसान।",
        "1 फेब्रुवारी 2018 नि सिगां बायनाय युनिट (31 जानुवारी 2018 नि दामनि आइन), आरो 1 एप्रिल 2023 नि सिगां बायनाय, गोलाव समनि दोननाय "
        "डेब्ट युनिट: बेफोरनि थाखाय इंराजि बिलाइनि म्युचुएल फान्ड खाजना कैलकुलेटर नाय।",
        "TDS: थाग्रानि फाननायाव फान्ड हाउसआ खाजना खावा; थाग्रा नङै (non-resident) मानसिनि फाननायाव फुंखायाव खाजना खावो।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: सुदआ दानफ्रोम नोंथांनि लिरनाय दरजों दाजाबो आरो बोसोरफ्रोम नोंथांनि स्लेबनि दरजों खाजना गोनां; TDS बेयाव गैया।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "नोंथांनि इनभेस्टमेन्ट", "Amount you invested": "नोंथां बेसेबां लाखिदों",
    "The total you put in, in rupees": "नोंथांनि लाखिनाय गासै रां, रांआव",
    "How you put it in": "माबोरै लाखिदों", "All at once": "खेबसेयाव", "Monthly SIP": "दानफ्रोम SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP आव रांआ दानफ्रोमनि समान किस्तियाव रानजायो",
    "Invested on": "इनभेस्टमेन्टनि तारिख", "For a SIP, the date of the first instalment": "SIP नि थाखाय, गिबि किस्तिनि तारिख",
    "SIP instalments": "SIP नि किस्ति", "Only for a SIP: how many months it ran (1 to 120)": "SIP नि थाखायल': बेसेबां दान थादोंमोन (1 निफ्राय 120)",
    "Type of fund": "फान्डनि रोखोम",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "फान्डनि फेक्टसिट नाय: आइनआ फान्डनि मुंजों नङा, बेयाव दोननाय मुवाफोरजों हाबा मावो",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "इक्विटि-मुखि फान्ड: 65% एबा बांसिन भारतनि शेयाराव (इक्विटि, इन्डेक्स, एग्रेसिभ हाइब्रिड)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "डेब्ट फान्ड: 65% निख्रुइ बांसिन डेब्ट आरो मानि मार्केटआव (स्पेसिफाइड म्युचुएल फान्ड, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "गुबुन हाइब्रिड: 65% निख्रुइ खम भारतनि शेयाराव आरो 65% निख्रुइ बांसिन डेब्टआव नङा",
    "The withdrawals": "बोखावनाय", "First withdrawal on": "गिबि बोखावनायनि तारिख",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "बेनि उनाव दानफ्रोम बेखौल' सानाव बोखावनाय जायो। लांदां दोनब्ला उननि दाननि 1 तारिख।",
    "Monthly withdrawal": "दानफ्रोमनि बोखावनाय", "₹ taken out each month": "दानफ्रोम बोखावनाय ₹",
    "For how many years": "बेसेबां बोसोर सिम", "Up to 40": "40 सिम",
    "Assumed return a year, %": "अनुमान खालामनाय बोसोरनि रिटार्न, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "बेयो अनुमान, भविस्यबानि नङा: फान्डनि दामआ खमो-बांगोन। 0 हाबा मावो; 50 निख्रुइ बांसिनखौ 50 ल' गनायो।",
    "Compare with a fixed deposit": "फिक्स्ड डिपजिट (FD) जों रुजु", "FD interest rate, % a year": "FD नि सुदनि दर, % बोसोरनि",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "गिबि बोखावनायनि तारिखआव फान्डनि दाम FD आव, दानफ्रोम बेसेबांल' बोखावनाय लोगो",
    "Your SWP, year by year": "नोंथांनि SWP, बोसोर-बोसोर",
    "Tax on a one-off redemption": "खेबसेनि फाननाय (redemption) आव खाजना",
    "FD, debt fund or arbitrage fund after tax": "खाजनानि उनाव FD, डेब्ट फान्ड एबा आर्बिट्राज फान्ड",
    "Advance tax on the gains": "मुनाफायाव एडभान्स खाजना",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "लाखिनाय रां लिर।",
    "Add the date you invested (for a SIP, the first instalment).": "इनभेस्टमेन्टनि तारिख लिर (SIP नि थाखाय, गिबि किस्तिनि)।",
    "Enter the monthly withdrawal.": "दानफ्रोमनि बोखावनाय लिर।",
    "Enter for how many years you will withdraw.": "बेसेबां बोसोर सिम बोखावगोन, बेखौ लिर।",
    "Enter how many monthly SIP instalments you made.": "SIP नि बेसेबां दाननि किस्ति होदों, बेखौ लिर।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 फेब्रुवारी 2018 नि सिगांनि बायनाय बेयाव गैया: बेफोराव 31 जानुवारी 2018 नि दामनि आइन लागो। बै युनिटफोरनि थाखाय म्युचुएल फान्ड "
        "खाजना कैलकुलेटर बाहाय।",
    "The first withdrawal must come after the date you invested.": "गिबि बोखावनाया इनभेस्टमेन्टनि तारिखनि उनाव जानांगौ।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "गिबि बोखावनाया 23 जुलाइ 2024 नि सिगां, जेब्ला केपिटेल गेइननि दिनैनि दरफोर जागायदोंमोन। बे कैलकुलेटरआ बै तारिखनिफ्राय खालामनाय बोखावनायनि थाखाय।",
    "<em>No tax</em> on these withdrawals": "बे बोखावनायफोराव <em>खाजना गैया</em>",
    "No tax on these withdrawals": "बे बोखावनायफोराव खाजना गैया",
    "SWP from the fund: tax": "फान्डनिफ्राय SWP: खाजना", "Taken out": "बोखावनाय", "Left at the end": "जोबथायाव थानाय",
    "Tax on interest": "सुदआव खाजना",
    "Withdrawals made": "बेसेबां खेप बोखावदों", "Total withdrawn": "गासै बोखावनाय", "Of which your money back": "बेयाव नोंथांनि गावनि रां फिन फैनाय",
    "Of which gain": "बेयाव मुनाफा", "Short-term gains, all years": "गुसु समनि मुनाफा, गासै बोसोर", "Long-term gains, all years": "गोलाव समनि मुनाफा, गासै बोसोर",
    "Tax, all years": "खाजना, गासै बोसोर", "In hand after tax": "खाजनानि उनाव आखायाव", "Left in the fund at the end": "जोबथायाव फान्डआव थानाय",
    "Withdrawn": "बोखावनाय", "Your money back": "नोंथांनि रां फिन फैनाय", "Short-term gain": "गुसु समनि मुनाफा", "Long-term gain": "गोलाव समनि मुनाफा",
    "FD: tax on interest": "FD: सुदआव खाजना",
    "NAV path": "NAV नि थांनाय", "Units bought": "बायनाय युनिट", "Value on the first withdrawal date": "गिबि बोखावनायनि तारिखआव दाम",
    "Withdrawals": "बोखावनाय", "Less your money back": "खमाय: नोंथांनि रां फिन फैनाय", "What the units sold cost": "फानजानाय युनिटनि दाम",
    "Gains": "मुनाफा",
    "Extra tax on these gains on top of your other income, cess included": "नोंथांनि गुबुन आयनि सायाव बे मुनाफाफोराव गुबुन खाजना, सेस (cess) लोगो",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% रिटार्नआव मुनाफा गैया: बोखावनाय फ्रोमबोआ नोंथांनि गावनि रां जाय फिन फैयो, बेनिखायनो खाजना गैया।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 एप्रिल 2023 निफ्राय बायनाय डेब्ट फान्ड युनिट</b> आव, बेसेबां समबो दोनब्ला, नोंथांनि स्लेबनि दरजों खाजना लागो (आय खाजना आइन, 2025 नि दफा 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat निफ्राय: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "नोंथांनि बोखावनायाव खाजना: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "नोंथां $2 खेपआव गासै $1 बोखावो; बेयाव $3 नोंथांनि गावनि रां फिन फैनाय आरो $4 मुनाफा।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "खाजनाया नोंथांनि बोखावनाय रांनि $1।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 नि बोखावनायजों रां जोबो।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 नि जोबथा बोखावनायनि उनाव फान्डआव मोटामुटि $2 थायो।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 दान)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 दान)"),
    (r"^FD at " + RATE + r": tax$", "$1 आव FD: खाजना"),
    (r"^(\d+) \(money runs out\)$", "$1 (रां जोबबाय)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 खेप बोखावनायाव 12 दान एबा खम दोननाय युनिट फानजायो</b>, जायाव $2 खाजना लागो। 12 दाननिख्रुइ बांसिन दोननाय युनिटफोरा गोलाव समनि।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 खेप बोखावनायाव 24 दान एबा खम दोननाय युनिट फानजायो</b>, जायाव नोंथांनि स्लेबनि दरजों खाजना लागो। बांसिन सम दोनब्ला मुनाफायाव $2 खाजना।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "इक्विटि फान्ड आरो लिस्टेड शेयारआव गोलाव समनि मुनाफा, दाजाबनानै, बोसोराव $1 सिम खाजना-गैयि। बेखौल' बोसोराव फाननाय शेयार एबा गुबुन फान्डनि मुनाफाबो बे सिमायाव सान जायो।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>बेयाव FD आव खाजना खम।</b> FD नि सुदआ स्लेबनि दरजों खाजना गोनां, जेराव बेसिक रेहाइ आरो रिबेट (rebate; दफा 156, सिगां 87A) आ बेखौ जोबहोनो हायो; "
     "गोदान बेबस्थायाव रिबेटआ स्लेबनि दरनि खाजना सिमल' (दफा 156(3)), बेनिखायनो बेयो $1 आरो $2 नि मुनाफानि खाजनायाव लागा।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "बोखावनायखौ $1 बोसोर सिम सान खालामनाय जादों, बे कैलकुलेटरआ जेसेबां सान खालामो।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "बोसोराव $1% निख्रुइ बांसिन रिटार्न सैथो नङा; $2% लानाय जादों।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 किस्ति सिमनि SIP सान खालामो; $2 लानाय जादों।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "गिबि बोखावनायनि तारिख होआखै: $1 लानाय जादों।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "गिबि बोखावनाया SIP नि जोबथा किस्ति ($1) नि उनाव जानांगौ।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 आव युनिट फ्रोमबो $1 निफ्राय जागायनाय, सान फ्रोमबोनि हिसाबै बोसोराव $3 बांगोन"),
    (r"^All on " + _SD + r"$", "गासैबो $1 आव"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 नि $1 किस्ति, $3 निफ्राय दानफ्रोम मोनसे"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 बोखावनाय, मोनफ्रोमबो $2 सिम, गासैनिख्रुइ गोजाम युनिटफोर गिबियाव फानजादों"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "गुसु समनि $1, गोलाव समनि $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 नि खाजना"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 नि स्लेब आरो दरनिफ्राय। नोंथांनि गुबुन आयनि सायाव बे मुनाफाफोराव गुबुन खाजना, सेस (cess) लोगो"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "रिटार्नआ नोंथांनि अनुमान: सैथो फान्डनि NAV सानफ्रोम सोलायो, बेनिखायनो मुनाफा आरो खाजना गुबुन जागोन। $1 नि उननि बोसोरफोरखौ $2 नि स्लेब आरो दरजों सान खालामनाय जादों, "
     "आरो नोंथांनि गुबुन आयखौ बोसोरफ्रोम मोनफानल' होनना गनायनाय जादों।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "आंनि SWP: $1 बोखावनाय, 1 खाजना बोसोराव $2 खाजना।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "आंनि SWP: $1 बोखावनाय, $3 खाजना बोसोराव $2 खाजना।"),
]
