"""Gujarati page gu/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "જૂની વ્યવસ્થામાં "

PAGE = dict(
    name="હોમ લોન ટેક્સ કેલ્ક્યુલેટર",
    title=f"હોમ લોન ટેક્સ કેલ્ક્યુલેટર: વ્યાજ, મુદ્દલ, 80EE, 80EEA, ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="લોન આપનારના સર્ટિફિકેટમાંથી વ્યાજ અને મુદ્દલ નાખો: હોમ લોનથી બંને વ્યવસ્થામાં કેટલો ટેક્સ બચે છે, પોતાના કે ભાડે આપેલા ઘર પર, એકલા કે સહ-માલિક સાથે.",
    blurb="હોમ લોનથી બંને વ્યવસ્થામાં કેટલો ટેક્સ બચે છે: વ્યાજ, મુદ્દલ, ભાડે આપેલું ઘર, સંયુક્ત લોન.",
    h1="હોમ લોન ટેક્સ કેલ્ક્યુલેટર",
    lede="તમારા લોન આપનારના સર્ટિફિકેટમાંથી આ વર્ષનું વ્યાજ અને મુદ્દલ નાખો, અને જુઓ કે તમારી હોમ લોન દરેક વ્યવસ્થામાં કેટલો ટેક્સ બચાવે છે, "
         "પોતે રહેતા હો તે ઘર માટે કે ભાડે આપેલા ઘર માટે, એકલા કે કોઈ સહ-માલિક સાથે.",
    small="ધારી લીધું છે કે એક ઘર અને એક લોન છે, તમે ઉંમર ન નાખો ત્યાં સુધી 60થી ઓછી ઉંમરના નિવાસી છો, અને મકાનમાંથી બીજી કોઈ આવક નથી. " + SHORT,
    secs=[("આ કેવી રીતે કામ કરે છે", [
        "પોતે રહેતા હો તે ઘર: જૂની વ્યવસ્થામાં વર્ષે ₹2 લાખ સુધીનું વ્યાજ તમારી આવકમાંથી મકાન મિલકતના નુકસાન તરીકે બાદ થાય છે. લોન સમારકામ માટે હોય, "
        "કે ઘર લોન લીધાના વર્ષના અંતથી પાંચ વર્ષ પછી પૂરું થયું હોય, તો મર્યાદા ₹30,000 છે. નવી વ્યવસ્થામાં કંઈ મળતું નથી.",
        "ભાડે આપેલું ઘર: ભાડું બાદ મિલકત વેરો, બાદ 30%, બાદ આખું વ્યાજ. બંને વ્યવસ્થામાં વ્યાજ ભાડામાંથી પૂરું બાદ થાય છે. નુકસાન બચે તો જૂની "
        "વ્યવસ્થા તેના ₹2 લાખ સુધી પગારમાંથી બાદ કરે છે અને બાકીનું 8 વર્ષ આગળ લઈ જાય છે; નવી વ્યવસ્થા તેને ગણતી નથી.",
        "મુદ્દલ અને સ્ટેમ્પ ડ્યૂટી: જૂની વ્યવસ્થામાં 80Cમાં, તમારા EPF, PPF અને વીમા સાથે એ જ ₹1.5 લાખની અંદર. આ કેલ્ક્યુલેટર મુદ્દલ ઘર પૂરું થયાના વર્ષથી ગણે છે.",
        "કબજા પહેલાંનું વ્યાજ: ઘર પૂરું થાય તે વર્ષથી પાંચ સરખા ભાગમાં બાદ થાય છે. પોતે રહેતા હો તે ઘર માટે એ એ જ ₹2 લાખની મર્યાદામાં છે.",
        "સંયુક્ત લોન: દરેક સહ-માલિક જે સહ-ઉધાર લેનાર પણ છે, વ્યાજ અને મુદ્દલનો પોતાનો હિસ્સો માગે છે, પોતાની ₹2 લાખ અને ₹1.5 લાખની મર્યાદા સાથે."]),
          ("કાયદો હવે ક્યાં છે", [
        "વ્યાજ: 1961ના અધિનિયમની કલમ 24(b) હવે આવકવેરા અધિનિયમ, 2025ની કલમ 22 છે. નુકસાનનું સરભર અને આગળ લઈ જવું: કલમ 109 અને 110.",
        "નવી વ્યવસ્થા: કલમ 202 (જૂની 115BAC) પોતે રહેતા હો તે ઘરનું વ્યાજ અને મકાન મિલકતનું નુકસાન ગણતી નથી.",
        "મુદ્દલ અને સ્ટેમ્પ ડ્યૂટી: 80C હવે કલમ 123 છે. 80EE અને 80EEA હવે કલમ 130 અને 131 છે, પહેલાંની તારીખો અને મર્યાદાઓ સાથે."])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", કારણ કે લોન સમારકામ માટે છે કે ઘર લોન લીધાના વર્ષનાં પાંચ વર્ષથી વધુ પછી પૂરું થયું",
    ", after 80EE or 80EEA": ", 80EE કે 80EEA પછી", ", inside the same cap": ", એ જ મર્યાદાની અંદર",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "તમારી હોમ લોન", "The home": "ઘર",
    "I live in it, or it’s empty": "હું એમાં રહું છું, કે એ ખાલી છે", "It’s let out": "એ ભાડે આપેલું છે",
    "Interest this year": "આ વર્ષનું વ્યાજ",
    "From your lender’s certificate, for the whole loan": "લોન આપનારના સર્ટિફિકેટમાંથી, આખી લોન માટે",
    "Principal repaid this year": "આ વર્ષે ચૂકવેલી મુદ્દલ",
    "Your share of the loan and home, %": "લોન અને ઘરમાં તમારો હિસ્સો, %",
    "For a joint loan with a co-owner; blank for 100%": "સહ-માલિક સાથેની સંયુક્ત લોન માટે; 100% માટે ખાલી રાખો",
    "Rent you receive a year": "વર્ષે મળતું ભાડું", "Your whole home’s rent": "તમારા આખા ઘરનું ભાડું",
    "Property tax you pay a year": "વર્ષે ભરતા મિલકત વેરો",
    "The loan was to": "લોન આ માટે હતી", "Buy or build": "ખરીદવા કે બાંધવા", "Repair or renovate": "સમારકામ કે નવીનીકરણ",
    "Bought under construction, first-home deductions, stamp duty": "બાંધકામ હેઠળ ખરીદેલું, પહેલા ઘરની કપાત, સ્ટેમ્પ ડ્યૂટી",
    "When you got possession": "તમને કબજો ક્યારે મળ્યો", "Or when building was completed": "અથવા બાંધકામ ક્યારે પૂરું થયું",
    "Before April 2022, or none": "એપ્રિલ 2022 પહેલાં, કે કોઈ નહીં", "2026-27, this year": "2026-27, આ વર્ષ",
    "Not finished yet": "હજી પૂરું નથી થયું",
    "Interest paid before that year, in total": "તે વર્ષ પહેલાં ચૂકવેલું વ્યાજ, કુલ",
    "Before possession; it comes off in five parts": "કબજા પહેલાંનું; પાંચ ભાગમાં બાદ થાય છે",
    "Finished more than five years after the year you borrowed": "લોન લીધાના વર્ષનાં પાંચ વર્ષથી વધુ પછી પૂરું થયું",
    "The limit for a home you live in drops to ₹30,000": "પોતે રહેતા હો તે ઘરની મર્યાદા ઘટીને ₹30,000 થાય છે",
    "Extra deduction for a first home": "પહેલા ઘર માટે વધારાની કપાત",
    "Only if the loan and home meet its conditions": "ફક્ત જો લોન અને ઘર તેની શરતો પૂરી કરે",
    "No, or not sure": "ના, કે ખાતરી નથી",
    "80EE: loan sanctioned in 2016-17": "80EE: 2016-17માં મંજૂર થયેલી લોન",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: એપ્રિલ 2019થી માર્ચ 2022 વચ્ચે મંજૂર થયેલી લોન",
    "Stamp duty and registration paid this year": "આ વર્ષે ભરેલી સ્ટેમ્પ ડ્યૂટી અને રજિસ્ટ્રેશન",
    "For 80C, in the year you bought": "80C માટે, ખરીદ્યું તે વર્ષમાં",
    "Tax-free HRA you claim": "તમે માગો છો તે ટેક્સ-ફ્રી HRA",
    "Old regime only; work it out with the HRA calculator": "ફક્ત જૂની વ્યવસ્થા; HRA કેલ્ક્યુલેટરથી ગણો",
    "Interest and the like": "વ્યાજ વગેરે", "Your other old-regime deductions": "જૂની વ્યવસ્થાની તમારી બીજી કપાતો",
    "Your own EPF a year": "વર્ષનો તમારો પોતાનો EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "એ મુદ્દલ સાથે 80Cની ₹1.5 લાખની મર્યાદા વહેંચે છે",
    "Other 80C: PPF, ELSS, insurance, school fees": "બીજું 80C: PPF, ELSS, વીમો, સ્કૂલ ફી",
    "Other deductions: 80D, NPS and the like": "બીજી કપાતો: 80D, NPS વગેરે",
    "Prepay the loan or not?": "લોન વહેલી ભરવી કે નહીં?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "તમારો હિસ્સો 0%થી વધુ અને વધુમાં વધુ 100% હોવો જોઈએ.",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "આ વર્ષે ભરો છો તે વ્યાજ અને મુદ્દલ, લોન આપનારના સર્ટિફિકેટમાંથી નાખો.",
    "The property tax is more than the rent. Check the two figures.": "મિલકત વેરો ભાડા કરતાં વધુ છે. બંને આંકડા ચકાસો.",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "ઘર પૂરું ન થાય ત્યાં સુધી બાદ કરવાનું કંઈ નથી: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "ઘર પૂરું ન થાય ત્યાં સુધી બાદ કરવાનું કંઈ નથી: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "કબજા પહેલાં ચૂકવેલું વ્યાજ ઘર પૂરું થાય તે વર્ષથી પાંચ સરખા ભાગમાં બાદ થાય છે, અને આ કેલ્ક્યુલેટર 80C માટે મુદ્દલ ત્યારથી જ ગણે છે.",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "એનાથી ટેક્સમાં કેટલું બચે છે અને કઈ વ્યવસ્થા સસ્તી છે તે જોવા તમારો પગાર કે બીજી આવક ઉમેરો.",
    "Keep every interest certificate.": "વ્યાજનું દરેક સર્ટિફિકેટ સાચવી રાખો.",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "પૂરું થવાના વર્ષ પહેલાંની 31 માર્ચ સુધી ચૂકવેલું વ્યાજ ઉમેરો; ત્યારથી પાંચ વર્ષ સુધી દર વર્ષે તેનો પાંચમો ભાગ બાદ થાય છે.",
    "The new regime can’t use the loss.": "નવી વ્યવસ્થા નુકસાન વાપરી શકતી નથી.",
    "The new regime is still cheaper.": "નવી વ્યવસ્થા હજી પણ સસ્તી છે.",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "તમે HRA પણ માગો છો: એ ત્યારે જ ચાલે જ્યારે તમે ભાડાના ઘરમાં રહો, જેમ કે તમારું પોતાનું ઘર બીજા શહેરમાં હોય કે હજી બંધાતું હોય.",
    "Your share of the interest": "વ્યાજમાં તમારો હિસ્સો", "Rent after property tax": "મિલકત વેરા પછીનું ભાડું",
    "Less 30% for repairs": "બાદ: સમારકામ માટે 30%", "Interest deducted, old regime": "બાદ મળેલું વ્યાજ, જૂની વ્યવસ્થા",
    "Interest above the limit": "મર્યાદાથી ઉપરનું વ્યાજ", "Principal and stamp duty in 80C": "80Cમાં મુદ્દલ અને સ્ટેમ્પ ડ્યૂટી",
    "Income or loss from the house": "ઘરમાંથી આવક કે નુકસાન", "Loss carried forward, old regime": "આગળ લઈ જવાયેલું નુકસાન, જૂની વ્યવસ્થા",
    "Loss lost in the new regime": "નવી વ્યવસ્થામાં વેડફાયેલું નુકસાન", "Old regime tax": "જૂની વ્યવસ્થાનો ટેક્સ",
    "Your co-owner’s share: interest": "તમારા સહ-માલિકનો હિસ્સો: વ્યાજ", "Your co-owner’s share: principal": "તમારા સહ-માલિકનો હિસ્સો: મુદ્દલ",
    "Your share": "તમારો હિસ્સો", "Rent less property tax": "ભાડું બાદ મિલકત વેરો",
    "Less 30% standard deduction": "બાદ: 30% સ્ટાન્ડર્ડ ડિડક્શન", "Whatever you spend on repairs": "સમારકામ પર તમે ગમે તેટલું ખર્ચો",
    "Less interest": "બાદ: વ્યાજ", "In full, in both regimes": "પૂરું, બંને વ્યવસ્થામાં", "Interest": "વ્યાજ",
    "Pre-construction interest": "બાંધકામ પહેલાંનું વ્યાજ", "Income from the house": "ઘરમાંથી આવક",
    "Loss from the house, old regime": "ઘરમાંથી નુકસાન, જૂની વ્યવસ્થા", "Negative is a loss": "નેગેટિવ એટલે નુકસાન",
    "Set off against other income, old regime": "બીજી આવક સામે સરભર, જૂની વ્યવસ્થા",
    "Carried forward, old regime": "આગળ લઈ જવાયેલું, જૂની વ્યવસ્થા",
    "Against house income for up to 8 years": "8 વર્ષ સુધી ઘરની આવક સામે",
    "80C room left": "80Cમાં બાકી જગ્યા", "Principal and stamp duty used": "વપરાયેલી મુદ્દલ અને સ્ટેમ્પ ડ્યૂટી",
    "Old regime tax without the loan": "લોન વિના જૂની વ્યવસ્થાનો ટેક્સ",
    "New regime tax without the loan": "લોન વિના નવી વ્યવસ્થાનો ટેક્સ", "New regime tax with it": "લોન સાથે નવી વ્યવસ્થાનો ટેક્સ",
    "Interest comes off the rent; a loss isn’t set off": "વ્યાજ ભાડામાંથી બાદ થાય છે; નુકસાન સરભર થતું નથી",
    "Nothing for a home you live in": "પોતે રહેતા હો તે ઘર માટે કંઈ નહીં", "Saved": "બચ્યું",
    "Cheaper regime without the loan minus cheaper regime with it": "લોન વિનાની સસ્તી વ્યવસ્થા બાદ લોન સાથેની સસ્તી વ્યવસ્થા",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "જૂની વ્યવસ્થા પોતે રહેતા હો તે ઘરનું વ્યાજ, મુદ્દલ અને સ્ટેમ્પ ડ્યૂટી, અને 80EE કે 80EEA ગણે છે; નવી વ્યવસ્થા ફક્ત ભાડે આપેલા ઘરનું વ્યાજ, તેના ભાડા સામે ગણે છે.",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "જૂની વ્યવસ્થા વાપરવા તમારે છેલ્લી તારીખ સુધીમાં રિટર્ન ભરવું પડે, મોટા ભાગના પગારદારો માટે 31 જુલાઈ.",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE માટે 1 એપ્રિલ 2016થી 31 માર્ચ 2017 વચ્ચે મંજૂર થયેલી ₹35 લાખ સુધીની લોન, ₹50 લાખ સુધીની કિંમતનું ઘર, અને ત્યારે બીજું કોઈ ઘર માલિકીનું ન હોય તે જરૂરી છે.",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA માટે 1 એપ્રિલ 2019થી 31 માર્ચ 2022 વચ્ચે મંજૂર થયેલી લોન, ₹45 લાખ સુધીની સ્ટેમ્પ ડ્યૂટી કિંમતવાળું ઘર, ત્યારે બીજું કોઈ ઘર માલિકીનું ન હોય, અને 80EE હેઠળ કોઈ દાવો ન કર્યો હોય તે જરૂરી છે.",
    "Interest deducted": "બાદ મળેલું વ્યાજ", "Principal in 80C": "80Cમાં મુદ્દલ", "80EE or 80EEA": "80EE કે 80EEA",
    "Saved by the loan": "લોનથી બચેલો ટેક્સ", "Loss not used": "ન વપરાયેલું નુકસાન", "Principal": "મુદ્દલ",
    "Tax without the loan": "લોન વિના ટેક્સ", "Tax with the loan": "લોન સાથે ટેક્સ",
    "My home isn’t finished yet, so nothing is deductible this year.": "મારું ઘર હજી પૂરું થયું નથી, એટલે આ વર્ષે કંઈ બાદ મળી શકે નહીં.",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "તમે <em>$1</em> બાદ કરી શકો"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "તમે $1 બાદ કરી શકો"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "તમારી હોમ લોન આ વર્ષે <em>$1</em> ટેક્સ બચાવે છે"),
    (r"^Your home loan saves " + A + r" in tax this year$", "તમારી હોમ લોન આ વર્ષે $1 ટેક્સ બચાવે છે"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "જૂની વ્યવસ્થા: $1 (લોન વિના કરતાં $2 ઓછો). નવી વ્યવસ્થા: $3 ($4 ઓછો). $5 વ્યવસ્થા $6 સસ્તી છે."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "જૂની વ્યવસ્થા: $1 (લોન વિના કરતાં $2 ઓછો). નવી વ્યવસ્થા: $3 ($4 ઓછો). $5 વ્યવસ્થા સસ્તી છે."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "જૂની વ્યવસ્થા: $1 (લોન વિના કરતાં $2 ઓછો). નવી વ્યવસ્થા: $3, જેમાં પોતે રહેતા હો તે ઘર પર કંઈ મળતું નથી. $4 વ્યવસ્થા $5 સસ્તી છે."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "જૂની વ્યવસ્થા: $1 (લોન વિના કરતાં $2 ઓછો). નવી વ્યવસ્થા: $3, જેમાં પોતે રહેતા હો તે ઘર પર કંઈ મળતું નથી. $4 વ્યવસ્થા સસ્તી છે."),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1ના વ્યાજ પર કોઈ કપાત મળતી નથી."),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "પોતે રહેતા હો તે ઘર માટે વર્ષે $1ની મર્યાદા છે$2$3. ઘર ભાડે આપ્યું હોત તો આખું વ્યાજ ભાડા સામે ગણાત."),
    (r"^" + A + r" of the loss carries forward\.$", "$1નું નુકસાન આગળ જાય છે."),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "મકાન મિલકતના નુકસાનમાંથી ફક્ત ₹2 લાખ આ વર્ષે તમારી બીજી આવકમાંથી બાદ થાય છે; બાકીનું પછીનાં 8 વર્ષમાં મકાન મિલકતની આવક સામે સરભર થઈ શકે. "
     "નવી વ્યવસ્થામાં $1નું આખું નુકસાન વેડફાય છે."),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "ઘરમાંથી તમારું $1નું નુકસાન નવી વ્યવસ્થામાં તમારો પગાર કે બીજી આવક ઘટાડી શકતું નથી, અને આગળ પણ લઈ જઈ શકાતું નથી. જૂની વ્યવસ્થામાં એ આખું આ જ વર્ષે બાદ થાય છે."),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "નવી વ્યવસ્થામાં પોતે રહેતા હો તે ઘરથી કંઈ મળતું નથી, છતાં લોન સાથે પણ જૂની વ્યવસ્થામાં $1 વધુ ટેક્સ લાગે છે. "
     "વ્યાજ અને મુદ્દલ ત્યારે જ મદદ કરે જ્યારે જૂની વ્યવસ્થાની તમારી કપાતો આનાથી વધુ હોય."),
    (r"^Pre-construction interest, part (\d) of 5$", "બાંધકામ પહેલાંનું વ્યાજ, 5માંથી ભાગ $1"),
    (r"^(80EEA?) on interest above the limit$", "મર્યાદાથી ઉપરના વ્યાજ પર $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "વ્યાજ $2 અને મુદ્દલ $3ના $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "પોતે રહેતા હો તે ઘર માટે $1 સુધી મર્યાદિત, ફક્ત જૂની વ્યવસ્થા"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5માંથી ભાગ $2$3"),
    (r"^Up to " + _RS + r" a year$", "વર્ષે $1 સુધી"),
    (r"^Interest above the limit, up to " + A + r"$", "મર્યાદાથી ઉપરનું વ્યાજ, $1 સુધી"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 બાદ EPF $2 અને બીજું 80C $3"),
    (r"^" + A + r" paid$", "$1 ભર્યા"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "દરેક સહ-માલિક જે ઉધાર લેનાર પણ છે અને પોતાના પૈસાથી ભરે છે, પોતાના રિટર્નમાં પોતાનો હિસ્સો માગે છે, પોતાની $1 અને $2ની મર્યાદા સાથે."),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "મારી હોમ લોન આ વર્ષે મારો $1 ટેક્સ બચાવે છે."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; બીજી આવક અને ઉંમર પણ",
    "Joint loan, or a loan for repairs":
        "સંયુક્ત લોન, કે સમારકામ માટેની લોન",
    "Can lower what you can claim":
        "તમે જેટલું બાદ માગી શકો તે આનાથી ઘટી શકે",
})
