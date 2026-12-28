"""Bodo page brx/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="भारानि आयआव खाजना कैलकुलेटर",
    title=f"भारानि आयआव खाजना कैलकुलेटर: 30% डिडाकसन, सुद, TDS, बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="भारायाव होनाय ननि भारा आरो खरच लिर: ननिफ्राय आय एबा लोकसान, 30% डिडाकसन, सम्पत्ति खाजना, धारनि सुद, भाराथाग्रानि TDS आरो मोननै बेबस्थायावबो खाजना।",
    blurb="भारायाव होनाय ननि खाजना: 30% डिडाकसन, सम्पत्ति खाजना, धारनि सुद, लोकसान, लोगो गिरि आरो TDS, मोननै बेबस्थायावबो।",
    h1="भारानि आयआव खाजना कैलकुलेटर",
    lede="भारायाव होनाय ननि भारा आरो बेयाव नोंथांनि खरच लिर। नोंथां ननि सम्पत्तिनिफ्राय आय एबा लोकसान नायनो हागोन, लोकसाननि बेसेबां बाहागो दासिम हाबायाव लागो, "
         "नोंथांनि भाराथाग्राया बेसेबां TDS खावनो हायो, आरो गोजाम आरो गोदान बेबस्थायाव नोंथांनि खाजना।",
    small="भाराखौ ननि सम्पत्तिनि आय होनना गनायनाय जादों। गनायनाय जादों नआ थानाय न, गोटै खाजना बोसोर भारायाव दंमोन नोंथां खम दान लिराखै सिम, नआ नोंथांनि, "
          "आरो 2% एबा 10% TDS आ भाराथाग्रानि रोखोमनि सायाव आथिं गाखों। बिदेसआव होनाय सुद, ननि बेपारनि बाहायनाय आरो मुवा बादि भारा बेयाव गैया। " + SHORT,
    secs=[("बेयो माबोरै हाबा मावो", [
        "बोसोरनि बेसेन (annual value): नआ बेसेबां भारा लाबोनो हायो आरो नोंथां बेसेबां भारा मोनो, बेफोरनि गेजेराव जेबे बांसिन। बोसोरनि माखासे बाहागो नआ लांदां थादोंमोन "
        "आरो भाराया मोननो हानायनिख्रुइ खम जायोब्ला, मोननाय भाराल'।",
        "सम्पत्ति खाजना खमाय: बोसोराव नोंथांनि होनाय मिउनिसिपेल खाजना खमो। भाराथाग्राया होनाय खाजना नङा।",
        "30% खमाय: थानाय बाहागोनि 30%, सुदेरनाय आरो रैखा खालामनायनि थाखाय। जेबो बिल नांगौ नङा।",
        "सुद खमाय: ननि धारनि गासै सुद, सिमा गैया। न आबुं जानायनि सिगांनि सुदआ मोनबा बाहागोआव फैयो।",
        "थानायआव खाजना: मुनाफाया नोंथांनि गुबुन आयआव दाजाबो। लोकसानआ गोजाम बेबस्थायाव ₹2 लाख सिम खमो, गोदानआव फिक्रिबो नङा।"]),
          ("गोसो होनानै नाय", [
        "30% आवनो सुदेरनाय, भारा लानाय आरो रैखा खालामनायनि गासै खरच दं; सुदेरनायखौ गुबुनै खमायनो नाङा।",
        "TDS खावबोब्लाबो गासै भारा दिन्थि, बेनि उनाव Form 26AS निफ्राय TDS नि क्रेडिट ला।",
        "मानसि एबा HUF भाराथाग्राया भारा दानाव ₹50,000 निख्रुइ बांसिन जायोब्ला 2% खावो; कम्पानि एबा फार्मआ बिल्डिंनि थाखाय 10% (दफा 393)।",
        "गोदान बेबस्थायाव भारानि ननि लोकसानआ नोंथांनि दरमाहानि खाजना खमाया आरो जेब्लाबोनि थाखाय गोमायो। लोकसान गेदेर जायोब्ला मोननै बेबस्थाखौबो रुजु।",
        "लोगो गिरिफोरा गावनि गावनि बाहागो दिन्थियो, डिडाव बाहागो लिरनाय थाब्ला आरो सासे सासे गावनि रांजों होदोंब्ला।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "भारा", "Rent you get each month": "दानफ्रोम मोननाय भारा", "From your tenant, before any TDS they cut": "भाराथाग्रानिफ्राय, बिनि खावनाय TDS नि सिगां",
    "Months the home was let out": "बेसेबां दान नआ भारायाव दंमोन",
    "Blank means all 12. Fewer means it stood empty for part of the year": "लांदांनि ओंथि गासै 12। खमनि ओंथि बोसोरनि माखासे बाहागो नआ लांदां थादोंमोन",
    "Rent it could fetch each month": "दानफ्रोम बेयो बेसेबां भारा लाबोनो हायो",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "नोंथांनि मोननाय भारानिख्रुइ बांसिन जायोब्लाल', जेरै हाटनिख्रुइ खम भारा। लांदां: मोननाय भारा",
    "Rent you could not recover this year": "बे बोसोराव लानो हाया भारा",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "भाराथाग्राया जेब्लाबो होआखै आरो नोंथां लानो नाजादों भारा। सर्तफोरा इंराजि बिलाइयाव दं",
    "Your share of the home, %": "नआव नोंथांनि बाहागो, %",
    "Co-owners each report their own share. Blank means you own all of it": "लोगो गिरि फ्रोमबोआ गावनि बाहागो दिन्थियो। लांदांनि ओंथि गासै नआ नोंथांनि",
    "What you pay": "नोंथां मा होयो", "Property tax you paid this year": "बे बोसोराव नोंथांनि होनाय सम्पत्ति खाजना",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "बे खाजना बोसोराव मिउनिसिपालिटिआव नोंथांनि होनाय खाजना, बेयो जेबो बोसोरनि जायोब्लाबो",
    "Home-loan interest for the year": "बोसोरनि न धारनि सुद",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "गासै ननि; नोंथांनि बाहागो गावनाथाय दिहुनो। भारानि नआव सिमा गैया",
    "Interest paid before the home was finished": "न आबुं जानायनि सिगां होनाय सुद",
    "Home finished this year: part 1 of 5": "नआ बे बोसोराव आबुं जादों: 5 नि बाहागो 1", "Finished last year: part 2 of 5": "सिगांनि बोसोराव आबुं जादों: 5 नि बाहागो 2",
    "Finished 2 years ago: part 3 of 5": "2 बोसोर सिगां आबुं जादों: 5 नि बाहागो 3", "Finished 3 years ago: part 4 of 5": "3 बोसोर सिगां आबुं जादों: 5 नि बाहागो 4",
    "Finished 4 years ago: part 5 of 5": "4 बोसोर सिगां आबुं जादों: 5 नि बाहागो 5",
    "It is claimed in five equal parts from the year the home is finished": "बेयो न आबुं जानाय बोसोरनिफ्राय मोनबा समान बाहागोआव खमो",
    "Total interest paid before it was finished": "आबुं जानायनि सिगां होनाय गासै सुद", "All of it, from your lender’s certificates": "गासैबो, नोंथांनि धार होग्रानि सार्टिफिकेटनिफ्राय",
    "House property loss brought forward": "सिगांथिं लाबोनाय ननि सम्पत्तिनि लोकसान",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "सिगांनि खाजना बोसोरनिफ्राय, 8 बोसोर उनथिं सिम; गिबियाव बे बोसोरनि भारानिफ्राय खमो",
    "Your tenant": "नोंथांनि भाराथाग्रा", "Who pays you rent": "नोंथांनो भारा सोर होयो", "An individual or HUF": "मोनसे मानसि एबा HUF",
    "A company, firm or audited business": "मोनसे कम्पानि, फार्म एबा अडिट दंनाय बेपार", "Decides the TDS rate, if any": "बेनिफ्रायनो TDS नि दर थिक जायो, लागोब्ला",
    "Your other income, to work out the tax": "खाजना दिहुननो नोंथांनि गुबुन आय", "Other income a year": "बोसोरनि गुबुन आय",
    "Old-regime deductions": "गोजाम बेबस्थानि डिडाकसनफोर",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS आरो गुबुनफोर, गोजाम बेबस्थानि थाखायल'",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS आरो गुबुनफोर (दासिम दफा 123 निफ्राय 154), गोजाम बेबस्थानि थाखायल'",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "दानफ्रोम मोननाय भारा लिर।",
    "Your share should be more than 0% and at most 100%.": "नोंथांनि बाहागोआ 0% निख्रुइ बांसिन आरो गासैनिख्रुइ बांसिन 100% जानांगौ।",
    "Months let out should be between 0 and 12.": "भारानि दानआ 0 निफ्राय 12 नि गेजेराव जानांगौ।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "ननिफ्राय नोंथांनि आय नायनो मोननाय दाननि भारा, एबा नोंथांनि होनाय सुद आरो सम्पत्ति खाजना लिर।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "लानो हायै भाराया भारानि दाननि भारानिख्रुइ बांसिन। मोननै अनजिमाखौबो नायसं।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "गोदान बेबस्थायाव लोकसानआ नोंथांनि गुबुन आय खमायनो हाया, बेनिखायनो बेयाव नोंथांनि खाजना सोलाया।",
    "Vacancy relief.": "लांदां थानायनि रिलिफ।", "The annual value is the higher figure.": "बोसोरनि बेसेनआ गेदेर अनजिमा।",
    "Your tenant should cut tax.": "नोंथांनि भाराथाग्राया खाजना खावनांगौ।",
    "Annual value": "बोसोरनि बेसेन (annual value)", "Annual value, your share": "बोसोरनि बेसेन, नोंथांनि बाहागो",
    "Less property tax you paid": "खमाय: नोंथांनि होनाय सम्पत्ति खाजना", "Less 30% standard deduction": "खमाय: 30% स्टेन्डार्ड डिडाकसन",
    "Less home-loan interest": "खमाय: न धारनि सुद", "Less loss brought forward": "खमाय: सिगांथिं लाबोनाय लोकसान",
    "Loss from house property": "ननि सम्पत्तिनिफ्राय लोकसान", "Income or loss from house property": "ननि सम्पत्तिनिफ्राय आय एबा लोकसान",
    "Carried forward, old regime": "सिगांथिं लाबोनाय, गोजाम बेबस्था",
    "Earlier loss still to carry forward": "दासिमबो सिगांथिं थांनो थानाय सिगांनि लोकसान", "New regime tax": "गोदान बेबस्थानि खाजना",
    "TDS your tenant may cut": "भाराथाग्राया खावनो हानाय TDS",
    "Rent for the year": "बोसोरनि भारा", "Less rent you couldn’t recover": "खमाय: लानो हायै भारा",
    "Left out if the tenant defaulted and you took the steps the rules ask": "नागारनाय, भाराथाग्राया होआखैब्ला आरो नोंथां आइनाव बुङनाय आगान लाखांब्ला",
    "Rent it could fetch": "बेयो बेसेबां भारा लाबोनो हायो",
    "Empty part of the year and the rent is lower, so the rent received": "बोसोरनि माखासे बाहागो लांदां थादोंमोन आरो भारा खम, बेनिखायनो मोननाय भारा",
    "The higher of the rent it could fetch and the rent received": "लाबोनो हानाय आरो मोननाय भारानि गेजेराव बांसिनखौ",
    "Your share": "नोंथांनि बाहागो", "Less property tax paid": "खमाय: होनाय सम्पत्ति खाजना",
    "Tax you paid to the local body in the year": "बोसोराव लक'ल अनस्थायाव नोंथांनि होनाय खाजना",
    "Tax you paid to the local body in the year, your share": "बोसोराव लक'ल अनस्थायाव नोंथांनि होनाय खाजना, नोंथांनि बाहागो",
    "Net annual value": "सुद्ध बोसोरनि बेसेन", "Less 30%": "खमाय: 30%", "A flat allowance for repairs; no bills needed": "सुदेरनायनि सोजा रेहाइ; जेबो बिल नांगौ नङा",
    "Less interest": "खमाय: सुद", "In full for a let-out home": "भारानि नआव गासैबो", "In full for a let-out home, your share": "भारानि नआव गासैबो, नोंथांनि बाहागो",
    "Less pre-construction interest": "खमाय: बानायनायनि सिगांनि सुद",
    "Set off against house property income only": "ननि सम्पत्तिनि आयनिफ्रायल' खमो", "A minus sign is a loss": "माइनासनि ओंथि लोकसान",
    "Set off this year, old regime": "बे बोसोराव खमनाय, गोजाम बेबस्था", "Up to ₹2 lakh against other income (section 109)": "गुबुन आयनिफ्राय ₹2 लाख सिम (दफा 109)",
    "Carried forward": "सिगांथिं लाबोनाय", "Up to 8 years, against house property income (section 110)": "8 बोसोर सिम, ननि सम्पत्तिनि आयनिफ्राय (दफा 110)",
    "Old regime tax without the house": "न गैयि गोजाम बेबस्थानि खाजना", "New regime tax without the house": "न गैयि गोदान बेबस्थानि खाजना",
    "A loss can’t reduce other income": "लोकसानआ गुबुन आय खमायनो हाया",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "नोंथांनि दकान एबा अफिसनि भाराबो ननि सम्पत्तिनि आय, नोंथां बेयाव गावनो बेपार खालामाखै सिम।",
    "To use the old regime a salaried person must file by the due date.":
        "गोजाम बेबस्था लानो दरमाहा मोनग्राया जोबथा तारिख सिम रिटार्न फाइल खालामनांगोन।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "लोगो गिरि फ्रोमबोआ गावनि बाहागो दिन्थियो, डिडाव बाहागो लिरनाय थाब्ला आरो सासे सासे गावनि रांजों होदोंब्ला।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS आ सिगाङावनो होनाय खाजना: बेयो नोंथांनि खाजनायाव क्रेडिट जायो आरो Form 26AS आरो नोंथांनि AIS आव दिन्थियो। बेयो गासै भारायाव खावो, बेनिखायनो लोगो गिरिफोरनि गेजेराव रानजायो।",
    "Old regime": "गोजाम बेबस्था", "New regime": "गोदान बेबस्था", "House saves": "ननिफ्राय खमनाय", "House adds": "ननिफ्राय बांनाय",
    "Loss set off": "खमायनाय लोकसान", "Loss used": "हाबायाव लागोनाय लोकसान",
    "Item": "मुवा", "Amount": "रां", "Property tax": "सम्पत्ति खाजना", "30% deduction": "30% डिडाकसन", "Annual value (your share)": "बोसोरनि बेसेन (नोंथांनि बाहागो)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "बे ननिफ्राय नोंथांनि आय: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "बे ननिफ्राय नोंथांनि लोकसान: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "बे नआव जेबो खाजना गोनां गैया: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "बेयो बेसेबां खाजना दाजाबो, बेखौ नायनो नोंथांनि दरमाहा एबा गुबुन आय लिर। 30% नि डिडाकसन आरो सुदनि उनाव ननिफ्राय $1।"),
    (r"^a loss of " + A + r"$", "$1 नि लोकसान"),
    (r"^income of " + A + r"$", "$1 नि आय"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "गोजाम बेबस्थायाव बेयो नोंथांनि खाजना $1 खमायो, मानोना लोकसाननि ₹2 लाख सिम नोंथांनि गुबुन आयनिफ्राय खमो।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "गोजाम बेबस्थायाव बेयो नोंथांनि खाजना खमाया, जाय लोकसान लोगो एबा गैयि $1।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "बेयो गोजाम बेबस्थायाव नोंथांनि खाजनायाव $1 आरो गोदानआव $2 दाजाबो।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 बेबस्थायाव नोंथां गासै $1 होयो$3।"),
    (r"^, " + A + r" less than in the other$", ", गुबुननिख्रुइ $1 खम"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 नि लोकसान।</b> गोजाम बेबस्था: बे बोसोराव $2 नोंथांनि गुबुन आयनिफ्राय खमो$3। गोदान बेबस्था: बेनि जेबो बाहागोआ नोंथांनि गुबुन आय खमायनो हाया, आरो आइनआ बेखौ जोबबाय होनना गनायो, "
     "बेनिखायनो जेबो सिगांथिं थांगोन होनना गनायनो नाङा।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " आरो $1 8 बोसोर सिगांथिं थांगोन, ननि सम्पत्तिनि आयनिफ्रायल' खमनो"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " आरो $1 8 बोसोर सिगांथिं थांगोन, ननि सम्पत्तिनि आयनिफ्रायल' खमनो"),
    (r"^A loss of " + A + r"\.$", "$1 नि लोकसान।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>लांदां थानायनि रिलिफ।</b> नआ $1 दान लांदां थादोंमोन आरो भाराया मोननो हानायनिख्रुइ खम, बेनिखायनो बोसोरनि बेसेनआ नोंथांनि मोननाय $2, बेयो मोननो हानाय $3 नङा।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>बोसोरनि बेसेनआ गेदेर अनजिमा।</b> नआ $1 लाबोनो हायोमोन, नोंथांनि मोननाय $2 निख्रुइ बांसिन, आरो लांदां थानायनि रिलिफ नआ बोसोरनि माखासे बाहागो लांदां थाब्लाल' मोनो।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>नोंथांनि भाराथाग्राया खाजना खावनांगौ।</b> दानाव ₹50,000 निख्रुइ बांसिन भारा: $2 आव मोटामुटि $1, जायनि क्रेडिट नोंथां नोंथांनि रिटार्नआव लायो।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "दानाव ₹50,000 निख्रुइ बांसिन भारा: $2 आव मोटामुटि $1, जायनि क्रेडिट नोंथां नोंथांनि रिटार्नआव लायो।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "खमाय: बानायनायनि सिगांनि सुद, 5 नि बाहागो $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 दान"),
    (r"^([\d.]+%) of the annual value$", "बोसोरनि बेसेननि $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; भाराया दानाव ₹50,000 निख्रुइ बांसिन"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% नि डिडाकसन आरो सुदनि उनाव बे बोसोराव भारानि ननिफ्राय आंनि आय $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "गोबाव रिटार्न फाइल खालामनायनि थाखायल' ननि लोकसाना बातिल जाया (धारा 121 आव बेनि मुंख' गैया)। नाथाय गोबाव फाइल खालामग्रा दरमाहा मोनग्रानिआव गोदान बेबस्थाव खाजना गोनांगोन, जेराव बे बिलाइआ लोकसाना सिगांथिं थाङा होनना गनायो।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>सिगांनि लोकसाना बबेनिफ्राय फैदों नाय।</b> नोंथाङा गावनो थानाय ननि दाहारनि सुदनिफ्राय जानाय लोकसानखौ गोदान बेबस्थाव खमायनो हाया (धारा 202(2)(b))। नोंथांनि लोकसाना बेबादि जाब्ला, गोदान बेबस्थानि खाजनाया बेयाव दिन्थिनायनिख्रुइ बांसिन जागोन।",
    "Empty months, co-owners or unpaid rent":
        "लांदां दान, लोगो मालिक एबा मोनि भारा",
    "Also a rent below the market":
        "हाथाइनिख्रुइ खम भाराबो",
    "Earlier interest or loss":
        "सिगांनि सुद एबा लोकसान",
    "Before it was finished":
        "न आबुं जानायनि सिगांनि",
    "Matters above ₹50,000 a month":
        "दानाव ₹50,000 निख्रुइ बांसिन जाब्ला गोनांथि",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "सिगांनि लोकसाना बबेनिफ्राय फैदों नाय। नोंथाङा गावनो थानाय ननि दाहारनि सुदनिफ्राय जानाय लोकसानखौ गोदान बेबस्थाव खमायनो हाया (धारा 202(2)(b))। नोंथांनि लोकसाना बेबादि जाब्ला, गोदान बेबस्थानि खाजनाया बेयाव दिन्थिनायनिख्रुइ बांसिन जागोन।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>गुबुन मोनसे बेखेवनाय।</b> भाराया “बेबादि लांदां थानायनि थाखाय” खम जायोब्ला धारा 21(2) आ बे रिलिफखौ होयो। लांदां दान गैयाब्लाबो नोंथांनि भाराया $1 निख्रुइ खम जागोनमोन, बेनिखायनो अफिसारा लांदां थानाया जाहोन नङा होनना बुंनो हायो आरो $2 खौ बोसोरनि बेसेन होनना लानो हायो। बे बिलाइआ नोंथांनि मोननाय भाराखौ लायो; $3लांदां थानाय आरो मोनि भारानि नायबिजिरनाया</a> मोननैबो दिन्थियो।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "गुबुन मोनसे बेखेवनाय। भाराया “बेबादि लांदां थानायनि थाखाय” खम जायोब्ला धारा 21(2) आ बे रिलिफखौ होयो। लांदां दान गैयाब्लाबो नोंथांनि भाराया $1 निख्रुइ खम जागोनमोन, बेनिखायनो अफिसारा लांदां थानाया जाहोन नङा होनना बुंनो हायो आरो $2 खौ बोसोरनि बेसेन होनना लानो हायो। बे बिलाइआ नोंथांनि मोननाय भाराखौ लायो; लांदां थानाय आरो मोनि भारानि नायबिजिरनाया मोननैबो दिन्थियो।"),
]
