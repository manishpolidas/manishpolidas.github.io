"""gu page gu/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='બોનસ, રાઇટ્સ અને ડીમર્જર ખર્ચ કેલ્ક્યુલેટર',
    title='બોનસ શેર, રાઇટ્સ ઇશ્યુ અને ડીમર્જર: ખર્ચ અને હોલ્ડિંગની તારીખ' + " | " + C.SITE_NAME,
    desc='બોનસ ઇશ્યુ, રાઇટ્સ ઇશ્યુ કે ડીમર્જર પછી દરેક લોટનો ખર્ચ અને હોલ્ડિંગની તારીખ, 2025ના કાયદાની કલમ 90(6), 73 અને 2(101) મુજબ.',
    blurb='બોનસ શેર, રાઇટ્સ શેર કે ડીમર્જરમાંથી શેર મળ્યા? દરેક લોટનો ખર્ચ અને હોલ્ડિંગની તારીખ જુઓ.',
    h1='બોનસ, રાઇટ્સ અને ડીમર્જર ખર્ચ કેલ્ક્યુલેટર',
    lede='બોનસ ઇશ્યુ, રાઇટ્સ ઇશ્યુ કે ડીમર્જર તમારા શેરને અલગ અલગ લોટમાં વહેંચે છે, દરેકનો પોતાનો ખર્ચ અને તારીખ. તમારી પાસે હતા તે શેર અને કંપનીની શરતો નાખો. દરેક લોટનો ખર્ચ, શેર દીઠ ખર્ચ, કઈ તારીખથી ગણાય અને ક્યારે લાંબા ગાળાનો થાય, તે દેખાશે.',
    small='શેરના અપૂર્ણાંક છોડી દેવાય છે. દર્શાવેલી તારીખથી 12 મહિના (લિસ્ટેડ) કે 24 મહિના પૂરા થયાના બીજા દિવસથી લોટ લાંબા ગાળાનો થાય છે, એટલે બરાબર વર્ષગાંઠે વેચવું હજી ટૂંકા ગાળાનું છે. સાચા આંકડા તમારી કોન્ટ્રાક્ટ નોટ અને કંપનીની સૂચનાથી નક્કી થાય છે. ' + SHORT,
    secs=[
        ('દરેક કોર્પોરેટ એક્શનના નિયમો', [
            'બોનસ શેરનો ખર્ચ શૂન્ય છે અને તે ફાળવણી (allotment)ની તારીખથી ગણાય છે (કલમ 90(6)(d), જૂની 55(2)(aa); કલમ 2(101)). મૂળ શેર પોતાનો ખર્ચ અને તારીખ રાખે છે. લીધેલા રાઇટ્સ શેરનો ખર્ચ તમે ચૂકવ્યો તે જ (કલમ 90(6)(c)), અને તે ફાળવણીની તારીખથી ગણાય છે. વેચેલો કે છોડેલો રાઇટ્સનો હક શૂન્ય ખર્ચનો છે અને ઓફરની તારીખથી ગણાય છે (કલમ 90(6)(b)).',
            'ડીમર્જરમાં નવી કંપનીના શેરનો ખર્ચ તમારા મૂળ ખર્ચનો A × B ÷ C છે, બાકીનો મૂળ શેર પાસે રહે છે (કલમ 73, કોષ્ટક: ક્રમ 14 અને 15, જૂની 49(2C) અને (2D)). B એટલે ડીમર્જરમાં ગયેલી મિલકતોની ચોખ્ખી બુક વેલ્યુ, C એટલે ડીમર્જર પહેલાં કંપનીની નેટવર્થ: ભરપાઈ થયેલી શેર મૂડી અને સામાન્ય અનામત (કલમ 73(2)(c)). નવી કંપની ભારતીય હોય તો તેના શેર મૂળ શેરની ખરીદીની તારીખથી ગણાય છે (કલમ 2(101)).',
        ]),
        ('ટૂંકા ગાળાનો કે લાંબા ગાળાનો', [
            'ભારતના સ્ટોક એક્સચેન્જ પર લિસ્ટેડ શેર 12 મહિનાથી વધુ રાખો તો લાંબા ગાળાના; અનલિસ્ટેડ કે વિદેશી શેર 24 મહિનાથી વધુ રાખો તો (કલમ 2(101), જૂની 2(42A)). બોનસ અને રાઇટ્સ શેરની ગણતરી ફાળવણીની તારીખથી અલગ શરૂ થાય છે, એટલે મૂળ શેર લાંબા ગાળાના હોય તોય આ ટૂંકા ગાળાના હોઈ શકે.',
            'શેર મળવા એ વેચાણ નથી. અમારી સમજ મુજબ કર ફક્ત વેચતી વખતે લાગે છે, અને ત્યારે આ જ ખર્ચ અને તારીખ વપરાય છે.',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'કોર્પોરેટ એક્શન',
    'What did the company do?':
        'કંપનીએ શું કર્યું?',
    'Bonus issue':
        'બોનસ ઇશ્યુ',
    'Rights issue':
        'રાઇટ્સ ઇશ્યુ',
    'Demerger':
        'ડીમર્જર',
    'Are the shares listed on a stock exchange in India?':
        'શું શેર ભારતના કોઈ સ્ટોક એક્સચેન્જ પર લિસ્ટેડ છે?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'લિસ્ટેડ: 12 મહિના પછી લાંબા ગાળાનો. નહીં તો 24 મહિના પછી (કલમ 2(101))',
    'Your shares before it':
        'તે પહેલાંના તમારા શેર',
    'Number of shares you held':
        'તમારી પાસે કેટલા શેર હતા',
    'Before the bonus, rights or demerger':
        'બોનસ, રાઇટ્સ કે ડીમર્જર પહેલાં',
    'What you paid for them, in all':
        'તેના માટે કુલ કેટલું ચૂકવ્યું',
    '₹, with the charges of buying':
        '₹, ખરીદીના ખર્ચ સાથે',
    'Date you bought them':
        'તમે તે ક્યારે ખરીદ્યા',
    'Shares bought on different days: one purchase at a time':
        'જુદા જુદા દિવસે ખરીદેલા શેર: એક વખતે એક ખરીદી',
    'The company’s terms':
        'કંપનીની શરતો',
    'New shares in the ratio':
        'ગુણોત્તરમાં નવા શેર',
    'The first number: 1 in a 1:2 ratio':
        'પહેલી સંખ્યા: 1:2 ગુણોત્તરમાં 1',
    'For every this many shares held':
        'દર આટલા શેર દીઠ',
    'The second number: 2 in a 1:2 ratio':
        'બીજી સંખ્યા: 1:2 ગુણોત્તરમાં 2',
    'Date of allotment':
        'ફાળવણી (allotment)ની તારીખ',
    'For rights you sold, the date of the offer':
        'વેચેલા રાઇટ્સ માટે ઓફરની તારીખ',
    'Did you take the rights shares?':
        'તમે રાઇટ્સ શેર લીધા?',
    'Yes, I paid for them':
        'હા, મેં તેના પૈસા ચૂકવ્યા',
    'No, I sold or gave up the right':
        'ના, મેં હક વેચી દીધો કે છોડી દીધો',
    'Price paid per rights share':
        'દરેક રાઇટ્સ શેર પર ચૂકવેલો ભાવ',
    '₹, as in the offer':
        '₹, ઓફરમાં હતો તેમ',
    'What did the company publish?':
        'કંપનીએ શું જાહેર કર્યું?',
    'Net book value and net worth':
        'ચોખ્ખી બુક વેલ્યુ અને નેટવર્થ',
    'A cost split percentage':
        'ખર્ચ વહેંચણીની ટકાવારી',
    'Net book value of the assets transferred':
        'ડીમર્જરમાં ગયેલી મિલકતોની ચોખ્ખી બુક વેલ્યુ (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'કંપનીએ જાહેર કરી તેમ, કોઈ પણ એકમમાં, જેમ કે ₹ કરોડ',
    'Net worth of the company before the demerger':
        'ડીમર્જર પહેલાં કંપનીની નેટવર્થ',
    'Paid-up capital plus general reserves, in the same unit':
        'ભરપાઈ થયેલી મૂડી અને સામાન્ય અનામત, એ જ એકમમાં',
    'Share of the cost for the new company, in %':
        'નવી કંપનીના ભાગનો ખર્ચ, %માં',
    'From the company’s note to shareholders':
        'શેરધારકો માટેની કંપનીની નોટમાંથી',
    'Enter your shares and the company’s terms to see each lot.':
        'દરેક લોટ જોવા તમારા શેર અને કંપનીની શરતો નાખો.',
    'Your lots':
        'તમારા લોટ',
    'Short-term or long-term on the sale date':
        'વેચાણની તારીખે ટૂંકા ગાળાનો કે લાંબા ગાળાનો',
    'Tax on the shares you sell':
        'વેચેલા શેર પર કર',
    'Check the dates.':
        'તારીખો તપાસો.',
    'Enter the number of shares you held and the date you bought them.':
        'તમારી પાસે કેટલા શેર હતા અને તે ક્યારે ખરીદ્યા, તે નાખો.',
    'Enter what you paid for the shares.':
        'શેર માટે તમે ચૂકવ્યું તે નાખો.',
    'Enter the ratio: new shares for every so many shares held.':
        'ગુણોત્તર નાખો: દર આટલા શેર દીઠ કેટલા નવા શેર.',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'આ ગુણોત્તરે તમને એક પણ નવો શેર મળતો નથી. ગુણોત્તર અને શેરની સંખ્યા તપાસો.',
    'Enter the date of the offer.':
        'ઓફરની તારીખ નાખો.',
    'Enter the date of allotment.':
        'ફાળવણીની તારીખ નાખો.',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'ફાળવણીની તારીખ શેર ખરીદ્યાની તારીખ પહેલાંની છે. બંને તારીખો તપાસો.',
    'Enter the price you paid per rights share.':
        'દરેક રાઇટ્સ શેર પર ચૂકવેલો ભાવ નાખો.',
    'Enter the net book value and the net worth the company published.':
        'કંપનીએ જાહેર કરેલી ચોખ્ખી બુક વેલ્યુ અને નેટવર્થ નાખો.',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'ચોખ્ખી બુક વેલ્યુ નેટવર્થ કરતાં વધુ છે: તેથી નવા શેર પર તમારા આખા ખર્ચ કરતાંય વધુ જાય. કંપનીના આંકડા તપાસો.',
    'Lot':
        'લોટ',
    'Shares':
        'શેર',
    'Cost per share':
        'શેર દીઠ ખર્ચ',
    'Held from':
        'કઈ તારીખથી',
    'Long-term if sold from':
        'આ તારીખથી વેચો તો લાંબા ગાળાનો',
    'Original shares':
        'મૂળ શેર',
    'Original shares, after the demerger':
        'મૂળ શેર, ડીમર્જર પછી',
    'Bonus shares':
        'બોનસ શેર',
    'Rights shares':
        'રાઇટ્સ શેર',
    'Rights entitlement sold':
        'વેચેલો રાઇટ્સનો હક',
    'New company’s shares':
        'નવી કંપનીના શેર',
    'New shares':
        'નવા શેર',
    'Cost of the bonus shares':
        'બોનસ શેરનો ખર્ચ',
    'Nil (section 90(6)(d))':
        'શૂન્ય (કલમ 90(6)(d))',
    'Cost of the rights shares':
        'રાઇટ્સ શેરનો ખર્ચ',
    'Cost of the rights entitlement':
        'રાઇટ્સના હકનો ખર્ચ',
    'Nil (section 90(6)(b))':
        'શૂન્ય (કલમ 90(6)(b))',
    'New company’s share of the cost':
        'નવી કંપનીના ભાગનો ખર્ચ',
    'Left with the original shares':
        'મૂળ શેર પાસે બાકી ખર્ચ',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'રાઇટ્સનો હક 12 મહિનાના નિયમ માટે લિસ્ટેડ ગણાય કે નહીં, તે અહીં નક્કી નથી. મોટા ભાગના હક ઓફર પછી થોડાં અઠવાડિયામાં વેચાઈ જાય છે, જે બંને રીતે ટૂંકા ગાળાનું છે.',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'અમારી સમજ મુજબ નવી કંપનીના શેર તમારી ખરીદીની તારીખ ત્યારે જ રાખે જ્યારે તે ભારતીય કંપની હોય (કલમ 2(101)). નેટવર્થ એટલે ડીમર્જર પહેલાં કંપનીના ચોપડામાં ભરપાઈ થયેલી શેર મૂડી અને સામાન્ય અનામત (કલમ 73(2)(c)). કંપનીએ જાહેર કરેલા આંકડા જ વાપરો.',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'શેરના અપૂર્ણાંક છોડી દીધા છે; કંપનીઓ સામાન્ય રીતે તેના બદલે રોકડ આપે છે. તમારા ડીમેટ ખાતામાં શેરની સંખ્યા તપાસો.',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ફેબ્રુઆરી 2018 પહેલાં ખરીદેલા લિસ્ટેડ શેર, કે તે પહેલાં ફાળવાયેલા બોનસ શેર, વધુ ખર્ચ લઈ શકે: 31 જાન્યુઆરી 2018નો ભાવ (કલમ 90(7)). શેર કેપિટલ ગેઇન્સ કેલ્ક્યુલેટર તે ગણે છે.',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 એપ્રિલ 2001 પહેલાંથી રાખેલા શેર માટે ખર્ચને બદલે 1 એપ્રિલ 2001નું મૂલ્ય લઈ શકાય (કલમ 90(9)(a)).',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'આ માહિતી છે, સલાહ નથી. સાચો ખર્ચ અને તારીખો કંપનીની સૂચના અને તમારી કોન્ટ્રાક્ટ નોટથી નક્કી થાય છે. શેર મળવા એ વેચાણ નથી: ખર્ચ અને તારીખ વેચતી વખતે વપરાય છે.',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 બોનસ શેર, $4શૂન્ય$5 ખર્ચે'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 રાઇટ્સ શેર, ખર્ચ $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'વેચેલો રાઇટ્સનો હક: ખર્ચ $1શૂન્ય$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'તમારા ખર્ચમાંથી $1$2$3 નવી કંપનીના શેર પર જાય છે'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'તમારા બોનસ શેર $1થી ગણાય છે, જે ફાળવણીની તારીખ છે (કલમ 2(101)). મૂળ શેર પોતાનો ખર્ચ અને તારીખ રાખે છે.'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'તમારા રાઇટ્સ શેર $1થી ગણાય છે, જે ફાળવણીની તારીખ છે (કલમ 2(101)). મૂળ શેર પોતાનો ખર્ચ અને તારીખ રાખે છે.'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'હક માટે મળેલો આખો ભાવ, વેચાણનો ખર્ચ બાદ કરીને, નફો છે. તે $1થી ગણાય છે, જે ઓફરની તારીખ છે (કલમ 2(101)).'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'બંને લોટ $1થી ગણાય છે, જ્યારે તમે મૂળ શેર ખરીદ્યા (કલમ 2(101)). બંનેનો ખર્ચ મળીને તમે ચૂકવેલા $2 થાય છે.'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, ફક્ત આખા શેર'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (કલમ 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (કલમ 73, કોષ્ટક: ક્રમ 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (કલમ 73, કોષ્ટક: ક્રમ 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (ક્રમ 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'કંપનીએ આપેલી ટકાવારી નાખો, $1થી વધુ અને $2 સુધી.'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 શેર, ખર્ચ $2, $3થી'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
