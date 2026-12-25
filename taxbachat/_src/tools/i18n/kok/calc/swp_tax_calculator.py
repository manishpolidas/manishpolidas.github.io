"""Konkani page kok/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "लाख")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP कर कॅल्क्युलेटर",
    title=f"SWP कर कॅल्क्युलेटर: फंडांतल्यान दर म्हयन्याक काडिल्ल्या पयशांचेर कर | {C.SITE_NAME}",
    desc="म्युच्युअल फंडांतल्यान दर म्हयन्याक काडिल्ल्या पयशांचेर (SWP) फकत फायद्याचेर कर लागता. दर वर्साचो फायदो, कर आनी हातांत उरिल्ले पयशे पळयात, FD कडेन तुळा सयत.",
    blurb="SWP च्या दर एका काडणेंत फायदो, अल्प मुदतीचो वा दीर्घ मुदतीचो, कर आनी दर वर्सा हातांत उरिल्ले पयशे, FD कडेन तुळा सयत.",
    h1="SWP कर कॅल्क्युलेटर",
    lede="सिस्टमॅटिक विड्रॉवल प्लान (SWP) हातूंत सगळ्या काडणेचेर न्हय, फकत ताच्या भितरल्या फायद्याचेर कर लागता. गुंतयल्ली रकम, दर म्हयन्याची काडणी आनी अदमासाचो परतावो घालात, आनी वर्सा वर्सा फायदो, कर आनी हातांत आयिल्ले पयशे पळयात, प्लान सोंपसर वा पयशे सोंपसर.",
    small=f"परतावो तुमचो अदमास. खऱ्या फंडाचो NAV दर दिसा बदलता, देखून दर एका काडणेचो फायदो आनी कर वेगळो आसतलो. {Y} उपरांतचीं वर्सां "
          f"{Y} च्या दरांनी मेजल्यांत, आनी तुमचें हेर उत्पन्न दर वर्सा सारकें मानलां. एक्झिट लोड आनी STT धरूंक नात. " + SHORT,
    secs=[("SWP चेर कर कसो लागता", [
        "दर एक काडणी एक विक्री (redemption): तुमकां पयशे दिवंक फंड त्या दिसाच्या NAV चेर गरजेचीं युनिटां विकता. युनिटां × NAV = तुमकां मेळिल्ली रकम.",
        "सगळ्यांत पोरनीं युनिटां पयलीं विकतात, म्हळ्यार जें पयलीं विकतें घेतलें तें पयलीं विकलें (आयकर कायदो, 2025 चें कलम 67(7)(c)). SIP त दर एक हप्तो एक वेगळी खेप.",
        "दर एका काडणेंत विकिल्ल्या युनिटांचो खर्च म्हळ्यार तुमचेच पयशे परत येतात; ताचेर कर ना. फकत उरिल्लो भाग भांडवली फायदो (capital gain).",
        "इक्विटी-केंद्रीत फंड: 12 म्हयन्यां परस चड दवरिल्लीं युनिटां दीर्घ मुदतीचीं. हेर हायब्रिड फंड: 24 म्हयन्यां परस चड. 1 एप्रील 2023 सावन विकतें घेतिल्लीं डेट फंड युनिटां: कितलोय तेंप दवरल्यार अल्प मुदतीचीं (कलम 76).",
        f"वर्साचो सगळो फायदो जोडून तुमच्या हेर उत्पन्नाच्या वयर कर लागता: इक्विटी फंडाचेर अल्प मुदतीचो फायदो {_ST}, दीर्घ मुदतीचो फायदो वर्साक "
        f"{_EX} वयर {_LT}; हेर हायब्रिड फंडाचेर तुमचो स्लॅब दर वा {_LT}; डेट फंडाचेर तुमचो स्लॅब दर."]),
          ("SWP चेर कर उणो कित्याक लागूं येता", [
        "सुरवातेच्या काडणेंत चडशे तुमचेच पयशे आसतात: युनिटां उणीं वाडल्यांत जाल्यार दर एका काडणेचो व्हडलो भाग विकिल्ल्या युनिटांचो खर्च, जाचेर कर ना.",
        f"{_EX} ची मर्यादा वर्साची: इक्विटी फंड आनी वळेरेंतल्या शेअरांचेर दीर्घ मुदतीचो फायदो, मेळून, वर्साक {_EX} मेरेन करमुक्त. "
        "12 काडणेंनी वांटिल्लो ल्हान SWP हाचे भितर उरूं येता.",
        "FD चें सगळें व्याज दर वर्सा तुमच्या स्लॅब दरान करपात्र, तुमी काडात वा ना. SWP त फकत काडिल्ल्या रकमेच्या फायद्याचेर कर लागता.",
        f"इक्विटी फंडाचे पयले 12 म्हयने म्हारग: 12 म्हयने वा उणो तेंप दवरिल्ल्या युनिटांच्या फायद्याचेर {_ST} कर. गुंतवणुकी उपरांत 12 म्हयन्यांनी SWP सुरू केल्यार "
        "हें टळटा."]),
          ("हातूंत कितें धरूंक ना", [
        "खरो NAV दर दिसा बदलता; हांगा परतावो तुमचो अदमास आनी दर वर्सा सारको.",
        f"{Y} उपरांतचे कर नेम अजून खबर नात; उपरांतचीं वर्सां {Y} च्या स्लॅब आनी दरांनी मेजल्यांत.",
        "एक्झिट लोड, STT आनी मुद्रांक शुल्क, आनी आदल्या वर्सां वयल्यान फुडें हाडिल्लें लुकसाण.",
        "1 फेब्रुवारी 2018 आदीं विकतें घेतिल्लीं युनिटां (31 जानेवारी 2018 च्या मोलाचो नेम), आनी 1 एप्रील 2023 आदीं विकतें घेतिल्लीं, दीर्घ मुदत दवरिल्लीं डेट युनिटां: हांचे खातीर इंग्लीश पानार म्युच्युअल फंड कर कॅल्क्युलेटर पळयात.",
        "TDS: निवासीच्या विक्रेचेर फंड हावस कर कापना; अनिवासीच्या (non-resident) विक्रेचेर मुळावेलो कर कापता."])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: व्याज दर म्हयन्याक तुमी घाल्ल्या दरान जोडटा आनी दर वर्सा तुमच्या स्लॅब दरान करपात्र; TDS धरूंक ना.",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "तुमची गुंतवणूक", "Amount you invested": "तुमी कितले गुंतयले",
    "The total you put in, in rupees": "तुमी गुंतयल्ली एकूण रकम, रुपयांनी",
    "How you put it in": "कशे गुंतयले", "All at once": "एकाच फावटीं", "Monthly SIP": "दर म्हयन्याक SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP त रकम दर म्हयन्याच्या सारक्या हप्त्यांनी वांटता",
    "Invested on": "गुंतवणुकेची तारीक", "For a SIP, the date of the first instalment": "SIP खातीर, पयल्या हप्त्याची तारीक",
    "SIP instalments": "SIP चे हप्ते", "Only for a SIP: how many months it ran (1 to 120)": "फकत SIP खातीर: कितले म्हयने चलली (1 ते 120)",
    "Type of fund": "फंडाचो प्रकार",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "फंडाची फॅक्टशीट पळयात: कायदो फंडाच्या नांवा प्रमाण न्हय, तातूंत आशिल्ल्या वस्तूं प्रमाण चलता",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "इक्विटी-केंद्रीत फंड: 65% वा चड भारतीय शेअरांनी (इक्विटी, इंडेक्स, एग्रेसिव हायब्रिड)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "डेट फंड: 65% परस चड डेट आनी मनी मार्केटांत (निर्दिश्ट म्युच्युअल फंड, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "हेर हायब्रिड: 65% परस उणें भारतीय शेअरांनी आनी 65% परस चड डेटांत न्हय",
    "The withdrawals": "काडणी", "First withdrawal on": "पयल्या काडणेची तारीक",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "ते उपरांत दर म्हयन्याक त्याच दिसा काडणी जाता. रितें दवरल्यार फुडल्या म्हयन्याची 1 तारीक.",
    "Monthly withdrawal": "दर म्हयन्याची काडणी", "₹ taken out each month": "दर म्हयन्याक काडिल्ले ₹",
    "For how many years": "कितलीं वर्सां", "Up to 40": "40 मेरेन",
    "Assumed return a year, %": "अदमासाचो वर्सुकी परतावो, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "हो अदमास, भाकीत न्हय: फंडाचें मोल देंवता-चडटा. 0 चलता; 50 परस चड 50 च मानतात.",
    "Compare with a fixed deposit": "मुदत ठेवी (FD) कडेन तुळा करात", "FD interest rate, % a year": "FD चो व्याज दर, वर्साक %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "पयल्या काडणेच्या तारखेर फंडाचें मोल FD त, दर म्हयन्याक तितलीच काडणी सयत",
    "Your SWP, year by year": "तुमचो SWP, वर्सा वर्सा",
    "Tax on a one-off redemption": "एकाच फावटीच्या विक्रेचेर (redemption) कर",
    "FD, debt fund or arbitrage fund after tax": "करा उपरांत FD, डेट फंड वा आर्बिट्राज फंड",
    "Advance tax on the gains": "फायद्याचेर आगाव कर",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "गुंतयल्ली रकम घालात.",
    "Add the date you invested (for a SIP, the first instalment).": "गुंतवणुकेची तारीक घालात (SIP खातीर, पयल्या हप्त्याची).",
    "Enter the monthly withdrawal.": "दर म्हयन्याची काडणी घालात.",
    "Enter for how many years you will withdraw.": "कितलीं वर्सां काडणी करतले तें घालात.",
    "Enter how many monthly SIP instalments you made.": "SIP चे कितले म्हयन्याचे हप्ते भरले तें घालात.",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 फेब्रुवारी 2018 आदली खरेदी हांगा धरूंक ना: तिका 31 जानेवारी 2018 च्या मोलाचो नेम लागता. त्या युनिटां खातीर म्युच्युअल फंड कर कॅल्क्युलेटर वापरात.",
    "The first withdrawal must come after the date you invested.": "पयली काडणी गुंतवणुकेच्या तारखे उपरांत आसूंक जाय.",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "पयली काडणी 23 जुलय 2024 आदली, जेन्ना आतांचे भांडवली फायद्याचे दर सुरू जाले. हो कॅल्क्युलेटर त्या तारखे सावन केल्ल्या काडणे खातीर.",
    "<em>No tax</em> on these withdrawals": "ह्या काडणेचेर <em>कर ना</em>",
    "No tax on these withdrawals": "ह्या काडणेचेर कर ना",
    "SWP from the fund: tax": "फंडांतल्यान SWP: कर", "Taken out": "काडले", "Left at the end": "शेवटाक उरले",
    "Tax on interest": "व्याजाचेर कर",
    "Withdrawals made": "कितले फावटीं काडणी जाली", "Total withdrawn": "एकूण काडणी", "Of which your money back": "हातूंत तुमचेच पयशे परत",
    "Of which gain": "हातूंत फायदो", "Short-term gains, all years": "अल्प मुदतीचो फायदो, सगळीं वर्सां", "Long-term gains, all years": "दीर्घ मुदतीचो फायदो, सगळीं वर्सां",
    "Tax, all years": "कर, सगळीं वर्सां", "In hand after tax": "करा उपरांत हातांत", "Left in the fund at the end": "शेवटाक फंडांत उरिल्ले",
    "Withdrawn": "काडले", "Your money back": "तुमचे पयशे परत", "Short-term gain": "अल्प मुदतीचो फायदो", "Long-term gain": "दीर्घ मुदतीचो फायदो",
    "FD: tax on interest": "FD: व्याजाचेर कर",
    "NAV path": "NAV ची चाल", "Units bought": "विकतें घेतिल्लीं युनिटां", "Value on the first withdrawal date": "पयल्या काडणेच्या तारखेर मोल",
    "Withdrawals": "काडणी", "Less your money back": "वजा: तुमचे पयशे परत", "What the units sold cost": "विकिल्ल्या युनिटांचो खर्च",
    "Gains": "फायदो",
    "Extra tax on these gains on top of your other income, cess included": "तुमच्या हेर उत्पन्नाच्या वयर ह्या फायद्याचेर चड कर, उपकर (cess) धरून",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% परताव्याचेर फायदो ना: दर एक काडणी तुमचेच पयशे परत, देखून कर ना.",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 एप्रील 2023 सावन विकतें घेतिल्ल्या डेट फंड युनिटांचेर</b>, कितलोय तेंप दवरल्यार, तुमच्या स्लॅब दरान कर लागता (आयकर कायदो, 2025 चें कलम 76).",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat कडल्यान: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "तुमच्या काडणेचेर कर: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "तुमी $2 फावटीं मेळून एकूण $1 काडटात; हातूंत $3 तुमचेच पयशे परत आनी $4 फायदो."),
    (r"^The tax is " + RATE + r" of what you take out\.$", "कर तुमी काडिल्ल्या रकमेच्या $1 आसा."),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 च्या काडणे वांगडा पयशे सोंपतात."),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 च्या निमण्या काडणे उपरांत फंडांत सुमार $2 उरतात."),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 म्हयनो)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 म्हयने)"),
    (r"^FD at " + RATE + r": tax$", "$1 चेर FD: कर"),
    (r"^(\d+) \(money runs out\)$", "$1 (पयशे सोंपले)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 फावटींच्या काडणेंत 12 म्हयने वा उणो तेंप दवरिल्लीं युनिटां विकतात</b>, जांचेर $2 कर लागता. 12 म्हयन्यां परस चड दवरिल्लीं युनिटां दीर्घ मुदतीचीं."),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 फावटींच्या काडणेंत 24 म्हयने वा उणो तेंप दवरिल्लीं युनिटां विकतात</b>, जांचेर तुमच्या स्लॅब दरान कर लागता. चड तेंप दवरल्यार फायद्याचेर $2 कर."),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "इक्विटी फंड आनी वळेरेंतल्या शेअरांचेर दीर्घ मुदतीचो फायदो, मेळून, वर्साक $1 मेरेन करमुक्त. त्याच वर्सा विकिल्ल्या शेअरांचो वा हेर फंडांचो फायदोय हेच मर्यादेंत मेजतात."),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>हांगा FD चेर कर उणो.</b> FD चें व्याज स्लॅब दरांनी करपात्र, थंय मूळ सूट आनी सूट (rebate; कलम 156, आदीं 87A) तो सोंपोवंक शकतात; नव्या पद्दतींत सूट फकत स्लॅब दरांच्या करा मेरेन (कलम 156(3)), देखून ती $1 आनी $2 च्या फायद्याच्या कराक लागू जायना."),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "काडणी $1 वर्सां मेरेन मेजल्या, हो कॅल्क्युलेटर चडांत चड तितलें मेजता."),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "वर्साक $1% परस चड परतावो वास्तवीक न्हय; $2% घेतला."),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 हप्त्यां मेरेनची SIP मेजतात; $2 घेतल्यात."),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "पयल्या काडणेची तारीक दिवंक ना: $1 घेतल्या."),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "पयली काडणी SIP च्या निमण्या हप्त्या ($1) उपरांत आसूंक जाय."),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 दिसा दर युनिटाक $1 सावन सुरू, दर दिसाच्या हिशोबान वर्साक $3 वाडटा"),
    (r"^All on " + _SD + r"$", "सगळें $1 दिसा"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 चे $1 हप्ते, $3 सावन दर म्हयन्याक एक"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 काडणी, दर एक $2 मेरेन, सगळ्यांत पोरनीं युनिटां पयलीं विकलीं"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "अल्प मुदतीचो $1, दीर्घ मुदतीचो $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 चो कर"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 च्या स्लॅब आनी दरांनी. तुमच्या हेर उत्पन्नाच्या वयर ह्या फायद्याचेर चड कर, उपकर (cess) धरून"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "परतावो तुमचो अदमास: खऱ्या फंडाचो NAV दर दिसा बदलता, देखून फायदो आनी कर वेगळो आसतलो. $1 उपरांतचीं वर्सां $2 च्या स्लॅब आनी दरांनी मेजल्यांत, आनी तुमचें हेर उत्पन्न दर वर्सा सारकें मानलां.$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "म्हजो SWP: $1 काडले, 1 कर वर्सांत $2 कर."),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "म्हजो SWP: $1 काडले, $3 कर वर्सांनी $2 कर."),
]
