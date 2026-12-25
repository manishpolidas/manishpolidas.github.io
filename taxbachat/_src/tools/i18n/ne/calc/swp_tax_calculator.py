"""Nepali page hi/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "लाख")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP कर क्याल्कुलेटर",
    title=f"SWP कर क्याल्कुलेटर: फन्डबाट हरेक महिनाको निकासीमा कर | {C.SITE_NAME}",
    desc="म्युचुअल फन्डबाट हरेक महिनाको निकासी (SWP) मा लाभमा मात्र कर लाग्छ। हरेक वर्षको लाभ, कर र हातमा बाँकी पैसा "
         "हेर्नुहोस्, FD सँग तुलनासहित।",
    blurb="SWP को हरेक निकासीमा लाभ, अल्पकालीन वा दीर्घकालीन, कर र हरेक वर्ष हातमा बाँकी पैसा, FD सँग तुलनासहित।",
    h1="SWP कर क्याल्कुलेटर",
    lede="सिस्टमेटिक विथड्रअल प्लान (SWP) मा पूरै निकासीमा होइन, त्यसभित्रको लाभमा मात्र कर लाग्छ। लगाएको रकम, हरेक महिनाको "
         "निकासी र एउटा अनुमानित प्रतिफल हाल्नुहोस्, र वर्षैपिच्छे लाभ, कर र हातमा आएको पैसा हेर्नुहोस्, प्लान नसकिएसम्म वा पैसा नसकिएसम्म "
         "।",
    small=f"प्रतिफल तपाईंको अनुमान हो। वास्तविक फन्डको NAV हरेक दिन बदलिन्छ, त्यसैले हरेक निकासीको लाभ र कर फरक हुनेछ। {Y} पछिका वर्ष "
          f"{Y} का दरमा गनिएका छन्, र तपाईंको अन्य आय हरेक वर्ष उस्तै मानिएको छ। एक्जिट लोड र STT समावेश छैनन्। " + SHORT,
    secs=[("SWP मा कर कसरी लाग्छ", [
        "हरेक निकासी एउटा बिक्री (redemption) हो: तपाईंलाई पैसा दिन फन्डले त्यो दिनको NAV मा आवश्यक युनिट बेच्छ। युनिट × NAV "
        "= तपाईंले पाएको रकम।",
        "सबैभन्दा पुराना युनिट पहिले बिक्छन्, अर्थात् जुन पहिले किनियो, त्यो पहिले बिक्यो (आयकर ऐन, 2025 को धारा 67(7)(c))। SIP मा हरेक "
        "किस्ता छुट्टै खेप हो।",
        "हरेक निकासीमा बिकेका युनिटको लागत तपाईंकै पैसा हो जो फर्किँदैछ; त्यसमा कर लाग्दैन। बाँकी भाग मात्र पुँजीगत लाभ "
        "(capital gain) हो।",
        "इक्विटी-उन्मुख फन्ड: 12 महिनाभन्दा बढी राखेका युनिट दीर्घकालीन। अन्य हाइब्रिड फन्ड: 24 महिनाभन्दा बढी। 1 अप्रिल 2023 "
        "देखि किनेका डेट फन्ड युनिट: जति समय राखे पनि, अल्पकालीन (धारा 76)।",
        f"वर्षका सबै लाभ जोडेर तपाईंको अन्य आयमाथि कर लाग्छ: इक्विटी फन्डमा अल्पकालीन लाभ {_ST}, दीर्घकालीन लाभ वर्षमा "
        f"{_EX} भन्दा माथि {_LT}; अन्य हाइब्रिड फन्डमा तपाईंको स्ल्याब दर वा {_LT}; डेट फन्डमा तपाईंको स्ल्याब दर।"]),
          ("SWP मा कर किन कम लाग्न सक्छ", [
        "सुरुका निकासीमा धेरैजसो तपाईंकै पैसा हुन्छ: युनिट कम बढेका छन् भने हरेक निकासीको ठूलो भाग बिकेका युनिटको "
        "लागत हो, जसमा कर लाग्दैन।",
        f"{_EX} को सीमा वर्षभरिको हो: इक्विटी फन्ड र सूचीकृत सेयरमा दीर्घकालीन लाभ, मिलाएर, वर्षमा {_EX} सम्म करमुक्त हुन्छन्। "
        "12 निकासीमा बाँडिएर सानो SWP यसभित्र रहन सक्छ।",
        "FD को पूरै ब्याज हरेक वर्ष तपाईंको स्ल्याब दरमा करयोग्य हुन्छ, तपाईं निकाल्नुस् वा ननिकाल्नुस्। SWP मा निकालेको रकमको लाभमा मात्र कर लाग्छ।",
        f"इक्विटी फन्डका पहिलो 12 महिना महँगा हुन्छन्: 12 महिना वा कम राखेका युनिटको लाभमा {_ST} कर। लगानीको 12 महिनापछि SWP सुरु गर्दा "
        "यो बच्छ।"]),
          ("यसमा के समावेश छैन", [
        "वास्तविक NAV हरेक दिन बदलिन्छ; यहाँ प्रतिफल तपाईंको अनुमान हो र हरेक वर्ष उस्तै।",
        f"{Y} पछिका कर नियम अझै थाहा छैनन्; पछिका वर्ष {Y} का स्ल्याब र दरमा गनिएका छन्।",
        "एक्जिट लोड, STT र स्टाम्प शुल्क, र अघिल्ला वर्षबाट अगाडि ल्याइएको घाटा।",
        "1 फेब्रुअरी 2018 अघि किनेका युनिट (31 जनवरी 2018 को मूल्यको नियम), र 1 अप्रिल 2023 अघि किनेका, दीर्घकालीन राखेका "
        "डेट युनिट: यिनका लागि अङ्ग्रेजी पेजको म्युचुअल फन्ड कर क्याल्कुलेटर हेर्नुहोस्।",
        "TDS: बासिन्दाको बिक्रीमा फन्ड हाउसले कर काट्दैन; गैर-बासिन्दा (non-resident) को बिक्रीमा स्रोतमा कर कट्छ।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: ब्याज हरेक महिना तपाईंले हालेको दरमा जोडिन्छ र हरेक वर्ष तपाईंको स्ल्याब दरमा करयोग्य हुन्छ; TDS समावेश छैन।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "तपाईंको लगानी", "Amount you invested": "तपाईंले कति लगाउनुभयो",
    "The total you put in, in rupees": "तपाईंले लगाएको कुल रकम, रुपैयाँमा",
    "How you put it in": "कसरी लगाउनुभयो", "All at once": "एकमुष्ट", "Monthly SIP": "हरेक महिना SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP मा रकम हरेक महिनाका बराबर किस्तामा बाँडिन्छ",
    "Invested on": "लगानीको मिति", "For a SIP, the date of the first instalment": "SIP का लागि, पहिलो किस्ताको मिति",
    "SIP instalments": "SIP का किस्ता", "Only for a SIP: how many months it ran (1 to 120)": "SIP का लागि मात्र: कति महिना चल्यो (1 देखि 120)",
    "Type of fund": "फन्डको किसिम",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "फन्डको फ्याक्टसिट हेर्नुहोस्: कानुन फन्डको नामले होइन, त्यसमा राखिएका कुराले चल्छ",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "इक्विटी-उन्मुख फन्ड: 65% वा बढी भारतीय सेयरमा (इक्विटी, इन्डेक्स, एग्रेसिभ हाइब्रिड)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "डेट फन्ड: 65% भन्दा बढी डेट र मनी मार्केटमा (निर्दिष्ट म्युचुअल फन्ड, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "अन्य हाइब्रिड: 65% भन्दा कम भारतीय सेयरमा र 65% भन्दा बढी डेटमा होइन",
    "The withdrawals": "निकासी", "First withdrawal on": "पहिलो निकासीको मिति",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "त्यसपछि हरेक महिना त्यही दिन निकासी हुन्छ। खाली छोडे अर्को महिनाको 1 गते।",
    "Monthly withdrawal": "हरेक महिनाको निकासी", "₹ taken out each month": "हरेक महिना निकालिने ₹",
    "For how many years": "कति वर्षसम्म", "Up to 40": "40 सम्म",
    "Assumed return a year, %": "अनुमानित वार्षिक प्रतिफल, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "यो अनुमान हो, भविष्यवाणी होइन: फन्डको मूल्य घटबढ हुन्छ। 0 चल्छ; 50 भन्दा माथि 50 नै मानिन्छ।",
    "Compare with a fixed deposit": "मुद्दती निक्षेप (FD) सँग तुलना गर्नुहोस्", "FD interest rate, % a year": "FD को ब्याज दर, % वार्षिक",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "पहिलो निकासीको मितिमा फन्डको मूल्य FD मा, हरेक महिना उत्ति नै निकासीसहित",
    "Your SWP, year by year": "तपाईंको SWP, वर्षैपिच्छे",
    "Tax on a one-off redemption": "एकमुष्ट बिक्री (redemption) मा कर",
    "FD, debt fund or arbitrage fund after tax": "करपछि FD, डेट फन्ड वा आर्बिट्राज फन्ड",
    "Advance tax on the gains": "लाभमा अग्रिम कर",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "लगाएको रकम हाल्नुहोस्।",
    "Add the date you invested (for a SIP, the first instalment).": "लगानीको मिति हाल्नुहोस् (SIP का लागि, पहिलो किस्ताको)।",
    "Enter the monthly withdrawal.": "हरेक महिनाको निकासी हाल्नुहोस्।",
    "Enter for how many years you will withdraw.": "कति वर्षसम्म निकासी गर्नुहुन्छ, त्यो हाल्नुहोस्।",
    "Enter how many monthly SIP instalments you made.": "SIP का कति मासिक किस्ता तिर्नुभयो, त्यो हाल्नुहोस्।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 फेब्रुअरी 2018 अघिका खरिद यहाँ समावेश छैनन्: तिनमा 31 जनवरी 2018 को मूल्यको नियम लाग्छ। ती युनिटका लागि म्युचुअल फन्ड "
        "कर क्याल्कुलेटर प्रयोग गर्नुहोस्।",
    "The first withdrawal must come after the date you invested.": "पहिलो निकासी लगानीको मितिपछि हुनुपर्छ।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "पहिलो निकासी 23 जुलाई 2024 अघि छ, जब पुँजीगत लाभका आजका दर सुरु भए। यो क्याल्कुलेटर त्यो मितिदेखि गरिएका निकासीका लागि हो।",
    "<em>No tax</em> on these withdrawals": "यी निकासीमा <em>कुनै कर छैन</em>",
    "No tax on these withdrawals": "यी निकासीमा कुनै कर छैन",
    "SWP from the fund: tax": "फन्डबाट SWP: कर", "Taken out": "निकालियो", "Left at the end": "अन्त्यमा बाँकी",
    "Tax on interest": "ब्याजमा कर",
    "Withdrawals made": "कति पटक निकासी भयो", "Total withdrawn": "कुल निकासी", "Of which your money back": "यसमा तपाईंकै पैसा फिर्ता",
    "Of which gain": "यसमा लाभ", "Short-term gains, all years": "अल्पकालीन लाभ, सबै वर्ष", "Long-term gains, all years": "दीर्घकालीन लाभ, सबै वर्ष",
    "Tax, all years": "कर, सबै वर्ष", "In hand after tax": "करपछि हातमा", "Left in the fund at the end": "अन्त्यमा फन्डमा बाँकी",
    "Withdrawn": "निकालियो", "Your money back": "तपाईंको पैसा फिर्ता", "Short-term gain": "अल्पकालीन लाभ", "Long-term gain": "दीर्घकालीन लाभ",
    "FD: tax on interest": "FD: ब्याजमा कर",
    "NAV path": "NAV को चाल", "Units bought": "किनेका युनिट", "Value on the first withdrawal date": "पहिलो निकासीको मितिमा मूल्य",
    "Withdrawals": "निकासी", "Less your money back": "घटाउ: तपाईंको पैसा फिर्ता", "What the units sold cost": "बिकेका युनिटको लागत",
    "Gains": "लाभ",
    "Extra tax on these gains on top of your other income, cess included": "तपाईंको अन्य आयमाथि यी लाभमा थप कर, उपकर (cess) सहित",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% प्रतिफलमा कुनै लाभ छैन: हरेक निकासी तपाईंकै पैसा हो जो फर्किँदैछ, त्यसैले कुनै कर छैन।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 अप्रिल 2023 देखि किनेका डेट फन्ड युनिट</b> मा, जति समय राखे पनि, तपाईंको स्ल्याब दरमा कर लाग्छ (आयकर ऐन, 2025 को धारा 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat बाट: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "तपाईंको निकासीमा कर: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "तपाईं $2 पटकमा जम्मा $1 निकाल्नुहुन्छ; यसमा $3 तपाईंकै पैसा फिर्ता हो र $4 लाभ हो।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "कर तपाईंले निकालेको रकमको $1 हो।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 को निकासीसँगै पैसा सकिन्छ।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 को अन्तिम निकासीपछि फन्डमा करिब $2 बाँकी रहन्छ।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 महिना)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 महिना)"),
    (r"^FD at " + RATE + r": tax$", "$1 मा FD: कर"),
    (r"^(\d+) \(money runs out\)$", "$1 (पैसा सकियो)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 पटकको निकासीमा 12 महिना वा कम राखेका युनिट बिक्छन्</b>, जसमा $2 कर लाग्छ। 12 महिनाभन्दा बढी राखेका युनिट दीर्घकालीन हुन्।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 पटकको निकासीमा 24 महिना वा कम राखेका युनिट बिक्छन्</b>, जसमा तपाईंको स्ल्याब दरमा कर लाग्छ। बढी समय राखे लाभमा $2 कर।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "इक्विटी फन्ड र सूचीकृत सेयरमा दीर्घकालीन लाभ, मिलाएर, वर्षमा $1 सम्म करमुक्त हुन्छन्। सोही वर्ष बेचिएका सेयर वा अन्य फन्डका लाभ पनि यही सीमामा गनिन्छन्।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>यहाँ FD मा कर कम छ।</b> FD को ब्याज स्ल्याब दरमा करयोग्य हुन्छ, जहाँ आधारभूत छुट र छुट (rebate; धारा 156, पहिले 87A) ले त्यसलाई सक्न सक्छन्; "
     "नयाँ व्यवस्थामा छुट स्ल्याब दरको करसम्म मात्र हो (धारा 156(3)), त्यसैले यो $1 र $2 वाला लाभको करमा लाग्दैन।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "निकासी $1 वर्षसम्म गनिएको छ, जति यो क्याल्कुलेटरले गन्छ।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "वर्षमा $1% भन्दा बढी प्रतिफल यथार्थ होइन; $2% लिइएको छ।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 किस्तासम्मको SIP गनिन्छ; $2 लिइएका छन्।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "पहिलो निकासीको मिति दिइएन: $1 लिइएको छ।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "पहिलो निकासी SIP को अन्तिम किस्ता ($1) पछि हुनुपर्छ।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 मा प्रति युनिट $1 बाट सुरु, हरेक दिनको हिसाबले वर्षमा $3 बढ्छ"),
    (r"^All on " + _SD + r"$", "सबै $1 मा"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 का $1 किस्ता, $3 देखि हरेक महिना एउटा"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 निकासी, हरेक $2 सम्म, सबैभन्दा पुराना युनिट पहिले बिके"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "अल्पकालीन $1, दीर्घकालीन $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 को कर"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 का स्ल्याब र दरबाट। तपाईंको अन्य आयमाथि यी लाभमा थप कर, उपकर (cess) सहित"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "प्रतिफल तपाईंको अनुमान हो: वास्तविक फन्डको NAV हरेक दिन बदलिन्छ, त्यसैले लाभ र कर फरक हुनेछन्। $1 पछिका वर्ष $2 का स्ल्याब र दरमा गनिएका छन्, "
     "र तपाईंको अन्य आय हरेक वर्ष उस्तै मानिएको छ।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "मेरो SWP: $1 निकालियो, 1 कर वर्षमा $2 कर।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "मेरो SWP: $1 निकालियो, $3 कर वर्षमा $2 कर।"),
]
