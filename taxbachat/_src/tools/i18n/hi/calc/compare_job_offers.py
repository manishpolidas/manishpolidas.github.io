"""Hindi page hi/compare-job-offers/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pay.py (offers_form, with ui.rep()), static/t/pay-offers.js with t/pay-core.js."""
import re

import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR

PAGE = dict(
    name="नौकरी के ऑफ़र की तुलना",
    title=f"नौकरी के ऑफ़र की तुलना हिन्दी में: कर के बाद कौन-सा ऑफ़र बेहतर, {Y} | {C.SITE_NAME}",
    desc="दो या तीन नौकरी के ऑफ़र साथ रखें और कर के बाद हर महीने और साल में हाथ में आने वाली रकम की तुलना करें।",
    blurb="दो या तीन ऑफ़र साथ-साथ: कर के बाद महीने और साल का इन-हैंड, परिवर्तनशील वेतन, जॉइनिंग बोनस, स्टॉक और सुविधाओं के साथ।",
    h1="नौकरी के ऑफ़र की तुलना",
    lede="दो या तीन ऑफ़र साथ रखें। कैलकुलेटर हर ऑफ़र से PF, पेशेवर कर और आयकर निकालता है, परिवर्तनशील वेतन (variable pay) को उतना गिनता है "
         "जितना आपको मिलने की उम्मीद है, और पहला साल, जिसमें जॉइनिंग बोनस हो सकता है, बाद के सालों से अलग दिखाता है। यह बेहतर ऑफ़र का नाम भी बताता है और वजह भी।",
    small="हर ऑफ़र उसी वेतन पर पूरा एक साल माना गया है, निवासी के लिए जिसकी और कोई आय नहीं, आपकी चुनी व्यवस्था में और मूल वेतन के एक ही हिस्से के साथ। "
          "परिवर्तनशील वेतन आपके डाले प्रतिशत पर गिना गया है। स्टॉक मिलने (vest) पर वेतन की तरह कर योग्य है और उसका मूल्य आपका अपना अनुमान है। "
          "सुविधाएँ आपके दिए मूल्य पर गिनी गई हैं। पहले साल में जॉइनिंग बोनस कर के बाद जोड़ा गया है, यह मानकर कि आप उसे रखने लायक समय तक टिकेंगे। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "हर ऑफ़र का अपना साल: तय वेतन और अपेक्षित परिवर्तनशील वेतन से इन-हैंड वैसे ही निकलता है जैसे इन-हैंड सैलरी कैलकुलेटर में: PF, राज्य का पेशेवर कर, "
        "पुरानी व्यवस्था में HRA, और स्लैब से कर।",
        "मिलने वाला स्टॉक और जॉइनिंग बोनस उस साल का वेतन हैं, इसलिए उन पर आपकी सबसे ऊँची स्लैब की दर लगती है। कैलकुलेटर उन्हें उस साल के बाक़ी वेतन के ऊपर जोड़कर कर निकालता है।",
        "कुल मूल्य = कर के बाद नक़द + कर के बाद स्टॉक + आपकी लिखी सुविधाएँ। बाद के सालों में जिस ऑफ़र का कुल ज़्यादा है, वह आगे है; पहला साल अलग दिखाया गया है।"]),
          ("कुल रकम के अलावा क्या देखें", [
        "कितना पक्का है: तय वेतन हर महीने आता है; परिवर्तनशील वेतन कंपनी और आप पर निर्भर है, और स्टॉक शेयर के भाव और आपके टिके रहने पर।",
        "वापसी की शर्त (clawback): जल्दी नौकरी छोड़ने पर जॉइनिंग बोनस अक्सर पूरा या कुछ हिस्सा लौटाना पड़ता है। उसे तभी गिनें जब आप रुकना चाहते हों।",
        "सिर्फ़ वेतन सीमा (wage ceiling) पर PF देने वाला नियोक्ता अभी ज़्यादा नक़द देता है और PF खाते में कम।",
        "शहर: किराया और पेशेवर कर शहर के साथ बदलते हैं, और पुरानी व्यवस्था में HRA छूट भी।"])])

def _s(rx, hi):
    """A sentence alone, or followed by more sentences (translated in turn)."""
    n = re.compile(rx).groups + 1
    return [("^" + rx + "$", hi), ("^" + rx + " (.+)$", hi + " $" + str(n))]


W = {}

