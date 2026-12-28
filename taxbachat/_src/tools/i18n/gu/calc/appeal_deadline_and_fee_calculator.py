"""gu page gu/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='અપીલની છેલ્લી તારીખ અને ફી',
    title='આવકવેરા અપીલની છેલ્લી તારીખ અને ફી: કમિશનર (અપીલ) અને ટ્રિબ્યુનલ' + " | " + C.SITE_NAME,
    desc='આવકવેરાના આદેશ સામે અપીલની છેલ્લી તારીખ, ફી, ફોર્મ (Form 35 / 99 કે Form 36 / 115) અને પહેલાં ભરવાનો કર, કલમ 358 અને 362 મુજબ.',
    blurb='આવકવેરાના આદેશ સામે અપીલની છેલ્લી તારીખ, ફી, ફોર્મ, અને અપીલ પહેલાં ભરવાનો કર.',
    h1='અપીલની છેલ્લી તારીખ અને ફી',
    lede='આકારણી, દંડ કે બીજો કોઈ આદેશ ખોટો લાગે છે? તે તમને મળ્યાની તારીખ લખો. અપીલની છેલ્લી તારીખ, ફી, ફોર્મ, પહેલી અપીલ પહેલાં ભરવાનો કર, અને સુધારો (rectification) સહેલો રહેશે કે નહીં, તે દેખાશે.',
    small='ત્રીસ દિવસ આદેશ મળ્યાના બીજા દિવસથી ગણાય છે, સામાન્ય રીતે થાય તેમ; રજા પર પડતો છેલ્લો દિવસ ખસેડાતો નથી. આ સમયમર્યાદાની માર્ગદર્શિકા છે, તમારા કેસનો ચુકાદો નહીં. ' + SHORT,
    secs=[
        ('સમયમર્યાદા, ફી અને ફોર્મ', [
            'પહેલી અપીલ: કમિશનર (અપીલ) કે જોઇન્ટ કમિશનર (અપીલ) પાસે Form 35 / 99 પર (નિયમ 167), ઈ-ફાઇલિંગ પોર્ટલ પર, માંગણી નોટિસ કે આદેશ મળ્યાના 30 દિવસમાં (આવકવેરા અધિનિયમ, 2025ની કલમ 358(3); જૂની 249). ફી (કલમ 358(2)): કુલ આવક ₹1,00,000 સુધી ₹250, ₹2,00,000 સુધી ₹500, તેથી વધુ ₹1,000; કુલ આવક વિશે ન હોય તો ₹250.',
            'અપીલ ટ્રિબ્યુનલ: Form 36 / 115 (નિયમ 193), આદેશ મળ્યો તે મહિનાના અંતથી બે મહિનામાં (કલમ 362(3); જૂની 253). ફી (કલમ 362(6)): ₹500, ₹1,500, કે આકારેલી આવકના 1%, વધુમાં વધુ ₹10,000; બીજા કિસ્સામાં ₹500. મોડી અપીલ પૂરતા કારણથી જ સ્વીકારાય છે (કલમ 358(5), 362(5)).',
        ]),
        ('પહેલાં કર ભરો, અને માફીની અરજી', [
            'પહેલી અપીલ ત્યારે જ સ્વીકારાય જ્યારે પોતાના રિટર્નની આવક પરનો કર ભરાઈ ગયો હોય (કલમ 358(6)(a)); રિટર્ન ન હોય તો બાકી એડવાન્સ ટેક્સ જેટલી રકમ, જેમાંથી કમિશનર (અપીલ) છૂટ આપી શકે (કલમ 358(7)).',
            'કલમ 440 હેઠળ અપીલને બદલે દંડ માફીની અરજી કરી શકાય (નાણા અધિનિયમ, 2026એ કલમ 440 બદલી છે). અરજી નામંજૂર થાય તો અરજીથી અસ્વીકાર સુધીના દિવસ ત્રીસ દિવસમાં ગણાતા નથી (કલમ 358(4)); મંજૂર થાય તો અપીલ થઈ શકતી નથી. આ નિર્ણય ચાર્ટર્ડ એકાઉન્ટન્ટ સાથે લો.',
        ]),
        ('સુધારો કે અપીલ?', [
            'સુધારો (rectification) (કલમ 287, જૂની 154) રેકર્ડ પર સ્પષ્ટ ભૂલ સુધારે છે, જેમ કે છૂટી ગયેલી TDS ક્રેડિટ. કોઈ ફી નથી, અને આદેશ થયો તે નાણાકીય વર્ષના અંતથી ચાર વર્ષ સુધી માંગી શકાય (કલમ 287(8)).',
            'અપીલ મતભેદ માટે છે. અમારી સમજ મુજબ સુધારો માંગવાથી અપીલનો સમય અટકતો નથી, તેથી જરૂર હોય તો સમયસર અપીલ પણ કરો.',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'આદેશ',
    'Where does the appeal go?':
        'અપીલ ક્યાં જશે?',
    'Commissioner (Appeals)':
        'કમિશનર (અપીલ)',
    'Appellate Tribunal':
        'અપીલ ટ્રિબ્યુનલ',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'આકારણી અધિકારી (Assessing Officer)ના આદેશ સામે પહેલી અપીલ કમિશનર (અપીલ) અથવા જોઇન્ટ કમિશનર (અપીલ) પાસે જાય છે. તેમના આદેશ સામે અપીલ અપીલ ટ્રિબ્યુનલ પાસે જાય છે.',
    'What is the order?':
        'આદેશ કયા પ્રકારનો છે?',
    'Assessment or reassessment':
        'આકારણી કે ફેરઆકારણી',
    'Penalty order':
        'દંડનો આદેશ',
    'Intimation that changed your return':
        'તમારું રિટર્ન બદલનારી સૂચના',
    'Rectification order':
        'સુધારાનો (rectification) આદેશ',
    'TDS or TCS order':
        'TDS કે TCSનો આદેશ',
    'Other order':
        'બીજો કોઈ આદેશ',
    'Used for an appeal to the Commissioner (Appeals)':
        'કમિશનર (અપીલ) પાસેની અપીલ માટે વપરાય છે',
    'Date you received it':
        'તમને મળ્યાની તારીખ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'આકારણી કે દંડ માટે, માંગણી નોટિસ (notice of demand) મળ્યાની તારીખ; બીજા આદેશ માટે, આદેશ મળ્યાની તારીખ',
    'Check as on':
        'આ તારીખે તપાસો',
    'Blank is today':
        'ખાલી રાખો તો આજની તારીખ',
    'Fee':
        'ફી',
    'Total income in the order':
        'આદેશમાં કુલ આવક',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'આકારણી અધિકારીએ ગણી તે મુજબ. અપીલ કુલ આવક વિશે ન હોય તો ખાલી રાખો',
    'Tax to pay before a first appeal':
        'પહેલી અપીલ પહેલાં ભરવાનો કર',
    'Did you file a return for that year?':
        'શું તમે તે વર્ષનું રિટર્ન ભર્યું હતું?',
    'Tax due on the income in your return':
        'તમારા રિટર્નની આવક પર બાકી કર',
    'Tax on the income you returned, before TDS and other payments':
        'તમે દર્શાવેલી આવક પરનો કર, TDS અને બીજી ચુકવણી પહેલાં',
    'Tax already paid for that year':
        'તે વર્ષ માટે પહેલેથી ભરેલો કર',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, એડવાન્સ ટેક્સ અને સ્વ-આકારણી કર',
    'Waiver application (section 440)':
        'માફીની અરજી (કલમ 440)',
    'Date you applied for the waiver':
        'માફી માટે અરજી કર્યાની તારીખ',
    'Date the rejection reached you':
        'અસ્વીકાર મળ્યાની તારીખ',
    'Blank if there is no decision yet':
        'હજુ નિર્ણય ન આવ્યો હોય તો ખાલી રાખો',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'ફક્ત ત્યારે, જો આકારણી અધિકારી પાસે દંડ માફીની અરજી કરી હોય',
    'Your appeal':
        'તમારી અપીલ',
    'Enter the date you received the order.':
        'આદેશ મળ્યાની તારીખ લખો.',
    'Check the dates.':
        'તારીખો તપાસો.',
    'Enter the date you applied for the waiver as well.':
        'માફીની અરજીની તારીખ પણ લખો.',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'તારીખો તપાસો: માફીની અરજી આદેશ પછી આવે છે, અને અસ્વીકાર અરજી પછી.',
    'Amounts can’t be below zero.':
        'રકમ શૂન્યથી ઓછી ન હોઈ શકે.',
    'Appeal not about total income':
        'અપીલ કુલ આવક વિશે નથી',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'તમારી માફીની અરજી ત્રીસ દિવસ પૂરા થયા પછી થઈ, તેથી કોઈ સમય બાદ થતો નથી.',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'કલમ 440ની માફીની અરજી ફક્ત આકારણી કે દંડના આદેશમાં સમય રોકે છે, તેથી તેની આપેલી તારીખો અહીં લીધી નથી.',
    'Time paused while your waiver application is pending':
        'માફીની અરજી બાકી છે ત્યાં સુધી સમય અટકેલો છે',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'અરજી નામંજૂર થાય તો, અસ્વીકાર મળ્યાના બીજા દિવસથી બાકીના દિવસ ફરી ગણાશે (કલમ 358(4)).',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ઈ-ફાઇલિંગ પોર્ટલ પર કમિશનર (અપીલ) પાસે Form 35 / 99 ભરો.',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'અપીલ ટ્રિબ્યુનલ પાસે Form 36 / 115 ભરો.',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'વિલંબ માફીની વિનંતી સાથે તમે હજુ અપીલ કરી શકો છો. પૂરતું કારણ હોય તો જ તે સ્વીકારાય છે (કલમ 358(5)).',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'વિલંબ માફીની વિનંતી સાથે તમે હજુ અપીલ કરી શકો છો. પૂરતું કારણ હોય તો જ તે સ્વીકારાય છે (કલમ 362(5)).',
    'Appeal to':
        'અપીલ કોની પાસે',
    'Form':
        'ફોર્મ',
    'Time limit':
        'સમયમર્યાદા',
    '30 days, section 358(3)':
        '30 દિવસ, કલમ 358(3)',
    'Two months, section 362(3)':
        'બે મહિના, કલમ 362(3)',
    'Days left once the rejection reaches you':
        'અસ્વીકાર મળ્યા પછી બાકી દિવસ',
    'Last date':
        'છેલ્લી તારીખ',
    'Days left':
        'બાકી દિવસ',
    'Days late':
        'મોડાના દિવસ',
    'Waiver application days left out (section 358(4))':
        'માફીની અરજીના બાદ થયેલા દિવસ (કલમ 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'માફીની અરજીની છેલ્લી તારીખ (કલમ 440(2))',
    'Appeal fee':
        'અપીલ ફી',
    'Pay before filing (section 358(6))':
        'અપીલ પહેલાં ભરો (કલમ 358(6))',
    'Advance tax due':
        'બાકી એડવાન્સ ટેક્સ',
    'Rectification open until (section 287(8))':
        'સુધારો આ તારીખ સુધી ખુલ્લો (કલમ 287(8))',
    'Form 35 / 99':
        'ફોર્મ 35 / 99',
    'Form 36 / 115':
        'ફોર્મ 36 / 115',
    'As you entered':
        'તમે લખ્યું તે મુજબ',
    'Less tax already paid':
        'બાદ: પહેલેથી ભરેલો કર',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, એડવાન્સ અને સ્વ-આકારણી કર',
    'Pay before filing':
        'અપીલ પહેલાં ભરો',
    'Not less than zero':
        'શૂન્યથી ઓછું નહીં',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'તમે રિટર્ન ભર્યું નથી, તેથી અપીલ પહેલાં તે વર્ષના બાકી એડવાન્સ ટેક્સ જેટલી રકમ ભરો, અથવા કમિશનર (અપીલ) પાસે છૂટ માંગો (કલમ 358(7)).',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'સુધારો રેકર્ડ પર સ્પષ્ટ દેખાતી ભૂલ માટે છે, અને ચાર વર્ષ આદેશ જે નાણાકીય વર્ષમાં થયો તેના અંતથી ગણાય છે: ઉપરની તારીખ તે વર્ષ આદેશ મળ્યાનું વર્ષ ગણે છે.',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ત્રીસ દિવસ કે બે મહિના આદેશ મળ્યાના બીજા દિવસથી ગણ્યા છે. છેલ્લો દિવસ રવિવાર કે રજા હોય તો તે પહેલાં અપીલ કરો.',
    'Before you file':
        'અપીલ પહેલાં',
    'Keep the order, the notice of demand and the date each reached you.':
        'આદેશ, માંગણી નોટિસ અને દરેક મળ્યાની તારીખ સાચવી રાખો.',
    'Pay the tax on your own return first, and keep the challan.':
        'પહેલાં પોતાના રિટર્નનો કર ભરો, અને ચલણ રાખો.',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'કમિશનર (અપીલ)નો આદેશ અને તમારી Form 35 / 99ની અપીલ રાખો.',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'અપીલના કારણો (grounds of appeal) લખો: જે મુદ્દે અસંમત છો, દરેક અલગ લીટીમાં.',
    'Value':
        'કિંમત',
    'Notice explainer':
        'નોટિસ સમજો',
    'Revised return checker':
        'સુધારેલું રિટર્ન તપાસ',
    'Intimation checker':
        'સૂચના (intimation) તપાસ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'અપીલની છેલ્લી તારીખ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'અપીલનો સમય $1$2$3ના રોજ પૂરો થયો'),
    ('^(\\d+) days?$',
     '$1 દિવસ'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'કુલ આવક $1 સુધી'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'કુલ આવક $1થી વધુ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'કુલ આવકના $1, વધુમાં વધુ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'કુલ આવકના $1, ઉપરના પૂરા રૂપિયા સુધી'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ટ્રિબ્યુનલ પાસે માંગણી પર સ્ટે (stay of demand) માંગવાની ફી વધારાના $1 છે (કલમ 362(8)). કલમ 358(6) મુજબ અપીલ પહેલાં પોતાના રિટર્નનો કર ભરવો પડે છે: તે પહેલી અપીલ વખતે ભરાઈ ગયો.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 ફી ભરો અને ઈ-ફાઇલિંગ પોર્ટલ પર Form 35 / 99 ભરો.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 ફી ભરો અને ટ્રિબ્યુનલ પાસે Form 36 / 115 ભરો.'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'નોટિસ સમયસર આવી?'})
# ---- END round-64 tax-time-limits-checker
