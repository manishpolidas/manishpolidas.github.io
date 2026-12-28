"""Konkani page kok/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="भाड्याच्या उत्पन्नाचेर कर कॅल्क्युलेटर",
    title=f"भाड्याच्या उत्पन्नाचेर कर कॅल्क्युलेटर: 30% वजावट, व्याज, TDS, कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="भाड्यान दिल्ल्या घराचें भाडें आनी खर्च घालात: घरा वयल्यान उत्पन्न वा लुकसाण, 30% वजावट, घरपट्टी, रिणाचें व्याज, भाडेकाराचो TDS आनी दोनूय पद्दतींनी कर.",
    blurb="भाड्यान दिल्ल्या घराचो कर: 30% वजावट, घरपट्टी, रिणाचें व्याज, लुकसाण, सह-मालक आनी TDS, दोनूय पद्दतींनी.",
    h1="भाड्याच्या उत्पन्नाचेर कर कॅल्क्युलेटर",
    lede="भाड्यान दिल्ल्या घराचें भाडें आनी ताचेर तुमचो खर्च घालात. तुमकां घर मालमत्तेचें उत्पन्न वा लुकसाण, लुकसाणीचो कितलो भाग आतां उपयोगाक पडटा, तुमचो भाडेकार कितलो TDS कापूं शकता, आनी पोरणी आनी नवी पद्दतींत तुमचो कर दिसतलो.",
    small="भाडें घर मालमत्तेचें उत्पन्न म्हूण मानलां. घर रावपाचें, तुमी उणे म्हयने घालीनात जाल्यार पुराय कर वर्स भाड्यान आशिल्लें, घर तुमचें, आनी 2% वा 10% TDS भाडेकाराच्या प्रकारा प्रमाण अशें मानलां. परदेशांत भरिल्लें व्याज, घराचो धंद्या खातीर वापर आनी वस्तू रुपान भाडें धरूंक ना." + SHORT,
    secs=[("हें कशें काम करता", [
        "वर्सुकी मोल (annual value): घराक जितलें भाडें मेळूं येता आनी तुमकां जें भाडें मेळटा, तातूंतलें चड. वर्साच्या कांय भागांत घर रितें आशिल्लें आनी भाडें मेळूं येताले परस उणें आशिल्लें जाल्यार, मेळिल्लें भाडेंच.",
        "घरपट्टी वजा करात: वर्सांत तुमी भरिल्लो नगरपालिकेचो कर वजा जाता. भाडेकारान भरिल्लो न्हय.",
        "30% वजा करात: उरिल्ल्या भागाचे 30%, दुरुस्ती आनी सांबाळ खातीर. बिलां नाका.",
        "व्याज वजा करात: घराच्या रिणाचें सगळें व्याज, मर्यादा ना. घर पुराय जावचे आदलें व्याज पांच भागांनी येता.",
        "उरिल्ल्याचेर कर: नफो तुमच्या हेर उत्पन्नांत जोडटा. लुकसाण पोरणे पद्दतींत ₹2 लाखां मेरेन वजा जाता, नव्या पद्दतींत अजिबात ना."]),
          ("लक्षांत दवरात", [
        "30% भितरूच दुरुस्ती, भाडें वसुली आनी सांबाळाचो सगळो खर्च आसा; दुरुस्ती वेगळी वजा करूं नाकात.",
        "TDS कापला जाल्यार लेगीत सगळें भाडें दाखयात, मागीर Form 26AS वयल्यान TDS चें क्रेडिट घेयात.",
        "व्यक्ती वा HUF भाडेकार भाडें म्हयन्याक ₹50,000 परस चड आसल्यार 2% कापता; कंपनी वा फर्म इमारती खातीर 10% (कलम 393).",
        "नव्या पद्दतींत भाड्याच्या घराचें लुकसाण तुमचो पगाराचो कर उणो करिना आनी सदांच खातीर वता. लुकसाण व्हड आसल्यार दोनूय पद्दतींची तुळा करात.",
        "सह-मालक आपापलो वांटो दाखयतात, जर डीडांत वांटे बरयल्ले आसल्यार आनी दर एकल्यान आपल्या पयशांनी भरिल्लें आसल्यार."])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "भाडें", "Rent you get each month": "दर म्हयन्याक मेळपी भाडें", "From your tenant, before any TDS they cut": "भाडेकारा कडल्यान, तो TDS कापता ताचे आदीं",
    "Months the home was let out": "घर कितले म्हयने भाड्यान आशिल्लें",
    "Blank means all 12. Fewer means it stood empty for part of the year": "रितें म्हळ्यार पुराय 12. उणे म्हळ्यार वर्साच्या कांय भागांत घर रितें आशिल्लें",
    "Rent it could fetch each month": "दर म्हयन्याक हाका कितलें भाडें मेळूं येता",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "फकत तुमकां मेळपी भाड्या परस चड आसल्यार, देखीक बाजारा परस उणें भाडें. रितें: मेळटा तें भाडें",
    "Rent you could not recover this year": "ह्या वर्सा वसूल करूंक जायनाशिल्लें भाडें",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "भाडेकारान केन्नाच दिवंक नाशिल्लें आनी तुमी वसूल करपाचो यत्न केल्लें भाडें. अटी इंग्लीश पानार आसात",
    "Your share of the home, %": "घरांत तुमचो वांटो, %",
    "Co-owners each report their own share. Blank means you own all of it": "दर एक सह-मालक आपलो वांटो दाखयता. रितें म्हळ्यार सगळें घर तुमचें",
    "What you pay": "तुमी कितें भरतात", "Property tax you paid this year": "ह्या वर्सा तुमी भरिल्ली घरपट्टी",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "ह्या कर वर्सांत तुमी नगरपालिकेक भरिल्लो कर, तो खंयच्याय वर्साचो आसूं",
    "Home-loan interest for the year": "वर्साचें घर रिणाचें व्याज",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "सगळ्या घराचें; तुमचो वांटो आपसूक काडटात. भाड्याच्या घराचेर मर्यादा ना",
    "Interest paid before the home was finished": "घर पुराय जावचे आदीं भरिल्लें व्याज",
    "Home finished this year: part 1 of 5": "घर ह्या वर्सा पुराय जालें: 5 तलो भाग 1", "Finished last year: part 2 of 5": "फाटल्या वर्सा पुराय जालें: 5 तलो भाग 2",
    "Finished 2 years ago: part 3 of 5": "2 वर्सां आदीं पुराय जालें: 5 तलो भाग 3", "Finished 3 years ago: part 4 of 5": "3 वर्सां आदीं पुराय जालें: 5 तलो भाग 4",
    "Finished 4 years ago: part 5 of 5": "4 वर्सां आदीं पुराय जालें: 5 तलो भाग 5",
    "It is claimed in five equal parts from the year the home is finished": "हें घर पुराय जाल्ल्या वर्सा सावन पांच सारक्या भागांनी वजा जाता",
    "Total interest paid before it was finished": "पुराय जावचे आदीं भरिल्लें एकूण व्याज", "All of it, from your lender’s certificates": "सगळें, तुमच्या रीण दिवप्याच्या दाखल्यां वयल्यान",
    "House property loss brought forward": "फुडें हाडिल्लें घर मालमत्तेचें लुकसाण",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "आदल्या कर वर्सां वयल्यान, 8 वर्सां फाटीं मेरेन; पयलीं ह्या वर्साच्या भाड्यांतल्यान वजा जाता",
    "Your tenant": "तुमचो भाडेकार", "Who pays you rent": "तुमकां भाडें कोण दिता", "An individual or HUF": "एखादो व्यक्ती वा HUF",
    "A company, firm or audited business": "एखादी कंपनी, फर्म वा ऑडिट आशिल्लो धंदो", "Decides the TDS rate, if any": "हाचे वयल्यान TDS चो दर थारता, लागू जाल्यार",
    "Your other income, to work out the tax": "कर काडपाक तुमचें हेर उत्पन्न", "Other income a year": "वर्साचें हेर उत्पन्न",
    "Old-regime deductions": "पोरणे पद्दतींतल्यो वजावटी",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS आनी हेर, फकत पोरणे पद्दती खातीर",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS आनी हेर (आतां कलम 123 ते 154), फकत पोरणे पद्दती खातीर",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "दर म्हयन्याक मेळपी भाडें घालात.",
    "Your share should be more than 0% and at most 100%.": "तुमचो वांटो 0% परस चड आनी चडांत चड 100% आसूंक जाय.",
    "Months let out should be between 0 and 12.": "भाड्याचे म्हयने 0 ते 12 मदीं आसूंक जाय.",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "घरा वयल्यान तुमचें उत्पन्न पळोवंक मेळपी म्हयन्याचें भाडें, वा तुमी भरिल्लें व्याज आनी घरपट्टी घालात.",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "वसूल जावंक नाशिल्लें भाडें भाड्याच्या म्हयन्यांच्या भाड्या परस चड आसा. दोनूय आंकडे तपासात.",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "नव्या पद्दतींत लुकसाण तुमचें हेर उत्पन्न उणें करूंक शकना, देखून थंय तुमचो कर बदलना.",
    "Vacancy relief.": "रितें आशिल्ल्याची सवलत.", "The annual value is the higher figure.": "वर्सुकी मोल म्हळ्यार व्हडलो आंकडो.",
    "Your tenant should cut tax.": "तुमच्या भाडेकारान कर कापूंक जाय.",
    "Annual value": "वर्सुकी मोल (annual value)", "Annual value, your share": "वर्सुकी मोल, तुमचो वांटो",
    "Less property tax you paid": "वजा: तुमी भरिल्ली घरपट्टी", "Less 30% standard deduction": "वजा: 30% प्रमाणीत वजावट",
    "Less home-loan interest": "वजा: घर रिणाचें व्याज", "Less loss brought forward": "वजा: फुडें हाडिल्लें लुकसाण",
    "Loss from house property": "घर मालमत्तेचें लुकसाण", "Income or loss from house property": "घर मालमत्तेचें उत्पन्न वा लुकसाण",
    "Carried forward, old regime": "फुडें व्हेल्लें, पोरणी पद्दत",
    "Earlier loss still to carry forward": "अजून फुडें व्हरपाचें आदलें लुकसाण", "New regime tax": "नव्या पद्दतींतलो कर",
    "TDS your tenant may cut": "भाडेकार कापूं शकता तो TDS",
    "Rent for the year": "वर्साचें भाडें", "Less rent you couldn’t recover": "वजा: वसूल जावंक नाशिल्लें भाडें",
    "Left out if the tenant defaulted and you took the steps the rules ask": "सोडलां, भाडेकारान दिवंक ना आनी तुमी नेमांनी सांगिल्लीं पावलां उखलल्यांत जाल्यार",
    "Rent it could fetch": "हाका कितलें भाडें मेळूं येता",
    "Empty part of the year and the rent is lower, so the rent received": "वर्साच्या कांय भागांत रितें आनी भाडें उणें, देखून मेळिल्लें भाडें",
    "The higher of the rent it could fetch and the rent received": "मेळूं येता तें भाडें आनी मेळिल्लें भाडें, तातूंतलें चड",
    "Your share": "तुमचो वांटो", "Less property tax paid": "वजा: भरिल्ली घरपट्टी",
    "Tax you paid to the local body in the year": "वर्सांत स्थानीक संस्थेक तुमी भरिल्लो कर",
    "Tax you paid to the local body in the year, your share": "वर्सांत स्थानीक संस्थेक तुमी भरिल्लो कर, तुमचो वांटो",
    "Net annual value": "निव्वळ वर्सुकी मोल", "Less 30%": "वजा: 30%", "A flat allowance for repairs; no bills needed": "दुरुस्तेची सरळ सूट; बिलां नाका",
    "Less interest": "वजा: व्याज", "In full for a let-out home": "भाड्याच्या घराचेर पुराय", "In full for a let-out home, your share": "भाड्याच्या घराचेर पुराय, तुमचो वांटो",
    "Less pre-construction interest": "वजा: बांदकामा आदलें व्याज",
    "Set off against house property income only": "फकत घर मालमत्तेच्या उत्पन्नांतल्यान वजा जाता", "A minus sign is a loss": "उणें (मायनस) म्हळ्यार लुकसाण",
    "Set off this year, old regime": "ह्या वर्सा वजा जालें, पोरणी पद्दत", "Up to ₹2 lakh against other income (section 109)": "हेर उत्पन्नांतल्यान ₹2 लाखां मेरेन (कलम 109)",
    "Carried forward": "फुडें व्हेल्लें", "Up to 8 years, against house property income (section 110)": "8 वर्सां मेरेन, घर मालमत्तेच्या उत्पन्नांतल्यान (कलम 110)",
    "Old regime tax without the house": "घरा बगर पोरणे पद्दतींतलो कर", "New regime tax without the house": "घरा बगर नव्या पद्दतींतलो कर",
    "A loss can’t reduce other income": "लुकसाण हेर उत्पन्न उणें करूंक शकना",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "तुमच्या दुकानाचें वा ऑफिसाचें भाडेंय घर मालमत्तेचें उत्पन्न, जो मेरेन तुमी थंय स्वता धंदो चलयनात.",
    "To use the old regime a salaried person must file by the due date.":
        "पोरणी पद्दत घेवंक पगारदारान निमण्या तारखे मेरेन रिटर्न भरपाक जाय.",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "दर एक सह-मालक आपलो वांटो दाखयता, जर डीडांत वांटे बरयल्ले आसल्यार आनी दर एकल्यान आपल्या पयशांनी भरिल्लें आसल्यार.",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS म्हळ्यार आदीं भरिल्लो कर: तो तुमच्या करांत क्रेडिट जाता आनी Form 26AS आनी तुमच्या AIS त दिसता. तो सगळ्या भाड्याचेर कापतात, देखून सह-मालकां मदीं वांटता.",
    "Old regime": "पोरणी पद्दत", "New regime": "नवी पद्दत", "House saves": "घरान बचत", "House adds": "घरान वाडलो",
    "Loss set off": "वजा केल्लें लुकसाण", "Loss used": "उपयोगाक आयिल्लें लुकसाण",
    "Item": "तपशील", "Amount": "रकम", "Property tax": "घरपट्टी", "30% deduction": "30% वजावट", "Annual value (your share)": "वर्सुकी मोल (तुमचो वांटो)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "ह्या घरा वयल्यान तुमचें उत्पन्न: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "ह्या घरा वयल्यान तुमचें लुकसाण: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "ह्या घराचेर कांयच कर लागपी ना: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "हें कितलो कर जोडटा तें पळोवंक तुमचो पगार वा हेर उत्पन्न घालात. 30% वजावट आनी व्याजा उपरांत घरा वयल्यान $1 आसा."),
    (r"^a loss of " + A + r"$", "$1 चें लुकसाण"),
    (r"^income of " + A + r"$", "$1 चें उत्पन्न"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "पोरणे पद्दतींत हें तुमचो कर $1 न उणो करता, कारण लुकसाणीचे ₹2 लाखां मेरेन तुमच्या हेर उत्पन्नांतल्यान वजा जातात."),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "पोरणे पद्दतींत हें तुमचो कर उणो करिना, जो लुकसाणी सयत वा बगर $1 आसा."),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "हें पोरणे पद्दतींत तुमच्या करांत $1 आनी नव्या पद्दतींत $2 जोडटा."),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 पद्दत: तुमी एकूण $1 भरतात$3."),
    (r"^, " + A + r" less than in the other$", ", दुसरे परस $1 उणो"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 चें लुकसाण.</b> पोरणी पद्दत: ह्या वर्सा $2 तुमच्या हेर उत्पन्नांतल्यान वजा जाता$3. नवी पद्दत: हातूंतलें कांयच तुमचें हेर उत्पन्न उणें करूंक शकना, आनी कायदो तें सोंपलें अशें मानता, देखून कांयच फुडें वता अशें मानूं नाकात."),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " आनी $1 8 वर्सां फुडें वता, फकत घर मालमत्तेच्या उत्पन्नांतल्यान वजा जावंक"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " आनी $1 8 वर्सां फुडें वता, फकत घर मालमत्तेच्या उत्पन्नांतल्यान वजा जावंक"),
    (r"^A loss of " + A + r"\.$", "$1 चें लुकसाण."),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>रितें आशिल्ल्याची सवलत.</b> घर $1 म्हयने रितें आशिल्लें आनी भाडें मेळूं येताले परस उणें आशिल्लें, देखून वर्सुकी मोल तुमकां मेळिल्ले $2, ताणें कमयले आसते ते $3 न्हय."),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>वर्सुकी मोल म्हळ्यार व्हडलो आंकडो.</b> घराक $1 मेळूं येताले, तुमकां मेळिल्ल्या $2 परस चड, आनी रितें आशिल्ल्याची सवलत फकत घर वर्साच्या कांय भागांत रितें आशिल्लें जाल्यारूच मेळटा."),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>तुमच्या भाडेकारान कर कापूंक जाय.</b> म्हयन्याक ₹50,000 परस चड भाडें: $2 न सुमार $1, जाचें क्रेडिट तुमी तुमच्या रिटर्नांत घेतात."),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "म्हयन्याक ₹50,000 परस चड भाडें: $2 न सुमार $1, जाचें क्रेडिट तुमी तुमच्या रिटर्नांत घेतात."),
    (r"^Less pre-construction interest, part (\d) of 5$", "वजा: बांदकामा आदलें व्याज, 5 तलो भाग $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 म्हयने"),
    (r"^([\d.]+%) of the annual value$", "वर्सुकी मोलाचे $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; भाडें म्हयन्याक ₹50,000 परस चड आसा"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% वजावट आनी व्याजा उपरांत ह्या वर्सा भाड्याच्या घरा वयल्यान म्हजें उत्पन्न $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "फकत उसरां रिटर्न भरिल्ल्यान घराचें लुकसाण रद्द जायना (कलम 121 त ताचो उल्लेख ना). पूण उसरां भरपी पगारदाराचेर नवे पद्दतींत कर लागता, थंय हें पान लुकसाण फुडें वचना अशें मानता.",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>आदलें लुकसाण खंयच्यान आयलां तें पळयात.</b> तुमी स्वता रावतात त्या घराच्या रिणाच्या व्याजाक लागून जाल्लें लुकसाण नवे पद्दतींत वजा जायना (कलम 202(2)(b)). तुमचें लुकसाण अशें आसल्यार, नवे पद्दतीचो कर हांगा दाखयल्ल्या परस चड आसतलो.",
    "Empty months, co-owners or unpaid rent":
        "रितें म्हयने, सह-मालक वा मेळूंक नाशिल्लें भाडें",
    "Also a rent below the market":
        "बाजारा परस उणें भाडेंय",
    "Earlier interest or loss":
        "आदलें व्याज वा लुकसाण",
    "Before it was finished":
        "घर पुराय जावचे आदलें",
    "Matters above ₹50,000 a month":
        "म्हयन्याक ₹50,000 परस चड आसल्यार म्हत्वाचें",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "आदलें लुकसाण खंयच्यान आयलां तें पळयात. तुमी स्वता रावतात त्या घराच्या रिणाच्या व्याजाक लागून जाल्लें लुकसाण नवे पद्दतींत वजा जायना (कलम 202(2)(b)). तुमचें लुकसाण अशें आसल्यार, नवे पद्दतीचो कर हांगा दाखयल्ल्या परस चड आसतलो.",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>आनीक एक अर्थ.</b> भाडें “अशें रितें आशिल्ल्यान” उणें आसता तेन्ना कलम 21(2) ही सवलत दिता. रितें म्हयने नासले तरी तुमचें भाडें $1 परस उणेंच आसतलें, देखून अधिकारी म्हणूं शकता की रितें आसप हें कारण न्हय, आनी $2 हें वर्सुकी मोल मानूं शकता. हें पान तुमकां मेळिल्लें भाडें घेता; $3रितें घर आनी मेळूंक नाशिल्ल्या भाड्याची तपासणी</a> दोनूय दाखयता."),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "आनीक एक अर्थ. भाडें “अशें रितें आशिल्ल्यान” उणें आसता तेन्ना कलम 21(2) ही सवलत दिता. रितें म्हयने नासले तरी तुमचें भाडें $1 परस उणेंच आसतलें, देखून अधिकारी म्हणूं शकता की रितें आसप हें कारण न्हय, आनी $2 हें वर्सुकी मोल मानूं शकता. हें पान तुमकां मेळिल्लें भाडें घेता; रितें घर आनी मेळूंक नाशिल्ल्या भाड्याची तपासणी दोनूय दाखयता."),
]
