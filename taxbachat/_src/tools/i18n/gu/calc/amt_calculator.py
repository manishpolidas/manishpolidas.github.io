"""gu page gu/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='વૈકલ્પિક લઘુતમ કર (AMT) કેલ્ક્યુલેટર',
    title='વૈકલ્પિક લઘુતમ કર (AMT) કેલ્ક્યુલેટર: ફર્મ, LLP અને અન્ય માટે' + " | " + C.SITE_NAME,
    desc='કલમ 206(2) હેઠળ 2026-27નો વૈકલ્પિક લઘુતમ કર: સમાયોજિત કુલ આવક, સામાન્ય કર સાથે સરખામણી અને આગળ લઈ જવાતી ક્રેડિટ.',
    blurb='નફા પર કપાત લેતી ફર્મ, LLP, સહકારી મંડળી કે વ્યક્તિ માટે: વૈકલ્પિક લઘુતમ કર, તે સામાન્ય કરથી વધુ છે કે નહીં, અને આગળ જતી ક્રેડિટ.',
    h1='વૈકલ્પિક લઘુતમ કર (AMT) કેલ્ક્યુલેટર',
    lede='નફા પર કપાત લેતી ફર્મ, LLP, સહકારી મંડળી કે વ્યક્તિએ સમાયોજિત કુલ આવકના ઓછામાં ઓછા {rate} કર ભરવો પડે છે. વર્ષના આંકડા ભરો અને જુઓ કે AMT તમારા સામાન્ય કરથી વધુ છે કે નહીં, અને કેટલી ક્રેડિટ બચે છે.'.format(**R),
    small='કર વર્ષ 2026-27, નિવાસી, બધી આવક સામાન્ય દરે (ખાસ દરવાળો મૂડી લાભ નહીં), અને કોઈ વિદેશી કર ક્રેડિટ નહીં. સામાન્ય કર અને AMT બંનેમાં સરચાર્જ (સીમાંત રાહત સાથે) અને સેસ ગણ્યા છે, જેમ રિટર્ન ફોર્મમાં ગણાતા આવ્યા છે; ચાર્ટર્ડ એકાઉન્ટન્ટ પાસે ખાતરી કરો.' + ' ' + SHORT,
    secs=[
        ('આ કેવી રીતે કામ કરે છે', [
            'સમાયોજિત કુલ આવક: કુલ આવક, તેમાં કલમ 138 થી 152 (149 નહીં)ની કપાતો ઉમેરીને, અને કલમ 46ની કપાતમાંથી એ અસ્કયામતોને મળત તે ઘસારો બાદ કરીને (કલમ 206(2)(b)(i)).',
            'AMT: સમાયોજિત કુલ આવકના {rate}; સહકારી મંડળી માટે {coop}, અને ફક્ત રૂપાંતરક્ષમ વિદેશી ચલણમાં કમાતા IFSC એકમ માટે {ifsc}. સામાન્ય કરની જેમ સરચાર્જ અને સેસ ઉમેરાય છે.'.format(**R),
            'કયો કર ભરશો: સામાન્ય કર AMTથી ઓછો હોય તો તમે AMT ભરો છો (કલમ 206(2)(a)).',
            'ક્રેડિટ: સામાન્ય કરથી વધુ ભરેલો AMT ક્રેડિટ બને છે. પછીના કોઈ વર્ષમાં, જ્યારે સામાન્ય કર AMTથી વધુ હોય, તે તફાવત સુધી તે સરભર થાય છે, વધુમાં વધુ {yrs} કર વર્ષ. તેના પર વ્યાજ મળતું નથી.'.format(**R),
        ]),
        ('આ કોને લાગુ પડતું નથી', [
            'જે કલમ 138 થી 152 (149 સિવાય) કે કલમ 46 હેઠળ કોઈ કપાત લેતા નથી.',
            'નવી કર વ્યવસ્થા (કલમ 202), અને કલમ 203 કે 204નો દર પસંદ કરનાર સહકારી મંડળી (આ કેલ્ક્યુલેટર મંડળીને સામાન્ય દરે ગણે છે).',
            'જે વ્યક્તિ કે HUFની સમાયોજિત કુલ આવક {free} સુધી છે.'.format(**R),
            'કંપનીઓ: તેમને બદલે બુક પ્રોફિટ પર લઘુતમ વૈકલ્પિક કર (MAT) લાગે છે (કલમ 206(1)).',
        ]),
        ('પ્રશ્નો', [
            'LLP AMT કેમ ભરે? સ્ટાર્ટઅપ કપાત (કલમ 140) લેતી LLPનો સામાન્ય કર AMTથી ઘણો નીચે જઈ શકે. ત્યારે તે AMT ભરે છે, અને વધારાની રકમ પછી ક્રેડિટ રૂપે પાછી કામ આવે છે.',
            'રિપોર્ટ જોઈએ? હા: નિયત તારીખ પહેલાં Form No. 67 (નિયમ 138)માં એકાઉન્ટન્ટનો રિપોર્ટ (કલમ 206(2)(j)).',
            'જે વર્ષે AMT લાગુ ન હોય, ત્યારે જૂની ક્રેડિટ વાપરી શકાય? હા, સામાન્ય કરમાંથી AMT બાદ કરતાં જે બચે તેટલી સુધી (કલમ 206(2)(i)).',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'કોણ ભરે છે',
    'You are':
        'તમે છો',
    'An individual':
        'વ્યક્તિ',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ફર્મ કે LLP',
    'A co-operative society':
        'સહકારી મંડળી',
    'Tax regime':
        'કર વ્યવસ્થા',
    'Old regime':
        'જૂની વ્યવસ્થા',
    'New regime':
        'નવી વ્યવસ્થા',
    'Individuals and HUFs only':
        'ફક્ત વ્યક્તિ અને HUF',
    'Age on 31 March 2027':
        '31 માર્ચ 2027ના રોજ ઉંમર',
    'Individuals only':
        'ફક્ત વ્યક્તિ',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'શું તમે IFSCમાં એવું એકમ છો જે ફક્ત રૂપાંતરક્ષમ વિદેશી ચલણમાં કમાય છે?',
    'Tax year 2026-27':
        'કર વર્ષ 2026-27',
    'Total income':
        'કુલ આવક',
    'After all deductions':
        'બધી કપાત પછી',
    'Deductions under sections 138 to 152':
        'કલમ 138 થી 152 હેઠળ કપાતો',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'સ્ટાર્ટઅપ, ઇન્ફ્રાસ્ટ્રક્ચર અને નફા પરની અન્ય કપાતો (જૂની 80-IA થી 80RRB), કલમ 149 નહીં',
    'Section 46 deduction':
        'કલમ 46ની કપાત',
    'Capital spending of a specified business (old 35AD)':
        'નિર્દિષ્ટ ધંધાનો મૂડી ખર્ચ (જૂની 35AD)',
    'Depreciation those assets would have got':
        'એ અસ્કયામતોને મળત તે ઘસારો',
    'Under section 33':
        'કલમ 33 હેઠળ',
    'AMT credit from earlier years':
        'અગાઉનાં વર્ષોની AMT ક્રેડિટ',
    'AMT credit brought forward':
        'આગળ લાવેલી AMT ક્રેડિટ',
    'Your alternate minimum tax':
        'તમારો વૈકલ્પિક લઘુતમ કર',
    'Enter your total income and the deductions you claimed.':
        'તમારી કુલ આવક અને લીધેલી કપાતો ભરો.',
    'Firm, company or sole proprietor: tax compared':
        'ફર્મ, કંપની કે એકલ માલિકી: કરની સરખામણી',
    'Tax saved by the section 46 write-off':
        'કલમ 46ની પૂરી કપાતથી કર બચત',
    'Work out your advance tax':
        'તમારો એડવાન્સ ટેક્સ ગણો',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'તમે કલમ 138 થી 152 (149 સિવાય) કે કલમ 46 હેઠળ કપાત લો તો જ AMT લાગુ પડે (કલમ 206(2)(c)).',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'નવી કર વ્યવસ્થામાં AMT લાગુ પડતો નથી (કલમ 206(2)(d)(ii)).',
    'Adjusted total income':
        'સમાયોજિત કુલ આવક',
    'Regular tax':
        'સામાન્ય કર',
    'Tax payable':
        'ભરવાપાત્ર કર',
    'AMT credit made this year':
        'આ વર્ષે બનેલી AMT ક્રેડિટ',
    'AMT credit set off this year':
        'આ વર્ષે સરભર કરેલી AMT ક્રેડિટ',
    'AMT credit carried forward':
        'આગળ લઈ જવાતી AMT ક્રેડિટ',
    'As you entered':
        'તમે ભર્યા મુજબ',
    'Add: deductions under sections 138 to 152':
        'ઉમેરો: કલમ 138 થી 152ની કપાતો',
    'Section 206(2)(b)(i)(I)':
        'કલમ 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'ઉમેરો: કલમ 46ની કપાત, ઘસારો બાદ કરીને',
    'Section 206(2)(b)(i)':
        'કલમ 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'સામાન્ય કર, સરચાર્જ અને સેસ સાથે',
    'On total income':
        'કુલ આવક પર',
    'AMT, with surcharge and cess':
        'AMT, સરચાર્જ અને સેસ સાથે',
    'Less: AMT credit set off':
        'બાદ: સરભર કરેલી AMT ક્રેડિટ',
    'Up to regular tax less AMT, section 206(2)(g)':
        'સામાન્ય કરમાંથી AMT બાદ કરતાં બચે તેટલી સુધી, કલમ 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, કલમ 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'નિયત તારીખ પહેલાં Form No. 67 (નિયમ 138)માં એકાઉન્ટન્ટનો રિપોર્ટ જોઈશે (કલમ 206(2)(j)).',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'આ વર્ષે કોઈ ક્રેડિટ સરભર થઈ શકતી નથી: સામાન્ય કર AMTથી વધુ નથી.',
    'Regular tax is worked out in the old regime, at slab rates.':
        'સામાન્ય કર જૂની વ્યવસ્થામાં, સ્લેબ દરે ગણ્યો છે.',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT ક્રેડિટ પર વ્યાજ મળતું નથી (કલમ 206(2)(f)).',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'તમે વૈકલ્પિક લઘુતમ કર ભરો છો: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'તમે સામાન્ય કર ભરો છો: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'આ તમારા $2ના સામાન્ય કરથી $1 વધુ છે. આ $3 પછીનાં વર્ષો માટે ક્રેડિટ છે, જ્યારે સામાન્ય કર AMTથી વધુ હોય, વધુમાં વધુ $4 કર વર્ષ.'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT લાગુ પડતો નથી: તમારી સમાયોજિત કુલ આવક $1થી વધુ નથી (કલમ 206(2)(d)(iii)).'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1નો સામાન્ય કર $2ના AMTથી ઓછો નથી, તેથી AMT ભરવાપાત્ર નથી.'),
    ('^AMT at ([\\d.]+%)$',
     '$1 દરે AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'સમાયોજિત કુલ આવકના $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
