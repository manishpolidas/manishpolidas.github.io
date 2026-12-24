"""Gujarati page gu/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS મોડું થવાનું વ્યાજ અને લેટ ફી",
    title=f"TDS મોડું થવાનું વ્યાજ અને લેટ ફી કેલ્ક્યુલેટર, ગુજરાતીમાં | {C.SITE_NAME}",
    desc=f"TDS મોડો કાપ્યો, કાપ્યો જ નહીં કે મોડો જમા કર્યો? {_R1} અને {_R15} માસિક વ્યાજ અને મોડા ભરેલા સ્ટેટમેન્ટની "
         f"રોજની {_FEE} ફી, દરેક પગલા સાથે જુઓ.",
    blurb=f"TDS મોડો કાપવા કે જમા કરવા પર {_R1} અને {_R15} માસિક વ્યાજ, અને મોડા ભરેલા સ્ટેટમેન્ટની રોજની {_FEE} ફી.",
    h1="TDS મોડું થવાનું વ્યાજ અને લેટ ફી કેલ્ક્યુલેટર",
    lede="એમ્પ્લોયર, ધંધો, ભાડા પર TDS કાપતા ભાડૂઆત કે મિલકત ખરીદનાર માટે. TDSની રકમ, તે કાપવાની તારીખ, "
         "તમે ક્યારે કાપ્યો અને ક્યારે જમા કર્યો, અને સ્ટેટમેન્ટ ક્યારે ભર્યું, એ નાખો. મોડું થયાના દરેક મહિનાનું વ્યાજ અને લેટ ફી જુઓ, હિસાબના "
         "દરેક પગલા સાથે.",
    small="1 એપ્રિલ 2026થી ભરવાપાત્ર TDS માટે, આવકવેરા અધિનિયમ, 2025 હેઠળ, સરકારી કચેરી ન હોય તેવા ચૂકવનાર માટે. TDSની એક "
          "રકમ, એક જ વારમાં જમા. વ્યાજ નાખેલી TDS રકમ પર, નજીકના રૂપિયા સુધી. આ એક વર્કશીટ (worksheet) છે: માગવામાં આવતી "
          "રકમ TRACES પર TDSનું પ્રોસેસિંગ નક્કી કરે છે. " + SHORT,
    secs=[("શું લાગે છે, અને ક્યારથી", [
        f"TDS કાપ્યો નહીં, કે મોડો કાપ્યો: જે તારીખે કાપવાનો હતો ત્યાંથી કાપ્યાની તારીખ સુધી, દર મહિના કે મહિનાના ભાગનું {_R1} વ્યાજ "
        "(કલમ 398(3)(a)(i), જૂની 201(1A)(i)).",
        f"કાપ્યો, પણ મોડો જમા કર્યો: કાપ્યાની તારીખથી (જમાની છેલ્લી તારીખથી નહીં) જમા કર્યાની તારીખ સુધી, દર મહિના કે મહિનાના "
        f"ભાગનું {_R15} વ્યાજ (કલમ 398(3)(a)(ii), જૂની 201(1A)(ii)).",
        f"સ્ટેટમેન્ટ મોડું ભર્યું: છેલ્લી તારીખના બીજા દિવસથી ભર્યાના દિવસ સુધી રોજના {_FEE}, સ્ટેટમેન્ટના TDS સુધી મર્યાદિત (કલમ 427, જૂની 234E).",
        "વ્યાજ સાદું વ્યાજ છે. એક જ TDS પર બંને ભાગ લાગી શકે. વ્યાજ સ્ટેટમેન્ટ ભરતાં પહેલાં ભરવાનું હોય છે (કલમ 398(3)(b)), "
        "અને ફી પણ (કલમ 427(2)(b))."]),
          ("વાપરેલી છેલ્લી તારીખો", [
        "જમા, Form 138, 140, 144: પછીના મહિનાની 7 તારીખ સુધીમાં; માર્ચમાં કપાયેલો TDS 30 એપ્રિલ સુધીમાં (આવકવેરા નિયમો, 2026નો નિયમ 218(2)).",
        "જમા અને સ્ટેટમેન્ટ, Form 141: કપાતનો મહિનો પૂરો થયાના 30 દિવસની અંદર (નિયમ 218(3) અને 219(5)).",
        "ત્રિમાસિક સ્ટેટમેન્ટ, Form 138, 140, 144: 31 જુલાઈ (એપ્રિલથી જૂન), 31 ઑક્ટોબર (જુલાઈથી સપ્ટેમ્બર), 31 જાન્યુઆરી (ઑક્ટોબરથી "
        "ડિસેમ્બર), 31 મે (જાન્યુઆરીથી માર્ચ) (નિયમ 219(4)).",
        "મોડો કાપ્યો હોય તો જમા અને સ્ટેટમેન્ટની તારીખો એ મહિનાથી ગણાય છે જેમાં તમે ખરેખર કાપ્યો; ક્યારેય ન કાપ્યો હોય તો એ મહિનાથી "
        "જેમાં TDS ભરવાપાત્ર હતો. તમારા સ્ટેટમેન્ટની છેલ્લી તારીખ જુદી રહી હોય, જેમ કે લંબાવાઈ હોય, તો એ નાખો."]),
          ("મહિના કેવી રીતે ગણાય છે", [
        "મહિનાનો ભાગ આખો મહિનો છે: કલમ 398(3)(a)માં “every month or part of a month” લખ્યું છે, અને નિયમ 269(b)માં “any "
        "fraction of a month shall be deemed to be a full month”.",
        "કયો મહિનો, એ લખાણ નક્કી કરતું નથી. એક અર્થ મુજબ સમયગાળો જે કેલેન્ડર મહિનાને અડે તે બધા ગણાય: 31 મેએ ભરવાપાત્ર, "
        "1 જૂને કાપ્યો તો 2 મહિના. બીજા અર્થ મુજબ શરૂઆતની તારીખથી મહિના ગણાય: 31 મેથી 1 જૂન 1 મહિનો. આ પેજ કેલેન્ડર મહિના "
        "લે છે, સિવાય કે તમે બીજું પસંદ કરો, અને બીજા અર્થનું પરિણામ પણ બતાવે છે. તમારા એકાઉન્ટન્ટ કે TRACESના ડિફૉલ્ટ સારાંશ સાથે "
        "ચકાસી લો.",
        "રાઉન્ડિંગ: નિયમ 269(c) “payable by the assessee” વ્યાજ માટે રકમને ₹100ના ગુણાંકમાં નીચે કરે છે. TDSનું પ્રોસેસિંગ "
        "ચૂકવનાર પર આ લગાવે છે કે નહીં, એ પાકું નથી, એટલે પેજ પૂરી રકમ પર હિસાબ કરે છે અને જુદો હોય તો રાઉન્ડ કરેલો "
        "આંકડો નોંધમાં બતાવે છે.",
        "સ્ટેટમેન્ટ મોડું ભરવા પર આકારણી અધિકારી (Assessing Officer) ₹10,000થી ₹1,00,000 સુધીનો દંડ પણ કરી શકે "
        "(કલમ 461, જૂની 271H); TDS, ફી અને વ્યાજ ભરીને છેલ્લી તારીખના એક મહિનાની અંદર સ્ટેટમેન્ટ ભરી દો તો મોડું થવાનો દંડ "
        "નથી.",
        "1 એપ્રિલ 2026 પહેલાં ભરવાપાત્ર TDS (ચુકવણી કે ક્રેડિટ, જે પહેલાં હોય, 31 માર્ચ 2026 કે તે પહેલાં) પર 1961નો અધિનિયમ લાગુ પડે છે "
        "(કલમો 201(1A) અને 234E)."])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "અડેલા કેલેન્ડર મહિના", "months from the start date": "શરૂઆતની તારીખથી ગણેલા મહિના",
    "calendar months": "કેલેન્ડર મહિના", "months counted from the start date": "શરૂઆતની તારીખથી ગણેલા મહિના",
    "for deducting late": "મોડું કાપવાનું", "for not deducting": "ન કાપવાનું", "for depositing late": "મોડું જમા કરવાનું",
    "late fee": "લેટ ફી",
    ", the date you deducted it": " (જે દિવસે તમે કાપ્યો)", ", the date you deposited it": " (જે દિવસે તમે જમા કર્યો)",
    ", the date of the payee’s return (398(3)(c))": " (ચૂકવણી મેળવનારના રિટર્નની તારીખ, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDSની રકમ",
    "The tax that should have been deducted on this payment": "આ ચુકવણી પર જે ટેક્સ કપાવો જોઈતો હતો",
    "Date it should have been deducted": "કાપવાનો હતો તે તારીખ",
    "The date you paid or credited the amount, whichever came first": "તમે રકમ ચૂકવી કે ક્રેડિટ કરી તે તારીખ, જે પહેલાં હોય",
    "Did you deduct it?": "તમે કાપ્યો હતો?", "Yes, late": "હા, મોડો", "Yes, on time": "હા, સમયસર", "No, not deducted": "ના, કાપ્યો નથી",
    "Date you actually deducted it": "તમે ખરેખર કાપ્યો તે તારીખ", "Only if you deducted it late": "ફક્ત જો મોડો કાપ્યો હોય તો",
    "Date you deposited it": "તમે જમા કર્યો તે તારીખ", "Or the day you plan to deposit it": "અથવા જે દિવસે જમા કરવાનું વિચારો છો",
    "The statement": "સ્ટેટમેન્ટ", "Statement or return": "સ્ટેટમેન્ટ કે રિટર્ન",
    "This also sets the deposit due date": "આનાથી જમાની છેલ્લી તારીખ પણ નક્કી થાય છે",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ત્રિમાસિક સ્ટેટમેન્ટ, નિવાસીઓને ચુકવણી (જૂનું 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ત્રિમાસિક સ્ટેટમેન્ટ, પગાર (જૂનું 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ત્રિમાસિક સ્ટેટમેન્ટ, બિન-નિવાસીઓને ચુકવણી (જૂનું 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: ચલણ-સહ-સ્ટેટમેન્ટ, વ્યક્તિનું ભાડું કે મિલકતની ખરીદી, 194M ચુકવણી, ક્રિપ્ટો",
    "Due date of the statement": "સ્ટેટમેન્ટની છેલ્લી તારીખ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "ખાલી: કપાતના ત્રિમાસિક કે મહિના માટે નિયમો પરથી ગણાય છે",
    "Date you filed it": "તમે ભર્યું તે તારીખ",
    "Or the day you plan to file it. Blank: no late fee is worked out": "અથવા જે દિવસે ભરવાનું વિચારો છો. ખાલી: કોઈ લેટ ફી ગણાતી નથી",
    "TDS in the whole statement": "આખા સ્ટેટમેન્ટમાં TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "ફી આનાથી વધુ ન હોઈ શકે. ખાલી: ઉપરની TDS રકમ",
    "Counting months, and the payee’s own return": "મહિના ગણવા, અને ચુકવણી મેળવનારનું પોતાનું રિટર્ન",
    "Count part of a month as": "મહિનાના ભાગને આ રીતે ગણો",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "અધિનિયમ “every month or part of a month” કહે છે પણ કયો મહિનો એ નથી કહેતો. કેલેન્ડર મહિનાથી એટલું કે વધુ આવે છે.",
    "Each calendar month touched": "અડેલો દરેક કેલેન્ડર મહિનો", "Months from the start date": "શરૂઆતની તારીખથી મહિના",
    "Payee filed their return on": "ચુકવણી મેળવનારે રિટર્ન ભર્યું તે તારીખ",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "ફક્ત જો તમે કાપ્યો ન હોય, મેળવનારે રિટર્ન ભર્યું હોય, આ આવક ગણી હોય અને ટેક્સ ભર્યો હોય, અને એકાઉન્ટન્ટ Form 149માં પ્રમાણિત કરે",
    "Interest and fee on this TDS": "આ TDS પર વ્યાજ અને ફી",
    "Keep a TDS ledger for the year": "વર્ષની TDS ખાતાવહી રાખો", "Check the TDS rate and limit": "TDSનો દર અને મર્યાદા ચકાસો",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "દર લોડ ન થયા. પેજ ફરીથી લોડ કરો.",
    "Enter the TDS amount and the date it should have been deducted.": "TDSની રકમ અને તે કાપવાની તારીખ નાખો.",
    "The TDS amount can’t be below zero.": "TDSની રકમ શૂન્યથી ઓછી ન હોઈ શકે.",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS કાપવાની તારીખ નાખો: તમે રકમ ચૂકવી કે ક્રેડિટ કરી તે તારીખ, જે પહેલાં હોય.",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "તમે ખરેખર TDS કાપ્યો તે તારીખ નાખો, અથવા “હા, સમયસર” કે “ના, કાપ્યો નથી” પસંદ કરો.",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "કાપ્યાની તારીખ કાપવાની તારીખ પહેલાં ન હોઈ શકે. વહેલો કાપ્યો હોય તો “હા, સમયસર” પસંદ કરો.",
    "Enter the date you deposited the TDS, or the day you plan to.": "તમે TDS જમા કર્યો તે તારીખ નાખો, અથવા જે દિવસે કરવાનું વિચારો છો.",
    "The deposit date can’t be before the date you deducted the TDS.": "જમાની તારીખ TDS કાપ્યાની તારીખ પહેલાં ન હોઈ શકે.",
    "The deposit date can’t be before the date the TDS should have been deducted.": "જમાની તારીખ TDS કાપવાની તારીખ પહેલાં ન હોઈ શકે.",
    "No interest or fee <em>on these dates</em>": "<em>આ તારીખો પર</em> કોઈ વ્યાજ કે ફી નહીં",
    "No interest or fee on these dates": "આ તારીખો પર કોઈ વ્યાજ કે ફી નહીં",
    "No interest or fee on these dates.": "આ તારીખો પર કોઈ વ્યાજ કે ફી નહીં.",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS સમયસર કાપ્યો અને જમા કર્યો અને સ્ટેટમેન્ટ છેલ્લી તારીખ સુધીમાં ભર્યું.",
    "TDS deducted and deposited on time.": "TDS સમયસર કાપ્યો અને જમા કર્યો.",
    "Late statement fee": "મોડા સ્ટેટમેન્ટની ફી", "Days late": "મોડું થયાના દિવસ", "Not entered": "નાખ્યું નથી",
    "Deposit was due by": "જમા કરવાની છેલ્લી તારીખ", "Statement was due by": "સ્ટેટમેન્ટ ભરવાની છેલ્લી તારીખ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "સ્ટેટમેન્ટ ભરતાં પહેલાં વ્યાજ ભરો (કલમ 398(3)(b)). લેટ ફી જોવા ભર્યાની તારીખ ઉમેરો.",
    "Should have been deducted on": "આ તારીખે કાપવાનો હતો", "The date of payment or credit, whichever came first": "ચુકવણી કે ક્રેડિટની તારીખ, જે પહેલાં હોય",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "મોડું કાપવાનું વ્યાજ, 398(3)(a)(i), જૂની 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "ન કાપવાનું વ્યાજ, 398(3)(a)(i), જૂની 201(1A)",
    "Deducted on time, so nothing is charged": "સમયસર કાપ્યો, એટલે કંઈ લાગતું નથી",
    "Deposit due date": "જમાની છેલ્લી તારીખ",
    "The 7th of the next month after you deducted it (rule 218)": "તમે કાપ્યો તે પછીના મહિનાની 7 તારીખ (નિયમ 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS ભરવાપાત્ર થયો તે પછીના મહિનાની 7 તારીખ (નિયમ 218)",
    "30 April, for March after you deducted it (rule 218)": "30 એપ્રિલ, તમે માર્ચમાં કાપ્યો હોય તો (નિયમ 218)",
    "30 April, for March after the TDS fell due (rule 218)": "30 એપ્રિલ, TDS માર્ચમાં ભરવાપાત્ર થયો હોય તો (નિયમ 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "તમે કાપ્યો તે મહિનો પૂરો થયાના 30 દિવસ (નિયમ 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS ભરવાપાત્ર થયો તે મહિનો પૂરો થયાના 30 દિવસ (નિયમ 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "મોડું જમા કરવાનું વ્યાજ, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "મોડું જમા કરવાનું વ્યાજ, 398(3)(a)(ii), જૂની 201(1A)",
    "Nothing was deducted, so this part does not apply": "કંઈ કપાયું ન હતું, એટલે આ ભાગ લાગુ પડતો નથી",
    "Statement due date": "સ્ટેટમેન્ટની છેલ્લી તારીખ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: મહિનો પૂરો થયાના 30 દિવસ (નિયમ 219(5))",
    "Late fee, section 427, old 234E": "લેટ ફી, કલમ 427, જૂની 234E",
    "Enter the date you filed or plan to file to work it out": "ગણવા માટે ભર્યાની કે ભરવાની તારીખ નાખો",
    "Interest and fee in all": "કુલ વ્યાજ અને ફી",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% મેળવનારના રિટર્ન સુધી ત્યારે જ ગણાય જ્યારે તમને ડિફૉલ્ટમાં ન ગણવામાં આવે: મેળવનારે આવક સામેલ કરી, ટેક્સ ભર્યો, "
        "અને એકાઉન્ટન્ટ Form 149માં પ્રમાણિત કરે (કલમ 398(2)).",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "અધિનિયમ 1% ટેક્સ “કપાય” તે તારીખ સુધી ગણે છે. જ્યાં ક્યારેય કપાયો નથી, ત્યાં અમે તમે જમા કરો તે તારીખ સુધી ગણીએ છીએ. "
        "આ અર્થ પાકો નથી; મેળવનારે રિટર્ન ભરી ટેક્સ ભર્યો હોય, તો મેળવનારના રિટર્નનું વૈકલ્પિક ખાનું જુઓ.",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "સ્ટેટમેન્ટની તારીખ TDS ભરવાપાત્ર થયો તે મહિના પરથી ગણાય છે. એ માટેનું તમારું સ્ટેટમેન્ટ બીજી તારીખે ભરવાનું હતું, તો એ નાખો.",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "વ્યાજ અને ફી: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1. મહિના ગણવાની રીત: $2."),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 અને $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "મોડું કાપવું, મહિને $1"),
    (r"^Depositing late, " + RATE + r" a month$", "મોડું જમા કરવું, મહિને $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>દંડનું જોખમ.</b> $1ના એક મહિના પછી ભર્યું, એટલે આકારણી અધિકારી (Assessing Officer) $2થી $3 સુધીનો દંડ પણ "
     "કરી શકે (કલમ 461, જૂની 271H)."),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>મોડું થવાનો કોઈ દંડ નહીં</b>, જો ભરતાં પહેલાં TDS, ફી અને વ્યાજ ચૂકવી દો અને $1 સુધીમાં ભરો (કલમ 461(2))."),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1થી $2$3 સુધી: $4 ($5). $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1ના રોજ જમા કર્યો, છેલ્લી તારીખ સુધીમાં, એટલે કંઈ લાગતું નથી"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1ના રોજ જમા કર્યો, છેલ્લી તારીખ પછી, એટલે વ્યાજ કાપ્યાની તારીખ $2થી ગણાય છે: $3 ($4). $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ત્રિમાસિકની છેલ્લી તારીખ (નિયમ 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1ના રોજ ભર્યું, છેલ્લી તારીખ સુધીમાં, એટલે કોઈ ફી નહીં"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1થી $2 સુધી: $3 × $4 = $5, કાપવાપાત્ર ટેક્સ $6 સુધી મર્યાદિત"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1થી $2 સુધી: $3 × $4 = $5, $6ની મર્યાદાની અંદર"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>ગણવાની બીજી રીત.</b> $1 સાથે વ્યાજ $3ને બદલે $2 થાય છે ($4), કુલ $5. અધિનિયમ નથી કહેતો કે કયો મહિનો."),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 પર $1, $4 પર $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 પર $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "જો TDS પહેલાં $1 સુધી નીચે રાઉન્ડ કરાય (નિયમ 269(c); TDSના વ્યાજ માટે પાકું નથી), તો વ્યાજ $2 થાય છે."),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "જમા અને સ્ટેટમેન્ટની તારીખો $1 પરથી ગણાય છે, જે મહિને તમે કાપ્યો. એ ચુકવણીનું સ્ટેટમેન્ટ બીજી તારીખે ભરવાનું હતું, તો એ નાખો."),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "આખા સ્ટેટમેન્ટનો TDS આ TDSથી ઓછો ન હોઈ શકે, એટલે મર્યાદા $1 છે."),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "આ આવકવેરા અધિનિયમ, 2025 હેઠળ $1થી ભરવાપાત્ર TDS માટે છે. જ્યાં ચુકવણી કે ક્રેડિટ 31 માર્ચ 2026 કે તે પહેલાં થઈ, ત્યાં 1961નો અધિનિયમ લાગુ પડે છે (કલમો 201(1A) અને 234E)."),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS મોડું થવાનું વ્યાજ અને ફી: $1 (મોડું કાપવાના $2, મોડું જમા કરવાના $3, લેટ ફી $4). TaxBachat પર ગણ્યું; સલાહ નથી."),
]
