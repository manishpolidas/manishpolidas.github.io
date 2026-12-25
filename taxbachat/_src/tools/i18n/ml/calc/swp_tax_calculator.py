"""Malayalam page ml/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "ലക്ഷം")   # ₹1.25 ലക്ഷം
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP നികുതി കാൽക്കുലേറ്റർ",
    title=f"SWP നികുതി കാൽക്കുലേറ്റർ: ഫണ്ടിൽ നിന്നുള്ള മാസ പിൻവലിക്കലിനുള്ള നികുതി | {C.SITE_NAME}",
    desc="മ്യൂച്വൽ ഫണ്ടിൽ നിന്നുള്ള മാസ പിൻവലിക്കലിൽ (SWP) നേട്ടത്തിന് മാത്രമേ നികുതിയുള്ളൂ. ഓരോ വർഷത്തെയും നേട്ടം, നികുതി, കൈയിൽ കിട്ടുന്ന പണം എന്നിവ FD-യുമായുള്ള താരതമ്യത്തോടെ കാണുക.",
    blurb="SWP-യിലെ ഓരോ പിൻവലിക്കലിലെയും നേട്ടം, ഹ്രസ്വകാലമോ ദീർഘകാലമോ, നികുതി, ഓരോ വർഷവും കൈയിൽ കിട്ടുന്ന പണം, FD-യുമായുള്ള താരതമ്യത്തോടെ.",
    h1="SWP നികുതി കാൽക്കുലേറ്റർ",
    lede="സിസ്റ്റമാറ്റിക് വിത്ഡ്രോവൽ പ്ലാനിൽ (SWP) മുഴുവൻ പിൻവലിക്കലിനല്ല, അതിനുള്ളിലെ നേട്ടത്തിന് മാത്രമാണ് നികുതി. നിക്ഷേപിച്ച തുക, മാസ പിൻവലിക്കൽ, കണക്കാക്കിയ റിട്ടേൺ എന്നിവ നൽകി, പ്ലാൻ അവസാനിക്കുന്നതുവരെയോ പണം തീരുന്നതുവരെയോ വർഷം തോറുമുള്ള നേട്ടം, നികുതി, കൈയിൽ കിട്ടുന്ന പണം എന്നിവ കാണുക.",
    small=f"റിട്ടേൺ നിങ്ങളുടെ അനുമാനമാണ്. യഥാർത്ഥ ഫണ്ടിന്റെ NAV ദിവസവും മാറും, അതിനാൽ ഓരോ പിൻവലിക്കലിന്റെയും നേട്ടവും നികുതിയും വ്യത്യസ്തമാകും. {Y}-ന് ശേഷമുള്ള വർഷങ്ങൾ " f"{Y}-ലെ നിരക്കുകളിലാണ് കണക്കാക്കിയത്, നിങ്ങളുടെ മറ്റ് വരുമാനം എല്ലാ വർഷവും ഒരുപോലെയാണെന്ന് കണക്കാക്കുന്നു. എക്സിറ്റ് ലോഡും STT-യും ഉൾപ്പെടുത്തിയിട്ടില്ല. " + SHORT,
    secs=[("SWP-ക്ക് നികുതി എങ്ങനെ", [
        "ഓരോ പിൻവലിക്കലും ഒരു വിൽപ്പനയാണ് (redemption): നിങ്ങൾക്ക് പണം നൽകാൻ ഫണ്ട് അന്നത്തെ NAV-യിൽ ആവശ്യമായ യൂണിറ്റുകൾ വിൽക്കുന്നു. യൂണിറ്റുകൾ × NAV = നിങ്ങൾക്ക് ലഭിക്കുന്ന തുക.",
        "ഏറ്റവും പഴയ യൂണിറ്റുകൾ ആദ്യം വിൽക്കും, അതായത് ആദ്യം വാങ്ങിയത് ആദ്യം വിൽക്കും (ആദായനികുതി നിയമം, 2025-ലെ സെക്ഷൻ 67(7)(c)). SIP-യിൽ ഓരോ ഗഡുവും വെവ്വേറെ ബാച്ചാണ്.",
        "ഓരോ പിൻവലിക്കലിലും വിറ്റ യൂണിറ്റുകളുടെ ചെലവ് തിരികെ വരുന്ന നിങ്ങളുടെ സ്വന്തം പണമാണ്; അതിന് നികുതിയില്ല. ബാക്കി ഭാഗം മാത്രമാണ് മൂലധന നേട്ടം (capital gain).",
        "ഇക്വിറ്റി അധിഷ്ഠിത ഫണ്ട്: 12 മാസത്തിൽ കൂടുതൽ കൈവശം വച്ച യൂണിറ്റുകൾ ദീർഘകാലം. മറ്റ് ഹൈബ്രിഡ് ഫണ്ടുകൾ: 24 മാസത്തിൽ കൂടുതൽ. 1 ഏപ്രിൽ 2023 മുതൽ വാങ്ങിയ ഡെറ്റ് ഫണ്ട് യൂണിറ്റുകൾ: എത്ര കാലം വച്ചാലും ഹ്രസ്വകാലം (സെക്ഷൻ 76).",
        f"വർഷത്തിലെ എല്ലാ നേട്ടങ്ങളും കൂട്ടി നിങ്ങളുടെ മറ്റ് വരുമാനത്തിന് മുകളിൽ നികുതി ചുമത്തും: ഇക്വിറ്റി ഫണ്ടുകളിൽ ഹ്രസ്വകാല നേട്ടത്തിന് {_ST}, ദീർഘകാല നേട്ടത്തിന് വർഷം " f"{_EX}-ന് മുകളിൽ {_LT}; മറ്റ് ഹൈബ്രിഡ് ഫണ്ടുകളിൽ നിങ്ങളുടെ സ്ലാബ് നിരക്ക് അല്ലെങ്കിൽ {_LT}; ഡെറ്റ് ഫണ്ടുകളിൽ നിങ്ങളുടെ സ്ലാബ് നിരക്ക്."]),
          ("SWP-ക്ക് നികുതി കുറയാവുന്നത് എന്തുകൊണ്ട്", [
        "ആദ്യ പിൻവലിക്കലുകളിൽ കൂടുതലും നിങ്ങളുടെ സ്വന്തം പണമാണ്: യൂണിറ്റുകൾ അധികം വളർന്നിട്ടില്ലെങ്കിൽ ഓരോ പിൻവലിക്കലിന്റെയും വലിയ ഭാഗം വിറ്റ യൂണിറ്റുകളുടെ ചെലവാണ്, അതിന് നികുതിയില്ല.",
        f"{_EX} പരിധി വർഷത്തേക്കുള്ളതാണ്: ഇക്വിറ്റി ഫണ്ടുകളിലും ലിസ്റ്റഡ് ഓഹരികളിലുമുള്ള ദീർഘകാല നേട്ടം, ചേർത്ത്, വർഷം {_EX} വരെ നികുതിയില്ലാത്തതാണ്. " "12 പിൻവലിക്കലുകളായി വിഭജിച്ച ഒരു ചെറിയ SWP ഇതിനുള്ളിൽ നിൽക്കാം.",
        "FD-യുടെ മുഴുവൻ പലിശയ്ക്കും, പിൻവലിച്ചാലും ഇല്ലെങ്കിലും, ഓരോ വർഷവും നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ നികുതി ബാധകമാണ്. SWP-യിൽ പിൻവലിച്ച തുകയിലെ നേട്ടത്തിന് മാത്രമാണ് നികുതി.",
        f"ഇക്വിറ്റി ഫണ്ടിന്റെ ആദ്യ 12 മാസം ചെലവേറിയതാണ്: 12 മാസമോ അതിൽ കുറവോ കൈവശം വച്ച യൂണിറ്റുകളുടെ നേട്ടത്തിന് {_ST} നികുതി. നിക്ഷേപിച്ച് 12 മാസത്തിന് ശേഷം SWP തുടങ്ങിയാൽ " "ഇത് ഒഴിവാക്കാം."]),
          ("ഇതിൽ ഉൾപ്പെടാത്തത്", [
        "യഥാർത്ഥ NAV ദിവസവും മാറും; ഇവിടെ റിട്ടേൺ നിങ്ങളുടെ അനുമാനമാണ്, എല്ലാ വർഷവും ഒരുപോലെ.",
        f"{Y}-ന് ശേഷമുള്ള നികുതി നിയമങ്ങൾ ഇതുവരെ അറിയില്ല; പിന്നീടുള്ള വർഷങ്ങൾ {Y}-ലെ സ്ലാബുകളിലും നിരക്കുകളിലുമാണ് കണക്കാക്കിയത്.",
        "എക്സിറ്റ് ലോഡ്, STT, സ്റ്റാമ്പ് ഡ്യൂട്ടി, മുൻ വർഷങ്ങളിൽ നിന്ന് കൊണ്ടുവന്ന നഷ്ടം.",
        "1 ഫെബ്രുവരി 2018-ന് മുമ്പ് വാങ്ങിയ യൂണിറ്റുകൾ (31 ജനുവരി 2018-ലെ മൂല്യ നിയമം), 1 ഏപ്രിൽ 2023-ന് മുമ്പ് വാങ്ങി ദീർഘകാലം കൈവശം വച്ച ഡെറ്റ് യൂണിറ്റുകൾ: ഇവയ്ക്ക് ഇംഗ്ലീഷ് പേജിലെ മ്യൂച്വൽ ഫണ്ട് നികുതി കാൽക്കുലേറ്റർ കാണുക.",
        "TDS: റസിഡന്റിന്റെ വിൽപ്പനയിൽ ഫണ്ട് ഹൗസ് നികുതി പിടിക്കില്ല; നോൺ-റസിഡന്റിന്റെ (non-resident) വിൽപ്പനയിൽ സ്രോതസ്സിൽ നികുതി പിടിക്കും."])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: നിങ്ങൾ നൽകിയ നിരക്കിൽ പലിശ മാസം തോറും ചേർത്ത്, ഓരോ വർഷവും നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ നികുതി; TDS ഉൾപ്പെടുത്തിയിട്ടില്ല.",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "നിങ്ങളുടെ നിക്ഷേപം", "Amount you invested": "നിങ്ങൾ നിക്ഷേപിച്ച തുക",
    "The total you put in, in rupees": "നിങ്ങൾ ഇട്ട ആകെ തുക, രൂപയിൽ",
    "How you put it in": "നിങ്ങൾ എങ്ങനെ നിക്ഷേപിച്ചു", "All at once": "ഒറ്റത്തവണയായി", "Monthly SIP": "മാസ SIP",
    "A SIP splits the amount into equal monthly instalments": "ഒരു SIP തുകയെ തുല്യ മാസ ഗഡുക്കളായി വിഭജിക്കുന്നു",
    "Invested on": "നിക്ഷേപിച്ചത്", "For a SIP, the date of the first instalment": "SIP-ക്ക്, ആദ്യ ഗഡുവിന്റെ തീയതി",
    "SIP instalments": "SIP ഗഡുക്കൾ", "Only for a SIP: how many months it ran (1 to 120)": "SIP-ക്ക് മാത്രം: എത്ര മാസം തുടർന്നു (1 മുതൽ 120 വരെ)",
    "Type of fund": "ഫണ്ടിന്റെ തരം",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "ഫണ്ടിന്റെ ഫാക്ട്ഷീറ്റ് പരിശോധിക്കുക: നിയമം അതിന്റെ പേരല്ല, അത് കൈവശം വയ്ക്കുന്നതാണ് നോക്കുന്നത്",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ഇക്വിറ്റി അധിഷ്ഠിത ഫണ്ട്: 65%-ഓ അതിൽ കൂടുതലോ ഇന്ത്യൻ ഓഹരികളിൽ (ഇക്വിറ്റി, ഇൻഡെക്സ്, അഗ്രസീവ് ഹൈബ്രിഡ്)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ഡെറ്റ് ഫണ്ട്: 65%-ൽ കൂടുതൽ ഡെറ്റിലും മണി മാർക്കറ്റിലും (നിർദ്ദിഷ്ട മ്യൂച്വൽ ഫണ്ട്)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "മറ്റ് ഹൈബ്രിഡ്: ഇന്ത്യൻ ഓഹരികളിൽ 65%-ൽ താഴെ, ഡെറ്റിൽ 65%-ൽ കൂടാതെ",
    "The withdrawals": "പിൻവലിക്കലുകൾ", "First withdrawal on": "ആദ്യ പിൻവലിക്കൽ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "തുടർന്ന് എല്ലാ മാസവും അതേ ദിവസം പിൻവലിക്കും. ശൂന്യമെങ്കിൽ: അടുത്ത മാസം 1-ാം തീയതി.",
    "Monthly withdrawal": "മാസ പിൻവലിക്കൽ", "₹ taken out each month": "ഓരോ മാസവും പിൻവലിക്കുന്ന ₹",
    "For how many years": "എത്ര വർഷത്തേക്ക്", "Up to 40": "40 വരെ",
    "Assumed return a year, %": "വർഷം കണക്കാക്കിയ റിട്ടേൺ, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "ഒരു അനുമാനം, പ്രവചനമല്ല: ഫണ്ട് മൂല്യങ്ങൾ കൂടുകയും കുറയുകയും ചെയ്യും. 0 അനുവദനീയം; 50-ന് മുകളിൽ പരിമിതപ്പെടുത്തും.",
    "Compare with a fixed deposit": "ഒരു സ്ഥിര നിക്ഷേപവുമായി (FD) താരതമ്യം ചെയ്യുക", "FD interest rate, % a year": "FD പലിശ നിരക്ക്, വർഷം %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "ആദ്യ പിൻവലിക്കൽ തീയതിയിലെ ഫണ്ടിന്റെ മൂല്യം ഒരു FD-യിൽ ഇട്ട്, അതേ മാസ പിൻവലിക്കലോടെ",
    "Your SWP, year by year": "നിങ്ങളുടെ SWP, വർഷം തോറും",
    "Tax on a one-off redemption": "ഒറ്റത്തവണ റിഡംപ്ഷനുള്ള നികുതി",
    "FD, debt fund or arbitrage fund after tax": "നികുതിക്ക് ശേഷം FD, ഡെറ്റ് ഫണ്ട് അല്ലെങ്കിൽ ആർബിട്രേജ് ഫണ്ട്",
    "Advance tax on the gains": "നേട്ടങ്ങൾക്കുള്ള മുൻകൂർ നികുതി",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "നിങ്ങൾ നിക്ഷേപിച്ച തുക നൽകുക.",
    "Add the date you invested (for a SIP, the first instalment).": "നിങ്ങൾ നിക്ഷേപിച്ച തീയതി ചേർക്കുക (SIP-ക്ക്, ആദ്യ ഗഡു).",
    "Enter the monthly withdrawal.": "മാസ പിൻവലിക്കൽ നൽകുക.",
    "Enter for how many years you will withdraw.": "എത്ര വർഷം പിൻവലിക്കുമെന്ന് നൽകുക.",
    "Enter how many monthly SIP instalments you made.": "എത്ര മാസ SIP ഗഡുക്കൾ അടച്ചുവെന്ന് നൽകുക.",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 ഫെബ്രുവരി 2018-ന് മുമ്പുള്ള വാങ്ങലുകൾ ഇവിടെ ഉൾപ്പെടുന്നില്ല: അവയ്ക്ക് 31 ജനുവരി 2018-ലെ മൂല്യ നിയമം ബാധകമാണ്. ആ യൂണിറ്റുകൾക്ക് മ്യൂച്വൽ ഫണ്ട് നികുതി കാൽക്കുലേറ്റർ ഉപയോഗിക്കുക.",
    "The first withdrawal must come after the date you invested.": "ആദ്യ പിൻവലിക്കൽ നിങ്ങൾ നിക്ഷേപിച്ച തീയതിക്ക് ശേഷമായിരിക്കണം.",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "ആദ്യ പിൻവലിക്കൽ, ഇന്നത്തെ മൂലധന നേട്ട നിരക്കുകൾ തുടങ്ങിയ 23 ജൂലൈ 2024-ന് മുമ്പാണ്. ആ തീയതി മുതലുള്ള പിൻവലിക്കലുകൾക്കാണ് ഈ കാൽക്കുലേറ്റർ.",
    "<em>No tax</em> on these withdrawals": "ഈ പിൻവലിക്കലുകൾക്ക് <em>നികുതിയില്ല</em>",
    "No tax on these withdrawals": "ഈ പിൻവലിക്കലുകൾക്ക് നികുതിയില്ല",
    "SWP from the fund: tax": "ഫണ്ടിൽ നിന്നുള്ള SWP: നികുതി", "Taken out": "പിൻവലിച്ചത്", "Left at the end": "അവസാനം ബാക്കി",
    "Tax on interest": "പലിശയ്ക്കുള്ള നികുതി",
    "Withdrawals made": "നടത്തിയ പിൻവലിക്കലുകൾ", "Total withdrawn": "ആകെ പിൻവലിച്ചത്", "Of which your money back": "അതിൽ തിരികെ ലഭിച്ച നിങ്ങളുടെ പണം",
    "Of which gain": "അതിൽ നേട്ടം", "Short-term gains, all years": "ഹ്രസ്വകാല നേട്ടം, എല്ലാ വർഷവും", "Long-term gains, all years": "ദീർഘകാല നേട്ടം, എല്ലാ വർഷവും",
    "Tax, all years": "നികുതി, എല്ലാ വർഷവും", "In hand after tax": "നികുതിക്ക് ശേഷം കൈയിൽ", "Left in the fund at the end": "അവസാനം ഫണ്ടിൽ ബാക്കി",
    "Withdrawn": "പിൻവലിച്ചത്", "Your money back": "തിരികെ ലഭിച്ച നിങ്ങളുടെ പണം", "Short-term gain": "ഹ്രസ്വകാല നേട്ടം", "Long-term gain": "ദീർഘകാല നേട്ടം",
    "FD: tax on interest": "FD: പലിശയ്ക്കുള്ള നികുതി",
    "NAV path": "NAV പാത", "Units bought": "വാങ്ങിയ യൂണിറ്റുകൾ", "Value on the first withdrawal date": "ആദ്യ പിൻവലിക്കൽ തീയതിയിലെ മൂല്യം",
    "Withdrawals": "പിൻവലിക്കലുകൾ", "Less your money back": "കുറയ്ക്കുക: തിരികെ ലഭിച്ച നിങ്ങളുടെ പണം", "What the units sold cost": "വിറ്റ യൂണിറ്റുകളുടെ ചെലവ്",
    "Gains": "നേട്ടങ്ങൾ",
    "Extra tax on these gains on top of your other income, cess included": "മറ്റ് വരുമാനത്തിന് മുകളിൽ ഈ നേട്ടങ്ങൾക്കുള്ള അധിക നികുതി, സെസ് ഉൾപ്പെടെ",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% റിട്ടേണിൽ നേട്ടമില്ല: ഓരോ പിൻവലിക്കലും നിങ്ങളുടെ സ്വന്തം പണം തിരികെ വരുന്നതാണ്, അതിനാൽ നികുതിയില്ല.",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 ഏപ്രിൽ 2023 മുതൽ വാങ്ങിയ ഡെറ്റ് ഫണ്ട് യൂണിറ്റുകൾക്ക്</b> എത്ര കാലം കൈവശം വച്ചാലും നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ നികുതി (ആദായനികുതി നിയമം, 2025-ലെ സെക്ഷൻ 76).",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat-ൽ നിന്ന്: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "നിങ്ങളുടെ പിൻവലിക്കലുകൾക്കുള്ള നികുതി: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "$2 പിൻവലിക്കലുകളിലായി നിങ്ങൾ $1 പിൻവലിക്കുന്നു; അതിൽ $3 നിങ്ങളുടെ സ്വന്തം പണം തിരികെ വരുന്നതും $4 നേട്ടവുമാണ്."),
    (r"^The tax is " + RATE + r" of what you take out\.$", "നിങ്ങൾ പിൻവലിക്കുന്നതിന്റെ $1 ആണ് നികുതി."),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1-ലെ പിൻവലിക്കലോടെ പണം തീരും."),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1-ലെ അവസാന പിൻവലിക്കലിന് ശേഷം ഫണ്ടിൽ ഏകദേശം $2 ബാക്കിയുണ്ടാകും."),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 മാസം)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 മാസം)"),
    (r"^FD at " + RATE + r": tax$", "$1 നിരക്കിൽ FD: നികുതി"),
    (r"^(\d+) \(money runs out\)$", "$1 (പണം തീരുന്നു)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 പിൻവലിക്കലുകൾ 12 മാസമോ അതിൽ കുറവോ കൈവശം വച്ച യൂണിറ്റുകൾ വിൽക്കുന്നു</b>, $2 നികുതി. 12 മാസത്തിൽ കൂടുതൽ കൈവശം വച്ച യൂണിറ്റുകൾ ദീർഘകാലമാണ്."),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 പിൻവലിക്കലുകൾ 24 മാസമോ അതിൽ കുറവോ കൈവശം വച്ച യൂണിറ്റുകൾ വിൽക്കുന്നു</b>, നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ നികുതി. കൂടുതൽ കാലം കൈവശം വച്ചാൽ നേട്ടത്തിന് $2 നികുതി."),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ഇക്വിറ്റി ഫണ്ടുകളിലും ലിസ്റ്റഡ് ഓഹരികളിലുമുള്ള ദീർഘകാല നേട്ടം, ചേർത്ത്, വർഷം $1 വരെ നികുതിയില്ലാത്തതാണ്. അതേ വർഷം നിങ്ങൾ വിൽക്കുന്ന ഓഹരികളിലെയോ മറ്റ് ഫണ്ടുകളിലെയോ നേട്ടങ്ങളും അതേ പരിധി ഉപയോഗിക്കും."),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>ഇവിടെ FD-ക്കാണ് നികുതി കുറവ്.</b> FD പലിശയ്ക്ക് സ്ലാബ് നിരക്കിലാണ് നികുതി, അവിടെ അടിസ്ഥാന ഇളവും റിബേറ്റും (സെക്ഷൻ 156, മുമ്പ് 87A) അത് ഇല്ലാതാക്കിയേക്കാം; പുതിയ രീതിയിൽ റിബേറ്റ് സ്ലാബ് നിരക്കിലുള്ള നികുതിക്ക് മാത്രമാണ് (സെക്ഷൻ 156(3)), അതിനാൽ $1, $2 നിരക്കുകളിലുള്ള നേട്ട നികുതിക്ക് ബാധകമല്ല."),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "ഈ കാൽക്കുലേറ്റർ ഉൾക്കൊള്ളുന്ന പരമാവധിയായ $1 വർഷത്തേക്കാണ് പിൻവലിക്കലുകൾ കണക്കാക്കിയത്."),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "വർഷം $1%-ന് മുകളിലുള്ള റിട്ടേൺ യാഥാർത്ഥ്യമല്ല; $2% ഉപയോഗിക്കുന്നു."),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 ഗഡുക്കൾ വരെയുള്ള SIP ഉൾക്കൊള്ളുന്നു; $2 ഉപയോഗിക്കുന്നു."),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "ആദ്യ പിൻവലിക്കൽ തീയതി നൽകിയിട്ടില്ല: $1 ഉപയോഗിക്കുന്നു."),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "ആദ്യ പിൻവലിക്കൽ അവസാന SIP ഗഡുവിന് ($1) ശേഷമായിരിക്കണം."),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2-ന് ഒരു യൂണിറ്റിന് $1-ൽ തുടങ്ങി വർഷം $3 വീതം ദിവസേന വളരുന്നു"),
    (r"^All on " + _SD + r"$", "മുഴുവനും $1-ന്"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2-ന്റെ $1 ഗഡുക്കൾ, $3 മുതൽ മാസം ഒന്ന്"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$2 വരെയുള്ള $1, ഏറ്റവും പഴയ യൂണിറ്റുകൾ ആദ്യം വിറ്റു"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "ഹ്രസ്വകാലം $1, ദീർഘകാലം $2"),
    (r"^Tax for " + _Y2 + r"$", "$1-ലെ നികുതി"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1-ലെ സ്ലാബുകളും നിരക്കുകളും ഉപയോഗിച്ച്. മറ്റ് വരുമാനത്തിന് മുകളിൽ ഈ നേട്ടങ്ങൾക്കുള്ള അധിക നികുതി, സെസ് ഉൾപ്പെടെ"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "റിട്ടേൺ നിങ്ങളുടെ അനുമാനമാണ്: യഥാർത്ഥ ഫണ്ടിന്റെ NAV ദിവസവും മാറും, അതിനാൽ നേട്ടങ്ങളും നികുതിയും വ്യത്യസ്തമാകും. $1-ന് ശേഷമുള്ള വർഷങ്ങൾ $2-ലെ സ്ലാബുകളും നിരക്കുകളും ഉപയോഗിക്കുന്നു, നിങ്ങളുടെ മറ്റ് വരുമാനം എല്ലാ വർഷവും ഒരുപോലെയാണെന്ന് കണക്കാക്കുന്നു.$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "എന്റെ SWP: $1 പിൻവലിച്ചു, 1 നികുതി വർഷത്തിൽ $2 നികുതി."),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "എന്റെ SWP: $1 പിൻവലിച്ചു, $3 നികുതി വർഷങ്ങളിൽ $2 നികുതി."),
]
