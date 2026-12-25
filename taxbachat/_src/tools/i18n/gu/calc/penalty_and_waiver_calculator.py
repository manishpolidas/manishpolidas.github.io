"""Gujarati page gu/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'દંડ અને તેની માફી',
    title=f'ઓછી કે ખોટી આવક બતાવવાનો દંડ અને તેની માફી, બંને અધિનિયમોમાં' + ' | ' + C.SITE_NAME,
    desc=f'આકારણી આદેશમાં આવક વધી? ઓછી કે ખોટી આવક બતાવવાનો દંડ કેટલો, માફીનો રસ્તો ખુલ્લો છે કે નહીં, તેનો ખર્ચ અને અરજીની છેલ્લી તારીખ જુઓ.',
    blurb=f'ઓછી કે ખોટી આવક બતાવવાનો દંડ, અને અપીલને બદલે કર ભરીને તેની માફી, બંને અધિનિયમોમાં.',
    h1=f'દંડ અને તેની માફી',
    lede=f'આકારણી આદેશે આવક વધારી છે અને દંડની નોટિસ આવી શકે છે. તમારા રિટર્ન અને આદેશના આંકડા નાખો: ઓછી કે ખોટી આવક બતાવવાનો દંડ, માફીનો રસ્તો ખુલ્લો છે કે નહીં, તેમાં કેટલું લાગશે અને અરજીની છેલ્લી તારીખ.',
    small=f'વરિષ્ઠ નાગરિક ન હોય એવી નિવાસી વ્યક્તિ માટે, સ્લેબ દરની આવક પર (કલમ 195ની આવક તેના પોતાના દરે). દંડ આખા તફાવત પર ગણ્યો છે; કેટલી આવક ઓછી બતાવી તે આદેશ નક્કી કરે છે. વ્યાજ ગણ્યું નથી.' + ' ' + SHORT,
    secs=[
        (f'આ કેવી રીતે ગણાય છે', [
            f'આકારણીમાં રિટર્ન કરતાં વધુ આવક મળે તો તફાવત એ ઓછી બતાવેલી આવક છે. દંડ તેના પરના કરનો {p50} છે, અને ખોટી માહિતી (misreporting) હોય તો {p200}: હકીકતો છુપાવવી, રોકાણ કે આવક નોંધવી નહીં, ખોટી નોંધો, પુરાવા વગરનો ખર્ચ, અને કર વર્ષ 2026-27થી રિટર્નમાં ન હોય તેવી કલમ 195ની આવક (આવકવેરા અધિનિયમ, 2025ની કલમ 439; અગાઉ 1961ના અધિનિયમની કલમ 270A).',
            f'દંડને બદલે તમે આકારણી અધિકારીને અરજી કરી શકો, જો આદેશનો કર અને વ્યાજ માંગણી નોટિસની તારીખ સુધીમાં ભરો અને અપીલ ન કરો. ખોટી માહિતીના કેસમાં દંડને બદલે ઓછી બતાવેલી આવક પરના કરનો {p100} વધારાનો આવકવેરો પણ ભરવો પડે છે (કલમ 195ની આવક પર {p120}). નાણાં અધિનિયમ, 2026એ આ રસ્તો ખોટી માહિતીના કેસો માટે પણ ખોલ્યો: 2025ના અધિનિયમની કલમ 440, અને 1961ના અધિનિયમની કલમ 270AA.',
            f'જે મહિનામાં આદેશ મળ્યો તે મહિનો પૂરો થયા પછી એક મહિનાની અંદર અરજી કરવી પડે છે. અરજી મળ્યાનો મહિનો પૂરો થયા પછી ત્રણ મહિનામાં અધિકારી નિર્ણય લે છે.',
        ]),
        (f'નિર્ણય લેતાં પહેલાં', [
            f'માફીનો રસ્તો એટલે અપીલ છોડી દેવી. હકીકત કે કાયદાની દૃષ્ટિએ આવક ખોટી રીતે ઉમેરાઈ હોય તો બચેલા દંડ કરતાં અપીલ વધુ કામની હોઈ શકે. કોઈ ચાર્ટર્ડ એકાઉન્ટન્ટ કે કર વકીલ સાથે આદેશ વાંચો.',
            f'પ્રકરણ XXII હેઠળ ફોજદારી કાર્યવાહી (prosecution) શરૂ થઈ ગઈ હોય તો માફી મળતી નથી (કલમ 440(4); 1961ના અધિનિયમમાં કલમ 270AA(3A)).',
            f'અરજી નામંજૂર થાય તો તેમાં ગયેલો સમય અપીલની સમયમર્યાદામાં ગણાતો નથી (કલમ 358(4)).',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'આદેશ',
    'Tax year of the order':
        'આદેશનું કર વર્ષ',
    'What the order says':
        'આદેશમાં શું કહ્યું છે',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'ખોટી માહિતી (misreporting) એ કલમ 439(11)ના કેસોમાંનો એક છે, જેમ કે હકીકતો છુપાવવી કે ચોપડામાં ખોટી નોંધો.',
    'Under-reporting':
        'ઓછી આવક બતાવવી',
    'Misreporting':
        'ખોટી માહિતી આપવી',
    'Unexplained income (section 195)':
        'સ્રોત વગરની આવક (કલમ 195)',
    'Date you received the order':
        'આદેશ મળ્યાની તારીખ',
    'The assessment or reassessment order with its demand notice':
        'આકારણી કે પુનઃઆકારણી આદેશ, માંગણી નોટિસ સાથે',
    'Tax and interest in the order':
        'આદેશનો કર અને વ્યાજ',
    'Paid in time, or still in time':
        'સમયસર ભર્યા, કે હજુ સમય છે',
    'Not paid in time':
        'સમયસર ભર્યા નથી',
    'Appeal against the order':
        'આદેશ સામે અપીલ',
    'No appeal':
        'અપીલ કરી નથી',
    'Appeal filed':
        'અપીલ કરી છે',
    'Income':
        'આવક',
    'Did you file a return?':
        'શું તમે રિટર્ન ભર્યું હતું?',
    'Answer No also if you filed only after a reassessment notice.':
        'ફક્ત પુનઃઆકારણીની નોટિસ પછી જ રિટર્ન ભર્યું હોય તો પણ ના પસંદ કરો.',
    'Income in your return':
        'તમારા રિટર્નમાં આવક',
    'Total income as processed, in the intimation':
        'સૂચનામાં (intimation) પ્રોસેસ થયેલી કુલ આવક',
    'Income in the order':
        'આદેશમાં આવક',
    'Total income assessed or reassessed':
        'આકારેલી કે પુનઃઆકારેલી કુલ આવક',
    'Tax regime':
        'કર વ્યવસ્થા',
    'Penalty and waiver':
        'દંડ અને માફી',
    'Enter the income in the order to see the penalty.':
        'દંડ જોવા માટે આદેશની આવક નાખો.',
    'No under-reported income on these figures':
        'આ આંકડા પર ઓછી બતાવેલી કોઈ આવક નથી',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'આદેશની આવક તમારા રિટર્નની આવક કરતાં વધુ નથી (રિટર્ન ન હોય તો મૂળ મુક્તિ મર્યાદા કરતાં).',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'આ માહિતી છે, સલાહ નથી. કર ભરીને અરજી કરવી કે અપીલ કરવી, તે આદેશના ગુણદોષ પર આધાર રાખે છે: કોઈ ચાર્ટર્ડ એકાઉન્ટન્ટ કે કર વકીલ તે તમારી સાથે વાંચી શકે.',
    'An appeal has been filed; the waiver needs no appeal.':
        'અપીલ થઈ ગઈ છે; માફી માટે અપીલ ન હોવી જરૂરી છે.',
    'The tax and interest were not paid in time.':
        'કર અને વ્યાજ સમયસર ભરાયા નથી.',
    'Enter the date you received the order to see the last day to apply.':
        'અરજીની છેલ્લી તારીખ જોવા માટે આદેશ મળ્યાની તારીખ નાખો.',
    'Under-reported income':
        'ઓછી બતાવેલી આવક',
    'Tax on under-reported income':
        'ઓછી બતાવેલી આવક પર કર',
    'Additional income-tax in lieu':
        'દંડને બદલે વધારાનો આવકવેરો',
    'Saved by the waiver route':
        'માફીના રસ્તે બચત',
    'Last day to apply':
        'અરજીની છેલ્લી તારીખ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'આ આંકડા અંદાજ છે; સાચી રકમ દંડ આદેશ અને માંગણી નોટિસ નક્કી કરે છે.',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'કલમ 440, નાણાં અધિનિયમ, 2026થી બદલાયેલી: કર અને વ્યાજ માંગણી નોટિસની તારીખ સુધીમાં ભરો, દંડને બદલે લાગતો વધારાનો આવકવેરો પણ એ જ મુદતમાં ભરો, અપીલ ન કરો, અને આદેશ મળ્યાનો મહિનો પૂરો થયા પછી એક મહિનાની અંદર અરજી કરો.',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'આ કલમ 270(10)ની આકારણી કે કલમ 279ની પુનઃઆકારણીને લાગુ પડે છે. કલમ 271ની શ્રેષ્ઠ નિર્ણય (best judgment) આકારણીનું નામ તેમાં નથી.',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'આ કલમ 143(3)ની આકારણી કે કલમ 147ની પુનઃઆકારણીને લાગુ પડે છે. કલમ 144ની શ્રેષ્ઠ નિર્ણય (best judgment) આકારણીનું નામ તેમાં નથી.',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'ખંડ (g) ફક્ત 2025ના અધિનિયમમાં છે, તેથી 1961ના અધિનિયમના વર્ષ માટે તેને ખોટી માહિતીનો કેસ ગણીને ગણ્યું છે.',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'પ્રકરણ XXII હેઠળ ફોજદારી કાર્યવાહી શરૂ થઈ ગઈ હોય તો માફી મળતી નથી (કલમ 440(4); 1961ના અધિનિયમમાં કલમ 270AA(3A)).',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'ઓછી બતાવેલી આવક પરનો કર કલમ 439(12) મુજબ: રિટર્નની આવક અને ઓછી બતાવેલી આવક મળીને કર, બાદ રિટર્નની આવક પરનો કર; રિટર્ન ન હોય તો રિટર્નની આવકની જગ્યાએ મૂળ મુક્તિ મર્યાદા. વર્ષના સ્લેબ દરો અને સેસ સાથે, વરિષ્ઠ નાગરિક ન હોય એવી નિવાસી વ્યક્તિ માટે.',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'જે રકમો અધિકારી પ્રામાણિકપણે સમજાવેલી માને છે, કેટલાક અંદાજ અને ટ્રાન્સફર પ્રાઇસિંગના કેટલાક ઉમેરા તેમાં ગણાતા નથી (કલમ 439(8)). આ પાનું આખો તફાવત લે છે; સાચી રકમ આદેશ નક્કી કરે છે.',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (આવકવેરા અધિનિયમ, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'કર વર્ષ $1થી આવકવેરા અધિનિયમ, 2025 લાગુ છે; તે પહેલાંનાં વર્ષો આવકવેરા અધિનિયમ, 1961 હેઠળ જ રહે છે.'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'દંડ: $1$2$3. માફીનો રસ્તો: તેને બદલે $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'દંડ: $1$2$3. માફીનો રસ્તો: કોઈ વધારાનો કર નહીં'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'દંડ: $1$2$3. માફીનો રસ્તો બંધ'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 સુધીમાં આકારણી અધિકારીને અરજી કરો (આવકવેરા અધિનિયમ, $3ની કલમ $2).'),
    (r"^The last day to apply was " + D + r"\.$",
     'અરજીની છેલ્લી તારીખ $1 હતી.'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'દંડ, તે કરનો $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'દંડને બદલે વધારાનો આવકવેરો, તે કરનો $1'),
    (r"^Last day to apply: " + D + r"$",
     'અરજીની છેલ્લી તારીખ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'આવકવેરા અધિનિયમ, 2025ની કલમ 439: દંડ ઓછી બતાવેલી આવક પર ભરવાપાત્ર કરનો $1 છે (પેટાકલમ (9)), અને ખોટી માહિતી હોય તો $2 (પેટાકલમ (10) અને (11)).'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'કલમ 195(1)(b)ની આવક કલમ 439(11)(g) હેઠળ ખોટી માહિતી છે, જે નાણાં અધિનિયમ, 2026એ ઉમેરી: વધારાનો આવકવેરો $1 છે. અહીં તેનો કર કલમ 195ના દરે, તેના સરચાર્જ અને સેસ સાથે છે.'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'આવકવેરા અધિનિયમ, 1961ની કલમ 270Aમાં પણ આ જ $1 અને $2 દરો છે. આ પાનું તે લખાણ ચકાસી શક્યું નથી; દર તમારી દંડ નોટિસ સાથે મેળવી લો.'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'કલમ 270AA, નાણાં અધિનિયમ, 2026થી $1થી બદલાયેલી: એ જ શરતો, અને કલમ 270A(9)ની ખોટી માહિતી પર $2 વધારાનો આવકવેરો.'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'નવી કલમ 270AA $1થી લાગુ છે. તે પહેલાં મળેલા આદેશ પર કયું લખાણ લાગુ પડશે, તે કોઈ કર નિષ્ણાતને પૂછો.'),
]
