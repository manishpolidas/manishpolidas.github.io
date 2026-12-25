"""Sanskrit page sa/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "लक्षम्")   # ₹1.25 लक्षम्
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP करगणकम्",
    title=f"SWP करगणकम्: निधेः प्रतिमासं निष्कासने करः | {C.SITE_NAME}",
    desc="म्यूचुअल-फण्डात् प्रतिमासं निष्कासने (SWP) केवलं लाभे करः भवति। प्रतिवर्षं लाभं, करं, हस्ते अवशिष्टं धनं च "
         "पश्यतु, FD सह तुलनया।",
    blurb="SWP प्रत्येकनिष्कासने लाभः, अल्पकालिकः दीर्घकालिकः वा, करः, प्रतिवर्षं हस्ते अवशिष्टं धनं च, FD सह तुलनया।",
    h1="SWP करगणकम्",
    lede="व्यवस्थितनिष्कासनयोजनायां (SWP) सम्पूर्णनिष्कासने न, केवलं तस्य अन्तर्गते लाभे करः भवति। निवेशितं धनं, मासिकं "
         "निष्कासनम्, एकम् अनुमानितं प्रतिफलं च लिखतु, वर्षानुवर्षं लाभं, करं, हस्ते आगतं धनं च पश्यतु, योजनासमाप्तिपर्यन्तं धनसमाप्तिपर्यन्तं "
         "वा।",
    small=f"प्रतिफलं भवतः अनुमानम्। वास्तविकनिधेः NAV प्रतिदिनं परिवर्तते, अतः प्रत्येकनिष्कासनस्य लाभः करः च भिन्नः भविष्यति। {Y} अनन्तरं वर्षाणि "
          f"{Y} दरैः गणितानि, भवतः अन्यायः च प्रतिवर्षं समानः मतः। निर्गमशुल्कं (exit load) STT च न अन्तर्भूते। " + SHORT,
    secs=[("SWP उपरि करः कथं भवति", [
        "प्रत्येकं निष्कासनम् एकः विक्रयः (redemption): भवते धनं दातुं निधिः तस्य दिनस्य NAV मूल्ये आवश्यकानि एककानि (units) विक्रीणाति। एककानि × NAV "
        "= भवता प्राप्तं धनम्।",
        "पुरातनतमानि एककानि प्रथमं विक्रीयन्ते, अर्थात् यत् प्रथमं क्रीतं तत् प्रथमं विक्रीतम् (आयकर-अधिनियम, 2025 इत्यस्य धारा 67(7)(c))। SIP मध्ये प्रत्येकः "
        "किस्तः पृथक् समूहः।",
        "प्रत्येकनिष्कासने विक्रीतानाम् एककानां क्रयमूल्यं भवतः स्वधनं यत् प्रत्यागच्छति; तस्मिन् करः नास्ति। केवलम् अवशिष्टः भागः मूलधनलाभः "
        "(capital gain)।",
        "इक्विटी-उन्मुखनिधिः: 12 मासेभ्यः अधिकं धृतानि एककानि दीर्घकालिकानि। अन्ये हाइब्रिड-निधयः: 24 मासेभ्यः अधिकम्। 1 अप्रैल 2023 "
        "तः क्रीतानि ऋणनिधि-(debt fund)-एककानि: यावत् अपि धारयतु, अल्पकालिकानि (धारा 76)।",
        f"वर्षस्य सर्वान् लाभान् योजयित्वा भवतः अन्यायस्य उपरि करः भवति: इक्विटी-निधिषु अल्पकालिकलाभे {_ST}, दीर्घकालिकलाभे वर्षे "
        f"{_EX} तः उपरि {_LT}; अन्येषु हाइब्रिड-निधिषु भवतः स्लैब-दरः अथवा {_LT}; ऋणनिधिषु भवतः स्लैब-दरः।"]),
          ("SWP उपरि करः किमर्थं न्यूनः भवितुम् अर्हति", [
        "आरम्भिकनिष्कासनेषु प्रायः भवतः स्वधनं भवति: एककानि अल्पं वर्धितानि चेत् प्रत्येकनिष्कासनस्य बृहद्भागः विक्रीतैककानां "
        "क्रयमूल्यम्, यस्मिन् करः नास्ति।",
        f"{_EX} सीमा वार्षिकी: इक्विटी-निधिषु सूचीबद्धशेयर-पत्रेषु च दीर्घकालिकलाभाः, मिलित्वा, वर्षे {_EX} पर्यन्तं करमुक्ताः। "
        "12 निष्कासनेषु विभक्तः लघुः SWP अस्याः अन्तः स्थातुं शक्नोति।",
        "FD इत्यस्य सम्पूर्णः व्याजः प्रतिवर्षं भवतः स्लैब-दरेण करयोग्यः, भवान् निष्कासयतु न वा। SWP मध्ये केवलं निष्कासितधनस्य लाभे करः भवति।",
        f"इक्विटी-निधेः प्रथमाः 12 मासाः व्ययशीलाः: 12 मासान् न्यूनं वा धृतानाम् एककानां लाभे {_ST} करः। निवेशात् 12 मासानन्तरं SWP आरम्भेण "
        "एतत् परिह्रियते।"]),
          ("अत्र किं न अन्तर्भूतम्", [
        "वास्तविकं NAV प्रतिदिनं परिवर्तते; अत्र प्रतिफलं भवतः अनुमानं प्रतिवर्षं समानं च।",
        f"{Y} अनन्तरं करनियमाः अद्यापि न ज्ञाताः; पश्चात्तनवर्षाणि {Y} स्लैब-दरैः च गणितानि।",
        "निर्गमशुल्कं (exit load), STT, मुद्राङ्कशुल्कं, पूर्ववर्षेभ्यः अग्रे आनीता हानिः च।",
        "1 फरवरी 2018 तः पूर्वं क्रीतानि एककानि (31 जनवरी 2018 मूल्यनियमः), 1 अप्रैल 2023 तः पूर्वं क्रीतानि दीर्घकालं धृतानि "
        "ऋण-एककानि च: एतेभ्यः आङ्ग्लपृष्ठस्य म्यूचुअल-फण्ड-करगणकं पश्यतु।",
        "TDS: निवासिनः विक्रये निधिगृहं करं न कर्तयति; अनिवासिनः (non-resident) विक्रये स्रोतसि करः कर्त्यते।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: व्याजः प्रतिमासं भवता लिखितेन दरेण योज्यते प्रतिवर्षं भवतः स्लैब-दरेण करयोग्यः च; TDS न अन्तर्भूतम्।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "भवतः निवेशः", "Amount you invested": "भवता कियत् निवेशितम्",
    "The total you put in, in rupees": "भवता निवेशितं सकलधनं, रूप्यकेषु",
    "How you put it in": "कथं निवेशितम्", "All at once": "एकवारम्", "Monthly SIP": "प्रतिमासं SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP मध्ये धनं प्रतिमासं समकिस्तेषु विभज्यते",
    "Invested on": "निवेशतिथिः", "For a SIP, the date of the first instalment": "SIP कृते, प्रथमकिस्तस्य तिथिः",
    "SIP instalments": "SIP किस्ताः", "Only for a SIP: how many months it ran (1 to 120)": "केवलं SIP कृते: कति मासान् चलितम् (1 तः 120)",
    "Type of fund": "निधेः प्रकारः",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "निधेः तथ्यपत्रं (factsheet) पश्यतु: विधिः निधेः नाम्ना न, तस्मिन् धृतवस्तुभिः चलति",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "इक्विटी-उन्मुखनिधिः: 65% तदधिकं वा भारतीयशेयर-पत्रेषु (इक्विटी, इंडेक्स, आक्रामक-हाइब्रिड)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ऋणनिधिः: 65% तः अधिकं ऋणे मुद्राविपणौ च (निर्दिष्टम्यूचुअल-फण्ड, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "अन्यः हाइब्रिड: 65% तः न्यूनं भारतीयशेयर-पत्रेषु 65% तः अधिकं ऋणे च न",
    "The withdrawals": "निष्कासनम्", "First withdrawal on": "प्रथमनिष्कासनतिथिः",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "ततः प्रतिमासं तस्मिन् एव दिने निष्कासनं भवति। रिक्तं त्यजति चेत् अग्रिममासस्य 1 दिनाङ्कः।",
    "Monthly withdrawal": "मासिकं निष्कासनम्", "₹ taken out each month": "प्रतिमासं निष्कासिताः ₹",
    "For how many years": "कति वर्षाणि यावत्", "Up to 40": "40 पर्यन्तम्",
    "Assumed return a year, %": "अनुमानितं वार्षिकं प्रतिफलम्, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "एतत् अनुमानं, न भविष्यवाणी: निधेः मूल्यं ह्रसति वर्धते च। 0 चलति; 50 तः अधिकं 50 एव मन्यते।",
    "Compare with a fixed deposit": "सावधिनिक्षेपेण (FD) सह तुलनां करोतु", "FD interest rate, % a year": "FD व्याजदरः, % वार्षिकम्",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "प्रथमनिष्कासनतिथौ निधेः मूल्यं FD मध्ये, प्रतिमासं तावता एव निष्कासनेन सह",
    "Your SWP, year by year": "भवतः SWP, वर्षानुवर्षम्",
    "Tax on a one-off redemption": "एकवारविक्रये (redemption) करः",
    "FD, debt fund or arbitrage fund after tax": "करानन्तरं FD, ऋणनिधिः, आर्बिट्राज-निधिः वा",
    "Advance tax on the gains": "लाभे अग्रिमकरः",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "निवेशितं धनं लिखतु।",
    "Add the date you invested (for a SIP, the first instalment).": "निवेशतिथिं लिखतु (SIP कृते, प्रथमकिस्तस्य)।",
    "Enter the monthly withdrawal.": "मासिकं निष्कासनं लिखतु।",
    "Enter for how many years you will withdraw.": "कति वर्षाणि यावत् निष्कासनं करिष्यति, तत् लिखतु।",
    "Enter how many monthly SIP instalments you made.": "SIP कति मासिककिस्ताः दत्ताः, तत् लिखतु।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 फरवरी 2018 तः पूर्वतनः क्रयः अत्र न अन्तर्भूतः: तेषु 31 जनवरी 2018 मूल्यनियमः प्रवर्तते। तेभ्यः एककेभ्यः म्यूचुअल-फण्ड-"
        "करगणकम् उपयुङ्क्ताम्।",
    "The first withdrawal must come after the date you invested.": "प्रथमनिष्कासनं निवेशतिथेः अनन्तरं भवेत्।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "प्रथमनिष्कासनं 23 जुलाई 2024 तः पूर्वम्, यदा मूलधनलाभस्य अद्यतनदराः आरब्धाः। एतत् गणकं तस्याः तिथेः कृतनिष्कासनाय।",
    "<em>No tax</em> on these withdrawals": "एषु निष्कासनेषु <em>करः नास्ति</em>",
    "No tax on these withdrawals": "एषु निष्कासनेषु करः नास्ति",
    "SWP from the fund: tax": "निधेः SWP: करः", "Taken out": "निष्कासितम्", "Left at the end": "अन्ते अवशिष्टम्",
    "Tax on interest": "व्याजे करः",
    "Withdrawals made": "कतिवारं निष्कासनं जातम्", "Total withdrawn": "सकलनिष्कासनम्", "Of which your money back": "अस्मिन् भवतः स्वधनं प्रत्यागतम्",
    "Of which gain": "अस्मिन् लाभः", "Short-term gains, all years": "अल्पकालिकलाभः, सर्वाणि वर्षाणि", "Long-term gains, all years": "दीर्घकालिकलाभः, सर्वाणि वर्षाणि",
    "Tax, all years": "करः, सर्वाणि वर्षाणि", "In hand after tax": "करानन्तरं हस्ते", "Left in the fund at the end": "अन्ते निधौ अवशिष्टम्",
    "Withdrawn": "निष्कासितम्", "Your money back": "भवतः धनं प्रत्यागतम्", "Short-term gain": "अल्पकालिकलाभः", "Long-term gain": "दीर्घकालिकलाभः",
    "FD: tax on interest": "FD: व्याजे करः",
    "NAV path": "NAV गतिः", "Units bought": "क्रीतानि एककानि", "Value on the first withdrawal date": "प्रथमनिष्कासनतिथौ मूल्यम्",
    "Withdrawals": "निष्कासनम्", "Less your money back": "न्यूनम्: भवतः धनं प्रत्यागतम्", "What the units sold cost": "विक्रीतैककानां क्रयमूल्यम्",
    "Gains": "लाभः",
    "Extra tax on these gains on top of your other income, cess included": "भवतः अन्यायस्य उपरि एषु लाभेषु अतिरिक्तः करः, उपकर-(cess)-सहितः",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% प्रतिफले लाभः नास्ति: प्रत्येकं निष्कासनं भवतः स्वधनं यत् प्रत्यागच्छति, अतः करः नास्ति।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 अप्रैल 2023 तः क्रीतेषु ऋणनिधि-एककेषु</b>, यावत् अपि धारयतु, भवतः स्लैब-दरेण करः भवति (आयकर-अधिनियम, 2025 इत्यस्य धारा 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat तः: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "भवतः निष्कासने करः: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "भवान् $2 वारेषु सकलं $1 निष्कासयति; अस्मिन् $3 भवतः स्वधनं प्रत्यागतं $4 लाभः च।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "करः भवता निष्कासितधनस्य $1।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 निष्कासनेन सह धनं समाप्यते।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 अन्तिमनिष्कासनानन्तरं निधौ प्रायः $2 अवशिष्यते।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 मासः)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 मासाः)"),
    (r"^FD at " + RATE + r": tax$", "$1 इत्यत्र FD: करः"),
    (r"^(\d+) \(money runs out\)$", "$1 (धनं समाप्तम्)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 वारस्य निष्कासने 12 मासान् न्यूनं वा धृतानि एककानि विक्रीयन्ते</b>, येषु $2 करः भवति। 12 मासेभ्यः अधिकं धृतानि एककानि दीर्घकालिकानि।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 वारस्य निष्कासने 24 मासान् न्यूनं वा धृतानि एककानि विक्रीयन्ते</b>, येषु भवतः स्लैब-दरेण करः भवति। अधिककालं धारयति चेत् लाभे $2 करः।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "इक्विटी-निधिषु सूचीबद्धशेयर-पत्रेषु च दीर्घकालिकलाभाः, मिलित्वा, वर्षे $1 पर्यन्तं करमुक्ताः। तस्मिन् एव वर्षे विक्रीतानां शेयर-पत्राणाम् अन्यनिधीनां वा लाभाः अपि अस्याम् एव सीमायां गण्यन्ते।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>अत्र FD उपरि करः न्यूनः।</b> FD व्याजः स्लैब-दरैः करयोग्यः, यत्र मूलमुक्तिः करलाघवं (rebate; धारा 156, पूर्वं 87A) च तं समापयितुं शक्नुतः; "
     "नूतनव्यवस्थायां करलाघवं केवलं स्लैब-दरकरपर्यन्तम् (धारा 156(3)), अतः एतत् $1 $2 च दरयुक्तलाभस्य करे न प्रवर्तते।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "निष्कासनं $1 वर्षपर्यन्तं गणितं, यावत् एतत् गणकं गणयति।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "वर्षे $1% तः अधिकं प्रतिफलं वास्तविकं न; $2% गृहीतम्।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 किस्तपर्यन्तं SIP गण्यते; $2 गृहीताः।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "प्रथमनिष्कासनतिथिः न दत्ता: $1 गृहीता।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "प्रथमनिष्कासनं SIP अन्तिमकिस्तात् ($1) अनन्तरं भवेत्।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 दिनाङ्के प्रत्येककं $1 तः आरभ्य, प्रतिदिनगणनया वर्षे $3 वर्धते"),
    (r"^All on " + _SD + r"$", "सर्वं $1 दिनाङ्के"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 इत्यस्य $1 किस्ताः, $3 तः प्रतिमासम् एकः"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 निष्कासनानि, प्रत्येकं $2 पर्यन्तं, पुरातनतमानि एककानि प्रथमं विक्रीतानि"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "अल्पकालिकः $1, दीर्घकालिकः $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 करः"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 स्लैब-दरैः च। भवतः अन्यायस्य उपरि एषु लाभेषु अतिरिक्तः करः, उपकर-(cess)-सहितः"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "प्रतिफलं भवतः अनुमानम्: वास्तविकनिधेः NAV प्रतिदिनं परिवर्तते, अतः लाभः करः च भिन्नौ भविष्यतः। $1 अनन्तरं वर्षाणि $2 स्लैब-दरैः च गणितानि, "
     "भवतः अन्यायः च प्रतिवर्षं समानः मतः।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "मम SWP: $1 निष्कासितम्, 1 करवर्षे $2 करः।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "मम SWP: $1 निष्कासितम्, $3 करवर्षेषु $2 करः।"),
]
