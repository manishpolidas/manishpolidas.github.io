"""Gujarati page gu/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "લાખ")   # ₹1.25 લાખ
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP ટેક્સ કેલ્ક્યુલેટર",
    title=f"SWP ટેક્સ કેલ્ક્યુલેટર: ફંડમાંથી દર મહિનાના ઉપાડ પર ટેક્સ | {C.SITE_NAME}",
    desc="મ્યુચ્યુઅલ ફંડમાંથી દર મહિનાના ઉપાડ (SWP)માં ફક્ત નફા પર ટેક્સ લાગે છે. દર વર્ષનો નફો, ટેક્સ અને હાથમાં બચેલા પૈસા "
         "જુઓ, FD સાથે સરખામણી સાથે.",
    blurb="SWPના દરેક ઉપાડમાં નફો, ટૂંકા કે લાંબા ગાળાનો, ટેક્સ અને દર વર્ષે હાથમાં બચેલા પૈસા, FD સાથે સરખામણી સાથે.",
    h1="SWP ટેક્સ કેલ્ક્યુલેટર",
    lede="સિસ્ટમેટિક વિડ્રૉઅલ પ્લાન (SWP)માં આખા ઉપાડ પર નહીં, ફક્ત તેની અંદરના નફા પર ટેક્સ લાગે છે. રોકેલી રકમ, દર મહિનાનો "
         "ઉપાડ અને એક અંદાજિત વળતર નાખો, અને વર્ષ-દર-વર્ષ નફો, ટેક્સ અને હાથમાં આવેલા પૈસા જુઓ, પ્લાન પૂરો થાય કે પૈસા ખૂટે "
         "ત્યાં સુધી.",
    small=f"વળતર તમારો અંદાજ છે. ખરેખરના ફંડનો NAV દરરોજ બદલાય છે, એટલે દરેક ઉપાડનો નફો અને ટેક્સ જુદો હશે. {Y} પછીનાં વર્ષ "
          f"{Y}ના દરે ગણ્યાં છે, અને તમારી બીજી આવક દર વર્ષે સરખી ગણી છે. એક્ઝિટ લોડ અને STT સામેલ નથી. " + SHORT,
    secs=[("SWP પર ટેક્સ કેવી રીતે લાગે છે", [
        "દરેક ઉપાડ એક વેચાણ (redemption) છે: તમને પૈસા આપવા ફંડ એ દિવસના NAV પર જરૂરી યુનિટ વેચે છે. યુનિટ × NAV "
        "= તમને મળેલી રકમ.",
        "સૌથી જૂનાં યુનિટ પહેલાં વેચાય છે, એટલે કે જે પહેલાં ખરીદ્યું, તે પહેલાં વેચાયું (આવકવેરા અધિનિયમ, 2025ની કલમ 67(7)(c)). SIPમાં દરેક "
        "હપ્તો અલગ ખેપ છે.",
        "દરેક ઉપાડમાં વેચાયેલાં યુનિટની કિંમત તમારા પોતાના પૈસા છે જે પાછા આવે છે; એના પર ટેક્સ નથી. ફક્ત બાકીનો ભાગ કેપિટલ ગેઇન "
        "(capital gain) છે.",
        "ઇક્વિટી-લક્ષી ફંડ: 12 મહિનાથી વધુ રાખેલાં યુનિટ લાંબા ગાળાનાં. બીજા હાઇબ્રિડ ફંડ: 24 મહિનાથી વધુ. 1 એપ્રિલ 2023 "
        "થી ખરીદેલાં ડેટ ફંડ યુનિટ: ગમે તેટલો સમય રાખો, ટૂંકા ગાળાનાં (કલમ 76).",
        f"વર્ષનો બધો નફો ઉમેરીને તમારી બીજી આવક ઉપર ટેક્સ લાગે છે: ઇક્વિટી ફંડ પર ટૂંકા ગાળાનો નફો {_ST}, લાંબા ગાળાનો નફો વર્ષે "
        f"{_EX}થી ઉપર {_LT}; બીજા હાઇબ્રિડ ફંડ પર તમારો સ્લેબ દર કે {_LT}; ડેટ ફંડ પર તમારો સ્લેબ દર."]),
          ("SWP પર ટેક્સ ઓછો કેમ લાગી શકે", [
        "શરૂઆતના ઉપાડમાં મોટા ભાગે તમારા પોતાના પૈસા હોય છે: યુનિટ ઓછાં વધ્યાં હોય તો દરેક ઉપાડનો મોટો ભાગ વેચાયેલાં યુનિટની "
        "કિંમત છે, જેના પર ટેક્સ નથી.",
        f"{_EX}ની મર્યાદા આખા વર્ષની છે: ઇક્વિટી ફંડ અને લિસ્ટેડ શેર પર લાંબા ગાળાનો નફો, મળીને, વર્ષે {_EX} સુધી ટેક્સ-ફ્રી છે. "
        "12 ઉપાડમાં વહેંચાઈને નાનો SWP આની અંદર રહી શકે.",
        "FDનું આખું વ્યાજ દર વર્ષે તમારા સ્લેબ દરે કરપાત્ર છે, તમે ઉપાડો કે નહીં. SWPમાં ફક્ત ઉપાડેલી રકમના નફા પર ટેક્સ લાગે છે.",
        f"ઇક્વિટી ફંડના પહેલા 12 મહિના મોંઘા છે: 12 મહિના કે ઓછો સમય રાખેલાં યુનિટના નફા પર {_ST} ટેક્સ. રોકાણના 12 મહિના પછી SWP શરૂ કરવાથી "
        "આ બચે છે."]),
          ("આમાં શું સામેલ નથી", [
        "ખરેખરનો NAV દરરોજ બદલાય છે; અહીં વળતર તમારો અંદાજ છે અને દર વર્ષે સરખું.",
        f"{Y} પછીના ટેક્સ નિયમો હજી ખબર નથી; પછીનાં વર્ષ {Y}ના સ્લેબ અને દરે ગણ્યાં છે.",
        "એક્ઝિટ લોડ, STT અને સ્ટેમ્પ ડ્યૂટી, અને પાછલાં વર્ષોથી આગળ લાવેલું નુકસાન.",
        "1 ફેબ્રુઆરી 2018 પહેલાં ખરીદેલાં યુનિટ (31 જાન્યુઆરી 2018ના મૂલ્યનો નિયમ), અને 1 એપ્રિલ 2023 પહેલાં ખરીદેલાં, લાંબા ગાળા માટે રાખેલાં "
        "ડેટ યુનિટ: એના માટે અંગ્રેજી પેજનું મ્યુચ્યુઅલ ફંડ ટેક્સ કેલ્ક્યુલેટર જુઓ.",
        "TDS: નિવાસીના વેચાણ પર ફંડ હાઉસ ટેક્સ કાપતું નથી; બિન-નિવાસી (non-resident)ના વેચાણ પર સ્રોત પર ટેક્સ કપાય છે."])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: વ્યાજ દર મહિને તમે નાખેલા દરે ઉમેરાય છે અને દર વર્ષે તમારા સ્લેબ દરે કરપાત્ર છે; TDS સામેલ નથી.",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "તમારું રોકાણ", "Amount you invested": "તમે રોકેલી રકમ",
    "The total you put in, in rupees": "તમે મૂકેલી કુલ રકમ, રૂપિયામાં",
    "How you put it in": "તમે કેવી રીતે મૂક્યા", "All at once": "એક સાથે", "Monthly SIP": "માસિક SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP રકમને સરખા માસિક હપ્તામાં વહેંચે છે",
    "Invested on": "રોકાણની તારીખ", "For a SIP, the date of the first instalment": "SIP માટે, પહેલા હપ્તાની તારીખ",
    "SIP instalments": "SIPના હપ્તા", "Only for a SIP: how many months it ran (1 to 120)": "ફક્ત SIP માટે: કેટલા મહિના ચાલી (1થી 120)",
    "Type of fund": "ફંડનો પ્રકાર",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "ફંડની ફૅક્ટશીટ જુઓ: કાયદો તેના નામ પરથી નહીં, તેમાં શું છે તે પરથી ચાલે છે",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ઇક્વિટી-લક્ષી ફંડ: 65% કે વધુ ભારતીય શેરમાં (ઇક્વિટી, ઇન્ડેક્સ, એગ્રેસિવ હાઇબ્રિડ)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ડેટ ફંડ: 65%થી વધુ ડેટ અને મની માર્કેટમાં (specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "બીજો હાઇબ્રિડ: 65%થી ઓછું ભારતીય શેરમાં અને 65%થી વધુ ડેટમાં નહીં",
    "The withdrawals": "ઉપાડ", "First withdrawal on": "પહેલો ઉપાડ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "પછી દર મહિને એ જ દિવસે ઉપાડ થાય છે. ખાલી: આવતા મહિનાની 1 તારીખ.",
    "Monthly withdrawal": "માસિક ઉપાડ", "₹ taken out each month": "દર મહિને ઉપાડેલા ₹",
    "For how many years": "કેટલાં વર્ષ માટે", "Up to 40": "40 સુધી",
    "Assumed return a year, %": "ધારેલું વાર્ષિક વળતર, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "ધારણા છે, આગાહી નહીં: ફંડની કિંમત વધે-ઘટે છે. 0 ચાલે; 50થી ઉપર મર્યાદિત થાય છે.",
    "Compare with a fixed deposit": "ફિક્સ્ડ ડિપોઝિટ સાથે સરખાવો", "FD interest rate, % a year": "FDનો વ્યાજ દર, વર્ષે %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "પહેલા ઉપાડની તારીખે ફંડનું મૂલ્ય FDમાં મૂક્યું હોય, એ જ માસિક ઉપાડ સાથે",
    "Your SWP, year by year": "તમારો SWP, વર્ષ-દર-વર્ષ",
    "Tax on a one-off redemption": "એક સાથે વેચાણ (redemption) પર ટેક્સ",
    "FD, debt fund or arbitrage fund after tax": "ટેક્સ પછી FD, ડેટ ફંડ કે આર્બિટ્રાજ ફંડ",
    "Advance tax on the gains": "નફા પર એડવાન્સ ટેક્સ",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "તમે રોકેલી રકમ નાખો.",
    "Add the date you invested (for a SIP, the first instalment).": "તમે રોકાણ કર્યું તે તારીખ ઉમેરો (SIP માટે, પહેલો હપ્તો).",
    "Enter the monthly withdrawal.": "માસિક ઉપાડ નાખો.",
    "Enter for how many years you will withdraw.": "તમે કેટલાં વર્ષ ઉપાડશો તે નાખો.",
    "Enter how many monthly SIP instalments you made.": "તમે કેટલા માસિક SIP હપ્તા ભર્યા તે નાખો.",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 ફેબ્રુઆરી 2018 પહેલાંની ખરીદી અહીં આવરી લેવાતી નથી: તેના પર 31 જાન્યુઆરી 2018ના મૂલ્યનો નિયમ લાગુ પડે છે. "
        "એ યુનિટ માટે મ્યુચ્યુઅલ ફંડ ટેક્સ કેલ્ક્યુલેટર વાપરો.",
    "The first withdrawal must come after the date you invested.": "પહેલો ઉપાડ રોકાણની તારીખ પછી હોવો જોઈએ.",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "પહેલો ઉપાડ 23 જુલાઈ 2024 પહેલાંનો છે, જ્યારે આજના કેપિટલ ગેઇનના દર શરૂ થયા. આ કેલ્ક્યુલેટર એ તારીખથી થતા ઉપાડ માટે છે.",
    "<em>No tax</em> on these withdrawals": "આ ઉપાડ પર <em>કોઈ ટેક્સ નહીં</em>",
    "No tax on these withdrawals": "આ ઉપાડ પર કોઈ ટેક્સ નહીં",
    "SWP from the fund: tax": "ફંડમાંથી SWP: ટેક્સ", "Taken out": "ઉપાડેલું", "Left at the end": "અંતે બાકી",
    "Tax on interest": "વ્યાજ પર ટેક્સ",
    "Withdrawals made": "થયેલા ઉપાડ", "Total withdrawn": "કુલ ઉપાડ", "Of which your money back": "એમાંથી તમારા પૈસા પાછા",
    "Of which gain": "એમાંથી નફો", "Short-term gains, all years": "ટૂંકા ગાળાનો નફો, બધાં વર્ષ", "Long-term gains, all years": "લાંબા ગાળાનો નફો, બધાં વર્ષ",
    "Tax, all years": "ટેક્સ, બધાં વર્ષ", "In hand after tax": "ટેક્સ પછી હાથમાં", "Left in the fund at the end": "અંતે ફંડમાં બાકી",
    "Withdrawn": "ઉપાડેલું", "Your money back": "તમારા પૈસા પાછા", "Short-term gain": "ટૂંકા ગાળાનો નફો", "Long-term gain": "લાંબા ગાળાનો નફો",
    "FD: tax on interest": "FD: વ્યાજ પર ટેક્સ",
    "NAV path": "NAVનો માર્ગ", "Units bought": "ખરીદેલાં યુનિટ", "Value on the first withdrawal date": "પહેલા ઉપાડની તારીખે મૂલ્ય",
    "Withdrawals": "ઉપાડ", "Less your money back": "બાદ: તમારા પૈસા પાછા", "What the units sold cost": "વેચાયેલાં યુનિટની કિંમત",
    "Gains": "નફો",
    "Extra tax on these gains on top of your other income, cess included": "તમારી બીજી આવક ઉપર આ નફા પર વધારાનો ટેક્સ, સેસ સહિત",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% વળતર સાથે કોઈ નફો નથી: દરેક ઉપાડ તમારા પોતાના પૈસા પાછા છે, એટલે કોઈ ટેક્સ નથી.",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 એપ્રિલ 2023થી ખરીદેલાં ડેટ ફંડ યુનિટ</b> પર ગમે તેટલો સમય રાખો, તમારા સ્લેબ દરે ટેક્સ લાગે છે (આવકવેરા અધિનિયમ, 2025ની કલમ 76).",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat તરફથી: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "તમારા ઉપાડ પર ટેક્સ: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "તમે $2 વારમાં કુલ $1 ઉપાડો છો; એમાંથી $3 તમારા પોતાના પૈસા પાછા છે અને $4 નફો છે."),
    (r"^The tax is " + RATE + r" of what you take out\.$", "ટેક્સ તમે ઉપાડેલી રકમના $1 છે."),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1ના ઉપાડ સાથે પૈસા ખૂટી જાય છે."),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1ના છેલ્લા ઉપાડ પછી ફંડમાં આશરે $2 બાકી રહે છે."),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 મહિનો)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 મહિના)"),
    (r"^FD at " + RATE + r": tax$", "$1 પર FD: ટેક્સ"),
    (r"^(\d+) \(money runs out\)$", "$1 (પૈસા ખૂટ્યા)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 વારના ઉપાડમાં 12 મહિના કે ઓછો સમય રાખેલાં યુનિટ વેચાય છે</b>, જેના પર $2 ટેક્સ લાગે છે. 12 મહિનાથી વધુ રાખેલાં યુનિટ લાંબા ગાળાનાં છે."),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 વારના ઉપાડમાં 24 મહિના કે ઓછો સમય રાખેલાં યુનિટ વેચાય છે</b>, જેના પર તમારા સ્લેબ દરે ટેક્સ લાગે છે. વધુ સમય રાખો તો નફા પર $2 ટેક્સ."),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ઇક્વિટી ફંડ અને લિસ્ટેડ શેર પર લાંબા ગાળાનો નફો, મળીને, વર્ષે $1 સુધી ટેક્સ-ફ્રી છે. એ જ વર્ષે વેચેલા શેર કે બીજા ફંડનો નફો પણ આ જ મર્યાદામાં ગણાય છે."),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>અહીં FD પર ટેક્સ ઓછો છે.</b> FDનું વ્યાજ સ્લેબ દરે કરપાત્ર છે, જ્યાં બેઝિક મુક્તિ અને રિબેટ (rebate; કલમ 156, પહેલાં 87A) તેને ખતમ કરી શકે; "
     "નવી વ્યવસ્થામાં રિબેટ ફક્ત સ્લેબ દરવાળા ટેક્સ સુધી છે (કલમ 156(3)), એટલે એ $1 અને $2વાળા નફાના ટેક્સ પર લાગતું નથી."),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "ઉપાડ $1 વર્ષ સુધી ગણ્યા છે, જેટલું આ કેલ્ક્યુલેટર ગણે છે."),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "વર્ષે $1%થી વધુ વળતર વાસ્તવિક નથી; $2% લીધું છે."),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 હપ્તા સુધીની SIP ગણાય છે; $2 લીધા છે."),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "પહેલા ઉપાડની તારીખ આપી નથી: $1 લીધી છે."),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "પહેલો ઉપાડ SIPના છેલ્લા હપ્તા ($1) પછી હોવો જોઈએ."),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2ના રોજ યુનિટ દીઠ $1થી શરૂ, દરરોજના હિસાબે વર્ષે $3 વધે છે"),
    (r"^All on " + _SD + r"$", "બધું $1ના રોજ"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2ના $1 હપ્તા, $3થી દર મહિને એક"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 ઉપાડ, દરેક $2 સુધી, સૌથી જૂનાં યુનિટ પહેલાં વેચાયાં"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "ટૂંકા ગાળાનો $1, લાંબા ગાળાનો $2"),
    (r"^Tax for " + _Y2 + r"$", "$1નો ટેક્સ"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1ના સ્લેબ અને દરે. તમારી બીજી આવક ઉપર આ નફા પર વધારાનો ટેક્સ, સેસ (cess) સહિત"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "વળતર તમારો અંદાજ છે: ખરેખરના ફંડનો NAV દરરોજ બદલાય છે, એટલે નફો અને ટેક્સ જુદા હશે. $1 પછીનાં વર્ષ $2ના સ્લેબ અને દરે ગણ્યાં છે, "
     "અને તમારી બીજી આવક દર વર્ષે સરખી ગણી છે.$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "મારો SWP: $1 ઉપાડ્યા, 1 ટેક્સ વર્ષમાં $2 ટેક્સ."),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "મારો SWP: $1 ઉપાડ્યા, $3 ટેક્સ વર્ષમાં $2 ટેક્સ."),
]
