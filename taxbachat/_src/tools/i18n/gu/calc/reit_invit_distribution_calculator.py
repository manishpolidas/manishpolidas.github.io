"""Gujarati page gu/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT અને InvIT પેઆઉટ પર ટેક્સ',
    title='REIT અને InvIT પેઆઉટ ટેક્સ કેલ્ક્યુલેટર: કરપાત્ર, મુક્ત ભાગ અને નવી કિંમત, ગુજરાતીમાં' + " | " + C.SITE_NAME,
    desc='REIT કે InvITના પેઆઉટને વ્યાજ, ડિવિડન્ડ, ભાડું અને પરતમાં વહેંચો: શેના પર ટેક્સ છે, શું મુક્ત છે, TDS અને દરેક યુનિટની નવી કિંમત જુઓ.',
    blurb='REIT કે InvITનો પેઆઉટ વહેંચો: કરપાત્ર ભાગ, મુક્ત ભાગ, TDS અને દરેક યુનિટની નવી કિંમત.',
    h1='REIT અને InvIT પેઆઉટ: શેના પર ટેક્સ લાગે અને શેના પર નહીં',
    lede='REIT કે InvIT તમને ભાગમાં પૈસા આપે છે: વ્યાજ, ડિવિડન્ડ, ભાડું અને દેવાની પરત ચુકવણી. દરેક ભાગ ટ્રસ્ટમાં જે સ્વરૂપમાં હતો તે જ રાખે છે, એટલે કેટલાક પર ટેક્સ લાગે અને કેટલાક પર નહીં. ટ્રસ્ટના સ્ટેટમેન્ટમાંથી ભાગ દાખલ કરો અને કરપાત્ર અને મુક્ત રકમ, TDS, વધારાનો ટેક્સ અને દરેક યુનિટની નવી કિંમત જુઓ.',
    small='દરેક ભાગ ટ્રસ્ટમાં જે સ્વરૂપમાં હતો તે જ રાખે છે (આવકવેરા કાયદો, 2025ની કલમ 223(1)). કરપાત્ર ભાગ અન્ય સ્રોતોમાંથી આવક છે, તમારા સ્લેબના દરે; વધારાનો ટેક્સ એટલે તેમની સાથે અને તેમના વગર વર્ષના ટેક્સનો તફાવત, સેસ સાથે. નિવાસી માટે, 2026-27ના દરે.' + " " + SHORT,
    secs=[
        ('ગણતરી કેવી રીતે થાય છે', [
            'પેઆઉટનો દરેક ભાગ ટ્રસ્ટમાં જે સ્વરૂપમાં હતો તે જ રાખે છે (આવકવેરા કાયદો, 2025ની કલમ 223(1)). ટ્રસ્ટને તેની પ્રોજેક્ટ કંપનીઓ પાસેથી મળેલું વ્યાજ, REITને સીધી માલિકીની મિલકતમાંથી મળતું ભાડું, અને કલમ 200નો ઓછો દર પસંદ કરનાર કંપનીનું ડિવિડન્ડ તમારા સ્લેબના દરે કરપાત્ર છે. બાકીનું મુક્ત છે (Schedule V, Sl. 5).',
            'દેવું કે મૂડીની પરત ચુકવણી શરૂઆતમાં આવક નથી: તે દરેક યુનિટની તમારી કિંમતમાંથી બાદ થાય છે (કલમ 72(4)). યુનિટ બહાર પડ્યું ત્યારથી તેના પર પરત ચુકવણી ઇશ્યૂ કિંમત વટાવે, ત્યારે ઉપરનો ભાગ કરપાત્ર બને છે: કલમ 92(2)(k)ની નિર્દિષ્ટ રકમ A − B − C.',
            'ટ્રસ્ટ નિવાસીના વ્યાજ, ભાડા અને કરપાત્ર ડિવિડન્ડ પર {T}% TDS કાપે છે (કલમ 393(1), Table Sl. 4(ii)). વધારાનો ટેક્સ એટલે કરપાત્ર ભાગ સાથે અને વગર વર્ષના તમારા ટેક્સનો તફાવત.'.format(**_F),
        ]),
        ('આ તપાસી લો', [
            'ટ્રસ્ટના સ્ટેટમેન્ટ (Form 77) કે તમારા AISનું વિભાજન વાપરો; આ પાનું તેના પર ફક્ત નિયમો લાગુ કરે છે. બહાર પડ્યા પછી દરેક યુનિટ પર થયેલી પરત ચુકવણી ખબર ન હોય તો ટ્રસ્ટને પૂછો.',
            'જે પરત પર ટેક્સ નથી લાગ્યો તે તમારી કિંમત કરતાં વધુ હોય તો આ પાનું શૂન્ય બતાવે છે; બાકીનું શું થાય તે અહીં નક્કી નથી. આ પાનું નિવાસીઓ માટે છે; બિનનિવાસીને બીજા દર લાગે છે.',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'આ વર્ષના પેઆઉટ, તમારાં બધાં યુનિટ પર',
    'Interest':
        'વ્યાજ',
    'From the trust’s statement (Form 77) or your AIS':
        'ટ્રસ્ટના સ્ટેટમેન્ટ (Form 77) કે તમારા AISમાંથી',
    'Dividend':
        'ડિવિડન્ડ',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ડિવિડન્ડ આપતી કંપનીએ કલમ 200નો ઓછો ટેક્સ દર પસંદ કર્યો છે?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ડિવિડન્ડ કરપાત્ર છે કે મુક્ત, તે ટ્રસ્ટના સ્ટેટમેન્ટમાં લખેલું હોય છે',
    'Rent':
        'ભાડું',
    'REIT only: rent from property the trust owns directly':
        'ફક્ત REIT: ટ્રસ્ટની સીધી માલિકીની મિલકતનું ભાડું',
    'Other income, exempt':
        'બીજી આવક, મુક્ત',
    'Income the trust has already paid tax on':
        'જે આવક પર ટ્રસ્ટે પહેલેથી ટેક્સ ભર્યો છે',
    'Repayment of debt or capital':
        'દેવું કે મૂડીની પરત ચુકવણી',
    'Also called return of capital or capital reduction':
        'તેને મૂડી પરત (return of capital) કે મૂડી ઘટાડો પણ કહે છે',
    'Your units':
        'તમારાં યુનિટ',
    'Number of units':
        'યુનિટની સંખ્યા',
    'Issue price per unit':
        'દરેક યુનિટની ઇશ્યૂ કિંમત',
    'The price at which the trust first issued the unit (in the offer document)':
        'જે કિંમતે ટ્રસ્ટે યુનિટ પહેલી વાર બહાર પાડ્યું (ઓફર દસ્તાવેજમાં)',
    'Repaid per unit in earlier years':
        'અગાઉનાં વર્ષોમાં દરેક યુનિટ પર પરત',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'યુનિટ બહાર પડ્યું ત્યારથી દરેક યુનિટ પર દેવું કે મૂડીની પરત ચુકવણી, તમને કે અગાઉના ધારકોને',
    'Taxed per unit in earlier years':
        'અગાઉનાં વર્ષોમાં દરેક યુનિટ પર ટેક્સ લાગેલી રકમ',
    'Specified sum on each unit already taxed in an earlier year':
        'દરેક યુનિટની નિર્દિષ્ટ રકમ (specified sum) જેના પર અગાઉના વર્ષે ટેક્સ લાગી ગયો',
    'Your cost per unit now':
        'હાલ દરેક યુનિટની તમારી કિંમત',
    'What you paid, less repayments already taken off it':
        'તમે જે ચૂકવ્યું, તેમાંથી પહેલેથી બાદ થયેલી પરત ચુકવણી બાદ કરીને',
    'Your other income':
        'તમારી બીજી આવક',
    'Other income for the year, after deductions':
        'વર્ષની બીજી આવક, કપાત પછી',
    'Salary after the standard deduction, interest and the rest':
        'સ્ટાન્ડર્ડ ડિડક્શન પછીનો પગાર, વ્યાજ અને બાકીનું',
    'Your payout, part by part':
        'તમારો પેઆઉટ, ભાગ પ્રમાણે',
    'Enter the parts of your payout from the trust’s statement.':
        'ટ્રસ્ટના સ્ટેટમેન્ટમાંથી તમારા પેઆઉટના ભાગ દાખલ કરો.',
    'Tax on dividends from companies':
        'કંપનીઓના ડિવિડન્ડ પર ટેક્સ',
    'Short-term or long-term gain when you sell':
        'વેચાણ પર નફો ટૂંકા ગાળાનો કે લાંબા ગાળાનો',
    'The rules did not load. Reload the page.':
        'નિયમો લોડ ન થયા. પાનું ફરી ખોલો.',
    'The amount can’t be below zero.':
        'રકમ શૂન્યથી ઓછી ન હોઈ શકે.',
    'Enter the number of units you hold.':
        'તમારી પાસે કેટલાં યુનિટ છે તે દાખલ કરો.',
    'Enter the issue price per unit.':
        'દરેક યુનિટની ઇશ્યૂ કિંમત દાખલ કરો.',
    'Dividend, taxable':
        'ડિવિડન્ડ, કરપાત્ર',
    'Dividend, exempt':
        'ડિવિડન્ડ, મુક્ત',
    'Repayment taxed as specified sum':
        'નિર્દિષ્ટ રકમ (specified sum) તરીકે કરપાત્ર પરત',
    'Repayment that cuts your cost':
        'તમારી કિંમત ઘટાડતી પરત',
    'Taxable in your hands':
        'તમારા હાથમાં કરપાત્ર',
    'Exempt':
        'મુક્ત',
    'TDS by the trust':
        'ટ્રસ્ટે કાપેલો TDS',
    'Extra tax, new regime':
        'વધારાનો ટેક્સ, નવી વ્યવસ્થા',
    'Extra tax, old regime':
        'વધારાનો ટેક્સ, જૂની વ્યવસ્થા',
    'Repaid per unit, earlier years and this year (A)':
        'દરેક યુનિટ પર પરત, અગાઉનાં વર્ષો અને આ વર્ષ (A)',
    'Issue price per unit (B)':
        'દરેક યુનિટની ઇશ્યૂ કિંમત (B)',
    'Taxed per unit in earlier years (C)':
        'અગાઉનાં વર્ષોમાં દરેક યુનિટ પર ટેક્સ લાગેલી રકમ (C)',
    'Specified sum per unit (A − B − C)':
        'દરેક યુનિટની નિર્દિષ્ટ રકમ (A − B − C)',
    'Cost per unit, before':
        'દરેક યુનિટની કિંમત, પહેલાં',
    'Cost per unit, after':
        'દરેક યુનિટની કિંમત, પછી',
    'Tax for the year':
        'વર્ષનો ટેક્સ',
    'Without the payout':
        'પેઆઉટ વગર',
    'With the payout':
        'પેઆઉટ સાથે',
    'Extra tax':
        'વધારાનો ટેક્સ',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'જે પરત પર ટેક્સ નથી લાગ્યો તે તમારી કિંમત કરતાં વધુ છે, એટલે નવી કિંમત શૂન્ય બતાવી છે. બાકીનું શું થાય તે આ સાઇટ પર નક્કી નથી.',
    'Enter your cost per unit to see the new cost.':
        'નવી કિંમત જોવા દરેક યુનિટની તમારી કિંમત દાખલ કરો.',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'કંપનીએ કલમ 200 પસંદ નથી કરી એટલે ડિવિડન્ડ મુક્ત છે. તેના પર TDS કપાતો નથી.',
    'The dividend is taxed because the company chose section 200.':
        'કંપનીએ કલમ 200 પસંદ કરી છે એટલે ડિવિડન્ડ પર ટેક્સ લાગે છે.',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'દરેક યુનિટ પર પરત હજુ તેની ઇશ્યૂ કિંમતની અંદર છે, એટલે આ વર્ષની પરત પર ટેક્સ નથી. તે તમારી કિંમતમાંથી બાદ થાય છે.',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'દરેક યુનિટ પર પરત તેની ઇશ્યૂ કિંમત વટાવી ગઈ છે. તેનાથી ઉપરનો ભાગ અન્ય સ્રોતોમાંથી આવક તરીકે કરપાત્ર છે (કલમ 92(2)(k)); કાયદાના TDS કોષ્ટકમાં તેની કોઈ હરોળ નથી.',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'તમારા હાથમાં કરપાત્ર: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'મુક્ત: $1. તમારી કિંમત ઘટે: $2.'),
    (r"^Exempt: " + A + r"\.$",
     'મુક્ત: $1.'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'વ્યાજ, ભાડું અને કરપાત્ર ડિવિડન્ડ પર $1 TDS (કલમ 393(1), Table Sl. 4(ii)), નિવાસી માટે. તે તમારા રિટર્નમાં ક્લેમ કરો.'),
]
