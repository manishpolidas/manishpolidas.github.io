"""gu page gu/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' લાખ')

PAGE = dict(
    name='શેર અને મ્યુચ્યુઅલ ફંડ પર NRIનો ટેક્સ',
    title='ભારતીય શેર અને મ્યુચ્યુઅલ ફંડ પર NRIનો ટેક્સ: ટેક્સ, TDS અને રિફંડ' + " | " + C.SITE_NAME,
    desc='NRI તરીકે ભારતીય શેર કે મ્યુચ્યુઅલ ફંડ વેચ્યા? બિન-નિવાસી તરીકે ટેક્સ, મૂળ મુક્તિ કે રિબેટ કેમ નથી, અને TDSનું રિફંડ કે બાકી ટેક્સ જુઓ.',
    blurb='ભારતીય શેર અને મ્યુચ્યુઅલ ફંડના નફા પર બિન-નિવાસીનો ટેક્સ, નફા પર મૂળ મુક્તિ મર્યાદા અને રિબેટ વગર, TDS સાથે સરખાવીને: તમારું રિફંડ કે બાકી ટેક્સ.',
    h1='ભારતીય શેર અને મ્યુચ્યુઅલ ફંડ પર NRIનો ટેક્સ: ટેક્સ, TDS અને રિફંડ',
    lede='આખું વર્ષ તમે બિન-નિવાસી (non-resident) રહ્યા અને ભારતીય શેર કે મ્યુચ્યુઅલ ફંડના યુનિટ વેચ્યા હોય, તો પ્રકાર પ્રમાણે તમારો નફો, બીજી ભારતીય આવક અને TDS નાખો. તમને બિન-નિવાસી તરીકે ટેક્સ, એટલી જ આવકવાળા નિવાસીનો ટેક્સ, અને રિફંડ મળશે કે ટેક્સ બાકી છે તે દેખાશે.',
    small=('ટેક્સ વર્ષ {ty}, આખું વર્ષ બિન-નિવાસી રહેલી વ્યક્તિ, નફો પહેલેથી રૂપિયામાં ગણેલો, અને ટેક્સ સંધિ (treaty)ની કોઈ રાહત નહીં. સરચાર્જ (surcharge) અને 4% સેસ (cess) સામેલ છે. નિવાસીનો આંકડો 60 વર્ષથી ઓછી ઉંમરના નિવાસીનો છે.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('બિન-નિવાસી માટે ટેક્સ કેવી રીતે ગણાય છે', [
            ('દર નિવાસી જેવા જ: લિસ્ટેડ શેર અને ઇક્વિટી ફંડનો ટૂંકા ગાળાનો નફો {st} (કલમ 196); લાંબા ગાળાના નફામાં વર્ષના {ex}થી ઉપરના ભાગ પર {lt} (કલમ 198); બીજો લાંબા ગાળાનો નફો {lt} (કલમ 197); બાકીનો ટૂંકા ગાળાનો નફો સ્લેબના દરે.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'નફા પર મૂળ મુક્તિ નહીં: કલમ 196(2), 197(2) અને 198(3) ન વપરાયેલી મૂળ મુક્તિ મર્યાદાથી આ નફો ઘટાડવાની સગવડ ફક્ત “નિવાસી વ્યક્તિ કે હિંદુ અવિભક્ત કુટુંબ”ને આપે છે.',
            'રિબેટ નહીં: કલમ 156 “ભારતમાં નિવાસી વ્યક્તિ” માટે છે, એટલે બિન-નિવાસીને કોઈ વ્યવસ્થામાં તે મળતું નથી.',
            'મોટી આવક પર સરચાર્જ (surcharge), આ નફા પર ક્યારેય 15%થી વધુ નહીં, પછી 4% આરોગ્ય અને શિક્ષણ સેસ (cess).',
            'TDS ટેક્સમાંથી બાદ થાય છે. તમારા ટેક્સ કરતાં વધુ TDS કપાયો હોય તો વધારાની રકમ ફક્ત રિટર્ન (ITR-2) ભરવાથી જ પાછી મળે છે.',
        ]),
        ('બિન-નિવાસી પર TDS', [
            ('નાણાં અધિનિયમ, 2026, પહેલી અનુસૂચિ, ભાગ II: કલમ 196ના ટૂંકા ગાળાના નફા પર {st}, લાંબા ગાળાના નફા પર {lt} (કલમ 198ના નફા પર ફક્ત {ex}થી ઉપર), NRO વ્યાજ જેવી બીજી આવક પર {top}, સાથે સરચાર્જ અને સેસ.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'દરેક ચૂકવનાર ફક્ત પોતાની ચુકવણી પર TDS ગણે છે, એટલે Form 168 (જૂનું Form 26AS)નો કુલ આંકડો તમારા આખા વર્ષના ટેક્સથી જુદો હોઈ શકે.',
        ]),
        ('આ પાનું શું નથી કરતું', [
            'તે દરેક નફો અલગથી નથી ગણતું: શેર કે મ્યુચ્યુઅલ ફંડ કેલ્ક્યુલેટર, કે તમારા બ્રોકરનું સ્ટેટમેન્ટ વાપરો, અને અહીં કુલ રકમ નાખો.',
            'તે નફાને વિદેશી ચલણમાં ફેરવતું નથી. બિન-નિવાસી માટે ભારતીય કંપનીના શેર પરનો નફો, લિસ્ટેડ ઇક્વિટી શેર સિવાય, જે વિદેશી ચલણથી ખરીદ્યા હતા તેમાં જ ગણાય છે (કલમ 72(6)). તેના માટે એક કેલ્ક્યુલેટર આવી રહ્યું છે.',
            'તે કોઈ ટેક્સ સંધિ (treaty) લાગુ કરતું નથી; તમારા દેશ સાથેની સંધિ કેટલાક નફા પર ટેક્સ ઘટાડી શકે.',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'આ વર્ષ માટે તમારી ટેક્સ વ્યવસ્થા',
    'Non-residents can choose either. The new regime is the default':
        'બિન-નિવાસી કોઈ પણ પસંદ કરી શકે. નવી વ્યવસ્થા આપમેળે લાગુ થાય છે',
    'Your gains in the year, after costs':
        'વર્ષમાં તમારો નફો, ખર્ચ બાદ કરીને',
    'Short-term gains: listed shares and equity funds':
        'ટૂંકા ગાળાનો નફો: લિસ્ટેડ શેર અને ઇક્વિટી ફંડ',
    'Long-term gains: listed shares and equity funds':
        'લાંબા ગાળાનો નફો: લિસ્ટેડ શેર અને ઇક્વિટી ફંડ',
    'Short-term gains taxed at slab rates':
        'સ્લેબના દરે ટેક્સવાળો ટૂંકા ગાળાનો નફો',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'નુકસાન માઇનસ ચિહ્ન સાથે નાખો. નફો તમારા બ્રોકર કે ફંડ હાઉસના કેપિટલ ગેઇન સ્ટેટમેન્ટમાંથી લો.',
    'Your other Indian income and TDS':
        'તમારી બીજી ભારતીય આવક અને TDS',
    'Other Indian income':
        'બીજી ભારતીય આવક',
    'TDS deducted in the year':
        'વર્ષમાં કપાયેલો TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'બધો, Form 168 (જૂનું Form 26AS) કે તમારા AISમાંથી',
    'Advance or self-assessment tax paid':
        'ભરેલો એડવાન્સ ટેક્સ કે સેલ્ફ-એસેસમેન્ટ ટેક્સ',
    'Losses from earlier years':
        'અગાઉનાં વર્ષોનું નુકસાન',
    'Short-term loss brought forward':
        'આગળ લાવેલું ટૂંકા ગાળાનું નુકસાન',
    'Long-term loss brought forward':
        'આગળ લાવેલું લાંબા ગાળાનું નુકસાન',
    'Enter your gains to see the tax and the refund.':
        'ટેક્સ અને રિફંડ જોવા તમારો નફો નાખો.',
    'Your tax and TDS':
        'તમારો ટેક્સ અને TDS',
    'Work out the gain on each share sale':
        'દરેક શેર વેચાણનો નફો ગણો',
    'Work out the gain on each fund redemption':
        'દરેક ફંડ રિડેમ્પ્શનનો નફો ગણો',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'રિફંડ કે બાકી ટેક્સ જોવા Form 168 (જૂનું Form 26AS) કે AISમાંથી TDS નાખો.',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>તમારો TDS તમારા ટેક્સ જેટલો જ છે</em>',
    'Your TDS covers your tax exactly':
        'તમારો TDS તમારા ટેક્સ જેટલો જ છે',
    'Short-term gains, listed shares and equity funds':
        'ટૂંકા ગાળાનો નફો, લિસ્ટેડ શેર અને ઇક્વિટી ફંડ',
    'Short-term gains at slab rates':
        'સ્લેબ દરનો ટૂંકા ગાળાનો નફો',
    'Long-term gains, listed shares and equity funds':
        'લાંબા ગાળાનો નફો, લિસ્ટેડ શેર અને ઇક્વિટી ફંડ',
    'Of which tax-free':
        'તેમાંથી ટેક્સ-ફ્રી',
    'Tax as a non-resident':
        'બિન-નિવાસી તરીકે ટેક્સ',
    'TDS and tax paid':
        'TDS અને ભરેલો ટેક્સ',
    'Balance to pay':
        'ભરવાનો બાકી',
    'A resident with the same income would pay':
        'એટલી જ આવકવાળો નિવાસી આટલો ટેક્સ ભરત',
    'TDS on these gains at the Part II rates (estimate)':
        'ભાગ IIના દરે આ નફા પર TDS (અંદાજ)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'રિફંડ ફક્ત રિટર્નથી જ મળે છે: વર્ષનું ITR-2 ભરો અને તપાસો કે બધો TDS Form 168 (જૂનું Form 26AS)માં દેખાય છે.',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'બાકી ટેક્સ રિટર્ન ભરતાં પહેલાં સેલ્ફ-એસેસમેન્ટ ટેક્સ તરીકે, કે વર્ષ દરમિયાન એડવાન્સ ટેક્સ તરીકે ભરો: મોડા ભરેલા ટેક્સ પર વ્યાજ લાગી શકે.',
    'Losses set off':
        'નુકસાનનું સમાયોજન',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'ટૂંકા ગાળાનું નુકસાન કોઈ પણ નફામાંથી બાદ થાય, લાંબા ગાળાનું નુકસાન ફક્ત લાંબા ગાળાના નફામાંથી',
    'Other Indian income and short-term gains at slab rates':
        'બીજી ભારતીય આવક અને સ્લેબ દરનો ટૂંકા ગાળાનો નફો',
    'No rebate for a non-resident':
        'બિન-નિવાસીને રિબેટ નહીં',
    'Tax-free long-term gains':
        'ટેક્સ-ફ્રી લાંબા ગાળાનો નફો',
    'Tax at special rates':
        'ખાસ દરે ટેક્સ',
    'On a larger income, capped on these gains':
        'મોટી આવક પર, આ નફા પર મર્યાદા સાથે',
    'Health and education cess':
        'આરોગ્ય અને શિક્ષણ સેસ (cess)',
    'On the tax and surcharge':
        'ટેક્સ અને સરચાર્જ પર',
    'Less TDS and tax paid':
        'બાદ: TDS અને ભરેલો ટેક્સ',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'નફો તમે નાખો તેમ જ રૂપિયામાં લેવાય છે. ભારતીય કંપનીના શેર પર બિન-નિવાસીનો નફો, લિસ્ટેડ ઇક્વિટી શેર સિવાય, પહેલાં જે વિદેશી ચલણથી ખરીદ્યા હતા તેમાં ગણાય છે (કલમ 72(6)); તેના માટે એક કેલ્ક્યુલેટર આવી રહ્યું છે.',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 મહિના કે ઓછા રાખેલા, વેચાણ પર STT ભરેલો. ટેક્સ $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 મહિનાથી વધુ રાખેલા, STT ભરેલો. $3થી ઉપરના ભાગ પર $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'અનલિસ્ટેડ શેર, અને ઇક્વિટી ફંડ સિવાયના બીજા ફંડ, $1 મહિનાથી વધુ રાખેલા. ટેક્સ $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 મહિના કે ઓછા રાખેલા અનલિસ્ટેડ શેર, અને $2થી ખરીદેલા ડેટ ફંડ'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO વ્યાજ, $1 કપાત પછીનું ભાડું, ડિવિડન્ડ'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'બિન-નિવાસી તરીકે તમારો ટેક્સ: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'મળવાપાત્ર TDS રિફંડ: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'હજી ભરવાનો બાકી ટેક્સ: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'બિન-નિવાસી તરીકે ટેક્સ: $1. TDS અને ભરેલો ટેક્સ: $2.'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'નફા પર મૂળ મુક્તિ નહીં: એટલી જ આવકવાળા નિવાસીના આ નફામાંથી $1 ન વપરાયેલી મૂળ મુક્તિ બાદ થાત (કલમ 196(2), 197(2) અને 198(3) ફક્ત “નિવાસી વ્યક્તિ કે હિંદુ અવિભક્ત કુટુંબ” માટે છે).'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'રિબેટ નહીં: નિવાસીને કલમ 156 હેઠળ $1 ઓછા થાત, જે ફક્ત “ભારતમાં નિવાસી વ્યક્તિ” માટે છે.'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'ભાગ IIના દરે બ્રોકર કે ફંડ હાઉસ આ નફા પર સામાન્ય રીતે લગભગ $1 TDS કાપે. ખરેખર કેટલો કપાયો તે Form 168 (જૂનું Form 26AS)માં દેખાય છે.'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'બાકી નુકસાન: $1, નિયત તારીખ સુધીમાં રિટર્ન ભરો તો આગળ લઈ જઈ શકાય.'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'લિસ્ટેડ શેર અને ઇક્વિટી ફંડના લાંબા ગાળાના નફાના પહેલા $1 (કલમ 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'ટૂંકા ગાળાનો નફો $1, લાંબા ગાળાનો $2, તેના પર મૂળ મુક્તિ બાદ કર્યા વગર'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 માટે ભારતીય શેર અને ફંડ પર બિન-નિવાસી તરીકે મારો ટેક્સ: $2. TDS અને ભરેલો ટેક્સ: $3.'),
]
