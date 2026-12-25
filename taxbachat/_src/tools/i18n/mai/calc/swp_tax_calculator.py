"""Maithili page mai/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "लाख")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP कर कैलकुलेटर",
    title=f"SWP कर कैलकुलेटर: फंडसँ सभ मासक निकासी पर कर | {C.SITE_NAME}",
    desc="म्यूचुअल फंडसँ सभ मासक निकासी (SWP) मे मात्र लाभ पर कर लगैत अछि। सभ सालक लाभ, कर आ हाथमे बाँचल पाइ देखू, FD सँ तुलनाक संग।",
    blurb="SWP क प्रत्येक निकासीमे लाभ, अल्पकालीन वा दीर्घकालीन, कर आ सभ साल हाथमे बाँचल पाइ, FD सँ तुलनाक संग।",
    h1="SWP कर कैलकुलेटर",
    lede="सिस्टमैटिक विदड्रॉल प्लान (SWP) मे पूरा निकासी पर नहि, मात्र ओकर भीतरक लाभ पर कर लगैत अछि। लगाओल रकम, सभ मासक निकासी आ एक अनुमानित रिटर्न भरू, आ साल-दर-साल लाभ, कर आ हाथमे आयल पाइ देखू, प्लान समाप्त होबा वा पाइ समाप्त होबा धरि।",
    small=f"रिटर्न अहाँक अनुमान अछि। असल फंडक NAV सभ दिन बदलैत अछि, तेँ प्रत्येक निकासीक लाभ आ कर अलग होयत। {Y} क बादक साल {Y} क दर पर गनल गेल अछि, आ अहाँक आन आय सभ साल एके रंग मानल गेल अछि। एग्जिट लोड आ STT शामिल नहि अछि। " + SHORT,
    secs=[("SWP पर कर कोना लगैत अछि", [
        "प्रत्येक निकासी एक बिक्री (redemption) अछि: अहाँकेँ पाइ देबाक लेल फंड ओहि दिनक NAV पर जरूरी यूनिट बेचैत अछि। यूनिट × NAV = अहाँकेँ भेटल रकम।",
        "सबसँ पुरान यूनिट पहिने बिकैत अछि, माने जे पहिने कीनल, से पहिने बिकल (आयकर अधिनियम, 2025 क धारा 67(7)(c))। SIP मे प्रत्येक किस्त एक अलग खेप अछि।",
        "प्रत्येक निकासीमे बिकल यूनिटक लागत अहाँक अपन पाइ अछि जे घुरि रहल अछि; ओहि पर कर नहि। मात्र बाँकी भाग पूँजीगत लाभ (capital gain) अछि।",
        "इक्विटी-उन्मुख फंड: 12 माससँ बेसी राखल यूनिट दीर्घकालीन। आन हाइब्रिड फंड: 24 माससँ बेसी। 1 अप्रैल 2023 सँ कीनल डेट फंड यूनिट: कतबो समय राखी, अल्पकालीन (धारा 76)।",
        f"सालक सभटा लाभ जोड़ि क' अहाँक आन आयक ऊपर कर लगैत अछि: इक्विटी फंड पर अल्पकालीन लाभ {_ST}, दीर्घकालीन लाभ सालमे {_EX} सँ ऊपर {_LT}; आन हाइब्रिड फंड पर अहाँक स्लैब दर वा {_LT}; डेट फंड पर अहाँक स्लैब दर।"]),
          ("SWP पर कर कम किएक लागि सकैत अछि", [
        "शुरुआतक निकासीमे बेसीतर अहाँक अपन पाइ होइत अछि: यूनिट कम बढ़ल हो तँ प्रत्येक निकासीक पैघ भाग बिकल यूनिटक लागत अछि, जाहि पर कर नहि।",
        f"{_EX} क सीमा साल भरिक अछि: इक्विटी फंड आ सूचीबद्ध शेयर पर दीर्घकालीन लाभ, मिला क', सालमे {_EX} धरि कर-मुक्त अछि। 12 निकासीमे बँटि क' एक छोट SWP एकर भीतर रहि सकैत अछि।",
        "FD क पूरा सूद सभ साल अहाँक स्लैब दर पर करयोग्य अछि, अहाँ निकाली वा नहि। SWP मे मात्र निकालल रकमक लाभ पर कर लगैत अछि।",
        f"इक्विटी फंडक पहिल 12 मास महग अछि: 12 मास वा कम राखल यूनिटक लाभ पर {_ST} कर। निवेशक 12 मासक बाद SWP शुरू कयलासँ ई बचैत अछि।"]),
          ("एहिमे की शामिल नहि", [
        "असल NAV सभ दिन बदलैत अछि; एतय रिटर्न अहाँक अनुमान अछि आ सभ साल एके रंग।",
        f"{Y} क बादक कर नियम एखन बुझल नहि; बादक साल {Y} क स्लैब आ दर पर गनल गेल अछि।",
        "एग्जिट लोड, STT आ स्टांप शुल्क, आ पछिला सालसँ आगाँ आनल घाटा।",
        "1 फरवरी 2018 सँ पहिने कीनल यूनिट (31 जनवरी 2018 क मूल्यक नियम), आ 1 अप्रैल 2023 सँ पहिने कीनल, दीर्घकालीन राखल डेट यूनिट: एकरा लेल अंग्रेजी पन्नाक म्यूचुअल फंड कर कैलकुलेटर देखू।",
        "TDS: निवासीक बिक्री पर फंड हाउस कर नहि कटैत अछि; अनिवासी (non-resident) क बिक्री पर स्रोत पर कर कटैत अछि।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: सूद सभ मास अहाँक भरल दर पर जुड़ैत अछि आ सभ साल अहाँक स्लैब दर पर करयोग्य अछि; TDS शामिल नहि।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "अहाँक निवेश", "Amount you invested": "अहाँ कतेक लगेलहुँ",
    "The total you put in, in rupees": "अहाँक लगाओल कुल रकम, टाकामे",
    "How you put it in": "कोना लगेलहुँ", "All at once": "एके बेर", "Monthly SIP": "सभ मास SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP मे रकम सभ मासक बराबर किस्तमे बँटैत अछि",
    "Invested on": "निवेशक तारीख", "For a SIP, the date of the first instalment": "SIP लेल, पहिल किस्तक तारीख",
    "SIP instalments": "SIP क किस्त", "Only for a SIP: how many months it ran (1 to 120)": "मात्र SIP लेल: कतेक मास चलल (1 सँ 120)",
    "Type of fund": "फंडक किस्म",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "फंडक फैक्टशीट देखू: कानून फंडक नामसँ नहि, ओहिमे राखल चीजसँ चलैत अछि",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "इक्विटी-उन्मुख फंड: 65% वा बेसी भारतीय शेयरमे (इक्विटी, इंडेक्स, एग्रेसिव हाइब्रिड)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "डेट फंड: 65% सँ बेसी डेट आ मनी मार्केटमे (निर्दिष्ट म्यूचुअल फंड, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "आन हाइब्रिड: 65% सँ कम भारतीय शेयरमे आ 65% सँ बेसी डेटमे नहि",
    "The withdrawals": "निकासी", "First withdrawal on": "पहिल निकासीक तारीख",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "ओकर बाद सभ मास ओही दिन निकासी होइत अछि। खाली छोड़ब तँ अगिला मासक 1 तारीख।",
    "Monthly withdrawal": "सभ मासक निकासी", "₹ taken out each month": "सभ मास निकालल ₹",
    "For how many years": "कतेक साल धरि", "Up to 40": "40 धरि",
    "Assumed return a year, %": "अनुमानित सालाना रिटर्न, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "ई अनुमान अछि, भविष्यवाणी नहि: फंडक मूल्य घटैत-बढ़ैत अछि। 0 चलि सकैत अछि; 50 सँ ऊपर 50 मानल जाइत अछि।",
    "Compare with a fixed deposit": "फिक्स्ड डिपॉजिट (FD) सँ तुलना करू", "FD interest rate, % a year": "FD क सूद दर, % सालाना",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "पहिल निकासीक तारीख पर फंडक मूल्य FD मे, सभ मास ओतबे निकासीक संग",
    "Your SWP, year by year": "अहाँक SWP, साल-दर-साल",
    "Tax on a one-off redemption": "एक बेरक बिक्री (redemption) पर कर",
    "FD, debt fund or arbitrage fund after tax": "करक बाद FD, डेट फंड वा आर्बिट्राज फंड",
    "Advance tax on the gains": "लाभ पर अग्रिम कर",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "लगाओल रकम भरू।",
    "Add the date you invested (for a SIP, the first instalment).": "निवेशक तारीख भरू (SIP लेल, पहिल किस्तक)।",
    "Enter the monthly withdrawal.": "सभ मासक निकासी भरू।",
    "Enter for how many years you will withdraw.": "कतेक साल धरि निकासी करब, से भरू।",
    "Enter how many monthly SIP instalments you made.": "SIP क कतेक मासिक किस्त भरलहुँ, से भरू।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 फरवरी 2018 सँ पहिनेक खरीद एतय शामिल नहि: ओहि पर 31 जनवरी 2018 क मूल्यक नियम लगैत अछि। ओहि यूनिट सभ लेल म्यूचुअल फंड कर कैलकुलेटर उपयोग करू।",
    "The first withdrawal must come after the date you invested.": "पहिल निकासी निवेशक तारीखक बाद होबाक चाही।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "पहिल निकासी 23 जुलाई 2024 सँ पहिने अछि, जखन पूँजीगत लाभक आजुक दर शुरू भेल। ई कैलकुलेटर ओहि तारीखसँ कयल निकासी लेल अछि।",
    "<em>No tax</em> on these withdrawals": "एहि निकासी सभ पर <em>कोनो कर नहि</em>",
    "No tax on these withdrawals": "एहि निकासी सभ पर कोनो कर नहि",
    "SWP from the fund: tax": "फंडसँ SWP: कर", "Taken out": "निकालल", "Left at the end": "अंतमे बाँचल",
    "Tax on interest": "सूद पर कर",
    "Withdrawals made": "कतेक बेर निकासी भेल", "Total withdrawn": "कुल निकासी", "Of which your money back": "एहिमे अहाँक अपन पाइ वापस",
    "Of which gain": "एहिमे लाभ", "Short-term gains, all years": "अल्पकालीन लाभ, सभ साल", "Long-term gains, all years": "दीर्घकालीन लाभ, सभ साल",
    "Tax, all years": "कर, सभ साल", "In hand after tax": "करक बाद हाथमे", "Left in the fund at the end": "अंतमे फंडमे बाँचल",
    "Withdrawn": "निकालल", "Your money back": "अहाँक पाइ वापस", "Short-term gain": "अल्पकालीन लाभ", "Long-term gain": "दीर्घकालीन लाभ",
    "FD: tax on interest": "FD: सूद पर कर",
    "NAV path": "NAV क चालि", "Units bought": "कीनल यूनिट", "Value on the first withdrawal date": "पहिल निकासीक तारीख पर मूल्य",
    "Withdrawals": "निकासी", "Less your money back": "घटाउ: अहाँक पाइ वापस", "What the units sold cost": "बिकल यूनिटक लागत",
    "Gains": "लाभ",
    "Extra tax on these gains on top of your other income, cess included": "अहाँक आन आयक ऊपर एहि लाभ पर अतिरिक्त कर, उपकर (cess) सहित",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% रिटर्न पर कोनो लाभ नहि: प्रत्येक निकासी अहाँक अपन पाइ अछि जे घुरि रहल अछि, तेँ कोनो कर नहि।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 अप्रैल 2023 सँ कीनल डेट फंड यूनिट</b> पर, कतबो समय राखी, अहाँक स्लैब दरसँ कर लगैत अछि (आयकर अधिनियम, 2025 क धारा 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat सँ: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "अहाँक निकासी पर कर: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "अहाँ $2 बेरमे कुल $1 निकालैत छी; एहिमे $3 अहाँक अपन पाइ वापस अछि आ $4 लाभ अछि।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "कर अहाँक निकालल रकमक $1 अछि।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 क निकासीक संग पाइ समाप्त भ' जाइत अछि।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 क अंतिम निकासीक बाद फंडमे लगभग $2 बचैत अछि।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 मास)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 मास)"),
    (r"^FD at " + RATE + r": tax$", "$1 पर FD: कर"),
    (r"^(\d+) \(money runs out\)$", "$1 (पाइ समाप्त)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 बेरक निकासीमे 12 मास वा कम राखल यूनिट बिकैत अछि</b>, जाहि पर $2 कर लगैत अछि। 12 माससँ बेसी राखल यूनिट दीर्घकालीन अछि।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 बेरक निकासीमे 24 मास वा कम राखल यूनिट बिकैत अछि</b>, जाहि पर अहाँक स्लैब दरसँ कर लगैत अछि। बेसी समय राखी तँ लाभ पर $2 कर।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "इक्विटी फंड आ सूचीबद्ध शेयर पर दीर्घकालीन लाभ, मिला क', सालमे $1 धरि कर-मुक्त अछि। ओही साल बेचल शेयर वा आन फंडक लाभ सेहो एही सीमामे गनल जाइत अछि।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>एतय FD पर कर कम अछि।</b> FD क सूद स्लैब दर पर करयोग्य अछि, जतय मूल छूट आ छूट (rebate; धारा 156, पहिने 87A) ओकरा समाप्त क' सकैत अछि; नव व्यवस्थामे छूट मात्र स्लैब दर बला कर धरि अछि (धारा 156(3)), तेँ ई $1 आ $2 बला लाभक कर पर नहि लगैत अछि।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "निकासी $1 साल धरि गनल गेल अछि, जतेक ई कैलकुलेटर गनैत अछि।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "सालमे $1% सँ बेसी रिटर्न वास्तविक नहि; $2% लेल गेल अछि।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 किस्त धरिक SIP गनल जाइत अछि; $2 लेल गेल अछि।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "पहिल निकासीक तारीख नहि देलहुँ: $1 लेल गेल अछि।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "पहिल निकासी SIP क अंतिम किस्त ($1) क बाद होबाक चाही।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 केँ $1 प्रति यूनिटसँ शुरू, प्रत्येक दिनक हिसाबसँ सालमे $3 बढ़ैत अछि"),
    (r"^All on " + _SD + r"$", "सभ $1 केँ"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 क $1 किस्त, $3 सँ सभ मास एक"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 निकासी, प्रत्येक $2 धरि, सबसँ पुरान यूनिट पहिने बिकल"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "अल्पकालीन $1, दीर्घकालीन $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 क कर"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 क स्लैब आ दरसँ। अहाँक आन आयक ऊपर एहि लाभ पर अतिरिक्त कर, उपकर (cess) सहित"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "रिटर्न अहाँक अनुमान अछि: असल फंडक NAV सभ दिन बदलैत अछि, तेँ लाभ आ कर अलग होयत। $1 क बादक साल $2 क स्लैब आ दर पर गनल गेल अछि, आ अहाँक आन आय सभ साल एके रंग मानल गेल अछि।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "हमर SWP: $1 निकालल, 1 कर वर्षमे $2 कर।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "हमर SWP: $1 निकालल, $3 कर वर्षमे $2 कर।"),
]
