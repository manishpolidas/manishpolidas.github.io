"""gu page gu/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ખામીયુક્ત રિટર્ન (defective return) તપાસ',
    title='ખામીયુક્ત રિટર્ન તપાસ: કલમ 263(7) અને નિયમ 166, તેને કેવી રીતે સુધારવું' + " | " + C.SITE_NAME,
    desc='નિયમ 166ની ચાર ખામીઓમાંથી કઈ તમારા રિટર્નને લાગુ પડે છે, તેને કેવી રીતે સુધારવી, નોટિસના જવાબના 15 દિવસ અને અમાન્ય રિટર્નનો અર્થ.',
    blurb='ખામીયુક્ત રિટર્નની નોટિસ મળી? ચાર શરતોમાંથી કઈ લાગુ પડે છે, તેને કેવી રીતે સુધારવી અને કઈ તારીખ સુધીમાં તે જુઓ.',
    h1='ખામીયુક્ત રિટર્ન (defective return) તપાસ',
    lede='તમારું આવકવેરા રિટર્ન ખામીયુક્ત છે એવી નોટિસ આવી છે, અથવા તેનાથી બચવું છે? થોડા પ્રશ્નોના જવાબ આપો. નિયમ 166ની કઈ શરત લાગુ પડે છે, તેને કેવી રીતે સુધારવી, નોટિસના જવાબની છેલ્લી તારીખ અને ન સુધારો તો શું થાય તે દેખાશે.',
    small='પંદર દિવસ નોટિસની તારીખના બીજા દિવસથી ગણાય છે, અને રજાના દિવસે આવતો છેલ્લો દિવસ આગળ ખસેડાતો નથી. તમારી તારીખ નોટિસ જ નક્કી કરે છે. આ માર્ગદર્શન છે, તમારા રિટર્ન પરનો ચુકાદો નહીં. ' + SHORT,
    secs=[
        ('નિયમ 166ની ચાર શરતો', [
            'આવકવેરા નિયમો, 2026ના નિયમ 166(1) મુજબ રિટર્ન ખામીયુક્ત છે જ્યારે: (a) તમને લાગુ પડતો કોઈ ભાગ, અનુસૂચિ કે કૉલમ ખાલી હોય, જેમાં દરેક શીર્ષક હેઠળની આવક, કુલ ગ્રોસ આવક અને કુલ આવક આવે છે; (b) હિસાબોનું ટેક્સ ઑડિટ જરૂરી હોય (કલમ 63, જૂની 44AB) પણ ઑડિટ રિપોર્ટ રિટર્ન પહેલાં ભરાયો ન હોય; (c) અપડેટેડ રિટર્નમાં (કલમ 263(6)) કલમ 267 હેઠળ ભરેલા કરની વિગતો ન હોય; (d) આગળ લાવેલી MAT કે AMT ક્રેડિટ તમારા છેલ્લા રિટર્નમાં આગળ લઈ જવાયેલી અને મંજૂર ક્રેડિટ સાથે મેળ ન ખાય.',
            'કેન્દ્રીય પ્રત્યક્ષ કર બોર્ડ કેટલાક લોકો માટે કોઈ શરત દૂર કે બદલી શકે છે (નિયમ 166(2)). આ પાનું આવી સૂચનાઓ તપાસતું નથી.',
        ]),
        ('કલમ 263(7) શું કહે છે', [
            'આકારણી અધિકારી ખામી જણાવીને તેને સુધારવા નોટિસની તારીખથી પંદર દિવસ આપી શકે છે, અને અરજી કરો તો વધુ સમય (કલમ 263(7)(a), જૂની 139(9)). સમયસર ન સુધરે તો રિટર્ન અમાન્ય ગણાય છે, જાણે ભર્યું જ નથી (કલમ 263(7)(b)). અમારી સમજ મુજબ ત્યારે મોડા કે ન ભરેલા રિટર્નનું વ્યાજ (કલમ 423, જૂની 234A) લાગી શકે અને તે રિટર્નની ખોટ આગળ લઈ જઈ શકાતી નથી (કલમ 121, જૂની 80).',
            'મોડું પણ આકારણી પહેલાં સુધારો તો અધિકારી વિલંબ માફ કરીને રિટર્નને માન્ય ગણી શકે છે (કલમ 263(7)(c)). પોર્ટલના e-Proceedings FAQમાં નોટિસ મળ્યાથી 15 દિવસ લખ્યું છે; નોટિસમાંની તારીખ માનો અને વહેલો જવાબ આપો.',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'તમારું રિટર્ન',
    'Which return is it?':
        'આ કયું રિટર્ન છે?',
    'Original, late or revised':
        'મૂળ, મોડું ભરેલું કે સુધારેલું',
    'Updated return':
        'અપડેટેડ રિટર્ન',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'અપડેટેડ રિટર્ન એ છે જે વધારાના કર સાથે કલમ 263(6) (જૂની 139(8A)) હેઠળ ભરાય છે',
    'Is any part of the return that applies to you left blank?':
        'તમને લાગુ પડતો રિટર્નનો કોઈ ભાગ ખાલી રહી ગયો છે?',
    'Not sure':
        'ખાતરી નથી',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'કોઈ અનુસૂચિ, ભાગ, પત્રક કે કૉલમ, જેમાં દરેક શીર્ષક હેઠળની આવક, કુલ ગ્રોસ આવક અને કુલ આવક આવે છે',
    'Audit, tax paid and MAT credit':
        'ઑડિટ, ભરેલો કર અને MAT ક્રેડિટ',
    'Do your accounts need a tax audit under section 63?':
        'તમારા હિસાબોનું કલમ 63 હેઠળ ટેક્સ ઑડિટ જરૂરી છે?',
    'Old section 44AB':
        'જૂની કલમ 44AB',
    'Was the audit report filed before the return?':
        'ઑડિટ રિપોર્ટ રિટર્ન પહેલાં ભરાયો હતો?',
    'Only if your accounts are audited':
        'ફક્ત તમારા હિસાબોનું ઑડિટ થતું હોય તો',
    'Are the details of the tax you paid filled in?':
        'તમે ભરેલા કરની વિગતો રિટર્નમાં ભરી છે?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'ફક્ત અપડેટેડ રિટર્ન માટે: કલમ 267 (જૂની 140B) હેઠળ ભરેલો કર, વ્યાજ, ફી અને વધારાનો કર',
    'Do you claim MAT or AMT credit brought forward?':
        'તમે અગાઉનાં વર્ષોની MAT કે AMT ક્રેડિટ લો છો?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'અગાઉનાં વર્ષોમાં ભરેલો લઘુતમ વૈકલ્પિક કર (MAT) કે વૈકલ્પિક લઘુતમ કર (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'તે તમારા છેલ્લા રિટર્નમાં આગળ લઈ જવાયેલી અને મંજૂર ક્રેડિટ સાથે મેળ ખાય છે?',
    'Only if you claim MAT or AMT credit':
        'ફક્ત તમે MAT કે AMT ક્રેડિટ લેતા હો તો',
    'The defect notice':
        'ખામીની નોટિસ',
    'Date of the defect notice':
        'ખામીની નોટિસની તારીખ',
    'Blank if you have not had one':
        'નોટિસ ન આવી હોય તો ખાલી રાખો',
    'Check as on':
        'આ તારીખે તપાસો',
    'Blank is today':
        'ખાલી રાખો તો આજની તારીખ',
    'Answer the questions to see the result.':
        'પરિણામ જોવા પ્રશ્નોના જવાબ આપો.',
    'Check the dates.':
        'તારીખો તપાસો.',
    'Parts left blank (rule 166(1)(a))':
        'ખાલી ભાગ (નિયમ 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'રિટર્ન પછી ઑડિટ રિપોર્ટ (નિયમ 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'ભરેલા કરની વિગતો વિનાનું અપડેટેડ રિટર્ન (નિયમ 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT કે AMT ક્રેડિટ મેળ ખાતી નથી (નિયમ 166(1)(d))',
    'Parts of the return left blank':
        'રિટર્નના ખાલી રહી ગયેલા ભાગ',
    'Audit report not filed before the return':
        'ઑડિટ રિપોર્ટ રિટર્ન પહેલાં ભરાયો નથી',
    'Tax paid details missing in the updated return':
        'અપડેટેડ રિટર્નમાં ભરેલા કરની વિગતો નથી',
    'MAT or AMT credit does not match':
        'MAT કે AMT ક્રેડિટ મેળ ખાતી નથી',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'ફોર્મમાં તમારી આવક માટે દેખાતી દરેક અનુસૂચિ, ભાગ અને કૉલમ ભરો, દરેક શીર્ષક હેઠળની આવક, કુલ ગ્રોસ આવક અને કુલ આવક સહિત. પછી સુધારેલું રિટર્ન અપલોડ કરો.',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'પહેલાં તમારા ચાર્ટર્ડ એકાઉન્ટન્ટ પાસે પોર્ટલ પર ટેક્સ ઑડિટ રિપોર્ટ ભરાવો. પછી સુધારેલું રિટર્ન અપલોડ કરો, જેથી તે રિપોર્ટ પછી આવે.',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'અપડેટેડ રિટર્નમાં કર, વ્યાજ, ફી અને વધારાના કરનું દરેક ચલણ ભરો. આ અપડેટેડ રિટર્ન ભરતાં પહેલાં જ ભરવાનાં હોય છે (કલમ 267(1)).',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'ફક્ત તમારા છેલ્લા રિટર્નમાં આગળ લઈ જવાયેલી અને વિભાગના કોઈ ફેરફાર પછી મંજૂર ક્રેડિટ જ લો, અને રકમ સુધારો.',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'ખાતરી નથી: ફોર્મમાં તમારી આવક માટે દેખાતી દરેક અનુસૂચિ જુઓ, અને કુલ ગ્રોસ આવક અને કુલ આવક ભરેલી છે કે નહીં તે તપાસો.',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'ખાતરી નથી: તમે લો છો તે ક્રેડિટને છેલ્લા રિટર્નમાં આગળ લઈ જવાયેલી ક્રેડિટ સાથે સરખાવો, વિભાગના કોઈ ફેરફાર પછી.',
    'Applies':
        'લાગુ પડે છે',
    'Does not apply':
        'લાગુ પડતું નથી',
    'Not relevant':
        'લાગુ નથી',
    'Last date to fix (15 days, section 263(7)(a))':
        'સુધારવાની છેલ્લી તારીખ (15 દિવસ, કલમ 263(7)(a))',
    'Days left':
        'બાકી દિવસ',
    'Days late':
        'મોડાના દિવસ',
    'If not fixed in time':
        'સમયસર ન સુધરે તો',
    'Invalid return':
        'અમાન્ય રિટર્ન',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'સુધારેલા રિટર્નનો સમય હજી ખુલ્લો હોય તો અત્યારે જ તેનાથી સુધારો, નહીં તો ખામીની નોટિસ આવ્યાના પંદર દિવસમાં (કલમ 263(7)(a)).',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'રિટર્ન ફક્ત નિયમ 166(1)ની ચાર શરતોથી જ ખામીયુક્ત બને છે. નીચે નિશાની કરેલી તપાસો.',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'તો પણ નોટિસ આવે તો તેમાં લખેલી ખામી વાંચો અને રિટર્નનો તે ભાગ તપાસો: નિયમ 166(1)માં ફક્ત આ ચાર શરતો છે.',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'સમયસર ખામી ન સુધરે તો રિટર્ન અમાન્ય ગણાય છે, જાણે તમે ભર્યું જ નથી (કલમ 263(7)(b)). અમારી સમજ મુજબ ત્યારે મોડા કે ન ભરેલા રિટર્નનું વ્યાજ લાગી શકે (કલમ 423), અને તે રિટર્નની ખોટ આગળ લઈ જઈ શકાતી નથી (કલમ 121).',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'પંદર દિવસ પછી પણ આકારણી પહેલાં સુધારો તો આકારણી અધિકારી વિલંબ માફ કરી શકે છે (કલમ 263(7)(c)).',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'પંદર દિવસ નોટિસની તારીખના બીજા દિવસથી ગણ્યા છે. પોર્ટલનું FAQ તેને નોટિસ મળ્યાના દિવસથી ગણે છે: તમારી નોટિસમાંની તારીખ માનો, અને જરૂર હોય તો સમય પૂરો થાય તે પહેલાં વધુ સમય માગો.',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'બોર્ડ કેટલાક લોકો માટે કોઈ શરત દૂર કે બદલી શકે છે (નિયમ 166(2)). આ પાનું આવી સૂચનાઓ તપાસતું નથી.',
    'How to answer the notice':
        'નોટિસનો જવાબ કેવી રીતે આપવો',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ઈ-ફાઇલિંગ પોર્ટલ પર: Pending Actions, પછી e-Proceedings, પછી View Notice.',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree પસંદ કરી સુધારેલું રિટર્ન અપલોડ કરો, અથવા Disagree પસંદ કરી રિટર્ન કેમ ખામીયુક્ત નથી તે લખો.',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID સાચવી રાખો, અને સુધારેલું રિટર્ન ઈ-વેરિફાય કરો.',
    'Value':
        'કિંમત',
    'Notice explainer':
        'નોટિસ સમજો',
    'Revised return checker':
        'સુધારેલું રિટર્ન તપાસ',
    'Tax audit checker':
        'ટેક્સ ઑડિટ તપાસ',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'તમારું રિટર્ન $1ખામીયુક્ત$2 લાગે છે'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'તમારું રિટર્ન $3 કારણોસર $1ખામીયુક્ત$2 લાગે છે'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'જે ભાગ વિશે $1ખાતરી નથી$2, તે તપાસો'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'ચારમાંથી કોઈ શરત $1લાગુ પડતી નથી$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 સુધીમાં સુધારો: ઈ-ફાઇલિંગ પોર્ટલ પર સુધારેલા રિટર્ન સાથે નોટિસનો જવાબ આપો.'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'પંદર દિવસ $1ના રોજ પૂરા થયા. તો પણ સુધારો: આકારણી પહેલાં આકારણી અધિકારી રિટર્નને માન્ય ગણી શકે છે (કલમ 263(7)(c)).'),
    ('^(\\d+) days?$',
     '$1 દિવસ'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
