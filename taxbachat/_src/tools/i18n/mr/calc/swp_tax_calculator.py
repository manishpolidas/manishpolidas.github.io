"""Marathi page mr/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "लाख")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP कर कॅल्क्युलेटर",
    title=f"SWP कर कॅल्क्युलेटर: फंडातून दरमहा काढलेल्या पैशांवर कर | {C.SITE_NAME}",
    desc="म्युच्युअल फंडातून दरमहा पैसे काढण्यावर (SWP) फक्त नफ्यावर कर लागतो. प्रत्येक वर्षाचा नफा, कर आणि हातात उरलेले पैसे "
         "पाहा, FD शी तुलनेसह.",
    blurb="SWP च्या प्रत्येक रकमेतील नफा, अल्पकालीन किंवा दीर्घकालीन, कर आणि दरवर्षी हातात उरलेले पैसे, FD शी तुलनेसह.",
    h1="SWP कर कॅल्क्युलेटर",
    lede="सिस्टिमॅटिक विड्रॉवल प्लॅनमध्ये (SWP) काढलेल्या संपूर्ण रकमेवर नाही, फक्त तिच्यातील नफ्यावर कर लागतो. गुंतवलेली रक्कम, दरमहा "
         "काढायची रक्कम आणि अंदाजे परतावा भरा, आणि वर्षागणिक नफा, कर आणि हातात आलेले पैसे पाहा, प्लॅन संपेपर्यंत किंवा पैसे संपेपर्यंत"
         ".",
    small=f"परतावा तुमचा अंदाज आहे. खऱ्या फंडाचा NAV रोज बदलतो, म्हणून प्रत्येक काढलेल्या रकमेचा नफा आणि कर वेगळा असेल. {Y} नंतरची वर्षे "
          f"{Y} च्या दरांनुसार मोजली आहेत, आणि तुमचे इतर उत्पन्न दरवर्षी सारखेच धरले आहे. एक्झिट लोड आणि STT धरलेले नाहीत. " + SHORT,
    secs=[("SWP वर कर कसा लागतो", [
        "प्रत्येक वेळी पैसे काढणे म्हणजे एक विक्री (redemption): तुम्हाला पैसे देण्यासाठी फंड त्या दिवसाच्या NAV वर आवश्यक युनिट्स विकतो. युनिट्स × NAV "
        "= तुम्हाला मिळालेली रक्कम.",
        "सर्वात जुनी युनिट्स आधी विकली जातात, म्हणजे जी आधी खरेदी केली, ती आधी विकली (आयकर कायदा, 2025 चे कलम 67(7)(c)). SIP मध्ये प्रत्येक "
        "हप्ता एक वेगळी खेप आहे.",
        "प्रत्येक वेळी विकलेल्या युनिट्सची खरेदी किंमत म्हणजे तुमचेच परत येणारे पैसे; त्यावर कर नाही. फक्त उरलेला भाग भांडवली नफा "
        "(capital gain) आहे.",
        "इक्विटी-केंद्रित फंड: 12 महिन्यांपेक्षा जास्त ठेवलेली युनिट्स दीर्घकालीन. इतर हायब्रिड फंड: 24 महिन्यांपेक्षा जास्त. 1 एप्रिल 2023 "
        "पासून खरेदी केलेली डेट फंड युनिट्स: कितीही काळ ठेवली तरी अल्पकालीन (कलम 76).",
        f"वर्षाचा सर्व नफा एकत्र करून तुमच्या इतर उत्पन्नाच्या वर कर लागतो: इक्विटी फंडांवर अल्पकालीन नफा {_ST}, दीर्घकालीन नफा वर्षाला "
        f"{_EX} पेक्षा जास्त रकमेवर {_LT}; इतर हायब्रिड फंडांवर तुमचा स्लॅब दर किंवा {_LT}; डेट फंडांवर तुमचा स्लॅब दर."]),
          ("SWP वर कर कमी का लागू शकतो", [
        "सुरुवातीला काढलेल्या रकमेत बहुतेक तुमचेच पैसे असतात: युनिट्स कमी वाढली असतील तर प्रत्येक वेळी काढलेल्या रकमेचा मोठा भाग विकलेल्या युनिट्सची "
        "खरेदी किंमत असतो, ज्यावर कर नाही.",
        f"{_EX} ची मर्यादा वर्षभराची आहे: इक्विटी फंड आणि सूचीबद्ध शेअर्सवरील दीर्घकालीन नफा, एकत्र, वर्षाला {_EX} पर्यंत करमुक्त आहे. "
        "12 वेळा वाटून काढलेला लहान SWP याच्या आत राहू शकतो.",
        "FD चे संपूर्ण व्याज दरवर्षी तुमच्या स्लॅब दराने करपात्र आहे, तुम्ही काढा किंवा नका काढू. SWP मध्ये फक्त काढलेल्या रकमेतील नफ्यावर कर लागतो.",
        f"इक्विटी फंडांचे पहिले 12 महिने महाग पडतात: 12 महिने किंवा कमी ठेवलेल्या युनिट्सच्या नफ्यावर {_ST} कर. गुंतवणुकीनंतर 12 महिन्यांनी SWP सुरू केल्याने "
        "हे टळते."]),
          ("यात काय धरलेले नाही", [
        "खरा NAV रोज बदलतो; इथे परतावा तुमचा अंदाज आहे आणि दरवर्षी सारखा.",
        f"{Y} नंतरचे कर नियम अजून माहीत नाहीत; नंतरची वर्षे {Y} च्या स्लॅब आणि दरांनुसार मोजली आहेत.",
        "एक्झिट लोड, STT आणि मुद्रांक शुल्क, आणि मागील वर्षांतून पुढे आणलेला तोटा.",
        "1 फेब्रुवारी 2018 पूर्वी खरेदी केलेली युनिट्स (31 जानेवारी 2018 च्या मूल्याचा नियम), आणि 1 एप्रिल 2023 पूर्वी खरेदी केलेली, दीर्घकाळ ठेवलेली "
        "डेट युनिट्स: यांसाठी इंग्रजी पानावरील म्युच्युअल फंड कर कॅल्क्युलेटर पाहा.",
        "TDS: रहिवाशाच्या विक्रीवर फंड हाउस कर कापत नाही; अनिवासीच्या (non-resident) विक्रीवर उगमस्थानी कर कापला जातो."])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: व्याज दरमहा तुम्ही भरलेल्या दराने जमा होते आणि दरवर्षी तुमच्या स्लॅब दराने करपात्र आहे; TDS धरलेला नाही.",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "तुमची गुंतवणूक", "Amount you invested": "तुम्ही किती गुंतवले",
    "The total you put in, in rupees": "तुम्ही गुंतवलेली एकूण रक्कम, रुपयांत",
    "How you put it in": "कसे गुंतवले", "All at once": "एकरकमी", "Monthly SIP": "दरमहा SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP मध्ये रक्कम दरमहा समान हप्त्यांत वाटली जाते",
    "Invested on": "गुंतवणुकीची तारीख", "For a SIP, the date of the first instalment": "SIP साठी, पहिल्या हप्त्याची तारीख",
    "SIP instalments": "SIP चे हप्ते", "Only for a SIP: how many months it ran (1 to 120)": "फक्त SIP साठी: किती महिने चालली (1 ते 120)",
    "Type of fund": "फंडाचा प्रकार",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "फंडाची फॅक्टशीट पाहा: कायदा फंडाच्या नावावरून नाही, त्यात ठेवलेल्या गोष्टींवरून चालतो",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "इक्विटी-केंद्रित फंड: 65% किंवा जास्त भारतीय शेअर्समध्ये (इक्विटी, इंडेक्स, अॅग्रेसिव्ह हायब्रिड)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "डेट फंड: 65% पेक्षा जास्त डेट आणि मनी मार्केटमध्ये (निर्दिष्ट म्युच्युअल फंड, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "इतर हायब्रिड: 65% पेक्षा कमी भारतीय शेअर्समध्ये आणि 65% पेक्षा जास्त डेटमध्ये नाही",
    "The withdrawals": "पैसे काढणे", "First withdrawal on": "पहिल्यांदा पैसे काढण्याची तारीख",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "त्यानंतर दरमहा त्याच दिवशी पैसे काढले जातात. रिकामे ठेवल्यास पुढच्या महिन्याची 1 तारीख.",
    "Monthly withdrawal": "दरमहा काढायची रक्कम", "₹ taken out each month": "दरमहा काढलेले ₹",
    "For how many years": "किती वर्षे", "Up to 40": "40 पर्यंत",
    "Assumed return a year, %": "अंदाजे वार्षिक परतावा, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "हा अंदाज आहे, भविष्यवाणी नाही: फंडाचे मूल्य कमी-जास्त होते. 0 चालेल; 50 पेक्षा जास्त 50 च धरले जाते.",
    "Compare with a fixed deposit": "मुदत ठेवीशी (FD) तुलना करा", "FD interest rate, % a year": "FD चा व्याजदर, % वार्षिक",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "पहिल्यांदा पैसे काढण्याच्या तारखेला फंडाचे मूल्य FD मध्ये, दरमहा तितकीच रक्कम काढून",
    "Your SWP, year by year": "तुमचा SWP, वर्षागणिक",
    "Tax on a one-off redemption": "एकरकमी विक्रीवर (redemption) कर",
    "FD, debt fund or arbitrage fund after tax": "करानंतर FD, डेट फंड किंवा आर्बिट्राज फंड",
    "Advance tax on the gains": "नफ्यावरील आगाऊ कर",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "गुंतवलेली रक्कम भरा.",
    "Add the date you invested (for a SIP, the first instalment).": "गुंतवणुकीची तारीख भरा (SIP साठी, पहिल्या हप्त्याची).",
    "Enter the monthly withdrawal.": "दरमहा काढायची रक्कम भरा.",
    "Enter for how many years you will withdraw.": "किती वर्षे पैसे काढणार, ते भरा.",
    "Enter how many monthly SIP instalments you made.": "SIP चे किती मासिक हप्ते भरले, ते भरा.",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 फेब्रुवारी 2018 पूर्वीची खरेदी इथे धरलेली नाही: तिला 31 जानेवारी 2018 च्या मूल्याचा नियम लागू होतो. त्या युनिट्ससाठी म्युच्युअल फंड "
        "कर कॅल्क्युलेटर वापरा.",
    "The first withdrawal must come after the date you invested.": "पहिल्यांदा पैसे काढणे गुंतवणुकीच्या तारखेनंतर असले पाहिजे.",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "पहिल्यांदा पैसे काढणे 23 जुलै 2024 पूर्वी आहे, जेव्हा भांडवली नफ्याचे आजचे दर सुरू झाले. हा कॅल्क्युलेटर त्या तारखेपासून काढलेल्या पैशांसाठी आहे.",
    "<em>No tax</em> on these withdrawals": "या काढलेल्या रकमांवर <em>कोणताही कर नाही</em>",
    "No tax on these withdrawals": "या काढलेल्या रकमांवर कोणताही कर नाही",
    "SWP from the fund: tax": "फंडातून SWP: कर", "Taken out": "काढले", "Left at the end": "शेवटी उरलेले",
    "Tax on interest": "व्याजावरील कर",
    "Withdrawals made": "किती वेळा पैसे काढले", "Total withdrawn": "एकूण काढलेली रक्कम", "Of which your money back": "यापैकी तुमचेच परत आलेले पैसे",
    "Of which gain": "यापैकी नफा", "Short-term gains, all years": "अल्पकालीन नफा, सर्व वर्षे", "Long-term gains, all years": "दीर्घकालीन नफा, सर्व वर्षे",
    "Tax, all years": "कर, सर्व वर्षे", "In hand after tax": "करानंतर हातात", "Left in the fund at the end": "शेवटी फंडात उरलेले",
    "Withdrawn": "काढले", "Your money back": "तुमचे पैसे परत", "Short-term gain": "अल्पकालीन नफा", "Long-term gain": "दीर्घकालीन नफा",
    "FD: tax on interest": "FD: व्याजावरील कर",
    "NAV path": "NAV ची वाटचाल", "Units bought": "खरेदी केलेली युनिट्स", "Value on the first withdrawal date": "पहिल्यांदा पैसे काढण्याच्या तारखेला मूल्य",
    "Withdrawals": "पैसे काढणे", "Less your money back": "वजा: तुमचे परत आलेले पैसे", "What the units sold cost": "विकलेल्या युनिट्सची खरेदी किंमत",
    "Gains": "नफा",
    "Extra tax on these gains on top of your other income, cess included": "तुमच्या इतर उत्पन्नाच्या वर या नफ्यावरील जादा कर, उपकरासह (cess)",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% परताव्यावर कोणताही नफा नाही: प्रत्येक वेळी काढलेले पैसे तुमचेच परत येणारे पैसे आहेत, म्हणून कोणताही कर नाही.",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 एप्रिल 2023 पासून खरेदी केलेल्या डेट फंड युनिट्सवर</b>, कितीही काळ ठेवली तरी, तुमच्या स्लॅब दराने कर लागतो (आयकर कायदा, 2025 चे कलम 76).",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat कडून: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "तुम्ही काढलेल्या पैशांवर कर: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "तुम्ही $2 वेळा मिळून एकूण $1 काढता; यात $3 तुमचेच परत आलेले पैसे आहेत आणि $4 नफा आहे."),
    (r"^The tax is " + RATE + r" of what you take out\.$", "कर तुम्ही काढलेल्या रकमेच्या $1 आहे."),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 रोजीच्या काढणीनंतर पैसे संपतात."),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 रोजीच्या शेवटच्या काढणीनंतर फंडात सुमारे $2 उरतात."),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 महिना)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 महिने)"),
    (r"^FD at " + RATE + r": tax$", "$1 वर FD: कर"),
    (r"^(\d+) \(money runs out\)$", "$1 (पैसे संपले)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 वेळा काढलेल्या पैशांत 12 महिने किंवा कमी ठेवलेली युनिट्स विकली जातात</b>, ज्यांवर $2 कर लागतो. 12 महिन्यांपेक्षा जास्त ठेवलेली युनिट्स दीर्घकालीन आहेत."),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 वेळा काढलेल्या पैशांत 24 महिने किंवा कमी ठेवलेली युनिट्स विकली जातात</b>, ज्यांवर तुमच्या स्लॅब दराने कर लागतो. जास्त काळ ठेवल्यास नफ्यावर $2 कर."),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "इक्विटी फंड आणि सूचीबद्ध शेअर्सवरील दीर्घकालीन नफा, एकत्र, वर्षाला $1 पर्यंत करमुक्त आहे. त्याच वर्षी विकलेल्या शेअर्सचा किंवा इतर फंडांचा नफाही याच मर्यादेत धरला जातो."),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>इथे FD वर कर कमी आहे.</b> FD चे व्याज स्लॅब दराने करपात्र आहे, जिथे मूळ सूट आणि सूट (rebate; कलम 156, आधी 87A) तो संपवू शकतात; "
     "नवीन करप्रणालीत सूट फक्त स्लॅब दराच्या करापर्यंत आहे (कलम 156(3)), म्हणून ती $1 आणि $2 दराच्या नफ्यावरील कराला लागू होत नाही."),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "पैसे काढणे $1 वर्षांपर्यंत मोजले आहे, जितके हा कॅल्क्युलेटर मोजतो."),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "वर्षाला $1% पेक्षा जास्त परतावा वास्तववादी नाही; $2% घेतला आहे."),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 हप्त्यांपर्यंतची SIP मोजली जाते; $2 घेतले आहेत."),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "पहिल्यांदा पैसे काढण्याची तारीख दिली नाही: $1 घेतली आहे."),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "पहिल्यांदा पैसे काढणे SIP च्या शेवटच्या हप्त्यानंतर ($1) असले पाहिजे."),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 रोजी प्रति युनिट $1 पासून सुरू, दररोजच्या हिशोबाने वर्षाला $3 वाढतो"),
    (r"^All on " + _SD + r"$", "सर्व $1 रोजी"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 चे $1 हप्ते, $3 पासून दरमहा एक"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 वेळा पैसे काढले, प्रत्येकी $2 पर्यंत, सर्वात जुनी युनिट्स आधी विकली"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "अल्पकालीन $1, दीर्घकालीन $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 चा कर"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 च्या स्लॅब आणि दरांनुसार. तुमच्या इतर उत्पन्नाच्या वर या नफ्यावरील जादा कर, उपकरासह (cess)"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "परतावा तुमचा अंदाज आहे: खऱ्या फंडाचा NAV रोज बदलतो, म्हणून नफा आणि कर वेगळे असतील. $1 नंतरची वर्षे $2 च्या स्लॅब आणि दरांनुसार मोजली आहेत, "
     "आणि तुमचे इतर उत्पन्न दरवर्षी सारखेच धरले आहे.$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "माझा SWP: $1 काढले, 1 कर वर्षात $2 कर."),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "माझा SWP: $1 काढले, $3 कर वर्षांत $2 कर."),
]
