"""gu page gu/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='મિલકત ખરીદનારની કર ચેકલિસ્ટ',
    title='ઘર ખરીદતી વખતે કરની ચેકલિસ્ટ: TDS, સ્ટેમ્પ ડ્યૂટી મૂલ્ય અને રોકડ' + " | " + C.SITE_NAME,
    desc='ઘર, ફ્લેટ કે પ્લોટ ખરીદો છો? કાપવાનો TDS અને જમા કરવાની તારીખ, સ્ટેમ્પ ડ્યૂટી મૂલ્યનો તફાવત, રોકડની મર્યાદા અને NRI વેચનારનો નિયમ જુઓ.',
    blurb='ઘર કે પ્લોટ ખરીદો છો: કાપવાનો TDS અને જમા કરવાની તારીખ, સ્ટેમ્પ ડ્યૂટી મૂલ્યનો તફાવત, રોકડની મર્યાદા અને NRI વેચનારનો નિયમ.',
    h1='મિલકત ખરીદનારની કર ચેકલિસ્ટ',
    lede='ઘર, ફ્લેટ કે પ્લોટ ખરીદો છો? કિંમત, સ્ટેમ્પ ડ્યૂટી મૂલ્ય અને ચુકવણીની તારીખ નાખો. કેટલો TDS કાપવો અને ક્યાં સુધી જમા કરવો, સ્ટેમ્પ ડ્યૂટી મૂલ્યનો તફાવત તમારી આવક છે કે નહીં, રોકડ ચાલે કે નહીં, અને વેચનાર બિનનિવાસી હોય તો શું બદલાય, તે દેખાશે.',
    small='1 એપ્રિલ 2026 થી બીજી વ્યક્તિ પાસેથી જમીન કે ઇમારત (ખેતીની જમીન નહીં) ખરીદનાર વ્યક્તિ માટે. TDS, તફાવત અને રોકડનો નિયમ આ સાઇટના મિલકત TDS, NRI મિલકત TDS, સ્ટેમ્પ ડ્યૂટી મૂલ્ય તફાવત અને રોકડ નિયમ કેલ્ક્યુલેટરથી ગણાય છે.' + ' ' + SHORT,
    secs=[
        ('ચેકલિસ્ટ કેવી રીતે બને છે', [
            'પહેલાં વેચનારનો PAN લો. PAN ન હોય તો TDS ઓછામાં ઓછો 20% (કલમ 397(2)). નિવાસી વેચનાર: કિંમત કે સ્ટેમ્પ ડ્યૂટી મૂલ્યમાંથી જે વધુ હોય તેના 1%, જ્યારે બેમાંથી કોઈ ₹50 લાખ કે વધુ હોય (કલમ 393(1), કોષ્ટક ક્રમ 3(i), જૂની 194-IA; Note 3, નાણાં અધિનિયમ, 2026 મુજબ બદલાયેલી).',
            'કાપ્યાનો મહિનો પૂરો થયાથી ત્રીસ દિવસમાં ઈ-ફાઇલિંગ પોર્ટલ પર Form 141 થી TDS જમા કરો (નિયમ 218(3)), અને તે પછી પંદર દિવસમાં વેચનારને Form 132 આપો. TAN જરૂરી નથી. બિનનિવાસી વેચનાર: આખી કિંમત પર મૂડી લાભનો દર, સરચાર્જ અને સેસ સાથે, ₹50 લાખની કોઈ મર્યાદા નહીં (કલમ 393(2), જૂની 195).',
        ]),
        ('સ્ટેમ્પ ડ્યૂટી મૂલ્યનો તફાવત અને રોકડ', [
            'સ્ટેમ્પ ડ્યૂટી મૂલ્ય કિંમત કરતાં, ₹50,000 અને કિંમતના 10% માંથી જે વધુ હોય તેના કરતાં પણ વધુ હોય, તો આખો તફાવત તમારી અન્ય સ્રોતોમાંથી આવક છે (કલમ 92(2)(m), જૂની 56(2)(x)). સગા પાસેથી ખરીદી પર આ નિયમ લાગુ નથી.',
            'વેચનાર મિલકત માટે ₹20,000 કે વધુ રોકડ લઈ શકે નહીં, એડવાન્સ પણ (કલમ 185; કલમ 189(c) માં “specified sum”), નહીં તો તેના પર એટલો જ દંડ થઈ શકે (કલમ 450). એકાઉન્ટ પેયી ચેક, ડ્રાફ્ટ કે બેંક ટ્રાન્સફરથી ચૂકવો.',
        ]),
        ('ઉદાહરણ', [
            'આશા એક નિવાસી પાસેથી ₹80,00,000 માં ફ્લેટ ખરીદે છે અને 20 ઓગસ્ટ 2026 એ નોંધણી કરાવે છે. સ્ટેમ્પ ડ્યૂટી મૂલ્ય ₹92,00,000 છે. TDS વધુ રકમના 1%: ₹92,000; વેચનારને ₹79,08,000. Form 141 થી 30 સપ્ટેમ્બર 2026 સુધી જમા, Form 132 15 ઓક્ટોબર 2026 સુધી. તફાવત ₹12,00,000, ₹8,00,000 થી વધુ: આ 2026-27 માં તેની આવક છે.',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'સોદો',
    'The seller is':
        'વેચનાર છે',
    'Resident in India':
        'ભારતના નિવાસી',
    'Non-resident (NRI)':
        'બિનનિવાસી (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'કર માટે, નાગરિકતા નહીં. વેચનાર બિનનિવાસી હોય તો TDS અલગ',
    'Price you pay':
        'તમે ચૂકવો છો તે કિંમત',
    'All of it: the token, the advances and the rest':
        'આખી: ટોકન, એડવાન્સ અને બાકીની',
    'Stamp duty value':
        'સ્ટેમ્પ ડ્યૂટી મૂલ્ય',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'રજિસ્ટ્રાર જે જંત્રી દર કે મૂલ્ય ગણે છે. કિંમત જેટલું હોય તો ખાલી રાખો',
    'Date you pay':
        'ચુકવણીની તારીખ',
    'The registration date, or the day you pay most of the price':
        'નોંધણીની તારીખ, અથવા જે દિવસે કિંમતનો મોટો ભાગ ચૂકવો',
    'The seller has not given me a PAN':
        'વેચનારે મને PAN આપ્યો નથી',
    'Paid in cash':
        'રોકડમાં ચૂકવ્યું',
    'Any part of the price, the token or an advance, in cash':
        'કિંમત, ટોકન કે એડવાન્સનો કોઈ પણ ભાગ, રોકડમાં',
    'Agreement signed before registration':
        'નોંધણી પહેલાં થયેલો કરાર',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'કિંમત નક્કી કરતો કરાર નોંધણી કરતાં પહેલાંની તારીખે થયો હતો',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'કિંમતનો થોડો ભાગ કરારની તારીખે કે તે પહેલાં એકાઉન્ટ પેયી ચેક, ડ્રાફ્ટ કે બેંક ટ્રાન્સફરથી ચૂકવાયો હતો',
    'Stamp duty value on the agreement date':
        'કરારની તારીખે સ્ટેમ્પ ડ્યૂટી મૂલ્ય',
    'Used instead of the value above when both boxes are ticked':
        'બંને ખાનામાં ટિક હોય તો ઉપરના મૂલ્યને બદલે આ લેવાય છે',
    'You and the seller':
        'તમે અને વેચનાર',
    'I am buying from a relative':
        'હું સગા પાસેથી ખરીદું છું',
    'Your other taxable income this year':
        'આ વર્ષની તમારી બીજી કરપાત્ર આવક',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'કપાત પછી. ફક્ત સ્ટેમ્પ ડ્યૂટી મૂલ્યના તફાવત પરના કરનો અંદાજ કાઢવા',
    'A non-resident seller has owned it':
        'બિનનિવાસી વેચનાર પાસે આ કેટલા સમયથી છે',
    'More than 24 months':
        '24 મહિનાથી વધુ',
    '24 months or less':
        '24 મહિના કે ઓછા',
    'Your purchase':
        'તમારી ખરીદી',
    'Enter the price you pay to see your checklist.':
        'તમારી ચેકલિસ્ટ જોવા તમે ચૂકવો છો તે કિંમત નાખો.',
    'TDS on each payment, with joint buyers or sellers':
        'દરેક ચુકવણી પર TDS, સંયુક્ત ખરીદનાર કે વેચનાર સાથે',
    'Check the date you pay.':
        'ચુકવણીની તારીખ તપાસો.',
    'Seller':
        'વેચનાર',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'વેચનારે PAN આપ્યો નથી: નિયમ 217 ની વિગતો ન આપે તો વધુ દર લાગી શકે. લેખિતમાં માંગો.',
    'Check the seller’s PAN before the first payment.':
        'પહેલી ચુકવણી પહેલાં વેચનારનો PAN તપાસો.',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS સ્ટેમ્પ ડ્યૂટી મૂલ્ય પર છે, કારણ કે તે કિંમત કરતાં વધુ છે.',
    'TDS rate':
        'TDS દર',
    'TDS to deduct':
        'કાપવાનો TDS',
    'You pay the seller':
        'તમે વેચનારને ચૂકવો છો',
    'Deposit the TDS by':
        'TDS જમા કરવાની છેલ્લી તારીખ',
    'Give the seller Form 132 by':
        'વેચનારને Form 132 આપવાની છેલ્લી તારીખ',
    'File Form 144 by':
        'Form 144 ભરવાની છેલ્લી તારીખ',
    'Give the seller Form 131 by':
        'વેચનારને Form 131 આપવાની છેલ્લી તારીખ',
    'Enter the date you pay to see the deposit dates.':
        'જમા કરવાની તારીખો જોવા ચુકવણીની તારીખ નાખો.',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'સગા પાસેથી ખરીદી: સ્ટેમ્પ ડ્યૂટી મૂલ્યનો તફાવત તમારી આવક નથી (કલમ 92(3)).',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'રજિસ્ટ્રાર પાસેથી સ્ટેમ્પ ડ્યૂટી મૂલ્ય જાણો: તે કિંમત કરતાં મર્યાદાથી વધુ હોય તો તફાવત તમારી આવક છે.',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'કરારની તારીખનું સ્ટેમ્પ ડ્યૂટી મૂલ્ય લીધું છે: કરાર પહેલાં થયો અને થોડી રકમ બેંક મારફતે ચૂકવાઈ.',
    'The stamp duty value is not above the price: no income to declare.':
        'સ્ટેમ્પ ડ્યૂટી મૂલ્ય કિંમત કરતાં વધુ નથી: બતાવવાની કોઈ આવક નથી.',
    'Stamp duty value above the price':
        'કિંમત કરતાં વધુ સ્ટેમ્પ ડ્યૂટી મૂલ્ય',
    'Limit for the gap':
        'તફાવતની મર્યાદા',
    'Income to declare':
        'બતાવવાની આવક',
    'Estimated extra tax, with cess':
        'અંદાજિત વધારાનો કર, સેસ સાથે',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'વધારાનો કર તમે નાખેલી બીજી આવક પરથી સ્લેબ દરે કાઢેલો અંદાજ છે.',
    'Cash limit (section 185)':
        'રોકડની મર્યાદા (કલમ 185)',
    'The cash is more than the price: check the figures.':
        'રોકડ કિંમત કરતાં વધુ છે: આંકડા તપાસો.',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS દરેક ચુકવણીમાંથી કપાય છે. ઉપરની તારીખો તમે નાખેલી તારીખની ચુકવણી માટે છે; બીજા મહિનામાં ચૂકવેલા ટોકન કે હપ્તાની તારીખો અલગ હોય છે.',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'વેચનાર વેચાણ પહેલાં ઓછી કપાતનું પ્રમાણપત્ર (Form 128) લે તો આ TDS ઘટી શકે.',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'આંકડા આ સાઇટના TDS, સ્ટેમ્પ ડ્યૂટી મૂલ્ય અને રોકડ નિયમ કેલ્ક્યુલેટરથી ગણેલા છે. આ માહિતી છે, સલાહ નહીં.',
    'Your checklist':
        'તમારી ચેકલિસ્ટ',
    'Download calendar file (.ics)':
        'કેલેન્ડર ફાઇલ (.ics) ડાઉનલોડ કરો',
    'No TDS to deduct':
        'કોઈ TDS કાપવાનો નથી',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'કાપવાનો TDS: $1$2$3, $4 સુધી જમા કરો'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'કાપવાનો TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'તમે વેચનારને $1 ચૂકવો છો.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'તમે વેચનારને $1 ચૂકવો છો. હજી એક મુદ્દે પગલું જરૂરી: ચેકલિસ્ટ જુઓ.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'તમે વેચનારને $1 ચૂકવો છો. હજી બે મુદ્દે પગલાં જરૂરી: ચેકલિસ્ટ જુઓ.'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'આ ચેકલિસ્ટ આવકવેરા અધિનિયમ, 2025 મુજબ $1 થી થતી ચુકવણીઓ માટે છે.'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'વેચનારે PAN આપ્યો નથી, તેથી TDS $1 છે (કલમ 397(2)). ચૂકવતાં પહેલાં PAN માંગો.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'તમે ચૂકવો છો તેમાંથી $1 TDS કાપો, ટોકન અને એડવાન્સ સહિત.'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'કોઈ TDS નહીં: કિંમત અને સ્ટેમ્પ ડ્યૂટી મૂલ્ય બંને $1 થી ઓછા છે.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS કાપો (આખી કિંમતના $2): વેચનાર બિનનિવાસી છે, તેથી $3 નહીં, મૂડી લાભનો દર લાગે છે.'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ઈ-ફાઇલિંગ પોર્ટલ પર Form 141 (Schedule E) થી $1 સુધી TDS જમા કરો.'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ઈ-ફાઇલિંગ પોર્ટલ પર Form 141 થી $1 સુધી TDS જમા કરો. TAN જરૂરી નથી.'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 સુધી વેચનારને Form 132 આપો.'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN લો, $1 સુધી TDS જમા કરો અને $2 સુધી Form 144 ભરો.'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 સુધી વેચનારને Form 131 આપો.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'સ્ટેમ્પ ડ્યૂટી મૂલ્ય કિંમત કરતાં $1 વધુ છે, $2 ની મર્યાદાથી વધુ: $4 ના રિટર્નમાં $3 અન્ય સ્રોતોમાંથી આવક તરીકે બતાવો (કલમ 92(2)(m)).'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'વેચતી વખતે તમારી પડતર સ્ટેમ્પ ડ્યૂટી મૂલ્ય હશે, $1.'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'રિટર્નની છેલ્લી તારીખ $1: તફાવત અન્ય સ્રોતોમાંથી આવક તરીકે બતાવો.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'સ્ટેમ્પ ડ્યૂટી મૂલ્ય કિંમત કરતાં $1 વધુ છે, $2 ની મર્યાદામાં: બતાવવાની કોઈ આવક નથી.'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 રોકડ, $2 થી ઓછી છે (કલમ 185). બાકીની રકમ એકાઉન્ટ પેયી ચેક, ડ્રાફ્ટ કે બેંક ટ્રાન્સફરથી ચૂકવો.'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 રોકડની છૂટ નથી: વેચનાર મિલકત માટે $2 કે વધુ રોકડ લઈ શકે નહીં, એડવાન્સ પણ (કલમ 185). એકાઉન્ટ પેયી ચેક, ડ્રાફ્ટ કે બેંક ટ્રાન્સફરથી ચૂકવો.'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'એકાઉન્ટ પેયી ચેક, ડ્રાફ્ટ કે બેંક ટ્રાન્સફરથી ચૂકવો: વેચનાર મિલકત માટે $1 કે વધુ રોકડ લઈ શકે નહીં (કલમ 185).'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
