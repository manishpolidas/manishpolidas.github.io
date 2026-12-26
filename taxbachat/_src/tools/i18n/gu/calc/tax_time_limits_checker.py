"""gu page gu/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='ટેક્સ નોટિસની સમયમર્યાદા તપાસ',
    title='આવકવેરા નોટિસ સમયસર આવી? 2025ના કાયદાની સમયમર્યાદા' + " | " + C.SITE_NAME,
    desc='તપાસો કે સૂચના, ચકાસણીની (scrutiny) નોટિસ, ફેરઆકારણીની નોટિસ કે સુધારો સમયસર આવ્યો કે નહીં: આવકવેરા કાયદો, 2025ની કલમ 270, 282 અને 287.',
    blurb='નોટિસ સમયસર છે? સૂચના, ચકાસણીની નોટિસ, ફેરઆકારણીની નોટિસ અને સુધારાની છેલ્લી તારીખ.',
    h1='ટેક્સ નોટિસની સમયમર્યાદા તપાસ',
    lede='સૂચના (intimation), ચકાસણીની (scrutiny) નોટિસ, છૂટી ગયેલી આવકની (escaped income) નોટિસ કે સુધારાનો આદેશ મળ્યો છે? ટેક્સ વર્ષ, રિટર્ન ભર્યાની તારીખ અને નોટિસ પરની તારીખ નાખો. દરેક પગલા માટે કાયદાએ આપેલી છેલ્લી તારીખ દેખાશે, અને તમારી નોટિસ તેની અંદર આવી કે નહીં.',
    small='ટેક્સ વર્ષ 2026-27થી આવકવેરા કાયદો, 2025ની સમયમર્યાદા ગણે છે. કોઈ વર્ષના અંતથી ચાર વર્ષ 31 માર્ચે, અને ચાર વર્ષ ત્રણ મહિના 30 જૂને પૂરા થાય છે એમ ગણ્યું છે. આ કાયદાની અમારી સમજ છે, તમારા કેસ પરનો ચુકાદો નથી. ' + SHORT,
    secs=[
        ('સમયમર્યાદા', [
            'પ્રોસેસિંગ પછીની સૂચના: જે નાણાકીય વર્ષમાં રિટર્ન ભર્યું તેના અંતથી નવ મહિના (કલમ 270(4); જૂની 143(1)). ચકાસણીની (scrutiny) નોટિસ: એ જ નાણાકીય વર્ષના અંતથી ત્રણ મહિના (કલમ 270(9); જૂની 143(2)).',
            'કારણ દર્શાવો નોટિસ: ટેક્સ વર્ષના અંતથી ચાર વર્ષ; છૂટી ગયેલી આવક ₹50 લાખ કે વધુ હોય તો છ વર્ષ (કલમ 282(2); જૂની 148A). છૂટી ગયેલી આવકની નોટિસ: ચાર વર્ષ ત્રણ મહિના, કે ₹50 લાખ કે વધુ પર છ વર્ષ ત્રણ મહિના (કલમ 282(1); જૂની 148). ટેક્સ વર્ષના અંતથી એક વર્ષની અંદર આમાંની કોઈ નોટિસ નહીં (કલમ 282(3)).',
            'સુધારો (rectification): જે નાણાકીય વર્ષમાં આદેશ કે સૂચના પસાર થઈ તેના અંતથી ચાર વર્ષ (કલમ 287(8); જૂની 154).',
        ]),
        ('ભરોસો કરતાં પહેલાં', [
            'આ પાનું ટેક્સ વર્ષ 2026-27થી આગળ માટે છે. અગાઉનાં વર્ષો માટે આવકવેરા કાયદો, 1961 અને 2025ના કાયદાના સંક્રમણના નિયમો (કલમ 536) નક્કી કરે છે: ચાર્ટર્ડ એકાઉન્ટન્ટ પાસે તપાસ કરાવો.',
            'અપીલ કે કોર્ટનો આદેશ, કે મંજૂરી પેનલના (Approving Panel) નિર્દેશ અમલમાં મૂકવા નોટિસ ગમે ત્યારે આવી શકે (કલમ 283, નાણાં કાયદો, 2026થી બદલાયેલી).',
            'છેલ્લો દિવસ કેવી રીતે ગણવો, નોટિસ પરની કઈ તારીખ ગણવી, અને મોડી આવેલી નોટિસ અમાન્ય છે કે નહીં, એ કોર્ટ નક્કી કરે છે. તારીખ નજીક હોય તો ચાર્ટર્ડ એકાઉન્ટન્ટને મળો, અને જવાબ તો પણ સમયસર આપો.',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'ટેક્સ વર્ષ અને તમારું રિટર્ન',
    'Before 2026-27':
        '2026-27 પહેલાં',
    'The year the income was earned':
        'જે વર્ષમાં આવક થઈ',
    'Date you filed the return':
        'રિટર્ન ભર્યાની તારીખ',
    'Blank if you have not filed':
        'ન ભર્યું હોય તો ખાલી રાખો',
    'The notice or order':
        'નોટિસ કે આદેશ',
    'What did you get?':
        'તમને શું મળ્યું?',
    'Nothing yet: show the dates':
        'હજી કંઈ નહીં: તારીખો બતાવો',
    'Intimation after processing (section 270(1))':
        'પ્રોસેસિંગ પછીની સૂચના (કલમ 270(1))',
    'Scrutiny notice (section 270(8))':
        'ચકાસણીની (scrutiny) નોટિસ (કલમ 270(8))',
    'Notice to show cause (section 281)':
        'કારણ દર્શાવો નોટિસ (કલમ 281)',
    'Notice about escaped income (section 280)':
        'છૂટી ગયેલી આવકની નોટિસ (કલમ 280)',
    'Rectification order (section 287)':
        'સુધારાનો (rectification) આદેશ (કલમ 287)',
    'Date on the notice or order':
        'નોટિસ કે આદેશ પરની તારીખ',
    'For a scrutiny notice, the date it was served on you':
        'ચકાસણીની નોટિસ માટે, તે તમને મળ્યાની તારીખ',
    'Escaped income named in the notice':
        'નોટિસમાં જણાવેલી છૂટી ગયેલી આવક',
    'Blank if the notice does not say':
        'નોટિસમાં ન લખ્યું હોય તો ખાલી રાખો',
    'Rectification':
        'સુધારો (rectification)',
    'Date of the order or intimation being corrected':
        'જે આદેશ કે સૂચના સુધારાય છે તેની તારીખ',
    'Only for a rectification order':
        'ફક્ત સુધારાના આદેશ માટે',
    'Time limits':
        'સમયમર્યાદા',
    'Pick the tax year to see the time limits.':
        'સમયમર્યાદા જોવા ટેક્સ વર્ષ પસંદ કરો.',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'આ પાનું ટેક્સ વર્ષ 2026-27થી આવકવેરા કાયદો, 2025ની સમયમર્યાદા ગણે છે. અગાઉના વર્ષ માટે જૂના કાયદાની સમયમર્યાદા અને 2025ના કાયદાના સંક્રમણના નિયમો (કલમ 536) નક્કી કરે છે: ચાર્ટર્ડ એકાઉન્ટન્ટ પાસે તપાસ કરાવો.',
    'Pick the tax year.':
        'ટેક્સ વર્ષ પસંદ કરો.',
    'Check the dates.':
        'તારીખો તપાસો.',
    'Amounts can’t be below zero.':
        'રકમ શૂન્યથી ઓછી ન હોઈ શકે.',
    'Check the filing date: a return is filed after its tax year ends.':
        'રિટર્ન ભર્યાની તારીખ તપાસો: રિટર્ન ટેક્સ વર્ષ પૂરું થયા પછી ભરાય છે.',
    'Enter the date on the notice or order.':
        'નોટિસ કે આદેશ પરની તારીખ નાખો.',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'રિટર્ન ભર્યાની તારીખ નાખો: સૂચના અને ચકાસણીની નોટિસની સમયમર્યાદા ત્યાંથી ગણાય છે.',
    'Enter the date of the order or intimation being corrected.':
        'જે આદેશ કે સૂચના સુધારાય છે તેની તારીખ નાખો.',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'તારીખો તપાસો: નોટિસ રિટર્ન પછી આવે છે, અને સુધારો જે આદેશને સુધારે છે તેના પછી.',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'કલમ 270(4): જે નાણાકીય વર્ષમાં રિટર્ન ભર્યું તેના અંતથી નવ મહિના પછી કોઈ સૂચના નહીં.',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'કલમ 270(9): જે નાણાકીય વર્ષમાં રિટર્ન ભર્યું તેના અંતથી ત્રણ મહિના પછી ચકાસણીની કોઈ નોટિસ નહીં.',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'કલમ 287(8): સુધારાતા આદેશ કે સૂચનાના નાણાકીય વર્ષના અંતથી ચાર વર્ષ પછી કોઈ સુધારો નહીં.',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'દરેક પગલાની છેલ્લી તારીખ, આવકવેરા કાયદો, 2025 નક્કી કરે છે તે પ્રમાણે.',
    'Days to spare':
        'બાકી દિવસ',
    'Days after the last date':
        'છેલ્લી તારીખ પછીના દિવસ',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'નોટિસ તમારા રિટર્ન માટે આપી શકે તે સૌથી વહેલી તારીખ (કલમ 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'નોટિસ તમારા રિટર્ન માટે આપી શકે તે સૌથી મોડી તારીખ (કલમ 280(1)(c))',
    'Needs the filing date':
        'રિટર્ન ભર્યાની તારીખ જોઈએ',
    'Intimation after processing, last date (section 270(4))':
        'પ્રોસેસિંગ પછીની સૂચના, છેલ્લી તારીખ (કલમ 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'ચકાસણીની નોટિસ, છેલ્લી તારીખ (કલમ 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'કારણ દર્શાવો કે છૂટી ગયેલી આવકની નોટિસ, આ પહેલાં નહીં (કલમ 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'કારણ દર્શાવો નોટિસ, છેલ્લી તારીખ (કલમ 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'કારણ દર્શાવો નોટિસ, મોટી છૂટી ગયેલી આવક (કલમ 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'છૂટી ગયેલી આવકની નોટિસ, છેલ્લી તારીખ (કલમ 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'છૂટી ગયેલી આવકની નોટિસ, મોટી છૂટી ગયેલી આવક (કલમ 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'સુધારો, છેલ્લી તારીખ (કલમ 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'રિટર્ન ભર્યાની તારીખ વગર સૂચના અને ચકાસણીની નોટિસની સમયમર્યાદા ગણી શકાતી નથી.',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'અપીલ કે કોર્ટનો આદેશ, કે મંજૂરી પેનલના (Approving Panel) નિર્દેશ અમલમાં મૂકવા નોટિસ પછીથી પણ આવી શકે (કલમ 283, નાણાં કાયદો, 2026થી બદલાયેલી).',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'નોટિસ કે આદેશ સમયમર્યાદા બહાર આવ્યો હોય તો જવાબમાં એ લખો, અને ચાર્ટર્ડ એકાઉન્ટન્ટને બતાવો: આ પાનું કાયદાની સમજ છે, તમારા કેસ પરનો ચુકાદો નથી.',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'કાયદાની અમારી સમજ પ્રમાણે ગણ્યું: ટેક્સ વર્ષના અંતથી ચાર વર્ષ 31 માર્ચે, ચાર વર્ષ ત્રણ મહિના 30 જૂને પૂરા થાય. ચકાસણીની નોટિસમાં કાયદો તે તમને મળ્યાનો દિવસ ગણે છે; બાકીમાં તે જારી કે પસાર થયાનો દિવસ.',
    'Value':
        'કિંમત',
    'Notice explainer':
        'નોટિસ સમજો',
    'Appeal deadline and fee calculator':
        'અપીલની છેલ્લી તારીખ અને ફી',
    'Intimation checker':
        'સૂચના (intimation) તપાસ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'ટેક્સ વર્ષ $1$2$3ની સમયમર્યાદા'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'સમયમર્યાદાની અંદર, જે $1$2$3 સુધી છે'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'સમયમર્યાદા પછી, જે $1$2$3એ પૂરી થઈ'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'સમયસર, ફક્ત જો છૂટી ગયેલી આવક $1$2$3 કે વધુ હોય'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'કાયદો મંજૂરી આપે તે પહેલાં: $1$2$3 પહેલાં નહીં'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'કલમ 282(2): ટેક્સ વર્ષના અંતથી ચાર વર્ષ, કે છૂટી ગયેલી આવક $1 કે વધુ હોય ત્યાં છ વર્ષ.'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'કલમ 282(1): ટેક્સ વર્ષના અંતથી ચાર વર્ષ ત્રણ મહિના, કે છૂટી ગયેલી આવક $1 કે વધુ હોય ત્યાં છ વર્ષ ત્રણ મહિના.'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'મોટી છૂટી ગયેલી આવક એટલે $1 કે વધુ (કલમ 282(1)(b) અને (2)(b)). કલમ 280ની નોટિસ માટે અધિકારી પાસે તે બતાવતા હિસાબ, દસ્તાવેજો કે પુરાવા પણ હોવા જોઈએ.'),
    ('^(\\d+) days?$',
     '$1 દિવસ'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
