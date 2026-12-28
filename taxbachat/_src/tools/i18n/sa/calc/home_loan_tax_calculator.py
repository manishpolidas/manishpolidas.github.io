"""Sanskrit page sa/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "पुरातनव्यवस्थायां "

PAGE = dict(
    name="गृहऋण-(home loan)-करगणकम्",
    title=f"गृहऋण-करगणकम्: व्याजः, मूलधनम्, 80EE, 80EEA, संस्कृते, {Y} | {C.SITE_NAME}",
    desc="ऋणदातुः प्रमाणपत्रात् व्याजं मूलधनं च लिखतु: गृहऋणेन उभयोः व्यवस्थयोः कियान् करः रक्ष्यते, स्वगृहे भाटकगृहे वा, एकाकी सहस्वामिना सह वा।",
    blurb="गृहऋणेन उभयोः व्यवस्थयोः कियान् करः रक्ष्यते: व्याजः, मूलधनम्, भाटकगृहम्, संयुक्तऋणम्।",
    h1="गृहऋण-(home loan)-करगणकम्",
    lede="स्वऋणदातुः प्रमाणपत्रात् अस्य वर्षस्य व्याजं मूलधनं च लिखतु, पश्यतु च भवतः गृहऋणं प्रत्येकव्यवस्थायां कियन्तं करं रक्षति, "
         "स्वनिवासगृहाय भाटकेन दत्तगृहाय वा, एकाकी केनचित् सहस्वामिना सह वा।",
    small="कल्पितं यत् एकं गृहम् एकम् ऋणं च, भवान् 60 तः न्यूनवयस्कः निवासी यावत् वयः न लिखति, गृहात् अन्यः आयः नास्ति। " + SHORT,
    secs=[("एतत् कथं कार्यं करोति", [
        "स्वनिवासगृहम्: पुरातनव्यवस्थायां वर्षे ₹2 लक्षपर्यन्तं व्याजः भवतः आयात् गृहसम्पत्तिहानिरूपेण न्यूनीभवति। ऋणं जीर्णोद्धाराय चेत्, "
        "अथवा गृहम् ऋणवर्षस्य अन्तात् पञ्चवर्षानन्तरं पूर्णं जातं चेत्, सीमा ₹30,000। नूतनव्यवस्थायां किमपि न प्राप्यते।",
        "भाटकेन दत्तं गृहम्: भाटकं न्यूनं सम्पत्तिकरः, न्यूनं 30%, न्यूनं सम्पूर्णः व्याजः। उभयोः व्यवस्थयोः व्याजः भाटकात् पूर्णं न्यूनीभवति। हानिः अवशिष्यते चेत् पुरातनी "
        "व्यवस्था तस्याः ₹2 लक्षपर्यन्तं वेतनात् न्यूनीकरोति अवशिष्टं च 8 वर्षाणि अग्रे नयति; नूतनव्यवस्था तां न गणयति।",
        "मूलधनं मुद्राङ्कशुल्कं (stamp duty) च: पुरातनव्यवस्थायां 80C मध्ये, भवतः EPF, PPF, विमा च सह तस्याम् एव ₹1.5 लक्षसीमायाम्। एतत् गणकं मूलधनं गृहपूर्णतावर्षात् गणयति।",
        "अधिग्रहणात् पूर्वतनः व्याजः: गृहपूर्णतावर्षात् पञ्चसु समभागेषु न्यूनीभवति। स्वनिवासगृहाय एषः तस्याम् एव ₹2 लक्षसीमायाम्।",
        "संयुक्तऋणम्: प्रत्येकः सहस्वामी यः सहऋणी अपि, व्याजस्य मूलधनस्य च स्वभागं याचते, स्वकीयाभ्यां ₹2 लक्ष-₹1.5 लक्षसीमाभ्यां सह।"]),
          ("विधिः अधुना कुत्र", [
        "व्याजः: 1961 अधिनियमस्य धारा 24(b) अधुना आयकर-अधिनियम, 2025 इत्यस्य धारा 22। हानिसमायोजनम् अग्रेनयनं च: धारा 109 110 च।",
        "नूतनव्यवस्था: धारा 202 (पुरातनी 115BAC) स्वनिवासगृहस्य व्याजं गृहसम्पत्तिहानिं च न गणयति।",
        "मूलधनं मुद्राङ्कशुल्कं च: 80C अधुना धारा 123। 80EE 80EEA च अधुना धारा 130 131 च, पूर्वतनतिथिभिः सीमाभिः च सह।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", यतः ऋणं जीर्णोद्धाराय अथवा गृहम् ऋणवर्षात् पञ्चवर्षेभ्यः अधिकं पश्चात् पूर्णम्",
    ", after 80EE or 80EEA": ", 80EE 80EEA वा अनन्तरम्", ", inside the same cap": ", तस्याः एव सीमायाः अन्तः",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "भवतः गृहऋणम्", "The home": "गृहम्",
    "I live in it, or it’s empty": "अहम् अत्र वसामि, अथवा एतत् रिक्तम्", "It’s let out": "एतत् भाटकेन दत्तम्",
    "Interest this year": "अस्य वर्षस्य व्याजः",
    "From your lender’s certificate, for the whole loan": "ऋणदातुः प्रमाणपत्रात्, सम्पूर्णऋणस्य",
    "Principal repaid this year": "अस्मिन् वर्षे प्रतिदत्तं मूलधनम्",
    "Your share of the loan and home, %": "ऋणे गृहे च भवतः भागः, %",
    "For a joint loan with a co-owner; blank for 100%": "सहस्वामिना सह संयुक्तऋणाय; 100% कृते रिक्तं त्यजतु",
    "Rent you receive a year": "वर्षे प्राप्यमाणं भाटकम्", "Your whole home’s rent": "सम्पूर्णगृहस्य भाटकम्",
    "Property tax you pay a year": "वर्षे दत्तः सम्पत्तिकरः",
    "The loan was to": "ऋणं किमर्थं गृहीतम्", "Buy or build": "क्रयणाय निर्माणाय वा", "Repair or renovate": "जीर्णोद्धाराय नवीकरणाय वा",
    "Bought under construction, first-home deductions, stamp duty": "निर्माणाधीनक्रयः, प्रथमगृहकर्तनानि, मुद्राङ्कशुल्कम्",
    "When you got possession": "अधिग्रहणं कदा प्राप्तम्", "Or when building was completed": "अथवा निर्माणं कदा पूर्णम्",
    "Before April 2022, or none": "अप्रैल 2022 तः पूर्वम्, अथवा न किमपि", "2026-27, this year": "2026-27, अस्मिन् वर्षे",
    "Not finished yet": "अद्यापि न पूर्णम्",
    "Interest paid before that year, in total": "तस्मात् वर्षात् पूर्वं दत्तः व्याजः, सकलम्",
    "Before possession; it comes off in five parts": "अधिग्रहणात् पूर्वतनः; एषः पञ्चभागेषु न्यूनीभवति",
    "Finished more than five years after the year you borrowed": "ऋणवर्षात् पञ्चवर्षेभ्यः अधिकं पश्चात् पूर्णम्",
    "The limit for a home you live in drops to ₹30,000": "स्वनिवासगृहस्य सीमा न्यूनीभूय ₹30,000 भवति",
    "Extra deduction for a first home": "प्रथमगृहाय अतिरिक्तं कर्तनम्",
    "Only if the loan and home meet its conditions": "केवलं तदा यदा ऋणं गृहं च अस्य प्रतिबन्धान् पूरयतः",
    "No, or not sure": "न, अथवा निश्चितं न",
    "80EE: loan sanctioned in 2016-17": "80EE: ऋणं 2016-17 वर्षे स्वीकृतम्",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ऋणम् अप्रैल 2019 तः मार्च 2022 मध्ये स्वीकृतम्",
    "Stamp duty and registration paid this year": "अस्मिन् वर्षे दत्तं मुद्राङ्कशुल्कं पञ्जीकरणं च",
    "For 80C, in the year you bought": "80C कृते, क्रयवर्षे",
    "Tax-free HRA you claim": "भवता याचितं करमुक्तं HRA",
    "Old regime only; work it out with the HRA calculator": "केवलं पुरातनव्यवस्था; HRA गणकेन गणयतु",
    "Interest and the like": "व्याजः इत्यादि", "Your other old-regime deductions": "पुरातनव्यवस्थायां भवतः अन्यानि कर्तनानि",
    "Your own EPF a year": "वर्षे भवतः स्वकीयं EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "एतत् मूलधनेन सह 80C इत्यस्य ₹1.5 लक्षसीमां विभजति",
    "Other 80C: PPF, ELSS, insurance, school fees": "अन्यत् 80C: PPF, ELSS, विमा, विद्यालयशुल्कम्",
    "Other deductions: 80D, NPS and the like": "अन्यानि कर्तनानि: 80D, NPS इत्यादि",
    "Prepay the loan or not?": "ऋणं पूर्वं प्रतिददातु न वा?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "भवतः भागः 0% तः अधिकः अधिकतमं 100% च भवेत्।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "स्वऋणदातुः प्रमाणपत्रात् अस्मिन् वर्षे दत्तं व्याजं मूलधनं च लिखतु।",
    "The property tax is more than the rent. Check the two figures.": "सम्पत्तिकरः भाटकात् अधिकः। उभौ अङ्कौ परीक्षताम्।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "गृहपूर्णतापर्यन्तं न्यूनीकर्तुं किमपि नास्ति: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "गृहपूर्णतापर्यन्तं न्यूनीकर्तुं किमपि नास्ति: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "अधिग्रहणात् पूर्वं दत्तः व्याजः गृहपूर्णतावर्षात् पञ्चसु समभागेषु न्यूनीभवति, एतत् गणकं 80C कृते मूलधनम् अपि तदा प्रभृति गणयति।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "अनेन कियान् करः रक्ष्यते कतमा व्यवस्था न्यूनव्यया इति द्रष्टुं स्ववेतनम् अन्यम् आयं वा लिखतु।",
    "Keep every interest certificate.": "व्याजस्य प्रत्येकं प्रमाणपत्रं रक्षतु।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "गृहपूर्णतावर्षात् पूर्वतन-31 मार्च पर्यन्तं दत्तं व्याजं योजयतु; तस्मात् वर्षात् पञ्चवर्षपर्यन्तं प्रतिवर्षम् अस्य पञ्चमः भागः न्यूनीभवति।",
    "The new regime can’t use the loss.": "नूतनव्यवस्था हानिम् उपयोक्तुं न शक्नोति।",
    "The new regime is still cheaper.": "नूतनव्यवस्था तथापि न्यूनव्यया।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "भवान् HRA अपि याचते: एतत् तदा एव चलति यदा भवान् भाटकगृहे वसति, यथा भवतः स्वगृहम् अन्यनगरे अस्ति अद्यापि निर्मीयते वा।",
    "Your share of the interest": "व्याजे भवतः भागः", "Rent after property tax": "सम्पत्तिकरानन्तरं भाटकम्",
    "Less 30% for repairs": "न्यूनम्: जीर्णोद्धाराय 30%", "Interest deducted, old regime": "न्यूनीकृतः व्याजः, पुरातनव्यवस्था",
    "Interest above the limit": "सीमायाः उपरि व्याजः", "Principal and stamp duty in 80C": "80C मध्ये मूलधनं मुद्राङ्कशुल्कं च",
    "Income or loss from the house": "गृहात् आयः हानिः वा", "Loss carried forward, old regime": "अग्रे नीता हानिः, पुरातनव्यवस्था",
    "Loss lost in the new regime": "नूतनव्यवस्थायां व्यर्था हानिः", "Old regime tax": "पुरातनव्यवस्थायाः करः",
    "Your co-owner’s share: interest": "सहस्वामिनः भागः: व्याजः", "Your co-owner’s share: principal": "सहस्वामिनः भागः: मूलधनम्",
    "Your share": "भवतः भागः", "Rent less property tax": "भाटकं न्यूनं सम्पत्तिकरः",
    "Less 30% standard deduction": "न्यूनम्: 30% मानककर्तनम्", "Whatever you spend on repairs": "जीर्णोद्धारे भवान् यत् किमपि व्ययीकरोति",
    "Less interest": "न्यूनम्: व्याजः", "In full, in both regimes": "सम्पूर्णम्, उभयोः व्यवस्थयोः", "Interest": "व्याजः",
    "Pre-construction interest": "निर्माणात् पूर्वतनः व्याजः", "Income from the house": "गृहात् आयः",
    "Loss from the house, old regime": "गृहात् हानिः, पुरातनव्यवस्था", "Negative is a loss": "ऋणात्मकम् इत्यस्य अर्थः हानिः",
    "Set off against other income, old regime": "अन्यायेन समायोजिता, पुरातनव्यवस्था",
    "Carried forward, old regime": "अग्रे नीता, पुरातनव्यवस्था",
    "Against house income for up to 8 years": "गृहायस्य सम्मुखे 8 वर्षपर्यन्तम्",
    "80C room left": "80C मध्ये अवशिष्टः अवकाशः", "Principal and stamp duty used": "उपयुक्तं मूलधनं मुद्राङ्कशुल्कं च",
    "Old regime tax without the loan": "ऋणं विना पुरातनव्यवस्थायाः करः",
    "New regime tax without the loan": "ऋणं विना नूतनव्यवस्थायाः करः", "New regime tax with it": "अनेन सह नूतनव्यवस्थायाः करः",
    "Interest comes off the rent; a loss isn’t set off": "व्याजः भाटकात् न्यूनीभवति; हानिः न समायोज्यते",
    "Nothing for a home you live in": "स्वनिवासगृहाय किमपि न", "Saved": "सञ्चयः",
    "Cheaper regime without the loan minus cheaper regime with it": "ऋणं विना न्यूनव्ययव्यवस्थायाः करः न्यूनम् ऋणसहितन्यूनव्ययव्यवस्थायाः करः",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "पुरातनव्यवस्था स्वनिवासगृहस्य व्याजं, मूलधनं, मुद्राङ्कशुल्कं, 80EE 80EEA वा च गणयति; नूतनव्यवस्था केवलं भाटकेन दत्तगृहस्य व्याजं, तस्य भाटकस्य सम्मुखे, गणयति।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "पुरातनव्यवस्थां ग्रहीतुं विवरणपत्रम् अन्तिमतिथिपर्यन्तं पूरणीयम्, या अधिकवेतनभोगिनां कृते 31 जुलाई।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE कृते ऋणं 1 अप्रैल 2016 तः 31 मार्च 2017 मध्ये स्वीकृतं भवेत्, ₹35 लक्षपर्यन्तम्, ₹50 लक्षपर्यन्तं गृहाय, तदा भवतः अन्यत् गृहं न भवेत्।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA कृते ऋणं 1 अप्रैल 2019 तः 31 मार्च 2022 मध्ये स्वीकृतं भवेत्, ₹45 लक्षपर्यन्तं मुद्राङ्कमूल्ययुक्ताय गृहाय, तदा अन्यत् गृहं न भवेत्, 80EE मध्ये च याचना न कृता भवेत्।",
    "Interest deducted": "न्यूनीकृतः व्याजः", "Principal in 80C": "80C मध्ये मूलधनम्", "80EE or 80EEA": "80EE अथवा 80EEA",
    "Saved by the loan": "ऋणात् सञ्चयः", "Loss not used": "अनुपयुक्ता हानिः", "Principal": "मूलधनम्",
    "Tax without the loan": "ऋणं विना करः", "Tax with the loan": "ऋणसहितः करः",
    "My home isn’t finished yet, so nothing is deductible this year.": "मम गृहम् अद्यापि न पूर्णम्, अतः अस्मिन् वर्षे किमपि न्यूनीकर्तुं न शक्यते।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "भवान् <em>$1</em> न्यूनीकर्तुं शक्नोति"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "भवान् $1 न्यूनीकर्तुं शक्नोति"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "भवतः गृहऋणम् अस्मिन् वर्षे <em>$1</em> करं रक्षति"),
    (r"^Your home loan saves " + A + r" in tax this year$", "भवतः गृहऋणम् अस्मिन् वर्षे $1 करं रक्षति"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पुरातनव्यवस्था: $1 (ऋणं विना इत्यस्मात् $2 न्यूनम्)। नूतनव्यवस्था: $3 ($4 न्यूनम्)। $5-व्यवस्था $6 न्यूनव्यया।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "पुरातनव्यवस्था: $1 (ऋणं विना इत्यस्मात् $2 न्यूनम्)। नूतनव्यवस्था: $3 ($4 न्यूनम्)। $5-व्यवस्था न्यूनव्यया।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पुरातनव्यवस्था: $1 (ऋणं विना इत्यस्मात् $2 न्यूनम्)। नूतनव्यवस्था: $3, यस्यां स्वनिवासगृहे किमपि न प्राप्यते। $4-व्यवस्था $5 न्यूनव्यया।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "पुरातनव्यवस्था: $1 (ऋणं विना इत्यस्मात् $2 न्यूनम्)। नूतनव्यवस्था: $3, यस्यां स्वनिवासगृहे किमपि न प्राप्यते। $4-व्यवस्था न्यूनव्यया।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 व्याजे कर्तनं न प्राप्यते।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "स्वनिवासगृहाय वर्षे $1 सीमा$2$3। गृहं भाटकेन दत्तं चेत् सर्वः व्याजः भाटकस्य सम्मुखे अगण्यिष्यत।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 हानिः अग्रे गच्छति।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "गृहसम्पत्तिहानेः केवलं ₹2 लक्षम् अस्मिन् वर्षे भवतः अन्यायात् न्यूनीभवति; अवशिष्टम् अग्रिमेषु 8 वर्षेषु गृहसम्पत्त्यायेन समायोजितुं शक्यते। "
     "नूतनव्यवस्थायां $1 सम्पूर्णा हानिः व्यर्था।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "गृहात् भवतः $1 हानिः नूतनव्यवस्थायां भवतः वेतनम् अन्यायं वा न्यूनीकर्तुं न शक्नोति, अग्रे अपि नेतुं न शक्यते। पुरातनव्यवस्थायाम् एषा सम्पूर्णा अस्मिन् एव वर्षे न्यूनीभवति।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "नूतनव्यवस्थायां स्वनिवासगृहात् किमपि न प्राप्यते, तथापि ऋणसहिते अपि पुरातनव्यवस्थायां $1 अधिकः करः भवति। "
     "व्याजः मूलधनं च तदा एव साहाय्यं कुरुतः यदा पुरातनव्यवस्थायां भवतः कर्तनानि ततः अधिकानि।"),
    (r"^Pre-construction interest, part (\d) of 5$", "निर्माणात् पूर्वतनः व्याजः, 5 मध्ये भागः $1"),
    (r"^(80EEA?) on interest above the limit$", "सीमायाः उपरि व्याजे $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "व्याजस्य $2 मूलधनस्य $3 च $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "स्वनिवासगृहाय $1 पर्यन्तं सीमितम्, केवलं पुरातनव्यवस्था"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 मध्ये भागः $2$3"),
    (r"^Up to " + _RS + r" a year$", "वर्षे $1 पर्यन्तम्"),
    (r"^Interest above the limit, up to " + A + r"$", "सीमायाः उपरि व्याजः, $1 पर्यन्तम्"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 न्यूनम् EPF $2 अन्यत् 80C $3 च"),
    (r"^" + A + r" paid$", "$1 दत्तम्"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "प्रत्येकः सहस्वामी यः ऋणी अपि स्वधनेन ददाति च, स्वविवरणपत्रे स्वभागं याचते, स्वकीयाभ्यां $1 $2 च सीमाभ्यां सह।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "मम गृहऋणम् अस्मिन् वर्षे मम $1 करं रक्षति।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; अन्यायः वयः च अपि",
    "Joint loan, or a loan for repairs":
        "संयुक्तऋणम्, संस्कारार्थम् ऋणं वा",
    "Can lower what you can claim":
        "यावत् भवान् न्यूनीकर्तुं शक्नोति तत् अनेन न्यूनं भवितुं शक्नोति",
})
