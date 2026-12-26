"""Gujarati page gu/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="બાકી ભાડા પર ટેક્સ".format(P=_P, K=_K),
    title="બાકી ભાડા પર ટેક્સ કેલ્ક્યુલેટર (કલમ 23, જૂની 25A), ગુજરાતીમાં".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="ભાડૂત પાસેથી જૂનું બાકી ભાડું કે ડૂબેલું ભાડું પાછું મળ્યું? {P} સીધી કપાત પછી ટેક્સપાત્ર {K} ભાગ અને બંને વ્યવસ્થામાં વધારાનો ટેક્સ જુઓ.".format(P=_P, K=_K),
    blurb="જૂનું બાકી કે ડૂબેલું ભાડું પાછું મળ્યું? {P} બાદ કરીને ટેક્સપાત્ર ભાગ અને દરેક વ્યવસ્થામાં વધારાનો ટેક્સ જુઓ.".format(P=_P, K=_K),
    h1="બાકી ભાડા પર ટેક્સ કેલ્ક્યુલેટર".format(P=_P, K=_K),
    lede="જે મકાનમાલિકોને જૂનું ભાડું મોડું મળે છે તેમના માટે: ભાડાવધારા કે વિવાદ પછીનું બાકી, અથવા ડૂબેલું માનીને છોડી દીધેલું અને પછી વસૂલ થયેલું ભાડું. રકમ અને તમારી બીજી આવક ભરો, અને કેટલા પર ટેક્સ લાગશે અને દરેક વ્યવસ્થામાં કેટલો વધારાનો ટેક્સ આવશે તે જુઓ.".format(P=_P, K=_K),
    small="જે ટેક્સ વર્ષમાં પૈસા મળ્યા તે જ વર્ષે આ રકમ પર ટેક્સ લાગે છે, મકાન મિલકતમાંથી આવક તરીકે, {P} સીધી કપાત પછી (કલમ 23). વધારાનો ટેક્સ એટલે આ રકમ સાથે અને વગર તમારા ટેક્સનો તફાવત, રિબેટ, સરચાર્જ અને સેસ સહિત.".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("હિસાબ કેવી રીતે થાય છે", [
            "બાકી ભાડું, અથવા પછી વસૂલ થયેલું ડૂબેલું ભાડું, જે ટેક્સ વર્ષમાં પૈસા મળ્યા તે વર્ષની આવક છે, ભાડું જે વર્ષનું હતું તે વર્ષની નહીં (આવકવેરા કાયદો, 2025ની કલમ 23(1), જૂની 25A).".format(P=_P, K=_K),
            "કોઈ બિલ વગર {P} બાદ થાય છે (કલમ 23(3)); બીજું કંઈ બાદ થતું નથી, ન લોનનું વ્યાજ, ન મ્યુનિસિપલ ટેક્સ. બાકીના {K} પર તમારા સ્લેબ દરે ટેક્સ લાગે છે.".format(P=_P, K=_K),
            "મિલકત હવે તમારી ન હોય તો પણ ટેક્સ તમારા પર જ લાગે છે (કલમ 23(2)). {P} કપાત નવી વ્યવસ્થામાં પણ મળે છે: કલમ 202(2) તેને દૂર કરતી નથી.".format(P=_P, K=_K),
        ]),
        ("આ તપાસો", [
            "ન મળેલું ભાડું તે વર્ષની આવકમાંથી ત્યારે જ બહાર રહે છે જ્યારે આવકવેરા નિયમો, 2026ના નિયમ 21ની શરતો પૂરી થાય: સાચો ભાડાકરાર, ભાડૂતે જગ્યા ખાલી કરી કે ખાલી કરાવવા પગલાં લેવાયાં, અને વસૂલાત માટે કાનૂની પગલાં લેવાયાં કે તે નકામાં હોય. જે ભાડા પર ત્યારે ટેક્સ લાગી ગયો હોય તે ફરી ન ગણો.".format(P=_P, K=_K),
            "આ રકમ રિટર્નના Schedule HPમાં બતાવો, અને ભાડૂતની ચુકવણીના રેકોર્ડ અને કોર્ટ કે સમાધાનના કાગળો રાખો.".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "મોડું મળેલું ભાડું",
    "Arrears of rent received":
        "મળેલું બાકી ભાડું",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "અગાઉના સમયનું ભાડું જે ભાડૂતે મોડું આપ્યું, જેમ કે ભાડાવધારા પછીનું બાકી",
    "Unpaid rent recovered":
        "વસૂલ થયેલું ડૂબેલું ભાડું",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "જે ભાડું અગાઉના કોઈ વર્ષની આવકમાંથી ડૂબેલું માનીને છોડ્યું હતું અને હવે પાછું મળ્યું",
    "Do you still own the property?":
        "શું મિલકત હજુ તમારી છે?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "વેચી દીધી કે ભેટમાં આપી? તો પણ આ રકમ પર ટેક્સ તમારા પર જ લાગશે.",
    "Tax on rent received late":
        "મોડા મળેલા ભાડા પર ટેક્સ",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "ટેક્સ જોવા માટે મળેલું બાકી કે ડૂબેલું ભાડું ભરો.",
    "Tax on this year’s rent":
        "આ વર્ષના ભાડા પર ટેક્સ",
    "With this rent, your tax for the year is the same in both regimes.":
        "આ ભાડા સાથે, વર્ષનો તમારો ટેક્સ બંને વ્યવસ્થામાં સરખો છે.",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "મિલકત હવે તમારી નથી, છતાં આ રકમ તમારી જ આવક છે (કલમ 23(2)).",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "આ રકમમાંથી બીજું કંઈ બાદ થતું નથી: ન લોનનું વ્યાજ, ન મ્યુનિસિપલ ટેક્સ.",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "ડૂબેલું ભાડું અહીં ત્યારે જ ગણો જ્યારે તે નિયમ 21 હેઠળ અગાઉના કોઈ વર્ષની આવકમાંથી બહાર રાખ્યું હોય. ત્યારે તેના પર ટેક્સ લાગી ગયો હોય, તો ફરી ન ગણો.",
    "Received":
        "મળ્યું",
    "Arrears and unpaid rent recovered":
        "બાકી અને વસૂલ થયેલું ડૂબેલું ભાડું",
    "Section 23(3), no bills needed":
        "કલમ 23(3), બિલની જરૂર નથી",
    "Taxed as income from house property":
        "મકાન મિલકતમાંથી આવક તરીકે ટેક્સપાત્ર",
    "Extra tax, new regime":
        "વધારાનો ટેક્સ, નવી વ્યવસ્થા",
    "Extra tax, old regime":
        "વધારાનો ટેક્સ, જૂની વ્યવસ્થા",
    "Without this rent":
        "આ ભાડા વગર",
    "With this rent":
        "આ ભાડા સાથે",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 બાદ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "મકાન મિલકતમાંથી આવક તરીકે ટેક્સપાત્ર: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "ટેક્સ વર્ષ $2માં $1 મળ્યા, $3 બાદ (કલમ 23(3)). વધારાનો ટેક્સ: નવી વ્યવસ્થામાં $4, જૂની વ્યવસ્થામાં $5."),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "આ ભાડા સાથે, વર્ષનો તમારો ટેક્સ નવી વ્યવસ્થામાં $1 ઓછો છે."),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "આ ભાડા સાથે, વર્ષનો તમારો ટેક્સ જૂની વ્યવસ્થામાં $1 ઓછો છે."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "આવકવેરા કાયદો, 2025ની કલમ 23 આ રકમ પર તે મળી તે ટેક્સ વર્ષમાં ટેક્સ લગાવે છે, મકાન મિલકતમાંથી આવક તરીકે, $1 સીધી કપાત પછી."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "આવકવેરા કાયદો, 2025ની કલમ 23 આ રકમ પર તે મળી તે ટેક્સ વર્ષમાં ટેક્સ લગાવે છે, મકાન મિલકતમાંથી આવક તરીકે, $1 સીધી કપાત પછી. 2026-27 પહેલાંના ટેક્સ વર્ષ માટે આ જ નિયમ આવકવેરા કાયદો, 1961ની કલમ 25Aમાં છે."),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "ટેક્સ વર્ષ $1ની તમારી આવકમાં ઉમેરાયું"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "તેની સાથે ટેક્સ $1, વગર $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "મોડું મળેલું ભાડું $1, ટેક્સ વર્ષ $2: $4 બાદ કરીને $3 પર ટેક્સ. વધારાનો ટેક્સ $5 (નવી વ્યવસ્થા), $6 (જૂની વ્યવસ્થા)."),
]
