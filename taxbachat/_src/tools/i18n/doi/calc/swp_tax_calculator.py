"""Dogri page doi/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "लाख")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP टैक्स कैलकुलेटर",
    title=f"SWP टैक्स कैलकुलेटर: फंड थमां हर म्हीने दी निकासी पर टैक्स | {C.SITE_NAME}",
    desc="म्यूचुअल फंड थमां हर म्हीने दी निकासी (SWP) च सिर्फ लाभ पर टैक्स लगदा ऐ। हर साल दा लाभ, टैक्स ते हत्थ च बचेआ पैसा "
         "दिक्खो, FD थमां तुलना कन्नै।",
    blurb="SWP दी हर निकासी च लाभ, अल्पकालिक जां दीर्घकालिक, टैक्स ते हर साल हत्थ च बचेआ पैसा, FD थमां तुलना कन्नै।",
    h1="SWP टैक्स कैलकुलेटर",
    lede="सिस्टमैटिक विदड्रॉल प्लान (SWP) च पूरी निकासी पर नेईं, सिर्फ उसदे अंदर दे लाभ पर टैक्स लगदा ऐ। लाई रकम, हर म्हीने दी "
         "निकासी ते इक अनुमानित रिटर्न पाओ, ते साल-दर-साल लाभ, टैक्स ते हत्थ च आया पैसा दिक्खो, प्लान खत्म होने जां पैसा खत्म "
         "होने तगर।",
    small=f"रिटर्न तुंदा अनुमान ऐ। असली फंड दा NAV हर दिन बदलदा ऐ, इस करी हर निकासी दा लाभ ते टैक्स बक्खरा होग। {Y} दे बाद दे साल "
          f"{Y} दी दरें पर गिने गे न, ते तुंदी दूई आमदनी हर साल इक जनेही मन्नी गेई ऐ। एग्जिट लोड ते STT शामिल नेईं न। " + SHORT,
    secs=[("SWP पर टैक्स कियां लगदा ऐ", [
        "हर निकासी इक बिक्री (redemption) ऐ: तुसें गी पैसा देने आस्तै फंड उस दिन दे NAV पर जरूरी यूनिटां बेचदा ऐ। यूनिटां × NAV "
        "= तुसें गी मिली रकम।",
        "सारें शा परानी यूनिटां पैह्लें बिकदी न, यानी जेह्ड़ा पैह्लें खरीदी, ओह् पैह्लें बिकी (इन्कम टैक्स अधिनियम, 2025 दी धारा 67(7)(c))। SIP च हर "
        "किस्त इक बक्खरा खेप ऐ।",
        "हर निकासी च बिकी यूनिटें दी लागत तुंदा अपना पैसा ऐ जेह्ड़ा परतदा ऐ; उस पर टैक्स नेईं। सिर्फ बाकी हिस्सा पूंजीगत लाभ "
        "(capital gain) ऐ।",
        "इक्विटी-उन्मुख फंड: 12 म्हीने शा मता रक्खी यूनिटां दीर्घकालिक। दूए हाइब्रिड फंड: 24 म्हीने शा मता। 1 अप्रैल 2023 "
        "थमां खरीदी डेट फंड यूनिटां: किन्ने बी समां रक्खो, अल्पकालिक (धारा 76)।",
        f"साल दे सारे लाभ जोड़ियै तुंदी दूई आमदनी दे उप्पर टैक्स लगदा ऐ: इक्विटी फंड पर अल्पकालिक लाभ {_ST}, दीर्घकालिक लाभ साल च "
        f"{_EX} शा उप्पर {_LT}; दूए हाइब्रिड फंड पर तुंदी स्लैब दर जां {_LT}; डेट फंड पर तुंदी स्लैब दर।"]),
          ("SWP पर टैक्स घट्ट कीऽ लग्गी सकदा ऐ", [
        "शुरू दी निकासियें च मते सारे तुंदा अपना पैसा होंदा ऐ: यूनिटां घट्ट बढ़ी होन तां हर निकासी दा बड्डा हिस्सा बिकी यूनिटें दी "
        "लागत ऐ, जिस पर टैक्स नेईं।",
        f"{_EX} दी सीमा साल भर कीती ऐ: इक्विटी फंड ते सूचीबद्ध शेयरें पर दीर्घकालिक लाभ, मलाइयै, साल च {_EX} तगर टैक्स-मुक्त न। "
        "12 निकासियें च बंडोइयै इक निक्का SWP इसदे अंदर रेही सकदा ऐ।",
        "FD दा पूरा ब्याज हर साल तुंदी स्लैब दर पर टैक्स जोग ऐ, तुस कड्ढो जां नेईं। SWP च सिर्फ कड्ढी रकम दे लाभ पर टैक्स लगदा ऐ।",
        f"इक्विटी फंड दे पैह्लें 12 म्हीने महंगे न: 12 म्हीने जां घट्ट रक्खी यूनिटें दे लाभ पर {_ST} टैक्स। निवेश दे 12 म्हीने बाद SWP शुरू करने "
        "थमां एह् बचदा ऐ।"]),
          ("इस च केह् शामिल नेईं", [
        "असली NAV हर दिन बदलदा ऐ; इत्थें रिटर्न तुंदा अनुमान ऐ ते हर साल इक जनेहा।",
        f"{Y} दे बाद दे टैक्स नियम अजें पता नेईं; बाद दे साल {Y} दी स्लैब ते दरें पर गिने गे न।",
        "एग्जिट लोड, STT ते स्टांप शुल्क, ते पिछले सालें थमां अग्गें लाया गेआ घाटा।",
        "1 फरवरी 2018 शा पैह्लें खरीदी यूनिटां (31 जनवरी 2018 दे मूल्य दा नियम), ते 1 अप्रैल 2023 शा पैह्लें खरीदी, दीर्घकालिक रक्खी "
        "डेट यूनिटां: इंदे आस्तै अंग्रेजी सफे दा म्यूचुअल फंड टैक्स कैलकुलेटर दिक्खो।",
        "TDS: निवासी दी बिक्री पर फंड हाउस टैक्स नेईं कट्टदा; अनिवासी (non-resident) दी बिक्री पर स्रोत पर टैक्स कटोंदा ऐ।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: ब्याज हर म्हीने तुंदी पाई दर पर जुड़दा ऐ ते हर साल तुंदी स्लैब दर पर टैक्स जोग ऐ; TDS शामिल नेईं।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "तुंदा निवेश", "Amount you invested": "तुसें किन्ना लाया",
    "The total you put in, in rupees": "तुंदी लाई कुल रकम, रुपयें च",
    "How you put it in": "कियां लाया", "All at once": "इक कन्नै", "Monthly SIP": "हर म्हीने SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP च रकम हर म्हीने दी बराबर किस्तें च बंडदी ऐ",
    "Invested on": "निवेश दी तरीक", "For a SIP, the date of the first instalment": "SIP आस्तै, पैह्ली किस्त दी तरीक",
    "SIP instalments": "SIP दी किस्तां", "Only for a SIP: how many months it ran (1 to 120)": "सिर्फ SIP आस्तै: किन्ने म्हीने चली (1 थमां 120)",
    "Type of fund": "फंड दी किस्म",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "फंड दी फैक्टशीट दिक्खो: कानून फंड दे नाम थमां नेईं, उस च रक्खी चीजें थमां चलदा ऐ",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "इक्विटी-उन्मुख फंड: 65% जां मता भारतीय शेयरें च (इक्विटी, इंडेक्स, एग्रेसिव हाइब्रिड)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "डेट फंड: 65% शा मता डेट ते मनी मार्केट च (निर्दिष्ट म्यूचुअल फंड, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "दूआ हाइब्रिड: 65% शा घट्ट भारतीय शेयरें च ते 65% शा मता डेट च नेईं",
    "The withdrawals": "निकासी", "First withdrawal on": "पैह्ली निकासी दी तरीक",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "उसदे बाद हर म्हीने उस्सै दिन निकासी होंदी ऐ। खाल्ली छोड़ो तां अगले म्हीने दी 1 तरीक।",
    "Monthly withdrawal": "हर म्हीने दी निकासी", "₹ taken out each month": "हर म्हीने कड्ढे गे ₹",
    "For how many years": "किन्ने साल तगर", "Up to 40": "40 तगर",
    "Assumed return a year, %": "अनुमानित सालाना रिटर्न, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "एह् अनुमान ऐ, भविष्यवाणी नेईं: फंड दा मूल्य घटदा-बधदा ऐ। 0 चली सकदा ऐ; 50 शा उप्पर 50 गै मन्नेआ जंदा ऐ।",
    "Compare with a fixed deposit": "फिक्स्ड डिपॉजिट (FD) थमां तुलना करो", "FD interest rate, % a year": "FD दी ब्याज दर, % सालाना",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "पैह्ली निकासी दी तरीक पर फंड दा मूल्य FD च, हर म्हीने उन्नी गै निकासी कन्नै",
    "Your SWP, year by year": "तुंदा SWP, साल-दर-साल",
    "Tax on a one-off redemption": "इक बारी दी बिक्री (redemption) पर टैक्स",
    "FD, debt fund or arbitrage fund after tax": "टैक्स दे बाद FD, डेट फंड जां आर्बिट्राज फंड",
    "Advance tax on the gains": "लाभ पर अग्रिम टैक्स",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "लाई गेई रकम पाओ।",
    "Add the date you invested (for a SIP, the first instalment).": "निवेश दी तरीक पाओ (SIP आस्तै, पैह्ली किस्त दी)।",
    "Enter the monthly withdrawal.": "हर म्हीने दी निकासी पाओ।",
    "Enter for how many years you will withdraw.": "किन्ने साल तगर निकासी करगे, एह् पाओ।",
    "Enter how many monthly SIP instalments you made.": "SIP दी किन्नी मासिक किस्तां भरीं, एह् पाओ।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 फरवरी 2018 शा पैह्लें दी खरीद इत्थें शामिल नेईं: उनें पर 31 जनवरी 2018 दे मूल्य दा नियम लगदा ऐ। उनें यूनिटें आस्तै म्यूचुअल फंड "
        "टैक्स कैलकुलेटर इस्तेमाल करो।",
    "The first withdrawal must come after the date you invested.": "पैह्ली निकासी निवेश दी तरीक दे बाद होनी चाहिदा।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "पैह्ली निकासी 23 जुलाई 2024 शा पैह्लें ऐ, जदूं पूंजीगत लाभ दी अज्ज दी दरां शुरू होइयां। एह् कैलकुलेटर उस तरीक थमां कीती गेई निकासी आस्तै ऐ।",
    "<em>No tax</em> on these withdrawals": "इनें निकासियें पर <em>कोई टैक्स नेईं</em>",
    "No tax on these withdrawals": "इनें निकासियें पर कोई टैक्स नेईं",
    "SWP from the fund: tax": "फंड थमां SWP: टैक्स", "Taken out": "कड्ढेआ", "Left at the end": "आखिर च बचेआ",
    "Tax on interest": "ब्याज पर टैक्स",
    "Withdrawals made": "किन्नी बारी निकासी होई", "Total withdrawn": "कुल निकासी", "Of which your money back": "इस च तुंदा अपना पैसा वापस",
    "Of which gain": "इस च लाभ", "Short-term gains, all years": "अल्पकालिक लाभ, सारे साल", "Long-term gains, all years": "दीर्घकालिक लाभ, सारे साल",
    "Tax, all years": "टैक्स, सारे साल", "In hand after tax": "टैक्स दे बाद हत्थ च", "Left in the fund at the end": "आखिर च फंड च बचेआ",
    "Withdrawn": "कड्ढेआ", "Your money back": "तुंदा पैसा वापस", "Short-term gain": "अल्पकालिक लाभ", "Long-term gain": "दीर्घकालिक लाभ",
    "FD: tax on interest": "FD: ब्याज पर टैक्स",
    "NAV path": "NAV दी चाल", "Units bought": "खरीदी यूनिटां", "Value on the first withdrawal date": "पैह्ली निकासी दी तरीक पर मूल्य",
    "Withdrawals": "निकासी", "Less your money back": "घटा: तुंदा पैसा वापस", "What the units sold cost": "बिकी यूनिटें दी लागत",
    "Gains": "लाभ",
    "Extra tax on these gains on top of your other income, cess included": "तुंदी दूई आमदनी दे उप्पर इनें लाभें पर अतिरिक्त टैक्स, उपकर (cess) समेत",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% रिटर्न पर कोई लाभ नेईं: हर निकासी तुंदा अपना पैसा ऐ जेह्ड़ा परतदा ऐ, इस करी कोई टैक्स नेईं।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 अप्रैल 2023 थमां खरीदी डेट फंड यूनिटें</b> पर, किन्ने बी समां रक्खो, तुंदी स्लैब दर थमां टैक्स लगदा ऐ (इन्कम टैक्स अधिनियम, 2025 दी धारा 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat थमां: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "तुंदी निकासी पर टैक्स: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "तुस $2 बारी च कुल $1 कड्ढदे ओ; इस च $3 तुंदा अपना पैसा वापस ऐ ते $4 लाभ ऐ।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "टैक्स तुंदी कड्ढी रकम दा $1 ऐ।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 दी निकासी कन्नै पैसा खत्म होई जंदा ऐ।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 दी आखरी निकासी दे बाद फंड च लगभग $2 बचदा ऐ।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 म्हीना)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 म्हीने)"),
    (r"^FD at " + RATE + r": tax$", "$1 पर FD: टैक्स"),
    (r"^(\d+) \(money runs out\)$", "$1 (पैसा खत्म)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 बारी दी निकासी च 12 म्हीने जां घट्ट रक्खी यूनिटां बिकदी न</b>, जिनें पर $2 टैक्स लगदा ऐ। 12 म्हीने शा मता रक्खी यूनिटां दीर्घकालिक न।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 बारी दी निकासी च 24 म्हीने जां घट्ट रक्खी यूनिटां बिकदी न</b>, जिनें पर तुंदी स्लैब दर थमां टैक्स लगदा ऐ। मता समां रक्खो तां लाभ पर $2 टैक्स।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "इक्विटी फंड ते सूचीबद्ध शेयरें पर दीर्घकालिक लाभ, मलाइयै, साल च $1 तगर टैक्स-मुक्त न। उस्सै साल बेचे गे शेयरें जां दूए फंड दे लाभ बी इस्सै सीमा च गिने जंदे न।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>इत्थें FD पर टैक्स घट्ट ऐ।</b> FD दा ब्याज स्लैब दरें पर टैक्स जोग ऐ, जित्थें मूल छूट ते छूट (rebate; धारा 156, पैह्लें 87A) उसगी खत्म करी सकदी न; "
     "नमीं व्यवस्था च छूट सिर्फ स्लैब दरें आह्ले टैक्स तगर ऐ (धारा 156(3)), इस करी एह् $1 ते $2 आह्ले लाभ दे टैक्स पर नेईं लगदी।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "निकासी $1 साल तगर गिनी गेई ऐ, जिन्ना एह् कैलकुलेटर गिनदा ऐ।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "साल च $1% शा मता रिटर्न वास्तविक नेईं; $2% लैता गेआ ऐ।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 किस्तें तगर दी SIP गिनी जंदी ऐ; $2 लैती गेई न।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "पैह्ली निकासी दी तरीक नेईं दित्ती: $1 लैती गेई ऐ।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "पैह्ली निकासी SIP दी आखरी किस्त ($1) दे बाद होनी चाहिदा।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 गी $1 प्रति यूनिट थमां शुरू, हर दिन दे हिसाब थमां साल च $3 बधदा ऐ"),
    (r"^All on " + _SD + r"$", "सब $1 गी"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 दी $1 किस्तां, $3 थमां हर म्हीने इक"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 निकासी, हर इक $2 तगर, सारें शा परानी यूनिटां पैह्लें बिकीं"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "अल्पकालिक $1, दीर्घकालिक $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 दा टैक्स"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 दी स्लैब ते दरें थमां। तुंदी दूई आमदनी दे उप्पर इनें लाभें पर अतिरिक्त टैक्स, उपकर (cess) समेत"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "रिटर्न तुंदा अनुमान ऐ: असली फंड दा NAV हर दिन बदलदा ऐ, इस करी लाभ ते टैक्स बक्खरा होङन। $1 दे बाद दे साल $2 दी स्लैब ते दरें पर गिने गे न, "
     "ते तुंदी दूई आमदनी हर साल इक जनेही मन्नी गेई ऐ।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "मेरा SWP: $1 कड्ढेआ, 1 टैक्स साल च $2 टैक्स।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "मेरा SWP: $1 कड्ढेआ, $3 टैक्स सालें च $2 टैक्स।"),
]
