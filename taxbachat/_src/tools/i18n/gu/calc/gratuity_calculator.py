"""Gujarati page gu/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "તમારા એમ્પ્લોયર TDS જુદી રીતે કાપી શકે."

PAGE = dict(
    name="ગ્રેચ્યુઇટી કેલ્ક્યુલેટર",
    title=f"ગ્રેચ્યુઇટી કેલ્ક્યુલેટર ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="નોકરીમાં જોડાયાની તારીખ, છેલ્લો કામકાજનો દિવસ અને પગાર નાખો: તમારી ગ્રેચ્યુઇટી કેટલી થાય છે, તેમાંથી કેટલી ટેક્સ-ફ્રી છે અને બાકી પર કેટલો ટેક્સ લાગશે.",
    blurb="નોકરી છોડો ત્યારે મળતી ગ્રેચ્યુઇટી, તેનો ટેક્સ-ફ્રી ભાગ અને બાકી પર ટેક્સ.",
    h1="ગ્રેચ્યુઇટી કેલ્ક્યુલેટર",
    lede="નોકરીમાં જોડાયાની તારીખ, છેલ્લો કામકાજનો દિવસ અને પગાર નાખો, અને જુઓ કે તમારી ગ્રેચ્યુઇટી કેટલી હોવી જોઈએ, તમે તેના હકદાર થયા "
         "કે નહીં, તેમાંથી કેટલી ટેક્સ-ફ્રી છે અને બાકી પર કેટલો ટેક્સ લાગશે.",
    small=f"ટેક્સ {Y}નો છે, અને ગ્રેચ્યુઇટીનો કરપાત્ર ભાગ તમે નાખેલા પગાર ઉપર પગાર ગણીને ઉમેર્યો છે. ટેક્સ-ફ્રી મર્યાદા બેઝિક પગાર અને "
          "મોંઘવારી ભથ્થા (DA) પરથી ગણાય છે. કાયદેસરની રકમ લેબર કોડ (labour codes)ના વેતન પરથી ગણાય છે, જે વધુ હોઈ શકે. " + SHORT,
    secs=[("ગ્રેચ્યુઇટી કેવી રીતે ગણાય છે", [
        "નોકરીમાં જોડાયાની તારીખથી છેલ્લા કામકાજના દિવસ સુધીની નોકરી ગણો. છ મહિનાથી વધુનું અધૂરું વર્ષ આખું વર્ષ ગણાય છે; છ મહિના કે ઓછું છોડી દેવાય છે.",
        "છેલ્લા મહિનાનું વેતન: બેઝિક પગાર અને મોંઘવારી ભથ્થું (DA). લેબર કોડમાં, જો બાકીનાં ભથ્થાં (HRA, સ્પેશિયલ ભથ્થું વગેરે) કુલ પગારના અડધાથી "
        "વધુ હોય, તો વધારાનો ભાગ વેતનમાં પાછો ઉમેરાય છે, જેથી વેતન કુલ પગારના 50%થી ઓછું ન રહે.",
        "સૂત્ર: દરેક વર્ષ માટે 15 દિવસનું વેતન, એટલે કે મહિનાનું વેતન × 15 ÷ 26 × નોકરીનાં વર્ષ. 26 એટલે મહિનાના કામકાજના દિવસ.",
        "કાયદેસરની વધુમાં વધુ મર્યાદા ₹20 લાખ છે. એમ્પ્લોયર પોતાની મરજીથી વધુ આપી શકે, પણ આખી કારકિર્દીમાં ₹20 લાખથી ઉપર કોઈ ટેક્સ મુક્તિ નથી."]),
          ("કોણ હકદાર છે", [
        "મોટા ભાગના લોકો માટે સળંગ પાંચ વર્ષની નોકરી, જ્યારે તમે રાજીનામું આપો, નિવૃત્ત થાઓ કે નોકરીમાંથી છૂટા કરાઓ.",
        "નિશ્ચિત મુદત (fixed-term)ના કર્મચારીઓ એક વર્ષ પછી હકદાર છે: સામાજિક સુરક્ષા સંહિતા, 2020 (21 નવેમ્બર 2025થી લાગુ) તેમને કરેલી નોકરીના પ્રમાણમાં ગ્રેચ્યુઇટી આપે છે.",
        "મૃત્યુ કે અપંગતા પર કોઈ ઓછામાં ઓછી નોકરી જરૂરી નથી: ગ્રેચ્યુઇટી તમને કે તમારા નૉમિની (nominee)ને મળે છે.",
        "ગંભીર ગેરવર્તણૂક માટે બરતરફી પર ગ્રેચ્યુઇટી ઘટાડી કે રોકી શકાય. આ કાયદાકીય સવાલ છે; કોઈ વકીલને પૂછો."]),
          ("ટેક્સ કેવી રીતે લાગે છે", [
        "સરકારી કર્મચારી: આખી ગ્રેચ્યુઇટી ટેક્સ-ફ્રી.",
        "ગ્રેચ્યુઇટી કાયદા હેઠળ આવતા ખાનગી એમ્પ્લોયર: આ ત્રણમાંથી સૌથી ઓછું ટેક્સ-ફ્રી છે: ₹20 લાખ (આખી કારકિર્દીમાં), 15 ÷ 26 × છેલ્લા મહિનાનો બેઝિક પગાર અને DA × વર્ષ, અને જે તમને મળ્યું.",
        "કાયદા હેઠળ ન આવતા ખાનગી એમ્પ્લોયર: ₹20 લાખ, છેલ્લા 10 મહિનાના સરેરાશ બેઝિક પગાર અને DAનો અડધો ભાગ × પૂરાં કરેલાં વર્ષ, અને જે મળ્યું, એમાંથી સૌથી ઓછું.",
        "ટેક્સ-ફ્રી ભાગ આવકવેરા અધિનિયમ, 2025ની કલમ 19 (જૂની કલમ 10(10)) હેઠળ બંને વ્યવસ્થામાં પગારમાંથી બાદ થાય છે. બાકી તમારા સ્લેબના દરે પગારની જેમ કરપાત્ર છે. "
        "નોકરી દરમિયાન મળેલી ગ્રેચ્યુઇટી પૂરી કરપાત્ર છે."])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "તમારી નોકરી",
    "Who is your employer": "તમારા એમ્પ્લોયર કોણ છે",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "દુકાનો, ફેક્ટરીઓ, ખાણો, બગીચા, બંદરો, રેલવે અને 10 કે વધુ કર્મચારીવાળી મોટા ભાગની સંસ્થાઓ કાયદા હેઠળ આવે છે. ખાતરી ન હોય તો પહેલો વિકલ્પ પસંદ કરો.",
    "A private employer covered by the gratuity law": "ગ્રેચ્યુઇટી કાયદા હેઠળ આવતા ખાનગી એમ્પ્લોયર",
    "A private employer not covered by it": "કાયદા હેઠળ ન આવતા ખાનગી એમ્પ્લોયર",
    "Government (central, state or local body)": "સરકાર (કેન્દ્ર, રાજ્ય કે સ્થાનિક સંસ્થા)",
    "How your service ends": "તમારી નોકરી કેવી રીતે પૂરી થાય છે",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "તમે હજી નોકરી કરતા હો, તો ફક્ત મળેલી ગ્રેચ્યુઇટી જોઈએ, ‘તમને ખરેખર શું મળ્યું’ હેઠળ.",
    "Resignation, retirement or termination": "રાજીનામું, નિવૃત્તિ કે છૂટા કરવું",
    "A fixed-term contract ends": "નિશ્ચિત મુદતનો કરાર પૂરો થાય",
    "Death or disablement": "મૃત્યુ કે અપંગતા",
    "Still working (paid during the job)": "હજી નોકરી ચાલુ (નોકરી દરમિયાન મળેલી)",
    "Date you joined": "તમે જોડાયા તે તારીખ",
    "Your last working day": "તમારો છેલ્લો કામકાજનો દિવસ",
    "The gratuity runs to the end of this day": "ગ્રેચ્યુઇટી આ દિવસના અંત સુધી ગણાય છે",
    "Your pay each month": "તમારો દર મહિનાનો પગાર",
    "Per month, in the last month you were paid": "દર મહિને, છેલ્લે પગાર મળ્યો તે મહિનામાં",
    "Dearness allowance": "મોંઘવારી ભથ્થું",
    "Per month, if your pay has it": "દર મહિને, જો તમારા પગારમાં હોય તો",
    "Total monthly pay, all allowances included": "મહિનાનો કુલ પગાર, બધાં ભથ્થાં સહિત",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "બેઝિક, DA, HRA, સ્પેશિયલ ભથ્થું, એમ્પ્લોયરનો PF અને બાકીનું, કોઈ કપાત પહેલાં. નીચેના 50%ના નિયમ માટે વપરાય છે.",
    "Apply the 50% rule of the labour codes": "લેબર કોડનો 50%નો નિયમ લાગુ કરો",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "કોડ મુજબ ગ્રેચ્યુઇટી ગણતી વખતે બેઝિક અને DA તમારા કુલ પગારના ઓછામાં ઓછા અડધા હોવા જોઈએ. ફક્ત બેઝિક અને DA વાપરવા ટિક કાઢી નાખો.",
    "Average monthly basic and DA of the last 10 months": "છેલ્લા 10 મહિનાનો સરેરાશ માસિક બેઝિક અને DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "ફક્ત કાયદા હેઠળ ન આવતા એમ્પ્લોયર માટે. આ મહિનાનો બેઝિક અને DA વાપરવા ખાલી રાખો.",
    "What you actually received, and earlier gratuity": "તમને ખરેખર શું મળ્યું, અને પહેલાંની ગ્રેચ્યુઇટી",
    "Gratuity your employer paid or offered": "તમારા એમ્પ્લોયરે ચૂકવેલી કે ઑફર કરેલી ગ્રેચ્યુઇટી",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "અહીં ગણેલી રકમ વાપરવા ખાલી રાખો. સરકારી કર્મચારીઓએ એ નાખવી જરૂરી છે.",
    "Gratuity already treated as tax-free earlier in your career": "કારકિર્દીમાં પહેલાં ટેક્સ-ફ્રી ગણાયેલી ગ્રેચ્યુઇટી",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "પહેલાંના એમ્પ્લોયર પાસેથી. ₹20 લાખની મર્યાદા આખી કારકિર્દી માટે છે.",
    "Your tax this year": "આ વર્ષનો તમારો ટેક્સ",
    "Your other salary this year": "આ વર્ષનો તમારો બીજો પગાર",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "આ ટેક્સ વર્ષમાં બધા એમ્પ્લોયરનો કુલ પગાર, સ્ટાન્ડર્ડ ડિડક્શન પહેલાં, ગ્રેચ્યુઇટી સિવાય. તમે કામ કરી લીધું છે તે મહિનાનો પગાર પણ ઉમેરો.",
    "Over 60 or 80 changes the old regime only": "60 કે 80થી વધુ ઉંમર ફક્ત જૂની વ્યવસ્થા બદલે છે",
    "Other income and deductions": "બીજી આવક અને કપાતો",
    "Interest, rent after 30%, and so on": "વ્યાજ, 30% પછીનું ભાડું, વગેરે",
    "Deductions in the old regime": "જૂની વ્યવસ્થામાં કપાતો",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D અને બાકીની; નવી વ્યવસ્થામાં ગણાતી નથી",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D અને બાકીની (હવે કલમ 123થી 154); નવી વ્યવસ્થામાં ગણાતી નથી",  # R62 section numbers: add-only
    "Work out your full and final settlement": "તમારું ફુલ એન્ડ ફાઇનલ સેટલમેન્ટ ગણો",
    "Leave encashment calculator": "રજા રોકડ (leave encashment) કેલ્ક્યુલેટર",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "તમારી ગ્રેચ્યુઇટી જોવા જોડાયાની તારીખ અને છેલ્લો દિવસ નાખો.",
    "Enter the date you joined and your last working day.": "તમે જોડાયા તે તારીખ અને તમારો છેલ્લો કામકાજનો દિવસ નાખો.",
    "Now enter your last working day to see your gratuity.": "હવે તમારી ગ્રેચ્યુઇટી જોવા છેલ્લો કામકાજનો દિવસ નાખો.",
    "Your last working day must be on or after the day you joined.": "તમારો છેલ્લો કામકાજનો દિવસ જોડાયાના દિવસે કે પછી હોવો જોઈએ.",
    "Enter your monthly basic pay.": "તમારો માસિક બેઝિક પગાર નાખો.",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "નોકરી ચાલુ હતી ત્યારે મળેલી ગ્રેચ્યુઇટી ‘તમને ખરેખર શું મળ્યું’ હેઠળ નાખો.",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "તમને મળેલી ગ્રેચ્યુઇટી નાખો. સરકારી ગ્રેચ્યુઇટી તમારા સર્વિસ નિયમો મુજબ હોય છે, એટલે આ પેજ તે ગણી શકતું નથી.",
    "Gratuity paid": "ચૂકવેલી ગ્રેચ્યુઇટી", "Gratuity received": "મળેલી ગ્રેચ્યુઇટી",
    "Tax-free": "ટેક્સ-ફ્રી", "Taxable": "કરપાત્ર", "Extra tax this year": "આ વર્ષે વધારાનો ટેક્સ", "You keep": "તમારી પાસે રહે છે",
    "Your service": "તમારી નોકરી", "Years counted": "ગણેલાં વર્ષ",
    "A part year over six months counts as a full year": "છ મહિનાથી વધુનું અધૂરું વર્ષ આખું વર્ષ ગણાય છે",
    "Completed years only": "ફક્ત પૂરાં કરેલાં વર્ષ",
    "Monthly wages": "માસિક વેતન", "Average monthly salary": "સરેરાશ માસિક પગાર",
    "Last 10 months’ basic and DA": "છેલ્લા 10 મહિનાનો બેઝિક અને DA",
    "Gratuity by the formula": "સૂત્ર મુજબ ગ્રેચ્યુઇટી",
    "Ceiling": "ટોચ મર્યાદા", "The legal ceiling is ₹20 lakh": "કાયદેસરની ટોચ મર્યાદા ₹20 લાખ છે",
    "You have not qualified yet": "તમે હજી હકદાર થયા નથી",
    "As above": "ઉપર મુજબ", "The amount you entered": "તમે નાખેલી રકમ", "As you entered it": "તમે નાખ્યા મુજબ",
    "Limit for tax-free": "ટેક્સ-ફ્રી માટે મર્યાદા", "₹20 lakh over your career": "આખી કારકિર્દીમાં ₹20 લાખ",
    "Tax-free formula amount": "ટેક્સ-ફ્રી સૂત્ર રકમ",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × બેઝિક અને DA × વર્ષ",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × સરેરાશ પગાર × પૂરાં કરેલાં વર્ષ",
    "Tax-free part": "ટેક્સ-ફ્રી ભાગ",
    "The least of the limit, the formula amount and the amount paid": "મર્યાદા, સૂત્રની રકમ અને ચૂકવેલી રકમમાંથી સૌથી ઓછી",
    "Taxable part": "કરપાત્ર ભાગ", "Added to your salary": "તમારા પગારમાં ઉમેરાયો",
    "Extra tax": "વધારાનો ટેક્સ",
    "Tax with the gratuity less tax without it, cess included": "ગ્રેચ્યુઇટી સાથેનો ટેક્સ બાદ તેના વિનાનો ટેક્સ, સેસ સહિત",
    "Your gratuity": "તમારી ગ્રેચ્યુઇટી", "Tax-free part plus taxable part": "ટેક્સ-ફ્રી ભાગ વત્તા કરપાત્ર ભાગ",
    "No gratuity is due yet": "હજી કોઈ ગ્રેચ્યુઇટી મળવાપાત્ર નથી",
    "Government employees pay no tax on gratuity, under both regimes.": "સરકારી કર્મચારીઓ ગ્રેચ્યુઇટી પર બંને વ્યવસ્થામાં કોઈ ટેક્સ ભરતા નથી.",
    "Tax on it": "તેના પર ટેક્સ", "All of it for government staff": "સરકારી કર્મચારીઓ માટે આખી",
    "None while you are still in the job": "નોકરી ચાલુ હોય ત્યાં સુધી કંઈ નહીં", "All of it, added to your salary": "આખી, તમારા પગારમાં ઉમેરાઈને",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“નોકરી ચાલુ હોય ત્યારે મળેલી ગ્રેચ્યુઇટી પર ટેક્સ લાગે છે.” એટલે આખી રકમ પર પગાર તરીકે ટેક્સ લાગે છે.",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>હજી નોકરી ચાલુ છે.</b> પાંચ વર્ષની લાયક નોકરી, 15 દિવસનું સૂત્ર અને ₹20 લાખની મર્યાદા નોકરી છોડતી વખતની ગ્રેચ્યુઇટી પર લાગુ પડે છે, એટલે અહીં વપરાતાં નથી.",
    "Still in the job.": "હજી નોકરી ચાલુ છે.",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "પાંચ વર્ષની લાયક નોકરી, 15 દિવસનું સૂત્ર અને ₹20 લાખની મર્યાદા નોકરી છોડતી વખતની ગ્રેચ્યુઇટી પર લાગુ પડે છે, એટલે અહીં વપરાતાં નથી.",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>નિશ્ચિત મુદતનો કરાર.</b> સામાજિક સુરક્ષા સંહિતા મુજબ ગ્રેચ્યુઇટી એક વર્ષ પછી, તમારી નોકરીના પ્રમાણમાં મળવાપાત્ર છે.",
    "Fixed-term contract.": "નિશ્ચિત મુદતનો કરાર.",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "સામાજિક સુરક્ષા સંહિતા મુજબ ગ્રેચ્યુઇટી એક વર્ષ પછી, તમારી નોકરીના પ્રમાણમાં મળવાપાત્ર છે.",
    "The 50% rule.": "50%નો નિયમ.", "Ceiling.": "ટોચ મર્યાદા.",
    "less than a day": "એક દિવસથી ઓછું",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 વર્ષ"),
    (r"^(\d+) days?$", "$1 દિવસ"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1થી $2 સુધી, છેલ્લો દિવસ મળીને"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "માસિક વેતન × 15 ÷ 26 × $1 વર્ષ"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "સરેરાશ માસિક પગાર × 15 ÷ 30 × $1 પૂરાં કરેલાં વર્ષ"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "બેઝિક અને DA $1 તમારા કુલ પગારના અડધાથી ઓછા છે, એટલે વેતન $2ના 50% છે"),
    (r"^You need (\d+) years of service for this kind of exit$", "આ રીતે નોકરી પૂરી થાય તો $1 વર્ષની નોકરી જોઈએ"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "આખી કારકિર્દીમાં ₹20 લાખ, બાદ પહેલાં વપરાયેલા $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "તમારી ગ્રેચ્યુઇટી: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "આ ગ્રેચ્યુઇટીના આખા $1$2$3 કરપાત્ર છે"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "તમારી $1$2$3ની ગ્રેચ્યુઇટી પૂરી ટેક્સ-ફ્રી છે"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "નોકરી ચાલુ હોય ત્યારે મળેલી ગ્રેચ્યુઇટીનો કોઈ ભાગ ટેક્સ-ફ્રી નથી. એ તમારા પગારમાં ઉમેરાય છે, અને આશરે $1 ટેક્સ લાગે છે."),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 ટેક્સ-ફ્રી છે અને $2 પર ટેક્સ લાગશે, આશરે $3. ગણેલી નોકરી: $4."),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "આખી ટેક્સ-ફ્રી છે. ગણેલી નોકરી: $1."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "તમારી નોકરી $1ની છે, અને આ રીતે નોકરી પૂરી થાય તો $2 વર્ષ જોઈએ. છેલ્લા દિવસ સુધી સૂત્રથી $3 થાય. તમે નજીક છો; HRને પૂછો કે શું તેઓ તમારી નોકરી પાંચ વર્ષ ગણે છે."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "તમારી નોકરી $1ની છે, અને આ રીતે નોકરી પૂરી થાય તો $2 વર્ષ જોઈએ. છેલ્લા દિવસ સુધી સૂત્રથી $3 થાય."),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ટેક્સ એટલે કરપાત્ર ભાગ સાથે અને તેના વિના તમારા $1ના ટેક્સનો તફાવત, $2 વ્યવસ્થાના દરે. " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ટેક્સ એટલે આની સાથે અને આના વિના તમારા $1ના ટેક્સનો તફાવત, $2 વ્યવસ્થાના દરે. " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50%નો નિયમ.</b> તમારો બેઝિક પગાર અને DA કુલ પગારના અડધાથી ઓછા છે, એટલે લેબર કોડ તમારું વેતન વધારીને $1 કરે છે. "
     "ટેક્સ-ફ્રી ભાગ તો પણ ફક્ત બેઝિક પગાર અને DA ($2) પરથી ગણાય છે, એટલે ગ્રેચ્યુઇટીના $3 કરપાત્ર છે."),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "તમારો બેઝિક પગાર અને DA કુલ પગારના અડધાથી ઓછા છે, એટલે લેબર કોડ તમારું વેતન વધારીને $1 કરે છે. "
     "ટેક્સ-ફ્રી ભાગ તો પણ ફક્ત બેઝિક પગાર અને DA ($2) પરથી ગણાય છે, એટલે ગ્રેચ્યુઇટીના $3 કરપાત્ર છે."),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>ટોચ મર્યાદા.</b> સૂત્રથી $1 થાય છે, પણ કાયદા હેઠળ ગ્રેચ્યુઇટી ₹20 લાખ સુધી મર્યાદિત છે. એમ્પ્લોયર તેનાથી ઉપર જે આપે તે મરજીથી છે, અને તેના પર ટેક્સ લાગે છે."),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "સૂત્રથી $1 થાય છે, પણ કાયદા હેઠળ ગ્રેચ્યુઇટી ₹20 લાખ સુધી મર્યાદિત છે. એમ્પ્લોયર તેનાથી ઉપર જે આપે તે મરજીથી છે, અને તેના પર ટેક્સ લાગે છે."),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "મારી ગ્રેચ્યુઇટી $1 થાય છે, જેમાંથી $2 ટેક્સ-ફ્રી છે."),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "નોકરી ચાલુ હતી ત્યારે મળેલી મારી ગ્રેચ્યુઇટી $1 છે, આખી કરપાત્ર."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>એક વર્ષથી ઓછા સમયની વાત નક્કી નથી.</b> નિશ્ચિત મુદત પૂરી થાય ત્યારે કલમ 53 પાંચ વર્ષની શરત હટાવે છે અને એક વર્ષની કોઈ લઘુતમ મુદત કહેતી નથી. પણ સરકારી પ્રેસ નોટ કહે છે કે ગ્રેચ્યુઇટી “એક વર્ષની સતત નોકરી પછી” શરૂ થાય છે. એમ્પ્લોયર ના પાડી શકે; તેમની પાસે કારણ લેખિતમાં માગો.",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "આ એવા લેખિત કરાર માટે છે જે તેની છેલ્લી તારીખ સુધી ચાલ્યો. તમે વહેલું રાજીનામું આપ્યું હોય, તો પાંચ વર્ષની શરત હજી પણ લાગી શકે.",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "અધૂરું વર્ષ કેવી રીતે ગણવું તે સંહિતા સ્પષ્ટ કહેતી નથી, એટલે આને અંદાજ ગણો. આ પેજ પર બતાવેલો ટેક્સ મુખ્ય પરિણામ પર છે, આ આંકડા પર નહીં.",
    "Contract ended, death, still working, government job":
        "કરાર પૂરો, મૃત્યુ, હજી નોકરી ચાલુ, સરકારી નોકરી",
    "DA and total pay. Can raise your gratuity":
        "DA અને કુલ પગાર. આનાથી ગ્રેચ્યુઇટી વધી શકે",
    "Salary, regime and age":
        "પગાર, વ્યવસ્થા અને ઉંમર",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "એક વર્ષથી ઓછા સમયની વાત નક્કી નથી. નિશ્ચિત મુદત પૂરી થાય ત્યારે કલમ 53 પાંચ વર્ષની શરત હટાવે છે અને એક વર્ષની કોઈ લઘુતમ મુદત કહેતી નથી. પણ સરકારી પ્રેસ નોટ કહે છે કે ગ્રેચ્યુઇટી “એક વર્ષની સતત નોકરી પછી” શરૂ થાય છે. એમ્પ્લોયર ના પાડી શકે; તેમની પાસે કારણ લેખિતમાં માગો.",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "નોકરીના ચોક્કસ સમય પ્રમાણે: લગભગ $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "સામાજિક સુરક્ષા સંહિતા, 2020 કહે છે કે નિશ્ચિત મુદતના કરારની ગ્રેચ્યુઇટી “પ્રમાણસર ધોરણે” અપાય છે: તમે જેટલો સમય કામ કર્યું તેના પ્રમાણમાં. બરાબર $1 ગણતાં: $2 × 15 ÷ 26 × $3 વર્ષ = $4$5."),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "કર્મચારીનું મૃત્યુ થયું હોય, તો સામાજિક સુરક્ષા સંહિતા, 2020 કહે છે કે ગ્રેચ્યુઇટી “પ્રમાણસર ધોરણે” અપાય છે: જેટલો સમય કામ કર્યું તેના પ્રમાણમાં. અપંગતા માટે તે આવું કહેતી નથી. બરાબર $1 ગણતાં: $2 × 15 ÷ 26 × $3 વર્ષ = $4$5."),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", જે $1ની મહત્તમ મર્યાદા સુધી સીમિત છે"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "આ પેજનું મુખ્ય પરિણામ $1 બતાવે છે, કારણ કે તે ફક્ત પૂરાં વર્ષ ગણે છે."),
]
