"""Telugu page te/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "లక్షలు")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP పన్ను కాలిక్యులేటర్",
    title=f"SWP పన్ను కాలిక్యులేటర్: ఫండ్ నుంచి నెలవారీ విత్‌డ్రాపై పన్ను | {C.SITE_NAME}",
    desc="మ్యూచువల్ ఫండ్ నుంచి నెలవారీ విత్‌డ్రా (SWP) లో లాభంపై మాత్రమే పన్ను పడుతుంది. ప్రతి సంవత్సరం లాభం, పన్ను, చేతికి మిగిలే డబ్బు "
         "చూడండి, FD తో పోలికతో.",
    blurb="SWP ప్రతి విత్‌డ్రాలో లాభం, స్వల్పకాలికమా దీర్ఘకాలికమా, పన్ను, ప్రతి సంవత్సరం చేతికి మిగిలే డబ్బు, FD తో పోలికతో.",
    h1="SWP పన్ను కాలిక్యులేటర్",
    lede="సిస్టమాటిక్ విత్‌డ్రాయల్ ప్లాన్ (SWP) లో విత్‌డ్రా మొత్తంపై కాదు, అందులోని లాభంపై మాత్రమే పన్ను. పెట్టిన మొత్తం, నెలవారీ "
         "విత్‌డ్రా, అంచనా రాబడి నమోదు చేసి, సంవత్సరం వారీగా లాభం, పన్ను, చేతికి వచ్చిన డబ్బు చూడండి, ప్లాన్ ముగిసే వరకు లేదా డబ్బు అయిపోయే "
         "వరకు.",
    small=f"రాబడి మీ అంచనా. నిజమైన ఫండ్ NAV ప్రతి రోజూ మారుతుంది, కాబట్టి ప్రతి విత్‌డ్రా లాభం, పన్ను వేరుగా ఉంటాయి. {Y} తర్వాతి సంవత్సరాలను "
          f"{Y} రేట్లపై లెక్కించాం, మీ ఇతర ఆదాయం ప్రతి సంవత్సరం ఒకేలా ఉంటుందని అనుకున్నాం. ఎగ్జిట్ లోడ్, STT కలపలేదు. " + SHORT,
    secs=[("SWP పై పన్ను ఎలా పడుతుంది", [
        "ప్రతి విత్‌డ్రా ఒక అమ్మకం (redemption): మీకు డబ్బు ఇవ్వడానికి ఫండ్ ఆ రోజు NAV పై అవసరమైన యూనిట్లు అమ్ముతుంది. యూనిట్లు × NAV "
        "= మీకు వచ్చిన మొత్తం.",
        "పాత యూనిట్లు ముందు అమ్ముతారు, అంటే ముందు కొన్నవి ముందు అమ్మినట్టు (ఆదాయపు పన్ను చట్టం, 2025 లోని సెక్షన్ 67(7)(c)). SIP లో ప్రతి "
        "వాయిదా ఒక వేరే విడత.",
        "ప్రతి విత్‌డ్రాలో అమ్మిన యూనిట్ల ఖర్చు మీ సొంత డబ్బు తిరిగి రావడమే; దానిపై పన్ను లేదు. మిగిలిన భాగం మాత్రమే మూలధన లాభం "
        "(capital gain).",
        "ఈక్విటీ ఆధారిత ఫండ్: 12 నెలలకు మించి ఉంచిన యూనిట్లు దీర్ఘకాలికం. ఇతర హైబ్రిడ్ ఫండ్లు: 24 నెలలకు మించి. 1 ఏప్రిల్ 2023 "
        "నుంచి కొన్న డెట్ ఫండ్ యూనిట్లు: ఎంత కాలం ఉంచినా స్వల్పకాలికమే (సెక్షన్ 76).",
        f"సంవత్సరం లాభాలన్నీ కలిపి మీ ఇతర ఆదాయానికి పైన పన్ను: ఈక్విటీ ఫండ్లపై స్వల్పకాలిక లాభం {_ST}, దీర్ఘకాలిక లాభం సంవత్సరానికి "
        f"{_EX} కు పైన {_LT}; ఇతర హైబ్రిడ్ ఫండ్లపై మీ స్లాబ్ రేటు లేదా {_LT}; డెట్ ఫండ్లపై మీ స్లాబ్ రేటు."]),
          ("SWP పై పన్ను ఎందుకు తక్కువ కావచ్చు", [
        "మొదటి విత్‌డ్రాలలో ఎక్కువ భాగం మీ సొంత డబ్బే: యూనిట్లు కొంచెమే పెరిగితే ప్రతి విత్‌డ్రాలో పెద్ద భాగం అమ్మిన యూనిట్ల "
        "ఖర్చు, దానిపై పన్ను లేదు.",
        f"{_EX} పరిమితి సంవత్సరం మొత్తానికి: ఈక్విటీ ఫండ్లు, లిస్టెడ్ షేర్లపై దీర్ఘకాలిక లాభాలు, కలిపి, సంవత్సరానికి {_EX} వరకు పన్ను లేనివి. "
        "12 విత్‌డ్రాలుగా పంచిన చిన్న SWP ఈ పరిమితిలోనే ఉండవచ్చు.",
        "FD వడ్డీ మొత్తం ప్రతి సంవత్సరం మీ స్లాబ్ రేటుపై పన్ను పడుతుంది, మీరు తీసినా తీయకపోయినా. SWP లో తీసిన మొత్తంలోని లాభంపై మాత్రమే పన్ను.",
        f"ఈక్విటీ ఫండ్ మొదటి 12 నెలలు ఖరీదైనవి: 12 నెలలు లేదా తక్కువ ఉంచిన యూనిట్ల లాభంపై {_ST} పన్ను. పెట్టుబడి పెట్టిన 12 నెలల తర్వాత SWP మొదలుపెడితే "
        "ఇది తప్పుతుంది."]),
          ("ఇందులో లేనివి", [
        "నిజమైన NAV ప్రతి రోజూ మారుతుంది; ఇక్కడ రాబడి మీ అంచనా, ప్రతి సంవత్సరం ఒకేలా.",
        f"{Y} తర్వాతి పన్ను నియమాలు ఇంకా తెలియదు; తర్వాతి సంవత్సరాలను {Y} స్లాబ్‌లు, రేట్లపై లెక్కించాం.",
        "ఎగ్జిట్ లోడ్, STT, స్టాంప్ డ్యూటీ, గత సంవత్సరాల నుంచి ముందుకు తెచ్చిన నష్టం.",
        "1 ఫిబ్రవరి 2018 కి ముందు కొన్న యూనిట్లు (31 జనవరి 2018 విలువ నియమం), 1 ఏప్రిల్ 2023 కి ముందు కొని దీర్ఘకాలం ఉంచిన "
        "డెట్ యూనిట్లు: వీటికి ఇంగ్లీష్ పేజీలోని మ్యూచువల్ ఫండ్ పన్ను కాలిక్యులేటర్ చూడండి.",
        "TDS: నివాసి అమ్మకంపై ఫండ్ హౌస్ పన్ను కట్ చేయదు; ప్రవాసి (non-resident) అమ్మకంపై మూలం వద్ద పన్ను కట్ అవుతుంది."])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: మీరు నమోదు చేసిన రేటుతో వడ్డీ నెలవారీగా కలుపుతూ, ప్రతి సంవత్సరం మీ స్లాబ్ రేటుపై పన్ను; TDS కలపలేదు.",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "మీ పెట్టుబడి", "Amount you invested": "మీరు పెట్టిన మొత్తం",
    "The total you put in, in rupees": "మీరు పెట్టిన మొత్తం, రూపాయల్లో",
    "How you put it in": "ఎలా పెట్టారు", "All at once": "ఒకేసారి", "Monthly SIP": "నెలవారీ SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP మొత్తాన్ని సమాన నెలవారీ వాయిదాలుగా విభజిస్తుంది",
    "Invested on": "పెట్టుబడి తేదీ", "For a SIP, the date of the first instalment": "SIP అయితే, మొదటి వాయిదా తేదీ",
    "SIP instalments": "SIP వాయిదాలు", "Only for a SIP: how many months it ran (1 to 120)": "SIP కి మాత్రమే: ఎన్ని నెలలు నడిచింది (1 నుంచి 120)",
    "Type of fund": "ఫండ్ రకం",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "ఫండ్ ఫ్యాక్ట్‌షీట్ చూడండి: చట్టం దాని పేరును కాదు, అది దేనిలో పెట్టుబడి పెట్టిందో చూస్తుంది",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ఈక్విటీ ఆధారిత ఫండ్: 65% లేదా ఎక్కువ భారతీయ షేర్లలో (ఈక్విటీ, ఇండెక్స్, అగ్రెసివ్ హైబ్రిడ్)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "డెట్ ఫండ్: 65% కంటే ఎక్కువ డెట్, మనీ మార్కెట్‌లో (specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "ఇతర హైబ్రిడ్: భారతీయ షేర్లలో 65% కంటే తక్కువ, డెట్‌లో 65% మించకుండా",
    "The withdrawals": "విత్‌డ్రాలు", "First withdrawal on": "మొదటి విత్‌డ్రా తేదీ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "తర్వాత ప్రతి నెలా అదే రోజు విత్‌డ్రా. ఖాళీగా వదిలితే: వచ్చే నెల 1వ తేదీ.",
    "Monthly withdrawal": "నెలవారీ విత్‌డ్రా", "₹ taken out each month": "ప్రతి నెలా తీసే ₹",
    "For how many years": "ఎన్ని సంవత్సరాలు", "Up to 40": "40 వరకు",
    "Assumed return a year, %": "సంవత్సరానికి అంచనా రాబడి, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "ఇది అంచనా, జోస్యం కాదు: ఫండ్ విలువలు పెరుగుతాయి, తగ్గుతాయి. 0 అనుమతి ఉంది; 50 మించితే 50 కే పరిమితం.",
    "Compare with a fixed deposit": "ఫిక్స్‌డ్ డిపాజిట్‌తో పోల్చండి", "FD interest rate, % a year": "FD వడ్డీ రేటు, సంవత్సరానికి %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "మొదటి విత్‌డ్రా తేదీన ఫండ్ విలువను FD లో పెడితే, అదే నెలవారీ విత్‌డ్రాతో",
    "Your SWP, year by year": "మీ SWP, సంవత్సరం వారీగా",
    "Tax on a one-off redemption": "ఒకేసారి రిడెంప్షన్‌పై పన్ను",
    "FD, debt fund or arbitrage fund after tax": "పన్ను తర్వాత FD, డెట్ ఫండ్ లేదా ఆర్బిట్రేజ్ ఫండ్",
    "Advance tax on the gains": "లాభంపై ముందస్తు పన్ను",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "మీరు పెట్టిన మొత్తం నమోదు చేయండి.",
    "Add the date you invested (for a SIP, the first instalment).": "మీరు పెట్టుబడి పెట్టిన తేదీ చేర్చండి (SIP అయితే, మొదటి వాయిదా).",
    "Enter the monthly withdrawal.": "నెలవారీ విత్‌డ్రా నమోదు చేయండి.",
    "Enter for how many years you will withdraw.": "ఎన్ని సంవత్సరాలు విత్‌డ్రా చేస్తారో నమోదు చేయండి.",
    "Enter how many monthly SIP instalments you made.": "మీరు ఎన్ని నెలవారీ SIP వాయిదాలు కట్టారో నమోదు చేయండి.",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 ఫిబ్రవరి 2018 కి ముందటి కొనుగోళ్లు ఇక్కడ కవర్ కావు: వాటికి 31 జనవరి 2018 విలువ నియమం వర్తిస్తుంది. ఆ యూనిట్లకు మ్యూచువల్ ఫండ్ పన్ను కాలిక్యులేటర్ వాడండి."
        "",
    "The first withdrawal must come after the date you invested.": "మొదటి విత్‌డ్రా మీరు పెట్టుబడి పెట్టిన తేదీ తర్వాత ఉండాలి.",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "మొదటి విత్‌డ్రా 23 జూలై 2024 కి ముందు ఉంది, ఈనాటి మూలధన లాభాల రేట్లు అప్పటి నుంచే మొదలయ్యాయి. ఈ కాలిక్యులేటర్ ఆ తేదీ నుంచి విత్‌డ్రాలకు.",
    "<em>No tax</em> on these withdrawals": "ఈ విత్‌డ్రాలపై <em>పన్ను లేదు</em>",
    "No tax on these withdrawals": "ఈ విత్‌డ్రాలపై పన్ను లేదు",
    "SWP from the fund: tax": "ఫండ్ నుంచి SWP: పన్ను", "Taken out": "తీసినది", "Left at the end": "చివరికి మిగిలినది",
    "Tax on interest": "వడ్డీపై పన్ను",
    "Withdrawals made": "చేసిన విత్‌డ్రాలు", "Total withdrawn": "మొత్తం తీసినది", "Of which your money back": "అందులో మీ డబ్బు తిరిగి",
    "Of which gain": "అందులో లాభం", "Short-term gains, all years": "స్వల్పకాలిక లాభాలు, అన్ని సంవత్సరాలు", "Long-term gains, all years": "దీర్ఘకాలిక లాభాలు, అన్ని సంవత్సరాలు",
    "Tax, all years": "పన్ను, అన్ని సంవత్సరాలు", "In hand after tax": "పన్ను తర్వాత చేతికి", "Left in the fund at the end": "చివరికి ఫండ్‌లో మిగిలినది",
    "Withdrawn": "తీసినది", "Your money back": "మీ డబ్బు తిరిగి", "Short-term gain": "స్వల్పకాలిక లాభం", "Long-term gain": "దీర్ఘకాలిక లాభం",
    "FD: tax on interest": "FD: వడ్డీపై పన్ను",
    "NAV path": "NAV దారి", "Units bought": "కొన్న యూనిట్లు", "Value on the first withdrawal date": "మొదటి విత్‌డ్రా తేదీన విలువ",
    "Withdrawals": "విత్‌డ్రాలు", "Less your money back": "తీసివేయండి: మీ డబ్బు తిరిగి", "What the units sold cost": "అమ్మిన యూనిట్ల ఖర్చు",
    "Gains": "లాభాలు",
    "Extra tax on these gains on top of your other income, cess included": "మీ ఇతర ఆదాయానికి పైన ఈ లాభాలపై అదనపు పన్ను, సెస్‌తో",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% రాబడితో లాభం ఉండదు: ప్రతి విత్‌డ్రా మీ సొంత డబ్బు తిరిగి రావడమే, కాబట్టి పన్ను లేదు.",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 ఏప్రిల్ 2023 నుంచి కొన్న డెట్ ఫండ్ యూనిట్లపై</b> ఎంత కాలం ఉంచినా మీ స్లాబ్ రేటుపై పన్ను (ఆదాయపు పన్ను చట్టం, 2025 లోని సెక్షన్ 76).",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat నుంచి: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "మీ విత్‌డ్రాలపై పన్ను: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "మీరు $2 సార్లు మొత్తం $1 తీస్తారు; అందులో $3 మీ సొంత డబ్బు తిరిగి, $4 లాభం."),
    (r"^The tax is " + RATE + r" of what you take out\.$", "పన్ను మీరు తీసిన మొత్తంలో $1."),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 విత్‌డ్రాతో డబ్బు అయిపోతుంది."),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 చివరి విత్‌డ్రా తర్వాత ఫండ్‌లో సుమారు $2 మిగులుతుంది."),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 నెల)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 నెలలు)"),
    (r"^FD at " + RATE + r": tax$", "$1 వద్ద FD: పన్ను"),
    (r"^(\d+) \(money runs out\)$", "$1 (డబ్బు అయిపోయింది)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 విత్‌డ్రాలలో 12 నెలలు లేదా తక్కువ ఉంచిన యూనిట్లు అమ్ముతారు</b>, వాటిపై $2 పన్ను. 12 నెలలకు మించి ఉంచిన యూనిట్లు దీర్ఘకాలికం."),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 విత్‌డ్రాలలో 24 నెలలు లేదా తక్కువ ఉంచిన యూనిట్లు అమ్ముతారు</b>, వాటిపై మీ స్లాబ్ రేటుపై పన్ను. ఎక్కువ కాలం ఉంచితే లాభంపై $2 పన్ను."),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ఈక్విటీ ఫండ్లు, లిస్టెడ్ షేర్లపై దీర్ఘకాలిక లాభాలు, కలిపి, సంవత్సరానికి $1 వరకు పన్ను లేనివి. అదే సంవత్సరం అమ్మిన షేర్లు లేదా ఇతర ఫండ్ల లాభాలు కూడా ఇదే పరిమితిలో లెక్కకు వస్తాయి."),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>ఇక్కడ FD పై పన్ను తక్కువ.</b> FD వడ్డీపై స్లాబ్ రేట్లపై పన్ను, అక్కడ ప్రాథమిక మినహాయింపు, రిబేట్ (rebate; సెక్షన్ 156, ఇంతకు ముందు 87A) దాన్ని పూర్తిగా తీసేయవచ్చు; "
     "కొత్త విధానంలో రిబేట్ స్లాబ్ రేట్ల పన్ను వరకే (సెక్షన్ 156(3)), కాబట్టి ఇది $1, $2 లాభాల పన్నుకు వర్తించదు."),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "విత్‌డ్రాలను $1 సంవత్సరాల వరకు లెక్కించాం, ఈ కాలిక్యులేటర్ లెక్కించగలిగినంత."),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "సంవత్సరానికి $1% మించిన రాబడి వాస్తవం కాదు; $2% వాడాం."),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 వాయిదాల వరకు SIP లెక్కిస్తాం; $2 వాడాం."),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "మొదటి విత్‌డ్రా తేదీ ఇవ్వలేదు: $1 వాడాం."),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "మొదటి విత్‌డ్రా SIP చివరి వాయిదా ($1) తర్వాత ఉండాలి."),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 న ఒక్కో యూనిట్ $1 తో మొదలై, రోజు వారీగా సంవత్సరానికి $3 పెరుగుతుంది"),
    (r"^All on " + _SD + r"$", "అంతా $1 న"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 చొప్పున $1 వాయిదాలు, $3 నుంచి నెలకు ఒకటి"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 విత్‌డ్రాలు, ఒక్కొక్కటి $2 వరకు, పాత యూనిట్లు ముందు అమ్మారు"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "స్వల్పకాలికం $1, దీర్ఘకాలికం $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 పన్ను"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 స్లాబ్‌లు, రేట్లతో. మీ ఇతర ఆదాయానికి పైన ఈ లాభాలపై అదనపు పన్ను, సెస్ (cess) తో"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "రాబడి మీ అంచనా: నిజమైన ఫండ్ NAV ప్రతి రోజూ మారుతుంది, కాబట్టి లాభాలు, పన్ను వేరుగా ఉంటాయి. $1 తర్వాతి సంవత్సరాలను $2 స్లాబ్‌లు, రేట్లపై లెక్కించాం, "
     "మీ ఇతర ఆదాయం ప్రతి సంవత్సరం ఒకేలా ఉంటుందని అనుకున్నాం.$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "నా SWP: $1 తీశాను, 1 పన్ను సంవత్సరంలో $2 పన్ను."),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "నా SWP: $1 తీశాను, $3 పన్ను సంవత్సరాల్లో $2 పన్ను."),
]
