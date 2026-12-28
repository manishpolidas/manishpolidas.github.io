"""Gujarati page gu/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ભાડાની આવક પર ટેક્સ કેલ્ક્યુલેટર",
    title=f"ભાડાની આવક પર ટેક્સ કેલ્ક્યુલેટર: 30% કપાત, વ્યાજ, TDS, ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="ભાડે આપેલા ઘરનું ભાડું અને ખર્ચ નાખો: મકાનમાંથી આવક કે નુકસાન, 30% કપાત, મિલકત વેરો, લોનનું વ્યાજ, ભાડૂઆતનો TDS અને બંને વ્યવસ્થામાં ટેક્સ.",
    blurb="ભાડે આપેલા ઘરનો ટેક્સ: 30% કપાત, મિલકત વેરો, લોનનું વ્યાજ, નુકસાન, સહ-માલિક અને TDS, બંને વ્યવસ્થામાં.",
    h1="ભાડાની આવક પર ટેક્સ કેલ્ક્યુલેટર",
    lede="ભાડે આપેલા ઘરનું ભાડું અને તેના પર તમારો ખર્ચ નાખો. તમને મકાન મિલકતમાંથી આવક કે નુકસાન મળશે, નુકસાનનો કેટલો ભાગ અત્યારે કામ આવે છે, "
         "તમારો ભાડૂઆત કેટલો TDS કાપી શકે, અને જૂની અને નવી વ્યવસ્થામાં તમારો ટેક્સ.",
    small="ભાડું મકાન મિલકતની આવક ગણ્યું છે. ધારી લીધું છે કે ઘર રહેણાક છે, તમે ઓછા મહિના ન નાખો ત્યાં સુધી આખું ટેક્સ વર્ષ ભાડે રહ્યું, ઘર તમારું છે, "
          "અને 2% કે 10% TDS ભાડૂઆતના પ્રકાર પર આધાર રાખે છે. વિદેશમાં ચૂકવેલું વ્યાજ, ઘરનો ધંધાકીય ઉપયોગ અને વસ્તુના રૂપમાં ભાડું સામેલ નથી. " + SHORT,
    secs=[("આ કેવી રીતે કામ કરે છે", [
        "વાર્ષિક મૂલ્ય (annual value): ઘર જેટલું ભાડું લાવી શકે અને તમને જે ભાડું મળે છે, એ બેમાંથી જે વધુ હોય. વર્ષના અમુક ભાગમાં ઘર ખાલી રહ્યું "
        "અને ભાડું મળી શકે તેનાથી ઓછું રહ્યું, તો જે ભાડું મળ્યું તે જ.",
        "મિલકત વેરો બાદ કરો: વર્ષમાં તમે ભરેલો મ્યુનિસિપલ ટેક્સ બાદ થાય છે. ભાડૂઆતે ભરેલો ટેક્સ નહીં.",
        "30% બાદ કરો: બાકીના ભાગના 30%, સમારકામ અને જાળવણી માટે. કોઈ બિલ જોઈતું નથી.",
        "વ્યાજ બાદ કરો: ઘરની લોનનું આખું વ્યાજ, કોઈ મર્યાદા નહીં. ઘર પૂરું થયા પહેલાંનું વ્યાજ પાંચ ભાગમાં આવે છે.",
        "બાકી પર ટેક્સ: નફો તમારી બીજી આવકમાં ઉમેરાય છે. નુકસાન જૂની વ્યવસ્થામાં ₹2 લાખ સુધી બાદ થાય છે, નવીમાં બિલકુલ નહીં."]),
          ("ધ્યાન રાખો", [
        "30%માં જ સમારકામ, ભાડાની વસૂલાત અને જાળવણીનો બધો ખર્ચ આવી જાય છે; સમારકામ અલગથી બાદ ન કરો.",
        "TDS કપાયો હોય તો પણ આખું ભાડું બતાવો, પછી Form 26ASમાંથી TDSની ક્રેડિટ લો.",
        "વ્યક્તિ કે HUF ભાડૂઆત મહિને ₹50,000થી વધુ ભાડું હોય તો 2% કાપે છે; કંપની કે ફર્મ મકાન માટે 10% (કલમ 393).",
        "નવી વ્યવસ્થામાં ભાડાના ઘરનું નુકસાન તમારા પગારનો ટેક્સ ઘટાડતું નથી અને કાયમ માટે જતું રહે છે. નુકસાન મોટું હોય તો બંને વ્યવસ્થાની સરખામણી કરો.",
        "સહ-માલિકો પોતપોતાનો હિસ્સો બતાવે છે, જો દસ્તાવેજમાં હિસ્સા લખેલા હોય અને દરેકે પોતાના પૈસાથી ચૂકવ્યું હોય."])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "ભાડું", "Rent you get each month": "તમને દર મહિને મળતું ભાડું", "From your tenant, before any TDS they cut": "તમારા ભાડૂઆત પાસેથી, તે કોઈ TDS કાપે તે પહેલાં",
    "Months the home was let out": "ઘર ભાડે આપ્યું તે મહિના",
    "Blank means all 12. Fewer means it stood empty for part of the year": "ખાલી એટલે આખા 12. ઓછા એટલે વર્ષના અમુક ભાગમાં ખાલી રહ્યું",
    "Rent it could fetch each month": "દર મહિને મળી શકે તેટલું ભાડું",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "ફક્ત જો તમને મળતા ભાડા કરતાં વધુ હોય, જેમ કે બજારથી ઓછું ભાડું. ખાલી: તમને મળતું ભાડું",
    "Rent you could not recover this year": "આ વર્ષે તમે વસૂલ ન કરી શક્યા તે ભાડું",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "ભાડૂઆતે ક્યારેય ન ભરેલું ભાડું, જે વસૂલવા તમે પ્રયત્ન કર્યો. નીચેના નિયમો જુઓ",
    "Your share of the home, %": "ઘરમાં તમારો હિસ્સો, %",
    "Co-owners each report their own share. Blank means you own all of it": "સહ-માલિકો દરેક પોતાનો હિસ્સો બતાવે છે. ખાલી એટલે આખું તમારું",
    "What you pay": "તમે શું ભરો છો", "Property tax you paid this year": "આ વર્ષે ભરેલો મિલકત વેરો",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "મ્યુનિસિપાલિટીને ટેક્સ, તમે આ ટેક્સ વર્ષમાં ભર્યો, ભલે ગમે તે વર્ષનો હોય",
    "Home-loan interest for the year": "વર્ષનું હોમ લોનનું વ્યાજ",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "આખા ઘર માટે; તમારો હિસ્સો ગણી અપાય છે. ભાડે આપેલા ઘર પર કોઈ મર્યાદા નથી",
    "Interest paid before the home was finished": "ઘર પૂરું થયા પહેલાં ચૂકવેલું વ્યાજ",
    "Home finished this year: part 1 of 5": "ઘર આ વર્ષે પૂરું થયું: 5માંથી ભાગ 1", "Finished last year: part 2 of 5": "ગયા વર્ષે પૂરું થયું: 5માંથી ભાગ 2",
    "Finished 2 years ago: part 3 of 5": "2 વર્ષ પહેલાં પૂરું થયું: 5માંથી ભાગ 3", "Finished 3 years ago: part 4 of 5": "3 વર્ષ પહેલાં પૂરું થયું: 5માંથી ભાગ 4",
    "Finished 4 years ago: part 5 of 5": "4 વર્ષ પહેલાં પૂરું થયું: 5માંથી ભાગ 5",
    "It is claimed in five equal parts from the year the home is finished": "ઘર પૂરું થાય તે વર્ષથી પાંચ સરખા ભાગમાં માગી શકાય છે",
    "Total interest paid before it was finished": "પૂરું થયા પહેલાં ચૂકવેલું કુલ વ્યાજ", "All of it, from your lender’s certificates": "આખું, લોન આપનારનાં સર્ટિફિકેટમાંથી",
    "House property loss brought forward": "આગળ લાવેલું મકાન મિલકતનું નુકસાન",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "પહેલાંનાં ટેક્સ વર્ષમાંથી, 8 વર્ષ સુધી પાછળનું; પહેલાં આ વર્ષના ભાડા સામે વપરાય છે",
    "Your tenant": "તમારો ભાડૂઆત", "Who pays you rent": "તમને ભાડું કોણ ચૂકવે છે", "An individual or HUF": "વ્યક્તિ કે HUF",
    "A company, firm or audited business": "કંપની, ફર્મ કે ઑડિટવાળો ધંધો", "Decides the TDS rate, if any": "TDSનો દર, જો હોય તો, નક્કી કરે છે",
    "Your other income, to work out the tax": "ટેક્સ ગણવા માટે તમારી બીજી આવક", "Other income a year": "વર્ષની બીજી આવક",
    "Old-regime deductions": "જૂની વ્યવસ્થાની કપાતો",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS અને બાકીની, ફક્ત જૂની વ્યવસ્થા માટે",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS અને બાકીની (હવે કલમ 123થી 154), ફક્ત જૂની વ્યવસ્થા માટે",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "તમને દર મહિને મળતું ભાડું નાખો.",
    "Your share should be more than 0% and at most 100%.": "તમારો હિસ્સો 0%થી વધુ અને વધુમાં વધુ 100% હોવો જોઈએ.",
    "Months let out should be between 0 and 12.": "ભાડે આપ્યાના મહિના 0થી 12 વચ્ચે હોવા જોઈએ.",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "ઘરમાંથી તમારી આવક જોવા તમને મળતું માસિક ભાડું, કે તમે ભરો છો તે વ્યાજ અને મિલકત વેરો નાખો.",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "વસૂલ ન થયેલું ભાડું ભાડે આપેલા મહિનાના ભાડા કરતાં વધુ છે. બંને આંકડા ચકાસો.",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "નવી વ્યવસ્થામાં નુકસાન તમારી બીજી આવક ઘટાડી શકતું નથી, એટલે ત્યાં તમારો ટેક્સ બદલાતો નથી.",
    "Vacancy relief.": "ખાલી રહેવાની રાહત.", "The annual value is the higher figure.": "વાર્ષિક મૂલ્ય મોટો આંકડો છે.",
    "Your tenant should cut tax.": "તમારા ભાડૂઆતે ટેક્સ કાપવો જોઈએ.",
    "Annual value": "વાર્ષિક મૂલ્ય", "Annual value, your share": "વાર્ષિક મૂલ્ય, તમારો હિસ્સો",
    "Less property tax you paid": "બાદ: તમે ભરેલો મિલકત વેરો", "Less 30% standard deduction": "બાદ: 30% સ્ટાન્ડર્ડ ડિડક્શન",
    "Less home-loan interest": "બાદ: હોમ લોનનું વ્યાજ", "Less loss brought forward": "બાદ: આગળ લાવેલું નુકસાન",
    "Loss from house property": "મકાન મિલકતમાંથી નુકસાન", "Income or loss from house property": "મકાન મિલકતમાંથી આવક કે નુકસાન",
    "Carried forward, old regime": "આગળ લઈ જવાયેલું, જૂની વ્યવસ્થા",
    "Earlier loss still to carry forward": "હજી આગળ લઈ જવાનું પહેલાંનું નુકસાન", "New regime tax": "નવી વ્યવસ્થાનો ટેક્સ",
    "TDS your tenant may cut": "તમારો ભાડૂઆત કાપી શકે તે TDS",
    "Rent for the year": "વર્ષનું ભાડું", "Less rent you couldn’t recover": "બાદ: વસૂલ ન થયેલું ભાડું",
    "Left out if the tenant defaulted and you took the steps the rules ask": "ભાડૂઆતે ચૂક કરી અને તમે નિયમો મુજબનાં પગલાં લીધાં હોય તો ગણાતું નથી",
    "Rent it could fetch": "મળી શકે તેટલું ભાડું",
    "Empty part of the year and the rent is lower, so the rent received": "વર્ષનો અમુક ભાગ ખાલી અને ભાડું ઓછું, એટલે મળેલું ભાડું",
    "The higher of the rent it could fetch and the rent received": "મળી શકે તેટલું ભાડું અને મળેલું ભાડું, એમાંથી વધુ",
    "Your share": "તમારો હિસ્સો", "Less property tax paid": "બાદ: ભરેલો મિલકત વેરો",
    "Tax you paid to the local body in the year": "વર્ષમાં સ્થાનિક સંસ્થાને તમે ભરેલો ટેક્સ",
    "Tax you paid to the local body in the year, your share": "વર્ષમાં સ્થાનિક સંસ્થાને તમે ભરેલો ટેક્સ, તમારો હિસ્સો",
    "Net annual value": "ચોખ્ખું વાર્ષિક મૂલ્ય", "Less 30%": "બાદ: 30%", "A flat allowance for repairs; no bills needed": "સમારકામ માટે નક્કી રકમ; કોઈ બિલ જોઈતું નથી",
    "Less interest": "બાદ: વ્યાજ", "In full for a let-out home": "ભાડે આપેલા ઘર માટે પૂરું", "In full for a let-out home, your share": "ભાડે આપેલા ઘર માટે પૂરું, તમારો હિસ્સો",
    "Less pre-construction interest": "બાદ: બાંધકામ પહેલાંનું વ્યાજ",
    "Set off against house property income only": "ફક્ત મકાન મિલકતની આવક સામે સરભર", "A minus sign is a loss": "માઇનસ નિશાની એટલે નુકસાન",
    "Set off this year, old regime": "આ વર્ષે સરભર, જૂની વ્યવસ્થા", "Up to ₹2 lakh against other income (section 109)": "બીજી આવક સામે ₹2 લાખ સુધી (કલમ 109)",
    "Carried forward": "આગળ લઈ જવાયેલું", "Up to 8 years, against house property income (section 110)": "8 વર્ષ સુધી, મકાન મિલકતની આવક સામે (કલમ 110)",
    "Old regime tax without the house": "ઘર વિના જૂની વ્યવસ્થાનો ટેક્સ", "New regime tax without the house": "ઘર વિના નવી વ્યવસ્થાનો ટેક્સ",
    "A loss can’t reduce other income": "નુકસાન બીજી આવક ઘટાડી શકતું નથી",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "તમારી માલિકીની દુકાન કે ઑફિસનું ભાડું પણ મકાન મિલકતની આવક છે, સિવાય કે તમે પોતે ત્યાંથી ધંધો ચલાવો.",
    "To use the old regime a salaried person must file by the due date.":
        "જૂની વ્યવસ્થા વાપરવા પગારદારે છેલ્લી તારીખ સુધીમાં રિટર્ન ભરવું પડે.",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "સહ-માલિકો દરેક પોતાનો હિસ્સો બતાવે છે, જો દસ્તાવેજમાં હિસ્સા લખેલા હોય અને દરેકે પોતાના પૈસાથી ચૂકવ્યું હોય.",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS એટલે પહેલેથી ભરેલો ટેક્સ: એ તમારા ટેક્સ સામે ક્રેડિટ થાય છે અને Form 26AS અને તમારા AISમાં દેખાય છે. એ આખા ભાડા પર કપાય છે, એટલે સહ-માલિકો હોય તો તમારી વચ્ચે વહેંચાય છે.",
    "Old regime": "જૂની વ્યવસ્થા", "New regime": "નવી વ્યવસ્થા", "House saves": "ઘરથી બચત", "House adds": "ઘરથી વધારો",
    "Loss set off": "સરભર થયેલું નુકસાન", "Loss used": "વપરાયેલું નુકસાન",
    "Item": "વિગત", "Amount": "રકમ", "Property tax": "મિલકત વેરો", "30% deduction": "30% કપાત", "Annual value (your share)": "વાર્ષિક મૂલ્ય (તમારો હિસ્સો)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "આ મકાનમાંથી તમારી આવક: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "આ મકાનમાંથી તમારું નુકસાન: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "આ મકાન પર કંઈ કરપાત્ર નથી: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "એ કેટલો ટેક્સ ઉમેરે છે તે જોવા તમારો પગાર કે બીજી આવક નાખો. 30%ની કપાત અને વ્યાજ પછી મકાનમાંથી $1 છે."),
    (r"^a loss of " + A + r"$", "$1નું નુકસાન"),
    (r"^income of " + A + r"$", "$1ની આવક"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "જૂની વ્યવસ્થામાં એ તમારો ટેક્સ $1 ઘટાડે છે, કારણ કે નુકસાનના ₹2 લાખ સુધી તમારી બીજી આવકમાંથી બાદ થાય છે."),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "જૂની વ્યવસ્થામાં એ તમારો ટેક્સ ઘટાડતું નથી, જે નુકસાન સાથે કે વિના $1 છે."),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "એ જૂની વ્યવસ્થામાં તમારા ટેક્સમાં $1 અને નવીમાં $2 ઉમેરે છે."),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 વ્યવસ્થામાં તમે કુલ $1 ભરો છો$3."),
    (r"^, " + A + r" less than in the other$", ", બીજી કરતાં $1 ઓછો"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1નું નુકસાન.</b> જૂની વ્યવસ્થા: આ વર્ષે $2 તમારી બીજી આવકમાંથી બાદ થાય છે$3. નવી વ્યવસ્થા: એનો કોઈ ભાગ તમારી બીજી આવક ઘટાડી શકતો નથી, અને અધિનિયમ એને વપરાઈ ગયેલું ગણે છે, "
     "એટલે કંઈ આગળ લઈ જવાનું ન માનીને ચાલો."),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " અને $1 8 વર્ષ આગળ જાય છે, ફક્ત મકાન મિલકતની આવક સામે"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " અને $1 8 વર્ષ આગળ જાય છે, ફક્ત મકાન મિલકતની આવક સામે"),
    (r"^A loss of " + A + r"\.$", "$1નું નુકસાન."),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>ખાલી રહેવાની રાહત.</b> ઘર $1 મહિના ખાલી રહ્યું અને ભાડું મળી શકે તેનાથી ઓછું રહ્યું, એટલે વાર્ષિક મૂલ્ય તમને મળેલા $2 છે, નહીં કે $3 જે એ કમાઈ શકત."),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>વાર્ષિક મૂલ્ય મોટો આંકડો છે.</b> ઘર $1 લાવી શકે, તમને મળેલા $2 કરતાં વધુ, અને ખાલી રહેવાની રાહત ત્યારે જ મળે જ્યારે ઘર વર્ષના અમુક ભાગમાં ખાલી રહ્યું હોય."),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>તમારા ભાડૂઆતે ટેક્સ કાપવો જોઈએ.</b> મહિને ₹50,000થી વધુ ભાડું: $2 પર આશરે $1, જેની ક્રેડિટ તમે તમારા રિટર્નમાં લો છો."),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "મહિને ₹50,000થી વધુ ભાડું: $2 પર આશરે $1, જેની ક્રેડિટ તમે તમારા રિટર્નમાં લો છો."),
    (r"^Less pre-construction interest, part (\d) of 5$", "બાદ: બાંધકામ પહેલાંનું વ્યાજ, 5માંથી ભાગ $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 મહિના"),
    (r"^([\d.]+%) of the annual value$", "વાર્ષિક મૂલ્યના $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; ભાડું મહિને ₹50,000થી વધુ છે"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30%ની કપાત અને વ્યાજ પછી આ વર્ષે ભાડે આપેલા મકાનમાંથી મારી આવક $1 છે."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "ફક્ત મોડું રિટર્ન ભરવાથી મકાનનું નુકસાન રદ થતું નથી (કલમ 121માં એનો ઉલ્લેખ નથી). પણ મોડું ભરનાર પગારદાર પર નવી વ્યવસ્થામાં ટેક્સ લાગે છે, જ્યાં આ પેજ નુકસાનને આગળ ન જતું ગણે છે.",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>પહેલાંનું નુકસાન ક્યાંથી આવ્યું તે તપાસો.</b> તમે પોતે રહો છો તે ઘરની લોનના વ્યાજથી થયેલું નુકસાન નવી વ્યવસ્થામાં બાદ મળતું નથી (કલમ 202(2)(b)). તમારું નુકસાન એવું હોય, તો નવી વ્યવસ્થાનો ટેક્સ અહીં બતાવ્યા કરતાં વધારે આવશે.",
    "Empty months, co-owners or unpaid rent":
        "ખાલી મહિના, સહ-માલિક કે ન મળેલું ભાડું",
    "Also a rent below the market":
        "બજારથી ઓછું ભાડું પણ",
    "Earlier interest or loss":
        "પહેલાંનું વ્યાજ કે નુકસાન",
    "Before it was finished":
        "ઘર પૂરું થયા પહેલાંનું",
    "Matters above ₹50,000 a month":
        "મહિને ₹50,000થી વધુ હોય તો મહત્ત્વનું",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "પહેલાંનું નુકસાન ક્યાંથી આવ્યું તે તપાસો. તમે પોતે રહો છો તે ઘરની લોનના વ્યાજથી થયેલું નુકસાન નવી વ્યવસ્થામાં બાદ મળતું નથી (કલમ 202(2)(b)). તમારું નુકસાન એવું હોય, તો નવી વ્યવસ્થાનો ટેક્સ અહીં બતાવ્યા કરતાં વધારે આવશે.",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>બીજું અર્થઘટન.</b> કલમ 21(2) આ રાહત ત્યારે આપે છે જ્યારે ભાડું “આવી રીતે ખાલી રહેવાને કારણે” ઓછું હોય. ખાલી મહિના વગર પણ તમારું ભાડું $1થી ઓછું હોત, એટલે અધિકારી કહી શકે કે ખાલી રહેવું કારણ નથી, અને $2ને વાર્ષિક મૂલ્ય ગણી શકે. આ પેજ તમને મળેલું ભાડું લે છે; $3ખાલી રહેવા અને ન મળેલા ભાડાની તપાસ</a> બંને બતાવે છે."),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "બીજું અર્થઘટન. કલમ 21(2) આ રાહત ત્યારે આપે છે જ્યારે ભાડું “આવી રીતે ખાલી રહેવાને કારણે” ઓછું હોય. ખાલી મહિના વગર પણ તમારું ભાડું $1થી ઓછું હોત, એટલે અધિકારી કહી શકે કે ખાલી રહેવું કારણ નથી, અને $2ને વાર્ષિક મૂલ્ય ગણી શકે. આ પેજ તમને મળેલું ભાડું લે છે; ખાલી રહેવા અને ન મળેલા ભાડાની તપાસ બંને બતાવે છે."),
]