E = {
    # compare-job-offers: the form (tools/pay.py offers_form)
    "Your offers": "आपके ऑफ़र",
    "Type each offer’s figures as a year. Leave out what an offer does not have.": "हर ऑफ़र के आँकड़े साल के हिसाब से डालें। जो चीज़ किसी ऑफ़र में नहीं है, उसे छोड़ दें।",
    "Offer": "ऑफ़र",
    "Company A": "कंपनी A", "Company B": "कंपनी B", "Company C": "कंपनी C",
    "Name": "नाम",
    "Company or role": "कंपनी या पद",
    "Fixed pay a year": "साल का तय वेतन",
    "The offer’s CTC without variable pay, including employer PF and gratuity": "परिवर्तनशील वेतन के बिना ऑफ़र का CTC, नियोक्ता के PF और ग्रेच्युटी समेत",
    "Variable pay a year, at target": "साल का परिवर्तनशील वेतन (variable pay), लक्ष्य पर",
    # round-108 H31: the folded boxes
    "Bonus or incentive. Counted in full unless you change that below": "बोनस या इंसेंटिव। नीचे न बदलें तो पूरा गिना जाता है",
    "Joining bonus, stock, benefits and PF": "जॉइनिंग बोनस, स्टॉक, सुविधाएँ और PF",
    "Also how much of the variable pay you expect": "परिवर्तनशील वेतन का कितना हिस्सा मिलेगा, यह भी यहीं",
    "Basic pay, and what the CTC includes": "मूल वेतन, और CTC में क्या शामिल है",
    "We take basic as 50%": "हम मूल वेतन 50% मानते हैं",
    "Share of variable pay you expect": "परिवर्तनशील वेतन का कितना हिस्सा मिलने की उम्मीद है",
    "A percentage. Blank means all of it": "प्रतिशत में। खाली छोड़ें तो पूरा",
    "Joining bonus": "जॉइनिंग बोनस",
    "Paid once, in your first year": "एक बार, पहले साल में मिलता है",
    "Months you must stay or repay it": "कितने महीने रुकना ज़रूरी है, वरना लौटाना पड़ेगा",
    "Zero if there is no clawback": "लौटाने की कोई शर्त (clawback) न हो तो शून्य",
    "Stock grants a year, as you value them": "साल के स्टॉक (stock grants), आपके आँके मूल्य पर",
    "What vests each year, at a value you believe, not the headline": "हर साल जो मिलता (vest) है, उस मूल्य पर जिस पर आपको भरोसा है, ऑफ़र में लिखे आँकड़े पर नहीं",
    "Benefits a year": "साल की सुविधाएँ",
    "Insurance, meal card, phone and similar: what they are worth to you": "बीमा, मील कार्ड, फ़ोन जैसी चीज़ें: आपके लिए इनकी जितनी क़ीमत है",
    "PF is worked on": "PF किस पर गिना जाता है",
    "Full basic pay": "पूरे मूल वेतन पर", "Wage ceiling only": "सिर्फ़ वेतन सीमा (wage ceiling) तक",
    "City, state and rent": "शहर, राज्य और किराया",
    "State": "राज्य",
    "For professional tax": "पेशेवर कर के लिए",
    "Rent you would pay a year": "साल भर में आप जितना किराया देंगे",
    "Matters only in the old regime": "सिर्फ़ पुरानी व्यवस्था में मायने रखता है",
    "Add a third offer": "तीसरा ऑफ़र जोड़ें",
    "How to compare": "तुलना कैसे करें",
    "The tax is worked in this regime": "कर इसी व्यवस्था में निकाला जाता है",
    "Basic pay as a share of fixed pay": "तय वेतन में मूल वेतन का हिस्सा",
    "A percentage. Blank means 50%": "प्रतिशत में। खाली छोड़ें तो 50%",
    "Fixed pay is a CTC that includes employer PF and gratuity": "तय वेतन ऐसा CTC है जिसमें नियोक्ता का PF और ग्रेच्युटी शामिल हैं",
    "Untick if the offer’s fixed pay is what you are paid and PF comes on top": "टिक हटाएँ, अगर ऑफ़र का तय वेतन वही है जो आपको मिलता है और PF उसके ऊपर से आता है",
    "Deductions in the old regime": "पुरानी व्यवस्था में कटौतियाँ",
    "Other 80C savings a year": "साल की बाक़ी 80C बचत",
    "Your own PF already counts. 80C is now section 123": "आपका अपना PF पहले से गिना गया है। 80C अब धारा 123 है",
    "Other deductions a year": "साल की दूसरी कटौतियाँ",
    "80D, home-loan interest, NPS 80CCD(1B); now sections 126, 22 and 124": "80D, होम लोन का ब्याज, NPS 80CCD(1B); अब धारा 126, 22 और 124",
    # compare-job-offers: what static/t/pay-offers.js writes
    "Enter the fixed pay of two offers to compare them.": "तुलना के लिए दो ऑफ़र का तय वेतन डालें।",
    "Enter the fixed pay of at least two offers.": "कम से कम दो ऑफ़र का तय वेतन डालें।",
    "Fill in a second offer with its fixed pay to compare.": "तुलना के लिए दूसरे ऑफ़र का तय वेतन भी डालें।",
    "The offers are about equal": "दोनों ऑफ़र लगभग बराबर हैं",
    "Fixed pay in hand a month": "हर महीने हाथ में तय वेतन",
    "Cash a year, later years": "साल का नक़द, बाद के साल",
    "Cash a year, first year": "साल का नक़द, पहला साल",
    "Stock after tax a year": "कर के बाद साल का स्टॉक",
    "Total value a year": "साल का कुल मूल्य",
    "Fixed pay a year (CTC)": "साल का तय वेतन (CTC)",
    "Variable pay at target": "लक्ष्य पर परिवर्तनशील वेतन",
    "Variable pay you expect": "अपेक्षित परिवर्तनशील वेतन",
    "Cash in hand a month, with variable pay": "हर महीने हाथ में नक़द, परिवर्तनशील वेतन के साथ",
    "Cash in hand a year, later years": "साल में हाथ में नक़द, बाद के साल",
    "Joining bonus after tax": "कर के बाद जॉइनिंग बोनस",
    "none": "कुछ नहीं",
    "Cash in hand, first year": "हाथ में नक़द, पहला साल",
    "Total value a year, later years": "साल का कुल मूल्य, बाद के साल",
    "Total value, first year": "कुल मूल्य, पहला साल",
    "Joining bonus.": "जॉइनिंग बोनस।",
    "Cash after tax + stock after tax + benefits you listed. Joining bonus is counted only in the first year":
        "कर के बाद नक़द + कर के बाद स्टॉक + आपकी लिखी सुविधाएँ। जॉइनिंग बोनस सिर्फ़ पहले साल में गिना गया है",
    "Stock is taxed as salary when it vests; any later gain or loss on selling the shares is not counted. Variable pay is counted at the payout you typed.":
        "स्टॉक मिलने (vest) पर वेतन की तरह कर योग्य है; बाद में शेयर बेचने पर हुआ लाभ या नुक़सान नहीं गिना गया। परिवर्तनशील वेतन आपके डाले भुगतान पर गिना गया है।",
    "Benefits are worth what you say they are worth: insurance you would otherwise buy, meal cards, and so on. They are not taxed here.":
        "सुविधाओं की क़ीमत उतनी है जितनी आप बताते हैं: वह बीमा जो आप वैसे भी ख़रीदते, मील कार्ड वग़ैरह। यहाँ उन पर कर नहीं गिना गया।",
}

