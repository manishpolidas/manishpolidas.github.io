"""Sanskrit page sa/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="भाटकाये करगणकम्",
    title=f"भाटकाये करगणकम्: 30% कर्तनम्, व्याजः, TDS, संस्कृते, {Y} | {C.SITE_NAME}",
    desc="भाटकेन दत्तस्य गृहस्य भाटकं व्ययं च लिखतु: गृहात् आयः हानिः वा, 30% कर्तनं, सम्पत्तिकरः, ऋणव्याजः, भाटकग्राहिणः TDS, उभयोः व्यवस्थयोः करः च।",
    blurb="भाटकेन दत्तस्य गृहस्य करः: 30% कर्तनं, सम्पत्तिकरः, ऋणव्याजः, हानिः, सहस्वामी, TDS च, उभयोः व्यवस्थयोः।",
    h1="भाटकाये करगणकम्",
    lede="भाटकेन दत्तस्य गृहस्य भाटकं तस्मिन् भवतः व्ययं च लिखतु। भवान् गृहसम्पत्तेः आयं हानिं वा, हानेः कियान् भागः अधुना उपयुज्यते, "
         "भवतः भाटकग्राही कियत् TDS कर्तयितुं शक्नोति, पुरातन-नूतनव्यवस्थयोः भवतः करं च द्रक्ष्यति।",
    small="भाटकं गृहसम्पत्त्यायः मतः। कल्पितं यत् गृहं निवासीयं, सम्पूर्णकरवर्षं भाटकेन दत्तं यावत् भवान् न्यूनमासान् न लिखति, गृहं भवदीयम्, "
          "2% 10% वा TDS भाटकग्राहिणः प्रकारे निर्भरम्। विदेशे दत्तः व्याजः, गृहस्य व्यापारोपयोगः, वस्तुरूपेण भाटकं च न अन्तर्भूताः। " + SHORT,
    secs=[("एतत् कथं कार्यं करोति", [
        "वार्षिकमूल्यम् (annual value): गृहं यावत् भाटकम् आनेतुं शक्नोति यत् भवते प्राप्यते च, तयोः यत् अधिकम्। वर्षस्य कतिपयभागे गृहं रिक्तम् आसीत् "
        "भाटकं च ततः न्यूनम् आसीत् यावत् प्राप्तुं शक्यते स्म, तर्हि यत् प्राप्तं तत् एव।",
        "सम्पत्तिकरं न्यूनीकरोतु: वर्षे भवता दत्तः नगरपालिकाकरः न्यूनीभवति। भाटकग्राहिणा दत्तः करः न।",
        "30% न्यूनीकरोतु: अवशिष्टभागस्य 30%, जीर्णोद्धाराय परिपालनाय च। देयकं (bill) न आवश्यकम्।",
        "व्याजं न्यूनीकरोतु: गृहऋणस्य सम्पूर्णः व्याजः, सीमा नास्ति। गृहपूर्णतायाः पूर्वतनः व्याजः पञ्चभागेषु आगच्छति।",
        "अवशिष्टे करः: लाभः भवतः अन्याये योज्यते। हानिः पुरातनव्यवस्थायां ₹2 लक्षपर्यन्तं न्यूनीभवति, नूतनायां सर्वथा न।"]),
          ("अवधेयम्", [
        "30% मध्ये एव जीर्णोद्धारस्य, भाटकसङ्ग्रहस्य, परिपालनस्य च सर्वः व्ययः अन्तर्भूतः; जीर्णोद्धारं पृथक् न न्यूनीकरोतु।",
        "TDS कर्तितं चेत् अपि सम्पूर्णं भाटकं दर्शयतु, ततः Form 26AS तः TDS श्रेयः गृह्णातु।",
        "व्यक्तिः HUF वा भाटकग्राही भाटकं मासे ₹50,000 तः अधिकं चेत् 2% कर्तयति; संस्था फर्म वा भवनाय 10% (धारा 393)।",
        "नूतनव्यवस्थायां भाटकगृहस्य हानिः भवतः वेतनकरं न न्यूनीकरोति सर्वदा च नश्यति। हानिः बृहती चेत् उभयोः व्यवस्थयोः तुलनां करोतु।",
        "सहस्वामिनः स्वं स्वं भागं दर्शयन्ति, यदि पत्रे (deed) भागाः लिखिताः प्रत्येकः च स्वधनेन दत्तवान्।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "भाटकम्", "Rent you get each month": "प्रतिमासं प्राप्यमाणं भाटकम्", "From your tenant, before any TDS they cut": "भाटकग्राहिणः, तेन कर्तितात् TDS तः पूर्वम्",
    "Months the home was let out": "कति मासान् गृहं भाटकेन दत्तम्",
    "Blank means all 12. Fewer means it stood empty for part of the year": "रिक्तम् इत्यस्य अर्थः सम्पूर्णाः 12। न्यूनम् इत्यस्य अर्थः वर्षस्य कतिपयभागे गृहं रिक्तम् आसीत्",
    "Rent it could fetch each month": "प्रतिमासम् एतत् कियत् भाटकम् आनेतुं शक्नोति",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "केवलं यदि एतत् भवते प्राप्यमाणात् भाटकात् अधिकम्, यथा विपणितः न्यूनं भाटकम्। रिक्तम्: यत् भाटकं प्राप्यते",
    "Rent you could not recover this year": "अस्मिन् वर्षे यत् भाटकं न सङ्गृहीतम्",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "यत् भाटकं भाटकग्राही कदापि न दत्तवान् भवान् च सङ्ग्रहीतुं प्रयत्नं कृतवान्। प्रतिबन्धाः आङ्ग्लपृष्ठे सन्ति",
    "Your share of the home, %": "गृहे भवतः भागः, %",
    "Co-owners each report their own share. Blank means you own all of it": "प्रत्येकः सहस्वामी स्वभागं दर्शयति। रिक्तम् इत्यस्य अर्थः सम्पूर्णं गृहं भवदीयम्",
    "What you pay": "भवान् किं ददाति", "Property tax you paid this year": "अस्मिन् वर्षे भवता दत्तः सम्पत्तिकरः",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "अस्मिन् करवर्षे नगरपालिकायै भवता दत्तः करः, सः कस्यापि वर्षस्य भवतु",
    "Home-loan interest for the year": "वर्षस्य गृहऋणव्याजः",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "सम्पूर्णगृहस्य; भवतः भागः स्वयमेव गण्यते। भाटकगृहे सीमा नास्ति",
    "Interest paid before the home was finished": "गृहपूर्णतायाः पूर्वं दत्तः व्याजः",
    "Home finished this year: part 1 of 5": "गृहम् अस्मिन् वर्षे पूर्णम्: 5 मध्ये भागः 1", "Finished last year: part 2 of 5": "गतवर्षे पूर्णम्: 5 मध्ये भागः 2",
    "Finished 2 years ago: part 3 of 5": "2 वर्षपूर्वं पूर्णम्: 5 मध्ये भागः 3", "Finished 3 years ago: part 4 of 5": "3 वर्षपूर्वं पूर्णम्: 5 मध्ये भागः 4",
    "Finished 4 years ago: part 5 of 5": "4 वर्षपूर्वं पूर्णम्: 5 मध्ये भागः 5",
    "It is claimed in five equal parts from the year the home is finished": "एषः गृहपूर्णतावर्षात् पञ्चसु समभागेषु न्यूनीभवति",
    "Total interest paid before it was finished": "पूर्णतायाः पूर्वं दत्तः सकलः व्याजः", "All of it, from your lender’s certificates": "सम्पूर्णम्, भवतः ऋणदातुः प्रमाणपत्रेभ्यः",
    "House property loss brought forward": "अग्रे आनीता गृहसम्पत्तिहानिः",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "पूर्वकरवर्षेभ्यः, 8 वर्षाणि पृष्ठतः यावत्; प्रथमम् अस्य वर्षस्य भाटकात् न्यूनीभवति",
    "Your tenant": "भवतः भाटकग्राही", "Who pays you rent": "भवते भाटकं कः ददाति", "An individual or HUF": "कश्चित् व्यक्तिः HUF वा",
    "A company, firm or audited business": "काचित् संस्था, फर्म, लेखापरीक्षायुक्तः व्यापारः वा", "Decides the TDS rate, if any": "अनेन एव TDS दरः निर्धार्यते, यदि प्रवर्तते",
    "Your other income, to work out the tax": "करगणनायै भवतः अन्यः आयः", "Other income a year": "वर्षस्य अन्यः आयः",
    "Old-regime deductions": "पुरातनव्यवस्थायाः कर्तनानि",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS अन्यानि च, केवलं पुरातनव्यवस्थायै",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS अन्यानि च (अधुना धारा 123 तः 154), केवलं पुरातनव्यवस्थायै",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "प्रतिमासं प्राप्यमाणं भाटकं लिखतु।",
    "Your share should be more than 0% and at most 100%.": "भवतः भागः 0% तः अधिकः अधिकतमं 100% च भवेत्।",
    "Months let out should be between 0 and 12.": "भाटकमासाः 0 तः 12 मध्ये भवेयुः।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "गृहात् स्वायं द्रष्टुं प्राप्यमाणं मासिकं भाटकं, अथवा भवता दत्तं व्याजं सम्पत्तिकरं च लिखतु।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "यत् भाटकं न सङ्गृहीतं तत् भाटकमासानां भाटकात् अधिकम्। उभौ अङ्कौ परीक्षताम्।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "नूतनव्यवस्थायां हानिः भवतः अन्यायं न्यूनीकर्तुं न शक्नोति, अतः तत्र भवतः करः न परिवर्तते।",
    "Vacancy relief.": "रिक्ततायाः राहतिः।", "The annual value is the higher figure.": "वार्षिकमूल्यं बृहत्तरः अङ्कः।",
    "Your tenant should cut tax.": "भवतः भाटकग्राहिणा करः कर्तनीयः।",
    "Annual value": "वार्षिकमूल्यम् (annual value)", "Annual value, your share": "वार्षिकमूल्यम्, भवतः भागः",
    "Less property tax you paid": "न्यूनम्: भवता दत्तः सम्पत्तिकरः", "Less 30% standard deduction": "न्यूनम्: 30% मानककर्तनम्",
    "Less home-loan interest": "न्यूनम्: गृहऋणव्याजः", "Less loss brought forward": "न्यूनम्: अग्रे आनीता हानिः",
    "Loss from house property": "गृहसम्पत्तेः हानिः", "Income or loss from house property": "गृहसम्पत्तेः आयः हानिः वा",
    "Carried forward, old regime": "अग्रे नीता, पुरातनव्यवस्था",
    "Earlier loss still to carry forward": "पूर्वतनी हानिः या अधुना अपि अग्रे गन्तव्या", "New regime tax": "नूतनव्यवस्थायाः करः",
    "TDS your tenant may cut": "भाटकग्राही यत् TDS कर्तयितुं शक्नोति",
    "Rent for the year": "वार्षिकं भाटकम्", "Less rent you couldn’t recover": "न्यूनम्: यत् भाटकं न सङ्गृहीतम्",
    "Left out if the tenant defaulted and you took the steps the rules ask": "त्यक्तम्, यदि भाटकग्राही न दत्तवान् भवान् च नियमोक्तानि पदानि कृतवान्",
    "Rent it could fetch": "एतत् कियत् भाटकम् आनेतुं शक्नोति",
    "Empty part of the year and the rent is lower, so the rent received": "वर्षस्य कतिपयभागे रिक्तम् आसीत् भाटकं च न्यूनम्, अतः प्राप्तं भाटकम्",
    "The higher of the rent it could fetch and the rent received": "यावत् भाटकम् आनेतुं शक्नोति यत् प्राप्तं च, तयोः अधिकम्",
    "Your share": "भवतः भागः", "Less property tax paid": "न्यूनम्: दत्तः सम्पत्तिकरः",
    "Tax you paid to the local body in the year": "वर्षे स्थानीयनिकायाय भवता दत्तः करः",
    "Tax you paid to the local body in the year, your share": "वर्षे स्थानीयनिकायाय भवता दत्तः करः, भवतः भागः",
    "Net annual value": "शुद्धं वार्षिकमूल्यम्", "Less 30%": "न्यूनम्: 30%", "A flat allowance for repairs; no bills needed": "जीर्णोद्धारस्य साक्षात् करमुक्तिः; देयकं न आवश्यकम्",
    "Less interest": "न्यूनम्: व्याजः", "In full for a let-out home": "भाटकगृहे सम्पूर्णम्", "In full for a let-out home, your share": "भाटकगृहे सम्पूर्णम्, भवतः भागः",
    "Less pre-construction interest": "न्यूनम्: निर्माणात् पूर्वतनः व्याजः",
    "Set off against house property income only": "केवलं गृहसम्पत्त्यायात् न्यूनीभवति", "A minus sign is a loss": "ऋणात्मकम् इत्यस्य अर्थः हानिः",
    "Set off this year, old regime": "अस्मिन् वर्षे न्यूनीकृता, पुरातनव्यवस्था", "Up to ₹2 lakh against other income (section 109)": "अन्यायात् ₹2 लक्षपर्यन्तम् (धारा 109)",
    "Carried forward": "अग्रे नीता", "Up to 8 years, against house property income (section 110)": "8 वर्षपर्यन्तं, गृहसम्पत्त्यायात् (धारा 110)",
    "Old regime tax without the house": "गृहं विना पुरातनव्यवस्थायाः करः", "New regime tax without the house": "गृहं विना नूतनव्यवस्थायाः करः",
    "A loss can’t reduce other income": "हानिः अन्यायं न्यूनीकर्तुं न शक्नोति",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "भवतः आपणस्य कार्यालयस्य वा भाटकम् अपि गृहसम्पत्त्यायः, यावत् भवान् तत्र स्वयं व्यापारं न चालयति।",
    "To use the old regime a salaried person must file by the due date.":
        "पुरातनव्यवस्थां ग्रहीतुं वेतनभोगिना अन्तिमतिथिपर्यन्तं विवरणपत्रं पूरणीयम्।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "प्रत्येकः सहस्वामी स्वभागं दर्शयति, यदि पत्रे (deed) भागाः लिखिताः प्रत्येकः च स्वधनेन दत्तवान्।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS पूर्वदत्तः करः: एषः भवतः करे श्रेयरूपेण गण्यते Form 26AS मध्ये भवतः AIS मध्ये च दृश्यते। एषः सम्पूर्णभाटके कर्त्यते, अतः सहस्वामिषु विभज्यते।",
    "Old regime": "पुरातनव्यवस्था", "New regime": "नूतनव्यवस्था", "House saves": "गृहात् सञ्चयः", "House adds": "गृहात् वृद्धिः",
    "Loss set off": "न्यूनीकृता हानिः", "Loss used": "उपयुक्ता हानिः",
    "Item": "मदः", "Amount": "धनम्", "Property tax": "सम्पत्तिकरः", "30% deduction": "30% कर्तनम्", "Annual value (your share)": "वार्षिकमूल्यम् (भवतः भागः)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "अस्मात् गृहात् भवतः आयः: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "अस्मात् गृहात् भवतः हानिः: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "अस्मिन् गृहे किमपि करयोग्यं नास्ति: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "एतत् कियन्तं करं योजयति इति द्रष्टुं स्ववेतनम् अन्यायं वा लिखतु। 30% कर्तनस्य व्याजस्य च अनन्तरं गृहात् $1।"),
    (r"^a loss of " + A + r"$", "$1 हानिः"),
    (r"^income of " + A + r"$", "$1 आयः"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "पुरातनव्यवस्थायाम् एतत् भवतः करं $1 न्यूनीकरोति, यतः हानेः ₹2 लक्षपर्यन्तं भवतः अन्यायात् न्यूनीभवति।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "पुरातनव्यवस्थायाम् एतत् भवतः करं न न्यूनीकरोति, यः हानिसहितः तद्रहितः वा $1।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "एतत् पुरातनव्यवस्थायां भवतः करे $1 नूतनायां च $2 योजयति।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2-व्यवस्थायां भवान् सकलं $1 ददाति$3।"),
    (r"^, " + A + r" less than in the other$", ", अन्यस्याः $1 न्यूनम्"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 हानिः।</b> पुरातनव्यवस्था: अस्मिन् वर्षे $2 भवतः अन्यायात् न्यूनीभवति$3। नूतनव्यवस्था: अस्याः किमपि भवतः अन्यायं न्यूनीकर्तुं न शक्नोति, अधिनियमः च एतां समाप्तां मन्यते, "
     "अतः किमपि अग्रे न मत्वा चलतु।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " $1 च 8 वर्षाणि अग्रे गच्छति, केवलं गृहसम्पत्त्यायात् न्यूनीभवितुम्"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " $1 च 8 वर्षाणि अग्रे गच्छति, केवलं गृहसम्पत्त्यायात् न्यूनीभवितुम्"),
    (r"^A loss of " + A + r"\.$", "$1 हानिः।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>रिक्ततायाः राहतिः।</b> गृहं $1 मासान् रिक्तम् आसीत् भाटकं च ततः न्यूनम् आसीत् यावत् प्राप्तुं शक्यते स्म, अतः वार्षिकमूल्यं भवता प्राप्तम् $2, न तु $3 यत् एतत् अर्जयितुं शक्नोति स्म।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>वार्षिकमूल्यं बृहत्तरः अङ्कः।</b> गृहं $1 आनेतुं शक्नोति स्म, भवता प्राप्तात् $2 तः अधिकम्, रिक्ततायाः राहतिः च तदा एव प्राप्यते यदा गृहं वर्षस्य कतिपयभागे रिक्तम् आसीत्।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>भवतः भाटकग्राहिणा करः कर्तनीयः।</b> मासे ₹50,000 तः अधिकं भाटकम्: $2 इत्यस्मिन् प्रायः $1, यस्य श्रेयः भवान् स्वविवरणपत्रे गृह्णाति।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "मासे ₹50,000 तः अधिकं भाटकम्: $2 इत्यस्मिन् प्रायः $1, यस्य श्रेयः भवान् स्वविवरणपत्रे गृह्णाति।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "न्यूनम्: निर्माणात् पूर्वतनः व्याजः, 5 मध्ये भागः $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 मासाः"),
    (r"^([\d.]+%) of the annual value$", "वार्षिकमूल्यस्य $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; भाटकं मासे ₹50,000 तः अधिकम्"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% कर्तनस्य व्याजस्य च अनन्तरम् अस्मिन् वर्षे भाटकगृहात् मम आयः $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "केवलं विलम्बेन विवरणपत्रपूरणात् गृहहानिः न निरस्यते (धारायां 121 तस्याः उल्लेखः नास्ति)। किन्तु विलम्बेन पूरयतः वेतनभोगिनः करः नूतनव्यवस्थायां भवति, यत्र एतत् पृष्ठं हानिम् अग्रे न गच्छन्तीं मन्यते।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>पूर्वहानिः कुतः आगता इति पश्यतु।</b> यस्मिन् गृहे भवान् स्वयं वसति, तस्य ऋणस्य व्याजात् जाता हानिः नूतनव्यवस्थायां न न्यूनीभवति (धारा 202(2)(b))। भवतः हानिः तादृशी चेत्, नूतनव्यवस्थायाः करः अत्र दर्शितात् अधिकः भविष्यति।",
    "Empty months, co-owners or unpaid rent":
        "रिक्तमासाः, सहस्वामिनः, अप्राप्तं भाटकं वा",
    "Also a rent below the market":
        "विपणितः न्यूनं भाटकम् अपि",
    "Earlier interest or loss":
        "पूर्वव्याजः हानिः वा",
    "Before it was finished":
        "गृहपूर्णतायाः पूर्वम्",
    "Matters above ₹50,000 a month":
        "मासे ₹50,000 इत्यस्मात् अधिकं चेत् महत्त्वपूर्णम्",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "पूर्वहानिः कुतः आगता इति पश्यतु। यस्मिन् गृहे भवान् स्वयं वसति, तस्य ऋणस्य व्याजात् जाता हानिः नूतनव्यवस्थायां न न्यूनीभवति (धारा 202(2)(b))। भवतः हानिः तादृशी चेत्, नूतनव्यवस्थायाः करः अत्र दर्शितात् अधिकः भविष्यति।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>अन्या व्याख्या।</b> यदा भाटकं “तादृशरिक्ततायाः कारणात्” न्यूनं भवति तदा धारा 21(2) एतां राहतिं ददाति। रिक्तमासान् विना अपि भवतः भाटकं $1 इत्यस्मात् न्यूनम् अभविष्यत्, अतः अधिकारी वक्तुं शक्नोति यत् रिक्तता कारणं नास्ति, $2 इति च वार्षिकमूल्यं मन्तुं शक्नोति। एतत् पृष्ठं भवता प्राप्तं भाटकं गृह्णाति; $3रिक्तगृहस्य अप्राप्तभाटकस्य च परीक्षणम्</a> उभयं दर्शयति।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "अन्या व्याख्या। यदा भाटकं “तादृशरिक्ततायाः कारणात्” न्यूनं भवति तदा धारा 21(2) एतां राहतिं ददाति। रिक्तमासान् विना अपि भवतः भाटकं $1 इत्यस्मात् न्यूनम् अभविष्यत्, अतः अधिकारी वक्तुं शक्नोति यत् रिक्तता कारणं नास्ति, $2 इति च वार्षिकमूल्यं मन्तुं शक्नोति। एतत् पृष्ठं भवता प्राप्तं भाटकं गृह्णाति; रिक्तगृहस्य अप्राप्तभाटकस्य च परीक्षणम् उभयं दर्शयति।"),
]
