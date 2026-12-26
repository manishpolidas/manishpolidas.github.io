"""Gujarati page gu/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='બોન્ડ અને ડિબેન્ચર પર ટેક્સ કેલ્ક્યુલેટર',
    title='બોન્ડ અને ડિબેન્ચર પર ટેક્સ કેલ્ક્યુલેટર: લિસ્ટેડ, અનલિસ્ટેડ, માર્કેટ-લિંક્ડ, ગુજરાતીમાં' + " | " + C.SITE_NAME,
    desc='બોન્ડ, ડિબેન્ચર, માર્કેટ-લિંક્ડ ડિબેન્ચર કે ઝીરો-કૂપન બોન્ડ વેચ્યો કે રિડીમ કર્યો? નફો ટૂંકા ગાળાનો છે કે લાંબા ગાળાનો, તેના પર અને વ્યાજ પર કેટલો ટેક્સ, જુઓ.',
    blurb='લિસ્ટેડ, અનલિસ્ટેડ, માર્કેટ-લિંક્ડ કે ઝીરો-કૂપન: ટૂંકા કે લાંબા ગાળાનો, નફા અને વ્યાજ પર ટેક્સ, અને TDS.',
    h1='બોન્ડ અને ડિબેન્ચર પર ટેક્સ કેલ્ક્યુલેટર',
    lede='તમારી પાસે શું હતું તે પસંદ કરો, કેટલું આપ્યું, કેટલું મળ્યું, તારીખો અને વર્ષનું વ્યાજ લખો. નફો ટૂંકા ગાળાનો છે કે લાંબા ગાળાનો, દરેક વ્યવસ્થામાં તેના પર અને વ્યાજ પર ટેક્સ, અને વ્યાજ પર TDS જુઓ.',
    small='રોકાણ તરીકે બોન્ડ રાખનાર રહેવાસી વ્યક્તિ માટે, {CD} જુલાઈ {CY}થી ટેક્સ વર્ષ {TY}ના અંત સુધીના વેચાણ પર. ટેક્સ એટલે નફા સાથે અને વગર, પછી વ્યાજ ઉમેરીને, વર્ષના તમારા ટેક્સનો તફાવત, રિબેટ, સરચાર્જ અને સેસ સહિત.'.format(**_F) + " " + SHORT,
    secs=[
        ('હિસાબ કેવી રીતે થાય છે', [
            'નફો = મળેલી રકમમાંથી આપેલી કિંમત અને વેચાણનો ખર્ચ બાદ કરીને, ઇન્ડેક્સેશન વગર (કલમ 72). લિસ્ટેડ બોન્ડ કે ડિબેન્ચર, કે ઝીરો-કૂપન બોન્ડ, {M} મહિનાથી વધુ રાખ્યો હોય તો લાંબા ગાળાનો (કલમ 2(101)) અને તેના પર {R} ટેક્સ (કલમ 197).'.format(**_F),
            'માર્કેટ-લિંક્ડ ડિબેન્ચર, અને {CD} જુલાઈ {CY}થી વેચાયેલ, રિડીમ થયેલ કે પાકેલ અનલિસ્ટેડ બોન્ડ કે ડિબેન્ચર, હંમેશાં ટૂંકા ગાળાનો (કલમ 76). ટૂંકા ગાળાનો નફો તમારી આવકમાં ઉમેરાય છે અને સ્લેબ દરે ટેક્સ લાગે છે.'.format(**_F),
            'વ્યાજ પર જે વર્ષે મળે તે જ વર્ષે સ્લેબ દરે ટેક્સ લાગે છે. વર્ષમાં {X}થી વધુ થાય તો ચૂકવનાર {T} TDS કાપે છે (કલમ 393(1)), PAN ન હોય તો {N}; તે તમારા ટેક્સમાં જ ગણાય છે.'.format(**_F),
        ]),
        ('આટલું ધ્યાન રાખો', [
            'અહીં ઝીરો-કૂપન બોન્ડ એટલે કેન્દ્ર સરકારે જાહેર (notified) કરેલો બોન્ડ (કલમ 2(112)). આ પાનું કલમ 76ને અનલિસ્ટેડ ઝીરો-કૂપન બોન્ડ પર પણ લાગુ ગણે છે; ટેક્સ નિષ્ણાતને પૂછો.',
            'ટેક્સ-ફ્રી બોન્ડનું વ્યાજ મુક્ત છે: વ્યાજ ખાલી રાખો. બે કૂપન તારીખો વચ્ચે વેચેલા લિસ્ટેડ બોન્ડની કિંમત કોન્ટ્રેક્ટ નોટ મુજબ લખો; કિંમતમાં સામેલ વ્યાજ પરના ટેક્સનો હિસાબ અહીં નથી.',
            'નુકસાન મૂડી લાભમાંથી બાદ થઈ શકે (લાંબા ગાળાનું નુકસાન માત્ર લાંબા ગાળાના લાભમાંથી) અને {Y} ટેક્સ વર્ષ સુધી આગળ લઈ જઈ શકાય. ટેક્સ વર્ષ {TY} પહેલાંના વેચાણ માટે આ જ નિયમો આવકવેરા અધિનિયમ, 1961માં હતા.'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'બોન્ડ કે ડિબેન્ચર',
    'What you held':
        'તમારી પાસે શું હતું',
    'Listed bond or debenture':
        'લિસ્ટેડ બોન્ડ કે ડિબેન્ચર',
    'Unlisted bond or debenture':
        'અનલિસ્ટેડ બોન્ડ કે ડિબેન્ચર',
    'Market-linked debenture':
        'માર્કેટ-લિંક્ડ ડિબેન્ચર',
    'Zero-coupon bond, listed':
        'ઝીરો-કૂપન બોન્ડ, લિસ્ટેડ',
    'Zero-coupon bond, not listed':
        'ઝીરો-કૂપન બોન્ડ, લિસ્ટેડ નહીં',
    'Date you bought it':
        'ખરીદ્યાની તારીખ',
    'The day it was allotted to you, or the day you bought it':
        'જે દિવસે તમને ફાળવાયો, કે જે દિવસે તમે ખરીદ્યો',
    'What you paid':
        'તમે કેટલું આપ્યું',
    'The price, plus brokerage when you bought':
        'કિંમત, અને ખરીદતી વખતનું બ્રોકરેજ',
    'Date you sold it, or it was redeemed or matured':
        'વેચ્યાની, રિડીમ થયાની કે પાક્યાની તારીખ',
    'What you got':
        'તમને કેટલું મળ્યું',
    'The sale price or the redemption amount, without the interest':
        'વેચાણ કિંમત કે રિડીમની રકમ, વ્યાજ વગર',
    'Costs of selling':
        'વેચાણનો ખર્ચ',
    'Brokerage and charges':
        'બ્રોકરેજ અને ચાર્જ',
    'Interest you got in that tax year':
        'તે ટેક્સ વર્ષમાં મળેલું વ્યાજ',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'વર્ષમાં આ બોન્ડ કે ડિબેન્ચર પર મળેલા કૂપન; ન મળ્યા હોય તો ખાલી રાખો',
    'Tax on your bond':
        'તમારા બોન્ડ પર ટેક્સ',
    'Pick what you held and enter the dates and the amounts.':
        'તમારી પાસે શું હતું તે પસંદ કરો અને તારીખો તથા રકમ લખો.',
    'TDS rates on interest and more':
        'વ્યાજ અને બીજી ચુકવણી પર TDS દર',
    'Short or long-term, any asset':
        'ટૂંકા કે લાંબા ગાળાનો, કોઈ પણ મિલકત પર',
    'Enter both dates, what you paid and what you got.':
        'બંને તારીખો, તમે કેટલું આપ્યું અને કેટલું મળ્યું, લખો.',
    'The sale date is before the purchase date. Check both dates.':
        'વેચાણની તારીખ ખરીદીની તારીખ પહેલાંની છે. બંને તારીખો તપાસો.',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'માર્કેટ-લિંક્ડ ડિબેન્ચરનો નફો હંમેશાં ટૂંકા ગાળાનો હોય છે (કલમ 76).',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'ટૂંકા ગાળાનો નફો તમારી આવકમાં ઉમેરાય છે અને તેના પર તમારા સ્લેબ દરે ટેક્સ લાગે છે.',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'ઝીરો-કૂપન બોન્ડ પર વ્યાજ મળતું નથી: પાકતી વખતે મળતો આખો તફાવત મૂડી લાભ છે. માત્ર કેન્દ્ર સરકારે જાહેર કરેલો બોન્ડ જ ગણાય (કલમ 2(112)).',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'આ પાનું કલમ 76ને અનલિસ્ટેડ ઝીરો-કૂપન બોન્ડ પર પણ લાગુ ગણે છે. ટેક્સ નિષ્ણાતને પૂછો.',
    'No gain and no loss':
        'ન નફો, ન નુકસાન',
    'Long-term loss':
        'લાંબા ગાળાનું નુકસાન',
    'Short-term loss':
        'ટૂંકા ગાળાનું નુકસાન',
    'Gain':
        'નફો',
    'Loss':
        'નુકસાન',
    'Tax on the gain, new regime':
        'નફા પર ટેક્સ, નવી વ્યવસ્થા',
    'Tax on the gain, old regime':
        'નફા પર ટેક્સ, જૂની વ્યવસ્થા',
    'Tax on the interest, new regime':
        'વ્યાજ પર ટેક્સ, નવી વ્યવસ્થા',
    'Tax on the interest, old regime':
        'વ્યાજ પર ટેક્સ, જૂની વ્યવસ્થા',
    'TDS on the interest':
        'વ્યાજ પર TDS',
    'On the gain':
        'નફા પર',
    'On the interest':
        'વ્યાજ પર',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'આ કેલ્ક્યુલેટર $1થી થયેલા વેચાણ માટે છે, જ્યારે હાલના નિયમો શરૂ થયા.'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'આ કેલ્ક્યુલેટર ટેક્સ વર્ષ $1ના અંત સુધીના વેચાણ માટે છે.'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1થી વેચાયેલ કે રિડીમ થયેલ અનલિસ્ટેડ બોન્ડ કે ડિબેન્ચર હંમેશાં ટૂંકા ગાળાનો હોય છે (કલમ 76).'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 મહિનાથી વધુ રાખ્યો, તેથી લાંબા ગાળાનો (કલમ 2(101)).'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 મહિના કે ઓછો રાખ્યો, તેથી ટૂંકા ગાળાનો (કલમ 2(101)).'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'બોન્ડ કે ડિબેન્ચરના લાંબા ગાળાના નફા પર ઇન્ડેક્સેશન મળતું નથી; તેના પર $1 ટેક્સ લાગે છે (કલમ 197).'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'ટૂંકા ગાળાનું નુકસાન કોઈ પણ મૂડી લાભમાંથી બાદ થઈ શકે, લાંબા ગાળાનું નુકસાન માત્ર લાંબા ગાળાના લાભમાંથી. બાકી રહે તે $1 ટેક્સ વર્ષ સુધી આગળ લઈ જવાય (કલમ 108 અને 111).'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'એક ચૂકવનાર પાસેથી વર્ષમાં વ્યાજ $2થી વધુ થાય તો $1 TDS કપાય છે (કલમ 393(1)), PAN વગર $3. તે તમારા ટેક્સનો જ ભાગ છે, વધારાનો નહીં: રિટર્નમાં ક્લેમ કરો.'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'લાંબા ગાળાનો નફો: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'લાંબા ગાળાનું નુકસાન: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'ટૂંકા ગાળાનો નફો: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'ટૂંકા ગાળાનું નુકસાન: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 પહેલાંના ટેક્સ વર્ષ માટે આ જ નિયમો આવકવેરા અધિનિયમ, $2 માં હતા.'),
]
