"""Gujarati page gu/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='બોનસ અને ડિવિડન્ડ સ્ટ્રિપિંગ તપાસ',
    title='બોનસ અને ડિવિડન્ડ સ્ટ્રિપિંગ: શું તમારી ખોટ ગણાશે નહીં? (કલમ 175), ગુજરાતીમાં' + " | " + C.SITE_NAME,
    desc='રેકોર્ડ તારીખ પહેલાં જ શેર કે યુનિટ લઈને ખોટમાં વેચ્યા? જુઓ કલમ 175 ખોટને અવગણે છે કે નહીં અને બોનસ યુનિટને કેટલી કિંમત મળે છે.',
    blurb='રેકોર્ડ તારીખ પહેલાં લીધું, ખોટમાં વેચ્યું? ખોટ ગણાશે કે નહીં અને બોનસ યુનિટની કિંમત જુઓ.',
    h1='બોનસ અને ડિવિડન્ડ સ્ટ્રિપિંગ તપાસ',
    lede='વર્ષ પૂરું થાય તે પહેલાં ખોટ બુક કરો છો? રેકોર્ડ તારીખ પહેલાં જ લીધેલા અને તરત પછી વેચેલા શેર કે યુનિટની ખોટ અવગણાઈ શકે છે. તારીખો અને રકમ ભરો અને જુઓ કલમ 175 લાગુ પડે છે કે નહીં, ખોટનો કેટલો ભાગ અવગણાય છે, કેટલો ગણાય છે, અને બોનસ શેર કે યુનિટને કેટલી કિંમત મળે છે.',
    small='આવકવેરા કાયદો, 2025ની કલમ 175(8) થી (10) મુજબ, ટેક્સ વર્ષ 2026-27 કે પછીના વેચાણ માટે. ડિવિડન્ડ કે આવક તમારા માટે કરમુક્ત હતી કે નહીં તે તમારો જવાબ છે; આ પાનું તે તપાસતું નથી.' + " " + SHORT,
    secs=[
        ('ગણતરી કેવી રીતે થાય છે', [
            'ખરીદીનો સમયગાળો: રેકોર્ડ તારીખના {P} મહિના પહેલાંથી રેકોર્ડ તારીખ સુધી. વેચાણનો સમયગાળો: રેકોર્ડ તારીખથી, ડિવિડન્ડ કે આવકમાં શેર અને બીજી સિક્યોરિટી માટે {S} મહિના, યુનિટ માટે {U} મહિના, અને બોનસમાં {B} મહિના સુધી. કોઈ પણ સમયગાળાની બહાર નિયમ લાગુ પડતો નથી અને તમારી ખોટ ગણાય છે.'.format(**_F),
            'ડિવિડન્ડ કે આવક: આવકવેરા કાયદો, 2025ની કલમ 175(8) ખોટને ત્યારે જ અવગણે છે જ્યારે તે ડિવિડન્ડ કે આવક તમારા માટે કરમુક્ત હતી, અને ફક્ત તે રકમ સુધી. બાકીની ખોટ ગણાય છે.',
            'બોનસ: વેચાણના દિવસે તમારી પાસે થોડા બોનસ શેર કે યુનિટ બાકી હોય તો કલમ 175(9) આખી ખોટ અવગણે છે. કલમ 175(10) આ ખોટને તે બોનસ શેર કે યુનિટની કિંમત બનાવે છે, તેથી તે વેચતી વખતે આ પાછી મળે છે.',
        ]),
        ('આ તપાસી લો', [
            'રેકોર્ડ તારીખે કે કોઈ સમયગાળાના છેલ્લા દિવસે થયેલી ખરીદી કે વેચાણ અહીં સમયગાળાની અંદર ગણ્યું છે; દિવસો કેવી રીતે ગણવા તે કાયદો કહેતો નથી, તેથી એક દિવસનો ગાળો શંકા દૂર કરે છે. કિંમત બધા બોનસ શેર કે યુનિટ પર સરખી વહેંચી છે.',
            'ડિવિડન્ડ અને મ્યુચ્યુઅલ ફંડની આવક પર સામાન્ય રીતે તમારા હાથમાં ટેક્સ લાગે છે; ત્યારે કલમ 175(8) લાગુ પડતી નથી. 1 એપ્રિલ 2026 પહેલાંના વેચાણ માટે આવકવેરા કાયદો, 1961ની કલમ 94(7) અને (8)માં આવા જ નિયમો હતા.',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'તમે શું લીધું અને વેચ્યું',
    'What came on the record date?':
        'રેકોર્ડ તારીખે શું મળ્યું?',
    'A dividend or income':
        'ડિવિડન્ડ કે આવક',
    'Bonus shares or units':
        'બોનસ શેર કે યુનિટ',
    'What did you buy?':
        'તમે શું લીધું?',
    'Shares or other securities':
        'શેર કે બીજી સિક્યોરિટી',
    'Units':
        'યુનિટ',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'યુનિટ: મ્યુચ્યુઅલ ફંડ, REIT કે InvIT, કે AIFના',
    'Date you bought':
        'ખરીદીની તારીખ',
    'Record date':
        'રેકોર્ડ તારીખ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'કંપની કે ફંડે ડિવિડન્ડ, આવક કે બોનસ માટે નક્કી કરેલી તારીખ',
    'Date you sold':
        'વેચાણની તારીખ',
    'Leave it blank to see what happens if you sell today.':
        'ખાલી રાખશો તો આજે વેચો તો શું થાય તે દેખાશે.',
    'The amounts':
        'રકમ',
    'Loss on the sale':
        'વેચાણ પર ખોટ',
    'What you paid for the shares or units you sold, minus what you got for them':
        'વેચેલા શેર કે યુનિટ માટે તમે ચૂકવેલી રકમમાંથી વેચાણમાં મળેલી રકમ બાદ કરીને',
    'Dividend or income received on them':
        'તેના પર મળેલું ડિવિડન્ડ કે આવક',
    'Dividend: what was paid on the shares or units you sold':
        'ડિવિડન્ડ: વેચેલા શેર કે યુનિટ પર જે ચૂકવાયું',
    'Was that dividend or income exempt from tax for you?':
        'શું તે ડિવિડન્ડ કે આવક તમારા માટે કરમુક્ત હતી?',
    'No, it is taxed':
        'ના, તેના પર ટેક્સ લાગે છે',
    'Yes, it is exempt':
        'હા, કરમુક્ત છે',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ડિવિડન્ડ અને મ્યુચ્યુઅલ ફંડની આવક સામાન્ય રીતે તમારી આવકમાં ઉમેરાય છે અને તેના પર ટેક્સ લાગે છે',
    'Bonus shares or units you still hold on the sale day':
        'વેચાણના દિવસે તમારી પાસે બાકી બોનસ શેર કે યુનિટ',
    'Bonus: how many of the free ones you kept':
        'બોનસ: મફત મળેલામાંથી કેટલા તમે રાખ્યા',
    'Enter the date you bought, the record date and the date you sold.':
        'ખરીદીની તારીખ, રેકોર્ડ તારીખ અને વેચાણની તારીખ ભરો.',
    'Is the loss ignored?':
        'શું ખોટ અવગણાય છે?',
    'Plan your tax-loss harvesting':
        'ટેક્સ-લૉસ હાર્વેસ્ટિંગનું આયોજન કરો',
    'Tax on your dividends':
        'તમારા ડિવિડન્ડ પર ટેક્સ',
    'The rules did not load. Reload the page.':
        'નિયમો લોડ થયા નથી. પાનું ફરી ખોલો.',
    'The sale date is before the date you bought.':
        'વેચાણની તારીખ ખરીદીની તારીખ પહેલાંની છે.',
    'The amount can’t be below zero.':
        'રકમ શૂન્યથી ઓછી ન હોઈ શકે.',
    'Enter your loss on the sale.':
        'વેચાણ પરની તમારી ખોટ ભરો.',
    'No sale date entered, so today’s date is used.':
        'વેચાણની તારીખ ભરી નથી, તેથી આજની તારીખ લીધી છે.',
    'You bought after the record date, so this record date does not touch the sale.':
        'તમે રેકોર્ડ તારીખ પછી લીધું, તેથી આ રેકોર્ડ તારીખ આ વેચાણને સ્પર્શતી નથી.',
    'You sold before the record date.':
        'તમે રેકોર્ડ તારીખ પહેલાં વેચ્યું.',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ડિવિડન્ડ કે આવક પર તમારા હાથમાં ટેક્સ લાગે છે, તેથી કલમ 175(8) લાગુ પડતી નથી.',
    'No dividend or income was received on these, so nothing is ignored.':
        'આના પર કોઈ ડિવિડન્ડ કે આવક મળી નથી, તેથી કંઈ અવગણાતું નથી.',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'તમારી પાસે હવે કોઈ બોનસ શેર કે યુનિટ નથી, તેથી કલમ 175(9) લાગુ પડતી નથી.',
    'Exempt dividend or income':
        'કરમુક્ત ડિવિડન્ડ કે આવક',
    'Dividend or income (taxed)':
        'ડિવિડન્ડ કે આવક (કરપાત્ર)',
    'Loss ignored':
        'અવગણાયેલી ખોટ',
    'Loss you can still set off':
        'તમે હજુ સરભર (set off) કરી શકો તેવી ખોટ',
    'Cost of the bonus shares or units you hold':
        'તમારી પાસેના બોનસ શેર કે યુનિટની કિંમત',
    'Cost per bonus share or unit':
        'દરેક બોનસ શેર કે યુનિટની કિંમત',
    'Buying window':
        'ખરીદીનો સમયગાળો',
    'Selling window':
        'વેચાણનો સમયગાળો',
    'Safe to sell from':
        'આ તારીખથી વેચવું સલામત',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'કલમ 175(9) લાગુ પડે છે: આખી ખોટ અવગણાય છે અને તમારા બોનસ શેર કે યુનિટની કિંમત બને છે.',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'કલમ 175(8) લાગુ પડે છે: કરમુક્ત ડિવિડન્ડ કે આવકની રકમ સુધી ખોટ અવગણાય છે.',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'ખોટનો ફક્ત કરમુક્ત ડિવિડન્ડ કે આવક સુધીનો ભાગ અવગણાય છે; બાકીની મૂડી ખોટ તરીકે ગણાય છે.',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'બોનસ શેર કે યુનિટ વેચશો ત્યારે આ કિંમત વેચાણ કિંમતમાંથી બાદ થશે, તેથી અવગણાયેલી ખોટ ત્યારે પાછી મળે છે.',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'કિંમત બોનસ શેર કે યુનિટ પર કેવી રીતે વહેંચવી તે કાયદો કહેતો નથી; અહીં સરખી વહેંચી છે.',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'રેકોર્ડ તારીખે, કે કોઈ સમયગાળાના છેલ્લા દિવસે થયેલી ખરીદી કે વેચાણ અહીં સમયગાળાની અંદર ગણ્યું છે; દિવસો કેવી રીતે ગણવા તે કાયદો કહેતો નથી.',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1એ લીધું, ખરીદીના સમયગાળા પહેલાં, જે $2એ શરૂ થાય છે.'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1એ વેચ્યું, વેચાણના સમયગાળા પછી, જે $2એ પૂરો થાય છે.'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'તમારી ખોટ ગણાય છે: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'અવગણાયેલી ખોટ: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'ટેક્સ વર્ષ $1માં આ ખોટ બુક કરવાથી કામ નહીં થાય: તે અવગણાય છે. $2થી વેચાણ નિયમની બહાર છે, ટેક્સ વર્ષ $3માં.'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1થી વેચાણ નિયમની બહાર છે અને છતાં ટેક્સ વર્ષ $2માં જ આવે છે.'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 પહેલાંના વેચાણ માટે આવકવેરા કાયદો, $2ની કલમ 94(7) અને (8)માં આવા જ નિયમો હતા.'),
    (r"^" + D + r" to " + D + r"$",
     '$1 થી $2'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'ખરીદીનો સમયગાળો: $1 થી $2'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'વેચાણનો સમયગાળો: $1 થી $2'),
    (r"^Safe to sell from: " + D + r"$",
     'આ તારીખથી વેચવું સલામત: $1'),
]
