"""Gujarati page gu/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='લૉક-ઇન તોડવા પર ટેક્સ',
    title='વહેલું વેચ્યું કે બંધ કર્યું? લૉક-ઇન તોડવા પર ટેક્સ (Schedule XV), ગુજરાતીમાં' + " | " + C.SITE_NAME,
    desc='ઘર {H} વર્ષમાં વેચ્યું, પૉલિસી બંધ કરી, SCSS કે પોસ્ટની થાપણ વહેલી તોડી? આવકમાં ફરી ઉમેરાતી કપાત, વધારાનો ટેક્સ અને સલામત તારીખ જુઓ.'.format(**_F),
    blurb='ઘર, પૉલિસી કે થાપણ વહેલી તોડી? કેટલું ફરી ટેક્સમાં આવે, વધારાનો ટેક્સ અને સલામત તારીખ જુઓ.',
    h1='વહેલું વેચ્યું કે બંધ કર્યું? શું ફરી ટેક્સમાં આવે',
    lede='જૂની વ્યવસ્થાની કેટલીક ટેક્સ બચત શરતો સાથે આવે છે: ઘર બહુ વહેલું વેચો, પૉલિસી બંધ કરો કે થાપણ તોડો, તો લીધેલી કપાત આવક બનીને પાછી આવે. તમે શું કર્યું તે પસંદ કરો, તારીખો અને રકમ ભરો, અને જુઓ કેટલું ફરી ઉમેરાય, દરેક વ્યવસ્થામાં વધારાનો ટેક્સ અને કઈ તારીખથી તે સલામત થાત.',
    small='કપાત કે મુક્તિ એ ટેક્સ વર્ષની આવક બનીને પાછી આવે જે વર્ષે તમે વેચ્યું, બંધ કર્યું કે પૈસા ઉપાડ્યા (Schedule XV, ફકરા 4 અને 5; કલમ 82 અને 86). વધારાનો ટેક્સ એટલે તે વર્ષે આ રકમ સાથે અને વગર તમારા ટેક્સનો ફરક, રિબેટ, સરચાર્જ અને સેસ સહિત.' + " " + SHORT,
    secs=[
        ('ગણતરી કેવી રીતે થાય', [
            'જે પાછું આવે તે એ ટેક્સ વર્ષની આવક છે જે વર્ષે તમે વેચ્યું, બંધ કર્યું કે પૈસા ઉપાડ્યા (આવકવેરા અધિનિયમ, 2025 ની Schedule XV, ફકરા 4 અને 5). કબજો મળ્યાના ટેક્સ વર્ષના અંતથી {H} વર્ષ પૂરાં થાય તે પહેલાં ઘર વેચો, તો તેના પર લીધેલી કલમ 123 (જૂની 80C) ની દરેક કપાત પાછી આવે.'.format(**_F),
            'જીવન વીમા પૉલિસી: શરૂઆતથી {L} વર્ષમાં બંધ (એક જ પ્રીમિયમ) કે {L} વર્ષનાં પ્રીમિયમ ભર્યા પહેલાં. UTI કે LIC Mutual Fund નો ULIP: {U} વર્ષના ફાળા પહેલાં. માન્ય eligible issue ના શેર: {S} વર્ષમાં વેચ્યા. SCSS કે પાંચ વર્ષની પોસ્ટ થાપણ: {D} વર્ષ પહેલાં ઉપાડેલી રકમ પર ટેક્સ, અગાઉ ટેક્સ લાગેલું વ્યાજ બાદ કરીને. વીમા કંપનીની પેન્શન યોજના (જૂની 80CCC): જે મળે તે બધા પર ટેક્સ.'.format(**_F),
            'કલમ 82 કે 86 ની મુક્તિથી લીધેલું નવું ઘર {G} વર્ષમાં વેચ્યું: મુક્તિ મૂડી લાભ બનીને પાછી આવે. વધારાનો ટેક્સ એટલે દરેક વ્યવસ્થામાં આ રકમ સાથે અને વગર તમારા ટેક્સનો ફરક.'.format(**_F),
        ]),
        ('આટલું ધ્યાન રાખો', [
            'આ કપાત માત્ર જૂની વ્યવસ્થામાં મળે છે (કલમ 202(2)). તમે ક્યારેય કપાત ન લીધી હોય તો કશું પાછું ન આવે. નવી વ્યવસ્થામાં આ રકમ બાકાત રહે એવું અધિનિયમ કહેતો નથી, તેથી બંને વ્યવસ્થા બતાવી છે.',
            'વીમા કંપનીનો ULIP, Schedule XV માં જીવન વીમા પૉલિસી છે, તેથી લખાણ {L} વર્ષના નિયમ તરફ ઇશારો કરે છે; તમારી વીમા કંપની કે ટેક્સ સલાહકારને પૂછી લો.'.format(**_F),
            'ઘર વેચવાથી હોમ લોનનું વ્યાજ પાછું લેવાતું નથી. 2026-27 પહેલાંના ટેક્સ વર્ષ માટે આ જ નિયમો આવકવેરા અધિનિયમ, 1961 માં હતા.',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'તમે શું વેચ્યું, બંધ કર્યું કે ઉપાડ્યું',
    'What was it?':
        'તે શું હતું?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'હોમ લોનથી લીધેલું ઘર (મુદ્દલ કે સ્ટેમ્પ ડ્યૂટીની કપાત લીધી)',
    'Life insurance policy, regular premiums':
        'જીવન વીમા પૉલિસી, નિયમિત પ્રીમિયમ',
    'Life insurance policy, single premium':
        'જીવન વીમા પૉલિસી, એક જ પ્રીમિયમ',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 યોજના) કે LIC Mutual Fund નો ULIP',
    'Shares or debentures of an approved eligible issue':
        'માન્ય eligible issue ના શેર કે ડિબેન્ચર',
    'Senior Citizens’ Savings Scheme deposit':
        'વરિષ્ઠ નાગરિક બચત યોજના (SCSS) ની થાપણ',
    'Five-year post office time deposit':
        'પાંચ વર્ષની પોસ્ટ મુદતી થાપણ',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC કે બીજી વીમા કંપનીની પેન્શન યોજના (જૂની 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'ઘરના વેચાણ પર ટેક્સ બચાવવા લીધેલું નવું ઘર (કલમ 82)',
    'New house bought to save tax on another sale (section 86)':
        'બીજા વેચાણ પર ટેક્સ બચાવવા લીધેલું નવું ઘર (કલમ 86)',
    'Start date':
        'શરૂઆતની તારીખ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'ઘર: જે દિવસે કબજો મળ્યો. પૉલિસી, યોજના કે થાપણ: જે દિવસે શરૂ થઈ. શેર: જે દિવસે રજિસ્ટરમાં તમારું નામ ચડ્યું. નવું ઘર: જે દિવસે ખરીદ્યું કે બંધાઈને પૂરું થયું.',
    'Date you sold, stopped or withdrew':
        'વેચ્યા, બંધ કર્યા કે ઉપાડ્યાની તારીખ',
    'Leave it blank to see what happens if you do it today.':
        'ખાલી રાખો તો દેખાશે કે આજે કરો તો શું થાય.',
    'Years of premiums paid':
        'કેટલાં વર્ષનાં પ્રીમિયમ ભર્યાં',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'નિયમિત પ્રીમિયમવાળી જીવન વીમા પૉલિસી કે ULIP: તમે કેટલાં વર્ષનાં પ્રીમિયમ ભર્યાં છે',
    'The money':
        'રકમ',
    'Deduction or exemption you claimed on it':
        'તેના પર લીધેલી કપાત કે મુક્તિ',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'ઘર, પૉલિસી, ULIP કે શેર: વર્ષો દરમિયાન કલમ 123 (જૂની 80C) હેઠળ લીધેલી કુલ કપાત. નવું ઘર: જે મૂડી લાભ પર ટેક્સ ન ભર્યો તે.',
    'Amount you received or withdrew':
        'મળેલી કે ઉપાડેલી રકમ',
    'Deposit or pension plan: what you got, interest included':
        'થાપણ કે પેન્શન યોજના: જે મળ્યું, વ્યાજ સહિત',
    'Interest already taxed in earlier years':
        'અગાઉનાં વર્ષોમાં ટેક્સ લાગેલું વ્યાજ',
    'Deposit: interest you showed in earlier returns':
        'થાપણ: અગાઉના રિટર્નમાં બતાવેલું વ્યાજ',
    'Did you claim the deduction on what you put in?':
        'ભરેલી રકમ પર તમે કપાત લીધી હતી?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'થાપણ કે પેન્શન યોજના: જૂની વ્યવસ્થામાં કલમ 123 (જૂની 80C કે 80CCC) ની કપાત',
    'Your other income that year':
        'તે વર્ષે તમારી બીજી આવક',
    'What is taxed back':
        'શું ફરી ટેક્સમાં આવે',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'તમે શું વેચ્યું, બંધ કર્યું કે ઉપાડ્યું તે પસંદ કરો, અને તેની શરૂઆતની તારીખ ભરો.',
    'When each tax saver unlocks':
        'દરેક ટેક્સ બચત ક્યારે છૂટી થાય',
    'SCSS interest and tax':
        'SCSS નું વ્યાજ અને ટેક્સ',
    'The rules did not load. Reload the page.':
        'નિયમો લોડ ન થયા. પાનું ફરી ખોલો.',
    'Enter the start date.':
        'શરૂઆતની તારીખ ભરો.',
    'The date you sold, stopped or withdrew is before the start date.':
        'વેચ્યા, બંધ કર્યા કે ઉપાડ્યાની તારીખ શરૂઆતની તારીખ પહેલાંની છે.',
    'Enter the deduction or exemption you claimed on it.':
        'તેના પર લીધેલી કપાત કે મુક્તિ ભરો.',
    'Enter the amount you received or withdrew.':
        'મળેલી કે ઉપાડેલી રકમ ભરો.',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'વેચાણ કે ઉપાડની તારીખ ભરી નથી, તેથી આજની તારીખ લીધી છે.',
    'Amount you received':
        'મળેલી રકમ',
    'Less interest already taxed':
        'બાદ: અગાઉ ટેક્સ લાગેલું વ્યાજ',
    'Deduction or exemption you claimed':
        'લીધેલી કપાત કે મુક્તિ',
    'Safe date':
        'સલામત તારીખ',
    'Safe after':
        'સલામત, આ પછી',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'આ યોજનાની કોઈ સલામત તારીખ નથી: તેમાંથી જે મળે, સરેન્ડર પર કે પેન્શન તરીકે, તેના પર મળ્યાના વર્ષે જ ટેક્સ લાગે.',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'કશું ફરી ટેક્સમાં નથી આવતું: ભરેલી રકમ પર તમે કોઈ કપાત લીધી નથી.',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'કશું ફરી ટેક્સમાં નથી આવતું: અગાઉ ટેક્સ લાગેલું વ્યાજ આ રકમ જેટલું કે વધુ છે.',
    'Nothing is taxed back: you are past the safe date.':
        'કશું ફરી ટેક્સમાં નથી આવતું: તમે સલામત તારીખ વટાવી ચૂક્યા છો.',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'વ્યાજ પર દર વર્ષની જેમ ટેક્સ લાગે; માત્ર મુદત પહેલાંના ઉપાડ પર આ રીતે ટેક્સ લાગે.',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'માત્ર મુદ્દલ અને સ્ટેમ્પ ડ્યૂટી તથા નોંધણી, જેના પર તમે કલમ 123 (જૂની 80C) હેઠળ કપાત લીધી, પાછાં આવે. હોમ લોનનું વ્યાજ પાછું ન આવે.',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'આ નિયમ UTI અને LIC Mutual Fund ની યોજનાઓ માટે લખાયો છે. વીમા કંપનીનો ULIP અધિનિયમમાં જીવન વીમા પૉલિસી છે: તમારી યોજનાને કયો નિયમ લાગે તે ચકાસો.',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'ત્રણ વર્ષ એ દિવસથી ગણાય જે દિવસે સભ્યો કે ડિબેન્ચર-ધારકોના રજિસ્ટરમાં તમારું નામ ચડ્યું.',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'થાપણદારના મૃત્યુ પર નોમિની કે કાનૂની વારસને મળેલી રકમ પર આ રીતે ટેક્સ ન લાગે, અગાઉ ટેક્સ ન લાગેલા વ્યાજ સિવાય.',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'કલમ 82 મુક્તિની રકમ નવા ઘરની કિંમતમાંથી બાદ કરે છે, તેથી તેના પર તમારો લાભ એટલો વધે. ખોટમાં વેચો તો ખોટ એટલી ઘટે.',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'અધિનિયમ આને એ વર્ષની આવક ગણે છે જે વર્ષે તમે વેચ્યું, બંધ કર્યું કે ઉપાડ્યું. નવી વ્યવસ્થામાં તે બાકાત રહે એવું તે કહેતો નથી, તેથી બંને વ્યવસ્થા બતાવી છે.',
    'Added to your capital gains':
        'તમારા મૂડી લાભમાં ઉમેરાયું',
    'Added back to your income':
        'તમારી આવકમાં ફરી ઉમેરાયું',
    'Without it':
        'તેના વગર',
    'With it':
        'તેની સાથે',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 વર્ષનાં પ્રીમિયમ'),
    (r"^Safe from " + D + r"\.$",
     '$1 થી સલામત.'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 વર્ષનાં પ્રીમિયમ ભર્યા પછી સલામત. અત્યાર સુધી ભરેલાં વર્ષ: $2.'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'તમારા મૂડી લાભમાં ઉમેરાયું: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'તમારી આવકમાં ફરી ઉમેરાયું: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'ટેક્સ વર્ષ $1. વધારાનો ટેક્સ: નવી વ્યવસ્થામાં $2, જૂની વ્યવસ્થામાં $3.'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'તમે નવું ઘર $1 મહિના કે ઓછું રાખ્યું, તેથી લાભ ટૂંકા ગાળાનો છે અને તેના પર સ્લેબ દરે ટેક્સ લાગે.'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'તમે નવું ઘર $1 મહિનાથી વધુ રાખ્યું, તેથી લાભ લાંબા ગાળાનો છે, $2 દરે ટેક્સ.'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'કલમ 86(7) મુક્તિની રકમ પર નવું ઘર વેચ્યાના વર્ષના લાંબા ગાળાના મૂડી લાભ તરીકે $1 દરે ટેક્સ લગાવે છે.'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'ટેક્સની ગણતરી $1 ના દરે; ટેક્સ વર્ષ $2 ના દર આ સાઇટ પર નથી.'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 પહેલાંના ટેક્સ વર્ષ માટે આ જ નિયમો આવકવેરા અધિનિયમ, $2 માં હતા.'),
    (r"^Safe date: " + D + r"$",
     'સલામત તારીખ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'સલામત, આ પછી: $1 વર્ષનાં પ્રીમિયમ'),
]
