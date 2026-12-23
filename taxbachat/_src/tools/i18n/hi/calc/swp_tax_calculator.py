"""Hindi page hi/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "लाख")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP कर कैलकुलेटर",
    title=f"SWP कर कैलकुलेटर: फ़ंड से हर महीने की निकासी पर कर | {C.SITE_NAME}",
    desc="म्यूचुअल फ़ंड से हर महीने की निकासी (SWP) में सिर्फ़ लाभ पर कर लगता है। हर साल का लाभ, कर और हाथ में बचा पैसा "
         "देखें, FD से तुलना के साथ।",
    blurb="SWP की हर निकासी में लाभ, अल्पकालिक या दीर्घकालिक, कर और हर साल हाथ में बचा पैसा, FD से तुलना के साथ।",
    h1="SWP कर कैलकुलेटर",
    lede="सिस्टमैटिक विदड्रॉल प्लान (SWP) में पूरी निकासी पर नहीं, सिर्फ़ उसके अंदर के लाभ पर कर लगता है। लगाई रकम, हर महीने की "
         "निकासी और एक अनुमानित रिटर्न डालें, और साल-दर-साल लाभ, कर और हाथ में आया पैसा देखें, प्लान ख़त्म होने या पैसा ख़त्म "
         "होने तक।",
    small=f"रिटर्न आपका अनुमान है। असली फ़ंड का NAV हर दिन बदलता है, इसलिए हर निकासी का लाभ और कर अलग होगा। {Y} के बाद के साल "
          f"{Y} की दरों पर गिने गए हैं, और आपकी दूसरी आय हर साल एक जैसी मानी गई है। एग्ज़िट लोड और STT शामिल नहीं हैं। " + SHORT,
    secs=[("SWP पर कर कैसे लगता है", [
        "हर निकासी एक बिक्री (redemption) है: आपको पैसा देने के लिए फ़ंड उस दिन के NAV पर ज़रूरी यूनिटें बेचता है। यूनिटें × NAV "
        "= आपको मिली रकम।",
        "सबसे पुरानी यूनिटें पहले बिकती हैं, यानी जो पहले ख़रीदी, वह पहले बिकी (आयकर अधिनियम, 2025 की धारा 67(7)(c))। SIP में हर "
        "किस्त एक अलग खेप है।",
        "हर निकासी में बिकी यूनिटों की लागत आपका अपना पैसा है जो लौट रहा है; उस पर कर नहीं। सिर्फ़ बाक़ी हिस्सा पूँजीगत लाभ "
        "(capital gain) है।",
        "इक्विटी-उन्मुख फ़ंड: 12 महीने से ज़्यादा रखी यूनिटें दीर्घकालिक। दूसरे हाइब्रिड फ़ंड: 24 महीने से ज़्यादा। 1 अप्रैल 2023 "
        "से ख़रीदी डेट फ़ंड यूनिटें: कितने भी समय रखें, अल्पकालिक (धारा 76)।",
        f"साल के सारे लाभ जोड़कर आपकी दूसरी आय के ऊपर कर लगता है: इक्विटी फ़ंड पर अल्पकालिक लाभ {_ST}, दीर्घकालिक लाभ साल में "
        f"{_EX} से ऊपर {_LT}; दूसरे हाइब्रिड फ़ंड पर आपकी स्लैब दर या {_LT}; डेट फ़ंड पर आपकी स्लैब दर।"]),
          ("SWP पर कर कम क्यों लग सकता है", [
        "शुरू की निकासियों में ज़्यादातर आपका अपना पैसा होता है: यूनिटें कम बढ़ी हों तो हर निकासी का बड़ा हिस्सा बिकी यूनिटों की "
        "लागत है, जिस पर कर नहीं।",
        f"{_EX} की सीमा साल भर की है: इक्विटी फ़ंड और सूचीबद्ध शेयरों पर दीर्घकालिक लाभ, मिलाकर, साल में {_EX} तक कर-मुक्त हैं। "
        "12 निकासियों में बँटकर एक छोटा SWP इसके भीतर रह सकता है।",
        "FD का पूरा ब्याज हर साल आपकी स्लैब दर पर कर योग्य है, आप निकालें या नहीं। SWP में सिर्फ़ निकाली रकम के लाभ पर कर लगता है।",
        f"इक्विटी फ़ंड के पहले 12 महीने महँगे हैं: 12 महीने या कम रखी यूनिटों के लाभ पर {_ST} कर। निवेश के 12 महीने बाद SWP शुरू करने "
        "से यह बचता है।"]),
          ("इसमें क्या शामिल नहीं", [
        "असली NAV हर दिन बदलता है; यहाँ रिटर्न आपका अनुमान है और हर साल एक जैसा।",
        f"{Y} के बाद के कर नियम अभी पता नहीं; बाद के साल {Y} की स्लैब और दरों पर गिने गए हैं।",
        "एग्ज़िट लोड, STT और स्टांप शुल्क, और पिछले सालों से आगे लाया गया घाटा।",
        "1 फ़रवरी 2018 से पहले ख़रीदी यूनिटें (31 जनवरी 2018 के मूल्य का नियम), और 1 अप्रैल 2023 से पहले ख़रीदी, दीर्घकालिक रखी "
        "डेट यूनिटें: इनके लिए अंग्रेज़ी पन्ने का म्यूचुअल फ़ंड कर कैलकुलेटर देखें।",
        "TDS: निवासी की बिक्री पर फ़ंड हाउस कर नहीं काटता; अनिवासी (non-resident) की बिक्री पर स्रोत पर कर कटता है।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: ब्याज हर महीने आपकी डाली दर पर जुड़ता है और हर साल आपकी स्लैब दर पर कर योग्य है; TDS शामिल नहीं।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "आपका निवेश", "Amount you invested": "आपने कितना लगाया",
    "The total you put in, in rupees": "आपकी लगाई कुल रकम, रुपयों में",
    "How you put it in": "कैसे लगाया", "All at once": "एक साथ", "Monthly SIP": "हर महीने SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP में रकम हर महीने की बराबर किस्तों में बँटती है",
    "Invested on": "निवेश की तारीख़", "For a SIP, the date of the first instalment": "SIP के लिए, पहली किस्त की तारीख़",
    "SIP instalments": "SIP की किस्तें", "Only for a SIP: how many months it ran (1 to 120)": "सिर्फ़ SIP के लिए: कितने महीने चली (1 से 120)",
    "Type of fund": "फ़ंड की किस्म",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "फ़ंड की फ़ैक्टशीट देखें: क़ानून फ़ंड के नाम से नहीं, उसमें रखी चीज़ों से चलता है",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "इक्विटी-उन्मुख फ़ंड: 65% या ज़्यादा भारतीय शेयरों में (इक्विटी, इंडेक्स, एग्रेसिव हाइब्रिड)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "डेट फ़ंड: 65% से ज़्यादा डेट और मनी मार्केट में (निर्दिष्ट म्यूचुअल फ़ंड, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "दूसरा हाइब्रिड: 65% से कम भारतीय शेयरों में और 65% से ज़्यादा डेट में नहीं",
    "The withdrawals": "निकासी", "First withdrawal on": "पहली निकासी की तारीख़",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "उसके बाद हर महीने उसी दिन निकासी होती है। खाली छोड़ें तो अगले महीने की 1 तारीख़।",
    "Monthly withdrawal": "हर महीने की निकासी", "₹ taken out each month": "हर महीने निकाले गए ₹",
    "For how many years": "कितने साल तक", "Up to 40": "40 तक",
    "Assumed return a year, %": "अनुमानित सालाना रिटर्न, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "यह अनुमान है, भविष्यवाणी नहीं: फ़ंड का मूल्य घटता-बढ़ता है। 0 चल सकता है; 50 से ऊपर 50 ही माना जाता है।",
    "Compare with a fixed deposit": "फ़िक्स्ड डिपॉज़िट (FD) से तुलना करें", "FD interest rate, % a year": "FD की ब्याज दर, % सालाना",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "पहली निकासी की तारीख़ पर फ़ंड का मूल्य FD में, हर महीने उतनी ही निकासी के साथ",
    "Your SWP, year by year": "आपका SWP, साल-दर-साल",
    "Tax on a one-off redemption": "एक बार की बिक्री (redemption) पर कर",
    "FD, debt fund or arbitrage fund after tax": "कर के बाद FD, डेट फ़ंड या आर्बिट्राज फ़ंड",
    "Advance tax on the gains": "लाभ पर अग्रिम कर",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "लगाई गई रकम डालें।",
    "Add the date you invested (for a SIP, the first instalment).": "निवेश की तारीख़ डालें (SIP के लिए, पहली किस्त की)।",
    "Enter the monthly withdrawal.": "हर महीने की निकासी डालें।",
    "Enter for how many years you will withdraw.": "कितने साल तक निकासी करेंगे, यह डालें।",
    "Enter how many monthly SIP instalments you made.": "SIP की कितनी मासिक किस्तें भरीं, यह डालें।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 फ़रवरी 2018 से पहले की ख़रीद यहाँ शामिल नहीं: उन पर 31 जनवरी 2018 के मूल्य का नियम लगता है। उन यूनिटों के लिए म्यूचुअल फ़ंड "
        "कर कैलकुलेटर इस्तेमाल करें।",
    "The first withdrawal must come after the date you invested.": "पहली निकासी निवेश की तारीख़ के बाद होनी चाहिए।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "पहली निकासी 23 जुलाई 2024 से पहले है, जब पूँजीगत लाभ की आज की दरें शुरू हुईं। यह कैलकुलेटर उस तारीख़ से की गई निकासी के लिए है।",
    "<em>No tax</em> on these withdrawals": "इन निकासियों पर <em>कोई कर नहीं</em>",
    "No tax on these withdrawals": "इन निकासियों पर कोई कर नहीं",
    "SWP from the fund: tax": "फ़ंड से SWP: कर", "Taken out": "निकाला", "Left at the end": "आख़िर में बचा",
    "Tax on interest": "ब्याज पर कर",
    "Withdrawals made": "कितनी बार निकासी हुई", "Total withdrawn": "कुल निकासी", "Of which your money back": "इसमें आपका अपना पैसा वापस",
    "Of which gain": "इसमें लाभ", "Short-term gains, all years": "अल्पकालिक लाभ, सभी साल", "Long-term gains, all years": "दीर्घकालिक लाभ, सभी साल",
    "Tax, all years": "कर, सभी साल", "In hand after tax": "कर के बाद हाथ में", "Left in the fund at the end": "आख़िर में फ़ंड में बचा",
    "Withdrawn": "निकाला", "Your money back": "आपका पैसा वापस", "Short-term gain": "अल्पकालिक लाभ", "Long-term gain": "दीर्घकालिक लाभ",
    "FD: tax on interest": "FD: ब्याज पर कर",
    "NAV path": "NAV की चाल", "Units bought": "ख़रीदी यूनिटें", "Value on the first withdrawal date": "पहली निकासी की तारीख़ पर मूल्य",
    "Withdrawals": "निकासी", "Less your money back": "घटा: आपका पैसा वापस", "What the units sold cost": "बिकी यूनिटों की लागत",
    "Gains": "लाभ",
    "Extra tax on these gains on top of your other income, cess included": "आपकी दूसरी आय के ऊपर इन लाभों पर अतिरिक्त कर, उपकर (cess) समेत",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% रिटर्न पर कोई लाभ नहीं: हर निकासी आपका अपना पैसा है जो लौट रहा है, इसलिए कोई कर नहीं।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 अप्रैल 2023 से ख़रीदी डेट फ़ंड यूनिटों</b> पर, कितने भी समय रखें, आपकी स्लैब दर से कर लगता है (आयकर अधिनियम, 2025 की धारा 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat से: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "आपकी निकासी पर कर: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "आप $2 बार में कुल $1 निकालते हैं; इसमें $3 आपका अपना पैसा वापस है और $4 लाभ है।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "कर आपकी निकाली रकम का $1 है।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 की निकासी के साथ पैसा ख़त्म हो जाता है।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 की आख़िरी निकासी के बाद फ़ंड में लगभग $2 बचता है।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 महीना)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 महीने)"),
    (r"^FD at " + RATE + r": tax$", "$1 पर FD: कर"),
    (r"^(\d+) \(money runs out\)$", "$1 (पैसा ख़त्म)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 बार की निकासी में 12 महीने या कम रखी यूनिटें बिकती हैं</b>, जिन पर $2 कर लगता है। 12 महीने से ज़्यादा रखी यूनिटें दीर्घकालिक हैं।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 बार की निकासी में 24 महीने या कम रखी यूनिटें बिकती हैं</b>, जिन पर आपकी स्लैब दर से कर लगता है। ज़्यादा समय रखें तो लाभ पर $2 कर।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "इक्विटी फ़ंड और सूचीबद्ध शेयरों पर दीर्घकालिक लाभ, मिलाकर, साल में $1 तक कर-मुक्त हैं। उसी साल बेचे गए शेयरों या दूसरे फ़ंड के लाभ भी इसी सीमा में गिने जाते हैं।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>यहाँ FD पर कर कम है।</b> FD का ब्याज स्लैब दरों पर कर योग्य है, जहाँ मूल छूट और छूट (rebate; धारा 156, पहले 87A) उसे ख़त्म कर सकती हैं; "
     "नई व्यवस्था में छूट सिर्फ़ स्लैब दरों वाले कर तक है (धारा 156(3)), इसलिए यह $1 और $2 वाले लाभ के कर पर नहीं लगती।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "निकासी $1 साल तक गिनी गई है, जितना यह कैलकुलेटर गिनता है।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "साल में $1% से ज़्यादा रिटर्न वास्तविक नहीं; $2% लिया गया है।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 किस्तों तक की SIP गिनी जाती है; $2 ली गई हैं।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "पहली निकासी की तारीख़ नहीं दी: $1 ली गई है।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "पहली निकासी SIP की आख़िरी किस्त ($1) के बाद होनी चाहिए।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 को $1 प्रति यूनिट से शुरू, हर दिन के हिसाब से साल में $3 बढ़ता है"),
    (r"^All on " + _SD + r"$", "सब $1 को"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 की $1 किस्तें, $3 से हर महीने एक"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 निकासी, हर एक $2 तक, सबसे पुरानी यूनिटें पहले बिकीं"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "अल्पकालिक $1, दीर्घकालिक $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 का कर"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 की स्लैब और दरों से। आपकी दूसरी आय के ऊपर इन लाभों पर अतिरिक्त कर, उपकर (cess) समेत"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "रिटर्न आपका अनुमान है: असली फ़ंड का NAV हर दिन बदलता है, इसलिए लाभ और कर अलग होंगे। $1 के बाद के साल $2 की स्लैब और दरों पर गिने गए हैं, "
     "और आपकी दूसरी आय हर साल एक जैसी मानी गई है।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "मेरा SWP: $1 निकाला, 1 कर वर्ष में $2 कर।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "मेरा SWP: $1 निकाला, $3 कर वर्षों में $2 कर।"),
]