P = [
    # compare-job-offers: what static/t/pay-offers.js writes
    (r"^Offer (\d)$", "ऑफ़र $1"),
    (r"^Your offers, tax year (\d{4}-\d{2})$", "आपके ऑफ़र, कर वर्ष $1"),
    (r"^(.+?) wins by " + _EM + A + _EM2 + r" a year$", "$1 साल में $2$3$4 से आगे है"),
    (r"^Tax a year on salary, (new|old) regime$", "वेतन पर साल का कर, $1 व्यवस्था"),
    (r"^Value counts cash after tax, stock after tax and benefits, in the (new|old) regime\.$",
     "मूल्य में कर के बाद नक़द, कर के बाद स्टॉक और सुविधाएँ गिनी गई हैं, $1 व्यवस्था में।"),
    (r"^(.+?): " + A + r" a month in cash\. (.+)$", "$1: हर महीने $2 नक़द। $3"),
    (r"^(.+?) is worth " + A + r" a year more than (.+?) in later years: " + A + r" against " + A + r"\.$",
     "बाद के सालों में $1 की क़ीमत $3 से साल में $2 ज़्यादा है: $4 बनाम $5।"),
    (r"^Cash after tax is " + A + r" a year higher \(" + A + r" a month\)\.$", "कर के बाद नक़द साल में $1 ज़्यादा है (महीने में $2)।"),
    (r"^Cash after tax is " + A + r" a year lower \(" + A + r" a month\)\.$", "कर के बाद नक़द साल में $1 कम है (महीने में $2)।"),
    (r"^Stock after tax is " + A + r" a year higher, but its value is your own estimate and can fall\.$",
     "कर के बाद स्टॉक साल में $1 ज़्यादा है, पर उसका मूल्य आपका अपना अनुमान है और गिर सकता है।"),
    (r"^Stock after tax is " + A + r" a year lower, but its value is your own estimate and can fall\.$",
     "कर के बाद स्टॉक साल में $1 कम है, पर उसका मूल्य आपका अपना अनुमान है और गिर सकता है।"),
    (r"^Benefits are worth " + A + r" a year more\.$", "सुविधाओं की क़ीमत साल में $1 ज़्यादा है।"),
    (r"^Benefits are worth " + A + r" a year less\.$", "सुविधाओं की क़ीमत साल में $1 कम है।"),
    (r"^More of (.+?) depends on variable pay and stock: (\d+%) of its pay before tax, against (\d+%)\. Fixed pay in hand is " + A + r" a month against " + A + r"\.$",
     "$1 का ज़्यादा हिस्सा परिवर्तनशील वेतन और स्टॉक पर टिका है: कर से पहले उसके वेतन का $2, जबकि दूसरे का $3। हाथ में तय वेतन महीने में $4 है, जबकि दूसरे का $5।"),
    (r"^The other offer pays more every month in fixed pay \(" + A + r" against " + A + r"\), so (.+?) only wins if you receive the variable pay and stock you expect\.$",
     "दूसरा ऑफ़र हर महीने ज़्यादा तय वेतन देता है ($1, जबकि $2), इसलिए $3 तभी आगे है जब आपको अपेक्षित परिवर्तनशील वेतन और स्टॉक सच में मिले।"),
    (r"^In the first year (.+?) is ahead by " + A + r" because of its joining bonus\.$", "पहले साल में जॉइनिंग बोनस की वजह से $1 $2 से आगे है।"),
    (r"^<b>Joining bonus\.</b> (.+)$", "<b>जॉइनिंग बोनस।</b> $1"),
    (r"^(.+?): you repay " + A + r" if you leave within ([\d.]+) months; (.+)$", "$1: $3 महीने के अंदर छोड़ने पर आपको $2 लौटाने होंगे; $4"),
    (r"^<b>PF\.</b> (.+)$", "<b>PF।</b> $1"),
    (r"^(.+?) pays? PF on the wage ceiling only, which puts more cash in hand and less into your PF account\. The money in your PF account is not counted here\.$",
     "$1 PF सिर्फ़ वेतन सीमा (wage ceiling) पर देता है, जिससे हाथ में ज़्यादा नक़द आता है और PF खाते में कम जाता है। PF खाते का पैसा यहाँ नहीं गिना गया है।"),
    (r"^(.+?): stock$", "$1: स्टॉक"),
    (r"^(.+?): joining bonus$", "$1: जॉइनिंग बोनस"),
    (r"^Fixed pay " + A + r" \+ variable " + A + r" at ([\d.]+%): taxable fixed pay " + A + r", your PF " + A + r", professional tax " + A + r", tax " + A + r"$",
     "तय वेतन $1 + परिवर्तनशील $2, $3 पर: कर योग्य तय वेतन $4, आपका PF $5, पेशेवर कर $6, कर $7"),
    (r"^Fixed pay " + A + r" \+ variable " + A + r" at ([\d.]+%): taxable fixed pay " + A + r", your PF " + A + r", tax " + A + r"$",
     "तय वेतन $1 + परिवर्तनशील $2, $3 पर: कर योग्य तय वेतन $4, आपका PF $5, कर $6"),
    (r"^Fixed pay " + A + r": taxable fixed pay " + A + r", your PF " + A + r", professional tax " + A + r", tax " + A + r"$",
     "तय वेतन $1: कर योग्य तय वेतन $2, आपका PF $3, पेशेवर कर $4, कर $5"),
    (r"^Fixed pay " + A + r": taxable fixed pay " + A + r", your PF " + A + r", tax " + A + r"$", "तय वेतन $1: कर योग्य तय वेतन $2, आपका PF $3, कर $4"),
    (r"^Taxed as salary when it vests, at your slab: tax on it " + A + r"$", "मिलने (vest) पर आपकी स्लैब दर से वेतन की तरह कर: इस पर कर $1"),
    (r"^Comparing job offers: (.+?) is worth " + A + r" a year more after tax\.$", "नौकरी के ऑफ़र की तुलना: कर के बाद $1 की क़ीमत साल में $2 ज़्यादा है।"),
    (r"^(.+?): ((?:Enter your CTC to start|After employer PF, gratuity|Basic pay of ).+)$", "$1: $2"),
]
P += _s(r"(.+?): you repay " + A + r" if you leave within ([\d.]+) months\. The first-year figures assume you stay\.",
        "$1: $3 महीने के अंदर छोड़ने पर आपको $2 लौटाने होंगे। पहले साल के आँकड़े यह मानते हैं कि आप टिके रहते हैं।")
