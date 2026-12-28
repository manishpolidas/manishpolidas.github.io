"""Bodo page brx/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "गोजाम बेबस्थायाव "

PAGE = dict(
    name="न धार (home loan) खाजना कैलकुलेटर",
    title=f"न धार खाजना कैलकुलेटर: सुद, मूल रां, 80EE, 80EEA, बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="धार होग्रानि सार्टिफिकेटनिफ्राय सुद आरो मूल रां लिर: न धारनिफ्राय मोननै बेबस्थायावबो बेसेबां खाजना खमो, गावनि एबा भारानि नआव, हारसिङै एबा लोगो गिरिजों।",
    blurb="न धारनिफ्राय मोननै बेबस्थायावबो बेसेबां खाजना खमो: सुद, मूल रां, भारानि न, लोगोसेनि धार।",
    h1="न धार (home loan) खाजना कैलकुलेटर",
    lede="नोंथांनि धार होग्रानि सार्टिफिकेटनिफ्राय बे बोसोरनि सुद आरो मूल रां लिर, आरो नाय नोंथांनि न धारआ बेबस्था फ्रोमबोआव बेसेबां खाजना खमायो, "
         "गावनो थानाय ननि थाखाय एबा भारायाव होनाय ननि थाखाय, हारसिङै एबा लोगो गिरिजों।",
    small="गनायनाय जादों मोनसे न आरो मोनसे धार दं, नोंथां बैसो 60 निफ्राय खम थाग्रा नोंथां बैसो लिराखै सिम, आरो ननिफ्राय गुबुन आय गैया। " + SHORT,
    secs=[("बेयो माबोरै हाबा मावो", [
        "गावनो थानाय न: गोजाम बेबस्थायाव बोसोराव ₹2 लाख सिमनि सुदआ नोंथांनि आयनिफ्राय ननि सम्पत्तिनि लोकसान बादि खमो। धारआ सुदेरनायनि थाखाय जायोब्ला, "
        "एबा नआ धार लानाय बोसोरनि जोबनायनिफ्राय मोनबा बोसोरनि उनाव आबुं जायोब्ला, सिमाया ₹30,000। गोदान बेबस्थायाव जेबो मोनाखै।",
        "भारायाव होनाय न: भारा बिखावनानै सम्पत्ति खाजना, बिखावनानै 30%, बिखावनानै गासै सुद। मोननै बेबस्थायावबो सुदआ भारानिफ्राय गासैबो खमो। लोकसान थाब्ला गोजाम "
        "बेबस्थाया बेनि ₹2 लाख सिम दरमाहानिफ्राय खमायो आरो बाकिखौ 8 बोसोर सिगांथिं लाबोयो; गोदान बेबस्थाया बेखौ सान खालामा।",
        "मूल रां आरो स्टाम्प फि: गोजाम बेबस्थायाव 80C आव, नोंथांनि EPF, PPF आरो बिमाजों बेखौल' ₹1.5 लाखनि सिङाव। बे कैलकुलेटरआ मूल रांखौ न आबुं जानाय बोसोरनिफ्राय सान खालामो।",
        "दखल मोननायनि सिगांनि सुद: न आबुं जानाय बोसोरनिफ्राय मोनबा समान बाहागोआव खमो। गावनो थानाय ननि थाखाय बेयो बेखौल' ₹2 लाखनि सिमायाव दं।",
        "लोगोसेनि धार: धार लाग्राबो जानाय गिरि फ्रोमबोआ सुद आरो मूल रांनि गावनि बाहागो बियो, गावनि ₹2 लाख आरो ₹1.5 लाखनि सिमाजों।"]),
          ("आइनआ दासिम बबेयाव", [
        "सुद: 1961 नि आइननि दफा 24(b) दासिम आय खाजना आइन, 2025 नि दफा 22। लोकसान समायोजन आरो सिगांथिं लाबोनाय: दफा 109 आरो 110।",
        "गोदान बेबस्था: दफा 202 (गोजाम 115BAC) गावनो थानाय ननि सुद आरो ननि सम्पत्तिनि लोकसानखौ सान खालामा।",
        "मूल रां आरो स्टाम्प फि: 80C दासिम दफा 123। 80EE आरो 80EEA दासिम दफा 130 आरो 131, सिगांनि तारिख आरो सिमाफोरजों।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", मानोना धारआ सुदेरनायनि थाखाय एबा नआ धार लानाय बोसोरनि मोनबा बोसोरनिख्रुइ बांसिन उनाव आबुं जादों",
    ", after 80EE or 80EEA": ", 80EE एबा 80EEA नि उनाव", ", inside the same cap": ", बेखौल' सिमानि सिङाव",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "नोंथांनि न धार", "The home": "न",
    "I live in it, or it’s empty": "आं बेयाव थायो, एबा बेयो लांदां", "It’s let out": "बेखौ भारायाव होनाय दं",
    "Interest this year": "बे बोसोरनि सुद",
    "From your lender’s certificate, for the whole loan": "धार होग्रानि सार्टिफिकेटनिफ्राय, गासै धारनि",
    "Principal repaid this year": "बे बोसोराव फिन होनाय मूल रां",
    "Your share of the loan and home, %": "धार आरो नआव नोंथांनि बाहागो, %",
    "For a joint loan with a co-owner; blank for 100%": "लोगो गिरिजों लोगोसेनि धारनि थाखाय; 100% नि थाखाय लांदां दोन",
    "Rent you receive a year": "बोसोराव मोननाय भारा", "Your whole home’s rent": "गासै ननि भारा",
    "Property tax you pay a year": "बोसोराव होनाय सम्पत्ति खाजना",
    "The loan was to": "धार मानो लादोंमोन", "Buy or build": "बायनो एबा बानायनो", "Repair or renovate": "सुदेरनो एबा गोदान खालामनो",
    "Bought under construction, first-home deductions, stamp duty": "बानायनाय सोमाव बायनाय, गिबि ननि डिडाकसन, स्टाम्प फि",
    "When you got possession": "दखल माब्ला मोनदों", "Or when building was completed": "एबा बानायनाया माब्ला जोबदों",
    "Before April 2022, or none": "एप्रिल 2022 नि सिगां, एबा जेबो नङा", "2026-27, this year": "2026-27, बे बोसोर",
    "Not finished yet": "दासिम आबुं जाखाङा",
    "Interest paid before that year, in total": "बै बोसोरनि सिगां होनाय सुद, गासै",
    "Before possession; it comes off in five parts": "दखल मोननायनि सिगांनि; बेयो मोनबा बाहागोआव खमो",
    "Finished more than five years after the year you borrowed": "धार लानाय बोसोरनि मोनबा बोसोरनिख्रुइ बांसिन उनाव आबुं जादों",
    "The limit for a home you live in drops to ₹30,000": "गावनो थानाय ननि सिमाया खमनानै ₹30,000 जायो",
    "Extra deduction for a first home": "गिबि ननि थाखाय गुबुन डिडाकसन",
    "Only if the loan and home meet its conditions": "धार आरो नआ बेनि सर्तफोर आबुंब्लाल'",
    "No, or not sure": "नङा, एबा थिक मिथिया",
    "80EE: loan sanctioned in 2016-17": "80EE: धारआ 2016-17 आव मन्जुर जादोंमोन",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: धारआ एप्रिल 2019 निफ्राय मार्स 2022 नि गेजेराव मन्जुर जादोंमोन",
    "Stamp duty and registration paid this year": "बे बोसोराव होनाय स्टाम्प फि आरो रेजिस्ट्रेसन",
    "For 80C, in the year you bought": "80C नि थाखाय, बायनाय बोसोराव",
    "Tax-free HRA you claim": "नोंथांनि बिनाय खाजना-गैयि HRA",
    "Old regime only; work it out with the HRA calculator": "गोजाम बेबस्था ल'; HRA कैलकुलेटरनिफ्राय दिहुन",
    "Interest and the like": "सुद बादि", "Your other old-regime deductions": "गोजाम बेबस्थानि नोंथांनि गुबुन डिडाकसनफोर",
    "Your own EPF a year": "बोसोराव नोंथांनि गावनि EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "बेयो मूल रांजों 80C नि ₹1.5 लाखनि सिमा रानो लायो",
    "Other 80C: PPF, ELSS, insurance, school fees": "गुबुन 80C: PPF, ELSS, बिमा, फरायसालि फि",
    "Other deductions: 80D, NPS and the like": "गुबुन डिडाकसनफोर: 80D, NPS बादि",
    "Prepay the loan or not?": "धार सिगाङाव फिन होनांगौ नामा?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "नोंथांनि बाहागोआ 0% निख्रुइ बांसिन आरो गासैनिख्रुइ बांसिन 100% जानांगौ।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "नोंथांनि धार होग्रानि सार्टिफिकेटनिफ्राय बे बोसोराव होनाय सुद आरो मूल रां लिर।",
    "The property tax is more than the rent. Check the two figures.": "सम्पत्ति खाजनाया भारानिख्रुइ बांसिन। मोननै अनजिमाखौबो नायसं।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "न आबुं जायाखै सिम खमायनो जेबो गैया: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "न आबुं जायाखै सिम खमायनो जेबो गैया: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "दखल मोननायनि सिगां होनाय सुदआ न आबुं जानाय बोसोरनिफ्राय मोनबा समान बाहागोआव खमो, आरो बे कैलकुलेटरआ 80C नि थाखाय मूल रांखौबो बेनिफ्रायल' सान खालामो।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "बेनिफ्राय बेसेबां खाजना खमो आरो माबे बेबस्थायाव खाजना खम, बेखौ नायनो नोंथांनि दरमाहा एबा गुबुन आय लिर।",
    "Keep every interest certificate.": "सुदनि सार्टिफिकेट फ्रोमबो रैखा खालामना दोन।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "न आबुं जानाय बोसोरनि सिगांनि 31 मार्स सिम होनाय सुद दाजाब; बै बोसोरनिफ्राय मोनबा बोसोर सिम बोसोरफ्रोम मोनबानि मोनसे बाहागो खमो।",
    "The new regime can’t use the loss.": "गोदान बेबस्थाया लोकसानखौ बाहायनो हाया।",
    "The new regime is still cheaper.": "गोदान बेबस्थायाव जेरैबादिबो खाजना खम।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "नोंथां HRA बो बिदों: बेयो नोंथां भारानि नआव थाब्लाल' हाबा मावो, जेरै नोंथांनि गावनि न गुबुन नगराव दं एबा दासिमबो बानायदों।",
    "Your share of the interest": "सुदआव नोंथांनि बाहागो", "Rent after property tax": "सम्पत्ति खाजनानि उनाव भारा",
    "Less 30% for repairs": "खमाय: सुदेरनायनि थाखाय 30%", "Interest deducted, old regime": "खमायनाय सुद, गोजाम बेबस्था",
    "Interest above the limit": "सिमानिख्रुइ बांसिन सुद", "Principal and stamp duty in 80C": "80C आव मूल रां आरो स्टाम्प फि",
    "Income or loss from the house": "ननिफ्राय आय एबा लोकसान", "Loss carried forward, old regime": "सिगांथिं लाबोनाय लोकसान, गोजाम बेबस्था",
    "Loss lost in the new regime": "गोदान बेबस्थायाव खोमानाय लोकसान", "Old regime tax": "गोजाम बेबस्थानि खाजना",
    "Your co-owner’s share: interest": "लोगो गिरिनि बाहागो: सुद", "Your co-owner’s share: principal": "लोगो गिरिनि बाहागो: मूल रां",
    "Your share": "नोंथांनि बाहागो", "Rent less property tax": "भारा बिखावनानै सम्पत्ति खाजना",
    "Less 30% standard deduction": "खमाय: 30% स्टेन्डार्ड डिडाकसन", "Whatever you spend on repairs": "सुदेरनायाव नोंथां जेसेबांबो खरच खालामो",
    "Less interest": "खमाय: सुद", "In full, in both regimes": "गासैबो, मोननै बेबस्थायावबो", "Interest": "सुद",
    "Pre-construction interest": "बानायनायनि सिगांनि सुद", "Income from the house": "ननिफ्राय आय",
    "Loss from the house, old regime": "ननिफ्राय लोकसान, गोजाम बेबस्था", "Negative is a loss": "माइनासनि ओंथि लोकसान",
    "Set off against other income, old regime": "गुबुन आयनिफ्राय समायोजन खालामनाय, गोजाम बेबस्था",
    "Carried forward, old regime": "सिगांथिं लाबोनाय, गोजाम बेबस्था",
    "Against house income for up to 8 years": "ननि आयनि सोमोनाव 8 बोसोर सिम",
    "80C room left": "80C आव थानाय जायगा", "Principal and stamp duty used": "बाहायनाय मूल रां आरो स्टाम्प फि",
    "Old regime tax without the loan": "धार गैयि गोजाम बेबस्थानि खाजना",
    "New regime tax without the loan": "धार गैयि गोदान बेबस्थानि खाजना", "New regime tax with it": "बेजों गोदान बेबस्थानि खाजना",
    "Interest comes off the rent; a loss isn’t set off": "सुदआ भारानिफ्राय खमो; लोकसानखौ समायोजन खालामा",
    "Nothing for a home you live in": "गावनो थानाय ननि थाखाय जेबो नङा", "Saved": "खमनाय",
    "Cheaper regime without the loan minus cheaper regime with it": "धार गैयि खम खाजनानि बेबस्थानि खाजना बिखावनानै धार लोगो खम खाजनानि बेबस्थानि खाजना",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "गोजाम बेबस्थाया गावनो थानाय ननि सुद, मूल रां आरो स्टाम्प फि, आरो 80EE एबा 80EEA सान खालामो; गोदान बेबस्थाया भारायाव होनाय ननि सुदल', बेनि भारानि सोमोनाव, सान खालामो।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "गोजाम बेबस्था लानो रिटार्नखौ जोबथा तारिख सिम फाइल खालामनांगौ, जाय गोबां दरमाहा मोनग्रानि थाखाय 31 जुलाइ।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE नि थाखाय धारआ 1 एप्रिल 2016 निफ्राय 31 मार्स 2017 नि गेजेराव मन्जुर जानांगौ, ₹35 लाख सिमनि, ₹50 लाख सिमनि ननि थाखाय, आरो बै समाव नोंथांनि गुबुन न थानो नाङा।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA नि थाखाय धारआ 1 एप्रिल 2019 निफ्राय 31 मार्स 2022 नि गेजेराव मन्जुर जानांगौ, ₹45 लाख सिमनि स्टाम्प फि दामनि ननि थाखाय, बै समाव गुबुन न थानो नाङा, आरो 80EE आव जेबो दाबि खालामनो नाङा।",
    "Interest deducted": "खमायनाय सुद", "Principal in 80C": "80C आव मूल रां", "80EE or 80EEA": "80EE एबा 80EEA",
    "Saved by the loan": "धारनिफ्राय खमनाय", "Loss not used": "बाहायाखै लोकसान", "Principal": "मूल रां",
    "Tax without the loan": "धार गैयि खाजना", "Tax with the loan": "धार लोगो खाजना",
    "My home isn’t finished yet, so nothing is deductible this year.": "आंनि न दासिम आबुं जाखाङा, बेनिखायनो बे बोसोराव जेबो खमायनो हाया।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "नोंथां <em>$1</em> खमायनो हायो"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "नोंथां $1 खमायनो हायो"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "नोंथांनि न धारआ बे बोसोराव <em>$1</em> खाजना खमायो"),
    (r"^Your home loan saves " + A + r" in tax this year$", "नोंथांनि न धारआ बे बोसोराव $1 खाजना खमायो"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "गोजाम बेबस्था: $1 (धार गैयिनिख्रुइ $2 खम)। गोदान बेबस्था: $3 ($4 खम)। $5 बेबस्थाया $6 खम।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "गोजाम बेबस्था: $1 (धार गैयिनिख्रुइ $2 खम)। गोदान बेबस्था: $3 ($4 खम)। $5 बेबस्थायाव खाजना खम।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "गोजाम बेबस्था: $1 (धार गैयिनिख्रुइ $2 खम)। गोदान बेबस्था: $3, जायाव गावनो थानाय ननि थाखाय जेबो मोनाखै। $4 बेबस्थाया $5 खम।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "गोजाम बेबस्था: $1 (धार गैयिनिख्रुइ $2 खम)। गोदान बेबस्था: $3, जायाव गावनो थानाय ननि थाखाय जेबो मोनाखै। $4 बेबस्थायाव खाजना खम।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 नि सुदआव जेबो डिडाकसन मोनाखै।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "गावनो थानाय ननि थाखाय बोसोराव $1 नि सिमा दं$2$3। नखौ भारायाव होब्ला गासै सुदखौ भारानि सोमोनाव सान खालामगोमोन।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 नि लोकसान सिगांथिं थांगोन।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "ननि सम्पत्तिनि लोकसाननि ₹2 लाखल' बे बोसोराव नोंथांनि गुबुन आयनिफ्राय खमो; बाकियाव उननि 8 बोसोराव ननि सम्पत्तिनि आयनिफ्राय समायोजन जानो हायो। "
     "गोदान बेबस्थायाव $1 नि गासै लोकसानआ खोमायो।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "ननिफ्राय नोंथांनि $1 नि लोकसानआ गोदान बेबस्थायाव नोंथांनि दरमाहा एबा गुबुन आय खमायनो हाया, आरो सिगांथिं लाबोनोबो हाया। गोजाम बेबस्थायाव बेयो गासैबो बे बोसोरावल' खमो।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "गोदान बेबस्थायाव गावनो थानाय ननिफ्राय जेबो मोनाखै, जेरैबादिबो धार लोगोबो गोजाम बेबस्थायाव $1 बांसिन खाजना लागो। "
     "गोजाम बेबस्थानि नोंथांनि डिडाकसनफोरा बेनिख्रुइ बांसिन जायोब्लाल' सुद आरो मूल रांआ हेफाजाब होयो।"),
    (r"^Pre-construction interest, part (\d) of 5$", "बानायनायनि सिगांनि सुद, 5 नि बाहागो $1"),
    (r"^(80EEA?) on interest above the limit$", "सिमानिख्रुइ बांसिन सुदआव $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "सुद $2 आरो मूल रां $3 नि $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "गावनो थानाय ननि थाखाय $1 सिम सिमा थानाय, गोजाम बेबस्था ल'"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 नि बाहागो $2$3"),
    (r"^Up to " + _RS + r" a year$", "बोसोराव $1 सिम"),
    (r"^Interest above the limit, up to " + A + r"$", "सिमानिख्रुइ बांसिन सुद, $1 सिम"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 बिखावनानै EPF $2 आरो गुबुन 80C $3"),
    (r"^" + A + r" paid$", "$1 होनाय"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "धार लाग्राबो जानाय आरो गावनि रांजों होनाय लोगो गिरि फ्रोमबोआ गावनि रिटार्नआव गावनि बाहागो बियो, गावनि $1 आरो $2 नि सिमाजों।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "आंनि न धारआ बे बोसोराव आंनि $1 खाजना खमायो।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; गुबुन आय आरो बैसोबो",
    "Joint loan, or a loan for repairs":
        "लोगोसे लानाय दाहार, एबा फाहामनायनि थाखाय दाहार",
    "Can lower what you can claim":
        "नोंथाङा दाबि खालामनो हानाया बेनिफ्राय खम जानो हायो",
})
