"""gu page gu/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='અનુપાલન દંડ શોધક',
    title='ચૂકી ગયેલી ફાઇલિંગ પર આવકવેરા ફી અને દંડ: રકમ અને મહત્તમ મર્યાદા' + " | " + C.SITE_NAME,
    desc='રિટર્ન, TDS સ્ટેટમેન્ટ, ટેક્સ ઓડિટ, SFT કે નોટિસ ચૂકી ગયા? આવકવેરા અધિનિયમ, 2025 હેઠળ ફી કે દંડ, તેની મહત્તમ મર્યાદા અને કલમ.',
    blurb='રિટર્ન, TDS સ્ટેટમેન્ટ, ટેક્સ ઓડિટ કે નોટિસ ચૂકી ગયા? ફી કે દંડ, અને તે વધુમાં વધુ કેટલો હોઈ શકે.',
    h1='અનુપાલન દંડ શોધક',
    lede='શું ચૂકી ગયું અને કેટલું મોડું થયું તે પસંદ કરો. તે ફી છે કે દંડ, રકમ, મહત્તમ મર્યાદા અને કલમ દેખાશે. જ્યાં બીજું કેલ્ક્યુલેટર પૂરો હિસાબ કરે છે, ત્યાં તેની લિંક મળશે.',
    small='ટેક્સ ઓડિટ અને કલમ 172 રિપોર્ટની ફીમાં 30 દિવસ સુધીના વિલંબને “એક મહિના સુધી” ગણ્યો છે. આ કાયદાની રકમો બતાવે છે; કેટલાક દંડમાં અધિકારી ઓછો લગાવી શકે, કે વાજબી કારણ હોય તો કંઈ નહીં. ' + SHORT,
    secs=[
        ('ફી અને દંડ એક નજરે', [
            'મોડું રિટર્ન: કુલ આવક ₹5,00,000 સુધી હોય તો ફી ₹1,000, નહીં તો ₹5,000 (કલમ 428(a), જૂની 234F); નવ મહિના પછીના સુધારેલા રિટર્ન પર પણ આ જ ફી (કલમ 428(b)). મોડું TDS કે TCS સ્ટેટમેન્ટ: રોજના ₹200, સ્ટેટમેન્ટના TDS સુધી (કલમ 427(1), જૂની 234E); એક મહિનાથી વધુ મોડું થાય તો ₹10,000 થી ₹1,00,000 દંડ પણ (કલમ 461).',
            'ટેક્સ ઓડિટ રિપોર્ટ: એક મહિના સુધી મોડું ₹75,000, પછી ₹1,50,000 (કલમ 428(c), જૂની 271B). કલમ 172 રિપોર્ટ: ₹50,000 અને ₹1,00,000 (કલમ 428(d)). SFT: રોજના ₹200, મહત્તમ ₹1,00,000 (કલમ 427(3)); નોટિસ પછી પણ ન ભરો તો રોજના ₹1,000, મહત્તમ ₹1,00,000 (કલમ 454).',
            'આધાર-PAN મોડું જોડવું: ₹1,000 (કલમ 430, નિયમ 158(10)). હિસાબી ચોપડા ન રાખવા: ₹25,000 (કલમ 441). કલમ 268(1) ની નોટિસનો જવાબ ન આપવો: દરેક ચૂક માટે ₹10,000 (કલમ 465(1)(d)). TDS ન કાપવો: તે કર જેટલો (કલમ 448). મર્યાદાથી વધુ રોકડ વ્યવહાર: તે રકમ જેટલો (કલમ 450, 451, 453). ઓછી આવક બતાવવી: તેના પરના કરના 50%, ખોટી માહિતી પર 200% (કલમ 439).',
        ]),
        ('ફી કે દંડ?', [
            'ફી (કલમ 427 થી 430) મોડું થતાં જ કાયદાથી લાગે છે અને ભરતાં પહેલાં ચૂકવવાની હોય છે. કલમ 470 ની વાજબી કારણની રાહત દંડ માટે છે, ફી માટે નહીં, એમ અમે કાયદો વાંચીને સમજીએ છીએ. દંડ સુનાવણી પછી આદેશથી લાગે છે (કલમ 471). નાણાં અધિનિયમ, 2026 એ ટેક્સ ઓડિટ, કલમ 172 રિપોર્ટ અને મોડા SFT ના જૂના દંડને કર વર્ષ 2026-27 થી નક્કી ફી બનાવ્યા.',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'શું થયું',
    'What did you miss?':
        'શું ચૂકી ગયું?',
    'Income tax return filed after the due date':
        'નિયત તારીખ પછી આવકવેરા રિટર્ન ભર્યું',
    'Revised return filed more than nine months after the tax year':
        'કર વર્ષ પછી નવ મહિનાથી વધુ સમયે સુધારેલું રિટર્ન',
    'TDS or TCS statement filed late':
        'TDS કે TCS સ્ટેટમેન્ટ મોડું ભર્યું',
    'TDS not deducted or not paid':
        'TDS કાપ્યો નહીં કે જમા કર્યો નહીં',
    'Tax audit report late or not filed':
        'ટેક્સ ઓડિટ રિપોર્ટ મોડો કે ભર્યો નહીં',
    'Section 172 accountant’s report late (transfer pricing)':
        'કલમ 172 નો એકાઉન્ટન્ટ રિપોર્ટ મોડો (ટ્રાન્સફર પ્રાઇસિંગ)',
    'Statement of financial transactions (SFT) filed late':
        'નાણાકીય વ્યવહારોનું સ્ટેટમેન્ટ (SFT) મોડું ભર્યું',
    'SFT still not filed after a notice':
        'નોટિસ પછી પણ SFT ભર્યું નહીં',
    'Aadhaar not linked to PAN in time':
        'આધાર સમયસર PAN સાથે જોડ્યું નહીં',
    'Books of account not kept':
        'હિસાબી ચોપડા રાખ્યા નહીં',
    'Notice under section 268(1) not answered':
        'કલમ 268(1) ની નોટિસનો જવાબ આપ્યો નહીં',
    'Cash loan, receipt or repayment over the limit':
        'મર્યાદાથી વધુ રોકડ લોન, આવક કે ચુકવણી',
    'Income under-reported in the return':
        'રિટર્નમાં ઓછી આવક બતાવી',
    'Days late':
        'મોડાના દિવસ',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ટેક્સ ઓડિટ રિપોર્ટ, કલમ 172 રિપોર્ટ અને SFT માટે: નિયત તારીખથી (કે નોટિસની મુદત પૂરી થયાથી) ભરવાના દિવસ સુધીના દિવસ',
    'Amount involved':
        'સંબંધિત રકમ',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'મોડા સુધારેલા રિટર્ન માટે કુલ આવક; TDS માટે ન કાપેલો કે ન ભરેલો કર; રોકડ લોન, આવક કે ચુકવણી માટે રોકડ રકમ',
    'Fee or penalty':
        'ફી કે દંડ',
    'Pick what you missed.':
        'શું ચૂકી ગયું તે પસંદ કરો.',
    'Days and amounts can’t be below zero.':
        'દિવસ અને રકમ શૂન્યથી ઓછી ન હોઈ શકે.',
    'Enter the number of days late.':
        'મોડાના દિવસ લખો.',
    'Enter your total income for the year.':
        'વર્ષની કુલ આવક લખો.',
    'Enter the tax not deducted or not paid.':
        'ન કાપેલો કે ન ભરેલો કર લખો.',
    'Enter the cash amount.':
        'રોકડ રકમ લખો.',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'લગભગ એક મહિનો: આ પાનું 30 દિવસ સુધી એક મહિનો ગણે છે. 28 થી 31 દિવસનો વિલંબ મહિના પ્રમાણે કોઈ પણ બાજુ પડી શકે.',
    'Fixed amount':
        'નક્કી રકમ',
    'The TDS or TCS in the statement':
        'સ્ટેટમેન્ટનો TDS કે TCS',
    'The tax not deducted or not paid':
        'ન કાપેલો કે ન ભરેલો કર',
    'Fixed amount for each default':
        'દરેક ચૂક માટે નક્કી રકમ',
    'The amount in cash':
        'રોકડ રકમ',
    'Set by the tax on the under-reported income':
        'ઓછી બતાવેલી આવક પરના કર પ્રમાણે',
    'Equal to the tax not deducted or not paid':
        'ન કાપેલા કે ન ભરેલા કર જેટલો',
    'Equal to the amount taken, received or repaid in cash':
        'રોકડમાં લીધેલી, મળેલી કે પરત કરેલી રકમ જેટલો',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'તમારે રિટર્ન ભરવું ફરજિયાત જ ન હોય તો ફી નથી. બાકી કર પર મહિને 1% વ્યાજ અલગ (કલમ 423).',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'કર વર્ષ પૂરું થયાના નવ મહિનાથી વધુ સમય પછી ભરેલા સુધારેલા રિટર્ન પર લાગે છે. કલમ 263(5) બાર મહિના સુધી સુધારેલું રિટર્ન ભરવા દે છે.',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'ન કાપેલા કે મોડા જમા TDS પર વ્યાજ પણ લાગે છે (કલમ 398(3)).',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'નાણાં અધિનિયમ, 2026 એ આ દંડને કર વર્ષ 2026-27 થી નક્કી ફી બનાવ્યો.',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'કલમ 508(7) ની નોટિસ પછી પણ ન ભરો તો કલમ 454 નો દંડ પણ લાગી શકે: તે જોવા એ વિકલ્પ પસંદ કરો.',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'આવકવેરા નિયમો, 2026 નો નિયમ 158(10) આ ફી નક્કી કરે છે. ફી ભરીને આધાર જોડો ત્યાં સુધી તમારો PAN નિષ્ક્રિય રહે છે (નિયમ 162).',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'મોડું થયું હોય તો પણ નોટિસનો જવાબ આપો, અને જવાબનો પુરાવો રાખો.',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'રોકડ મર્યાદા લાગુ પડે કે નહીં તે રકમ, વ્યક્તિ અને પૈસાના પ્રકાર પર આધાર રાખે છે: આગળ વધતાં પહેલાં તપાસો.',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'કર, વ્યાજ અને વધારાનો આવકવેરો ભરીને અપીલ ન કરો તો માફીનો રસ્તો ખુલ્લો છે (કલમ 440).',
    'Fee':
        'ફી',
    'Penalty':
        'દંડ',
    'Penalty that can be imposed':
        'લાગી શકે તેવો દંડ',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'નીચે લિંક કરેલું કેલ્ક્યુલેટર પૂરો હિસાબ કરે છે, લાગુ પડે ત્યાં વ્યાજ સાથે.',
    'A fee is due by law once you are late, and is paid before you file.':
        'મોડું થતાં જ ફી કાયદાથી લાગે છે, અને ભરતાં પહેલાં ચૂકવવાની હોય છે.',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'દંડ સુનાવણી પછી આદેશથી લાગે છે (કલમ 471). વાજબી કારણ બતાવો તો લાગતો નથી (કલમ 470).',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'દંડ સુનાવણી પછી આદેશથી લાગે છે (કલમ 471). કલમ 470 ની વાજબી કારણની રાહત તેને લાગુ પડતી નથી.',
    'Section (Income-tax Act, 2025)':
        'કલમ (આવકવેરા અધિનિયમ, 2025)',
    'Old section (1961 Act)':
        'જૂની કલમ (1961 અધિનિયમ)',
    'Rule':
        'નિયમ',
    'Most it can be':
        'વધુમાં વધુ',
    'Total income':
        'કુલ આવક',
    'Amount':
        'રકમ',
    'Worked out on another calculator':
        'હિસાબ બીજા કેલ્ક્યુલેટર પર',
    'Work out the full sum:':
        'પૂરો હિસાબ કરો:',
    'Late filing fee and interest calculator':
        'મોડા રિટર્નની ફી અને વ્યાજ કેલ્ક્યુલેટર',
    'Revised return checker':
        'સુધારેલું રિટર્ન તપાસ',
    'TDS late interest and fee calculator':
        'TDS મોડાનું વ્યાજ અને ફી કેલ્ક્યુલેટર',
    'Tax audit checker':
        'ટેક્સ ઓડિટ તપાસ',
    'Books of account checker':
        'હિસાબી ચોપડા તપાસ',
    'Cash rules checker':
        'રોકડ નિયમ તપાસ',
    'Penalty and waiver calculator':
        'દંડ અને માફી કેલ્ક્યુલેટર',
    'Item':
        'વિગત',
    'Value':
        'કિંમત',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'કુલ આવક $2 સુધી હોય તો $1, નહીં તો $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'સ્ટેટમેન્ટ મોડું હોય તે દરેક દિવસના $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'એક મહિનાથી વધુ મોડું થાય કે ભર્યું જ ન હોય તો $1 થી $2 સુધી દંડ પણ લાગી શકે (કલમ 461).'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'એક મહિના સુધી મોડું $1, પછી $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'નોટિસની મુદત પૂરી થયા પછી રોજના $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'નક્કી $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'દરેક ચૂક માટે $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'ઓછી બતાવેલી આવક પરના કરના $1, ખોટી માહિતી હોય તો $2'),
    ('^(\\d+) days?$',
     '$1 દિવસ'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
