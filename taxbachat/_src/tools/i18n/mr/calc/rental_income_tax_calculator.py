"""Marathi page mr/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="भाड्याच्या उत्पन्नावरील कर कॅल्क्युलेटर",
    title=f"भाड्याच्या उत्पन्नावरील कर कॅल्क्युलेटर: 30% वजावट, व्याज, TDS, मराठीत, {Y} | {C.SITE_NAME}",
    desc="भाड्याने दिलेल्या घराचे भाडे आणि खर्च भरा: घरापासूनचे उत्पन्न किंवा तोटा, 30% वजावट, मालमत्ता कर, कर्जाचे व्याज, भाडेकरूचा TDS आणि दोन्ही करप्रणालींमध्ये कर.",
    blurb="भाड्याने दिलेल्या घरावरील कर: 30% वजावट, मालमत्ता कर, कर्जाचे व्याज, तोटा, सह-मालक आणि TDS, दोन्ही करप्रणालींमध्ये.",
    h1="भाड्याच्या उत्पन्नावरील कर कॅल्क्युलेटर",
    lede="भाड्याने दिलेल्या घराचे भाडे आणि त्यावरील तुमचे खर्च भरा. तुम्हाला घरमालमत्तेपासूनचे उत्पन्न किंवा तोटा मिळेल, तोट्याचा किती भाग आता कामी येतो, "
         "तुमचा भाडेकरू किती TDS कापू शकतो, आणि जुन्या व नवीन करप्रणालीत तुमचा कर.",
    small="भाडे घरमालमत्तेचे उत्पन्न मानले आहे. घर निवासी आहे, तुम्ही कमी महिने भरले नाहीत तर पूर्ण कर वर्ष भाड्याने होते, घर तुमचे आहे, असे गृहीत धरले आहे, "
          "आणि 2% किंवा 10% TDS भाडेकरूच्या प्रकारावर अवलंबून आहे. परदेशात भरलेले व्याज, घराचा व्यावसायिक वापर आणि वस्तुरूपात भाडे धरलेले नाहीत. " + SHORT,
    secs=[("हे कसे चालते", [
        "वार्षिक मूल्य (annual value): घरातून जितके भाडे मिळू शकते आणि तुम्हाला जे भाडे मिळते, त्यांपैकी जे जास्त असेल ते. वर्षाच्या काही भागात घर रिकामे राहिले "
        "आणि भाडे मिळू शकले असते त्यापेक्षा कमी राहिले, तर जे भाडे मिळाले तेच.",
        "मालमत्ता कर वजा करा: वर्षात तुम्ही भरलेला महापालिका कर वजा होतो. भाडेकरूने भरलेला कर नाही.",
        "30% वजा करा: उरलेल्या भागाच्या 30%, दुरुस्ती आणि देखभालीसाठी. कोणतेही बिल लागत नाही.",
        "व्याज वजा करा: घराच्या कर्जाचे संपूर्ण व्याज, कोणतीही मर्यादा नाही. घर पूर्ण होण्यापूर्वीचे व्याज पाच भागांत येते.",
        "उरलेल्यावर कर: नफा तुमच्या इतर उत्पन्नात जोडला जातो. तोटा जुन्या करप्रणालीत ₹2 लाखांपर्यंत वजा होतो, नवीनमध्ये अजिबात नाही."]),
          ("लक्षात ठेवा", [
        "30% मध्येच दुरुस्ती, भाडे वसुली आणि देखभालीचा सर्व खर्च धरलेला आहे; दुरुस्ती वेगळी वजा करू नका.",
        "TDS कापला असला तरी संपूर्ण भाडे दाखवा, मग Form 26AS मधून TDS चे क्रेडिट घ्या.",
        "व्यक्ती किंवा HUF भाडेकरू भाडे महिन्याला ₹50,000 पेक्षा जास्त असल्यास 2% कापतो; कंपनी किंवा फर्म इमारतीसाठी 10% (कलम 393).",
        "नवीन करप्रणालीत भाड्याच्या घराचा तोटा तुमच्या पगारावरील कर कमी करत नाही आणि कायमचा जातो. तोटा मोठा असेल तर दोन्ही करप्रणालींची तुलना करा.",
        "सह-मालक आपापला वाटा दाखवतात, जर करारपत्रात (deed) वाटे लिहिलेले असतील आणि प्रत्येकाने स्वतःच्या पैशांतून भरले असेल."])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "भाडे", "Rent you get each month": "दर महिन्याला मिळणारे भाडे", "From your tenant, before any TDS they cut": "भाडेकरूकडून, त्याने कापलेल्या TDS पूर्वी",
    "Months the home was let out": "किती महिने घर भाड्याने होते",
    "Blank means all 12. Fewer means it stood empty for part of the year": "रिकामे म्हणजे पूर्ण 12. कमी म्हणजे वर्षाच्या काही भागात घर रिकामे होते",
    "Rent it could fetch each month": "दर महिन्याला यातून किती भाडे मिळू शकते",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "फक्त जर हे तुम्हाला मिळणाऱ्या भाड्यापेक्षा जास्त असेल, उदा. बाजारापेक्षा कमी भाडे. रिकामे: जे भाडे मिळते ते",
    "Rent you could not recover this year": "या वर्षी जे भाडे वसूल होऊ शकले नाही",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "जे भाडे भाडेकरूने कधीच दिले नाही आणि तुम्ही वसूल करण्याचा प्रयत्न केला. अटी इंग्रजी पानावर आहेत",
    "Your share of the home, %": "घरातील तुमचा वाटा, %",
    "Co-owners each report their own share. Blank means you own all of it": "प्रत्येक सह-मालक आपला वाटा दाखवतो. रिकामे म्हणजे संपूर्ण घर तुमचे आहे",
    "What you pay": "तुम्ही काय भरता", "Property tax you paid this year": "या वर्षी तुम्ही भरलेला मालमत्ता कर",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "महापालिकेला या कर वर्षात तुम्ही भरलेला कर, तो कोणत्याही वर्षाचा असो",
    "Home-loan interest for the year": "वर्षाचे गृहकर्ज व्याज",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "संपूर्ण घराचे; तुमचा वाटा आपोआप काढला जातो. भाड्याच्या घरावर कोणतीही मर्यादा नाही",
    "Interest paid before the home was finished": "घर पूर्ण होण्यापूर्वी भरलेले व्याज",
    "Home finished this year: part 1 of 5": "घर या वर्षी पूर्ण झाले: 5 पैकी भाग 1", "Finished last year: part 2 of 5": "मागच्या वर्षी पूर्ण झाले: 5 पैकी भाग 2",
    "Finished 2 years ago: part 3 of 5": "2 वर्षांपूर्वी पूर्ण झाले: 5 पैकी भाग 3", "Finished 3 years ago: part 4 of 5": "3 वर्षांपूर्वी पूर्ण झाले: 5 पैकी भाग 4",
    "Finished 4 years ago: part 5 of 5": "4 वर्षांपूर्वी पूर्ण झाले: 5 पैकी भाग 5",
    "It is claimed in five equal parts from the year the home is finished": "हे घर पूर्ण झाल्याच्या वर्षापासून पाच समान भागांत वजा होते",
    "Total interest paid before it was finished": "पूर्ण होण्यापूर्वी भरलेले एकूण व्याज", "All of it, from your lender’s certificates": "संपूर्ण, तुमच्या कर्जदात्याच्या प्रमाणपत्रांतून",
    "House property loss brought forward": "पुढे आणलेला घरमालमत्तेचा तोटा",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "मागील कर वर्षांतून, 8 वर्षे मागेपर्यंत; आधी या वर्षीच्या भाड्यातून वजा होतो",
    "Your tenant": "तुमचा भाडेकरू", "Who pays you rent": "तुम्हाला भाडे कोण देते", "An individual or HUF": "एखादी व्यक्ती किंवा HUF",
    "A company, firm or audited business": "एखादी कंपनी, फर्म किंवा ऑडिट असलेला व्यवसाय", "Decides the TDS rate, if any": "यावरूनच TDS चा दर ठरतो, लागू असल्यास",
    "Your other income, to work out the tax": "कर काढण्यासाठी तुमचे इतर उत्पन्न", "Other income a year": "वर्षाचे इतर उत्पन्न",
    "Old-regime deductions": "जुन्या करप्रणालीतील वजावटी",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS आणि इतर, फक्त जुन्या करप्रणालीसाठी",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS आणि इतर (आता कलम 123 ते 154), फक्त जुन्या करप्रणालीसाठी",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "दर महिन्याला मिळणारे भाडे भरा.",
    "Your share should be more than 0% and at most 100%.": "तुमचा वाटा 0% पेक्षा जास्त आणि जास्तीत जास्त 100% असला पाहिजे.",
    "Months let out should be between 0 and 12.": "भाड्याचे महिने 0 ते 12 च्या दरम्यान असले पाहिजेत.",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "घरापासूनचे तुमचे उत्पन्न पाहण्यासाठी मिळणारे मासिक भाडे, किंवा तुम्ही भरलेले व्याज आणि मालमत्ता कर भरा.",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "जे भाडे वसूल झाले नाही ते भाड्याच्या महिन्यांच्या भाड्यापेक्षा जास्त आहे. दोन्ही आकडे तपासा.",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "नवीन करप्रणालीत तोटा तुमचे इतर उत्पन्न कमी करू शकत नाही, म्हणून तिथे तुमचा कर बदलत नाही.",
    "Vacancy relief.": "रिकामे राहण्याचा दिलासा.", "The annual value is the higher figure.": "वार्षिक मूल्य हा मोठा आकडा आहे.",
    "Your tenant should cut tax.": "तुमच्या भाडेकरूने कर कापला पाहिजे.",
    "Annual value": "वार्षिक मूल्य (annual value)", "Annual value, your share": "वार्षिक मूल्य, तुमचा वाटा",
    "Less property tax you paid": "वजा: तुम्ही भरलेला मालमत्ता कर", "Less 30% standard deduction": "वजा: 30% प्रमाणित वजावट",
    "Less home-loan interest": "वजा: गृहकर्जाचे व्याज", "Less loss brought forward": "वजा: पुढे आणलेला तोटा",
    "Loss from house property": "घरमालमत्तेपासूनचा तोटा", "Income or loss from house property": "घरमालमत्तेपासूनचे उत्पन्न किंवा तोटा",
    "Carried forward, old regime": "पुढे नेलेला, जुनी करप्रणाली",
    "Earlier loss still to carry forward": "आधीचा तोटा जो अजून पुढे जायचा आहे", "New regime tax": "नवीन करप्रणालीतील कर",
    "TDS your tenant may cut": "भाडेकरू कापू शकतो तो TDS",
    "Rent for the year": "वर्षाचे भाडे", "Less rent you couldn’t recover": "वजा: जे भाडे वसूल झाले नाही",
    "Left out if the tenant defaulted and you took the steps the rules ask": "सोडलेले, जर भाडेकरूने दिले नाही आणि तुम्ही नियमांत सांगितलेली पावले उचलली",
    "Rent it could fetch": "यातून किती भाडे मिळू शकते",
    "Empty part of the year and the rent is lower, so the rent received": "वर्षाच्या काही भागात रिकामे होते आणि भाडे कमी आहे, म्हणून मिळालेले भाडे",
    "The higher of the rent it could fetch and the rent received": "जितके भाडे मिळू शकते आणि जे मिळाले, त्यांपैकी जास्त",
    "Your share": "तुमचा वाटा", "Less property tax paid": "वजा: भरलेला मालमत्ता कर",
    "Tax you paid to the local body in the year": "वर्षात स्थानिक स्वराज्य संस्थेला तुम्ही भरलेला कर",
    "Tax you paid to the local body in the year, your share": "वर्षात स्थानिक स्वराज्य संस्थेला तुम्ही भरलेला कर, तुमचा वाटा",
    "Net annual value": "निव्वळ वार्षिक मूल्य", "Less 30%": "वजा: 30%", "A flat allowance for repairs; no bills needed": "दुरुस्तीची सरळ वजावट; कोणतेही बिल लागत नाही",
    "Less interest": "वजा: व्याज", "In full for a let-out home": "भाड्याच्या घरावर संपूर्ण", "In full for a let-out home, your share": "भाड्याच्या घरावर संपूर्ण, तुमचा वाटा",
    "Less pre-construction interest": "वजा: बांधकामापूर्वीचे व्याज",
    "Set off against house property income only": "फक्त घरमालमत्तेच्या उत्पन्नातून वजा होते", "A minus sign is a loss": "उणे म्हणजे तोटा",
    "Set off this year, old regime": "या वर्षी वजा झाला, जुनी करप्रणाली", "Up to ₹2 lakh against other income (section 109)": "इतर उत्पन्नातून ₹2 लाखांपर्यंत (कलम 109)",
    "Carried forward": "पुढे नेलेला", "Up to 8 years, against house property income (section 110)": "8 वर्षांपर्यंत, घरमालमत्तेच्या उत्पन्नातून (कलम 110)",
    "Old regime tax without the house": "घराशिवाय जुन्या करप्रणालीतील कर", "New regime tax without the house": "घराशिवाय नवीन करप्रणालीतील कर",
    "A loss can’t reduce other income": "तोटा इतर उत्पन्न कमी करू शकत नाही",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "तुमच्या दुकानाचे किंवा कार्यालयाचे भाडेही घरमालमत्तेचे उत्पन्न आहे, जोपर्यंत तुम्ही तिथे स्वतः व्यवसाय करत नाही.",
    "To use the old regime a salaried person must file by the due date.":
        "जुनी करप्रणाली घेण्यासाठी पगारदाराने शेवटच्या तारखेपर्यंत रिटर्न भरले पाहिजे.",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "प्रत्येक सह-मालक आपला वाटा दाखवतो, जर करारपत्रात (deed) वाटे लिहिलेले असतील आणि प्रत्येकाने स्वतःच्या पैशांतून भरले असेल.",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS म्हणजे आधीच भरलेला कर: तो तुमच्या करात क्रेडिट होतो आणि Form 26AS आणि तुमच्या AIS मध्ये दिसतो. तो संपूर्ण भाड्यावर कापला जातो, म्हणून सह-मालकांमध्ये वाटला जातो.",
    "Old regime": "जुनी करप्रणाली", "New regime": "नवीन करप्रणाली", "House saves": "घरामुळे बचत", "House adds": "घरामुळे वाढलेला",
    "Loss set off": "वजा केलेला तोटा", "Loss used": "कामी आलेला तोटा",
    "Item": "बाब", "Amount": "रक्कम", "Property tax": "मालमत्ता कर", "30% deduction": "30% वजावट", "Annual value (your share)": "वार्षिक मूल्य (तुमचा वाटा)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "या घरापासून तुमचे उत्पन्न: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "या घरापासून तुमचा तोटा: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "या घरावर काहीही करपात्र नाही: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "हे किती कर वाढवते हे पाहण्यासाठी तुमचा पगार किंवा इतर उत्पन्न भरा. 30% वजावट आणि व्याजानंतर घरापासून $1 आहे."),
    (r"^a loss of " + A + r"$", "$1 चा तोटा"),
    (r"^income of " + A + r"$", "$1 चे उत्पन्न"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "जुन्या करप्रणालीत यामुळे तुमचा कर $1 ने कमी होतो, कारण तोट्यापैकी ₹2 लाखांपर्यंत तुमच्या इतर उत्पन्नातून वजा होतात."),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "जुन्या करप्रणालीत यामुळे तुमचा कर कमी होत नाही, जो तोट्यासह किंवा तोट्याशिवाय $1 आहे."),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "यामुळे जुन्या करप्रणालीत तुमच्या करात $1 आणि नवीनमध्ये $2 वाढतात."),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 करप्रणालीत तुम्ही एकूण $1 भरता$3."),
    (r"^, " + A + r" less than in the other$", ", दुसरीपेक्षा $1 कमी"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 चा तोटा.</b> जुनी करप्रणाली: या वर्षी $2 तुमच्या इतर उत्पन्नातून वजा होतात$3. नवीन करप्रणाली: यातील काहीही तुमचे इतर उत्पन्न कमी करू शकत नाही, आणि कायदा तो संपलेला मानतो, "
     "म्हणून काहीही पुढे जाईल असे धरू नका."),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " आणि $1 फक्त घरमालमत्तेच्या उत्पन्नातून वजा होण्यासाठी 8 वर्षे पुढे जातात"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " आणि $1 फक्त घरमालमत्तेच्या उत्पन्नातून वजा होण्यासाठी 8 वर्षे पुढे जातात"),
    (r"^A loss of " + A + r"\.$", "$1 चा तोटा."),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>रिकामे राहण्याचा दिलासा.</b> घर $1 महिने रिकामे होते आणि भाडे मिळू शकले असते त्यापेक्षा कमी राहिले, म्हणून वार्षिक मूल्य तुम्हाला मिळालेले $2 आहे, हे कमवू शकत होते ते $3 नाही."),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>वार्षिक मूल्य हा मोठा आकडा आहे.</b> घरातून $1 मिळू शकत होते, तुम्हाला मिळालेल्या $2 पेक्षा जास्त, आणि रिकामे राहण्याचा दिलासा तेव्हाच मिळतो जेव्हा घर वर्षाच्या काही भागात रिकामे होते."),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>तुमच्या भाडेकरूने कर कापला पाहिजे.</b> महिन्याला ₹50,000 पेक्षा जास्त भाडे: $2 वर सुमारे $1, ज्याचे क्रेडिट तुम्ही तुमच्या रिटर्नमध्ये घेता."),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "महिन्याला ₹50,000 पेक्षा जास्त भाडे: $2 वर सुमारे $1, ज्याचे क्रेडिट तुम्ही तुमच्या रिटर्नमध्ये घेता."),
    (r"^Less pre-construction interest, part (\d) of 5$", "वजा: बांधकामापूर्वीचे व्याज, 5 पैकी भाग $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 महिने"),
    (r"^([\d.]+%) of the annual value$", "वार्षिक मूल्याच्या $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; भाडे महिन्याला ₹50,000 पेक्षा जास्त आहे"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% वजावट आणि व्याजानंतर या वर्षी भाड्याच्या घरापासून माझे उत्पन्न $1 आहे."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "केवळ उशिरा रिटर्न भरल्याने घराचा तोटा रद्द होत नाही (कलम 121 मध्ये त्याचा उल्लेख नाही). पण उशिरा भरणाऱ्या पगारदारावर नवीन करप्रणालीत कर लागतो, जिथे हे पान तोटा पुढे जात नाही असे धरते.",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>आधीचा तोटा कुठून आला ते पाहा.</b> तुम्ही स्वतः राहता त्या घराच्या कर्जाच्या व्याजातून झालेला तोटा नवीन करप्रणालीत वजा होत नाही (कलम 202(2)(b)). तुमचा तोटा तसा असेल, तर नवीन करप्रणालीचा कर इथे दाखवल्यापेक्षा जास्त असेल.",
    "Empty months, co-owners or unpaid rent":
        "रिकामे महिने, सह-मालक किंवा न मिळालेले भाडे",
    "Also a rent below the market":
        "बाजारापेक्षा कमी भाडेही",
    "Earlier interest or loss":
        "आधीचे व्याज किंवा तोटा",
    "Before it was finished":
        "घर पूर्ण होण्यापूर्वीचे",
    "Matters above ₹50,000 a month":
        "महिन्याला ₹50,000 पेक्षा जास्त असेल तर महत्त्वाचे",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "आधीचा तोटा कुठून आला ते पाहा. तुम्ही स्वतः राहता त्या घराच्या कर्जाच्या व्याजातून झालेला तोटा नवीन करप्रणालीत वजा होत नाही (कलम 202(2)(b)). तुमचा तोटा तसा असेल, तर नवीन करप्रणालीचा कर इथे दाखवल्यापेक्षा जास्त असेल.",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>आणखी एक अर्थ.</b> भाडे “अशा रिकामे राहण्यामुळे” कमी असेल तेव्हा कलम 21(2) हा दिलासा देते. रिकामे महिने नसते तरी तुमचे भाडे $1 पेक्षा कमीच असते, म्हणून अधिकारी म्हणू शकतो की रिकामे राहणे हे कारण नाही, आणि $2 हे वार्षिक मूल्य धरू शकतो. हे पान तुम्हाला मिळालेले भाडे घेते; $3रिकामे घर आणि न मिळालेल्या भाड्याची तपासणी</a> दोन्ही दाखवते."),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "आणखी एक अर्थ. भाडे “अशा रिकामे राहण्यामुळे” कमी असेल तेव्हा कलम 21(2) हा दिलासा देते. रिकामे महिने नसते तरी तुमचे भाडे $1 पेक्षा कमीच असते, म्हणून अधिकारी म्हणू शकतो की रिकामे राहणे हे कारण नाही, आणि $2 हे वार्षिक मूल्य धरू शकतो. हे पान तुम्हाला मिळालेले भाडे घेते; रिकामे घर आणि न मिळालेल्या भाड्याची तपासणी दोन्ही दाखवते."),
]
