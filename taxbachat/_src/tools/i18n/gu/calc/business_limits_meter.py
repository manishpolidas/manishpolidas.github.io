"""Gujarati page gu/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ધંધાની મર્યાદાઓનું મીટર',
    title=f'ધંધાની મર્યાદાઓનું મીટર: ઑડિટ, ચોપડા, GST, અંદાજિત ટેક્સ, ગુજરાતીમાં, {Y}' + f" | {C.SITE_NAME}",
    desc='અત્યાર સુધીની અને અપેક્ષિત આવક લખો: અંદાજિત ટેક્સ યોજના, ટેક્સ ઑડિટ, ચોપડા અને GST નોંધણીની મર્યાદા પહેલાં કેટલી જગ્યા બાકી છે.',
    blurb='આ વર્ષે તમારા ધંધાએ કઈ મર્યાદાઓ પાર કરી, અને કેટલી જગ્યા બાકી છે.',
    h1='ધંધાની મર્યાદાઓનું મીટર',
    lede='આ વર્ષે અત્યાર સુધીની આવક અને વર્ષના બાકીના સમયમાં અપેક્ષિત આવક લખો. જુઓ કે અંદાજિત ટેક્સ યોજના, ટેક્સ ઑડિટ, ચોપડા અને GST નોંધણીની મર્યાદા પહેલાં કેટલી જગ્યા બાકી છે, અને કઈ મર્યાદાઓ તમે પાર કરી ચૂક્યા છો.',
    small=f'નિવાસી વ્યક્તિ કે HUF માટે, ટેક્સ વર્ષ {Y}, નવી વ્યવસ્થાની મૂળ છૂટ સાથે. આંકડા ફક્ત ધંધા કે વ્યવસાયના.' + " " + SHORT,
    secs=[('મર્યાદાઓ', [
        'અંદાજિત ટેક્સ યોજના (કલમ 58): ટર્નઓવર ₹2 કરોડ સુધી, કે રોકડ આવકના 5% કે ઓછી હોય તો ₹3 કરોડ; કલમ 62(4)ની યાદીના વ્યવસાય માટે ₹50 લાખ કે ₹75 લાખ.',
        'ટેક્સ ઑડિટ (કલમ 63): ટર્નઓવર ₹1 કરોડથી વધુ, કે રોકડ આવક અને રોકડ ચુકવણી બંને 5% કે ઓછી હોય તો ₹10 કરોડ; વ્યવસાયમાં ₹50 લાખથી વધુ. યોજનાની મર્યાદામાં માનેલો નફો જાહેર કરો તો ઑડિટ નહીં.',
        'ચોપડા (કલમ 62): પાછલાં ત્રણમાંથી કોઈ વર્ષે આવક ₹2,50,000થી કે ટર્નઓવર ₹25 લાખથી વધુ હોય તો; કલમ 62(4)ની યાદીના વ્યવસાય માટે હંમેશાં.',
        'GST નોંધણી: માલ માટે ₹40 લાખથી, સેવા માટે ₹20 લાખથી વધુ ટર્નઓવર, કેટલાંક રાજ્યોમાં ઓછી. પાર થયાના 30 દિવસમાં નોંધણી કરાવો.',
    ]), ('મીટર કેવી રીતે કામ કરે છે', [
        'વર્ષનો તમારો આંકડો = અત્યાર સુધી મળેલી રકમ અને 31 માર્ચ 2027 સુધી અપેક્ષિત રકમ; બાકી જગ્યા એટલે દરેક મર્યાદા સુધીનું અંતર.',
        'મૂળ છૂટથી વધુ આવક સાથે માનેલા નફાથી ઓછું જાહેર કરો તો આ જ વર્ષે ચોપડા અને ઑડિટ જોઈએ (કલમ 58(3) અને 62(2)(c)).',
        'આ માહિતી છે, સલાહ નથી. નિયમો એ જ છે જે ટેક્સ ઑડિટ, ચોપડા અને GST નોંધણી ચેકરમાં છે.',
    ])])

W = {}

E = {
    'Your business':
        'તમારો ધંધો',
    'Your work':
        'તમારું કામ',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'કલમ 62(4)ની યાદી: કાયદો, તબીબી, ઇજનેરી, સ્થાપત્ય, એકાઉન્ટન્સી, ટેકનિકલ સલાહ, ઇન્ટિરિયર ડેકોરેશન, માહિતી ટેકનોલોજી (IT), કંપની સેક્રેટરી',
    'A business selling goods':
        'માલ વેચતો ધંધો',
    'A business selling services':
        'સેવા આપતો ધંધો',
    'A business selling goods and services':
        'માલ અને સેવા, બંનેનો ધંધો',
    'A profession on the section 62(4) list':
        'કલમ 62(4)ની યાદીનો વ્યવસાય',
    'Another profession or freelancing':
        'બીજો વ્યવસાય કે ફ્રીલાન્સિંગ',
    'Pick your state':
        'તમારું રાજ્ય પસંદ કરો',
    'Your state or union territory':
        'તમારું રાજ્ય કે કેન્દ્રશાસિત પ્રદેશ',
    'For the GST limit, which is lower in some states':
        'GSTની મર્યાદા માટે, જે કેટલાંક રાજ્યોમાં ઓછી છે',
    'Receipts for 2026-27':
        '2026-27ની આવક',
    'Receipts so far':
        'અત્યાર સુધીની આવક',
    'Sales or fees since 1 April 2026':
        '1 એપ્રિલ 2026થી વેચાણ કે ફી',
    'Expected for the rest of the year':
        'વર્ષના બાકીના સમયમાં અપેક્ષિત',
    'Up to 31 March 2027':
        '31 માર્ચ 2027 સુધી',
    'Share received in cash (%)':
        'રોકડમાં મળેલો હિસ્સો (%)',
    'Cash, and cheques or drafts that are not account payee':
        'રોકડ, અને એકાઉન્ટ-પેયી ન હોય તેવા ચેક કે ડ્રાફ્ટ',
    'More than 5% of my payments are in cash':
        'મારી 5%થી વધુ ચુકવણી રોકડમાં થાય છે',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'તો ઑડિટની મર્યાદા ₹10 કરોડ નહીં, ₹1 કરોડ',
    'Profit and other income':
        'નફો અને બીજી આવક',
    'Profit you will declare for the year':
        'વર્ષનો જે નફો તમે જાહેર કરશો',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'ખાલી: માનેલો નફો (6% કે 8%, કે 50%)',
    'Other income':
        'બીજી આવક',
    'Salary after the standard deduction, interest, rent and the rest':
        'સ્ટાન્ડર્ડ ડિડક્શન પછીનો પગાર, વ્યાજ, ભાડું વગેરે',
    'I used the presumptive scheme in any of the last five years':
        'છેલ્લાં પાંચ વર્ષમાંથી કોઈ વર્ષે મેં અંદાજિત ટેક્સ યોજના લીધી હતી',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'હવે ઓછું જાહેર કરો તો ચોપડા અને ઑડિટ જોઈએ (કલમ 58(7) અને (8))',
    'Do you need a tax audit?':
        'શું તમારે ટેક્સ ઑડિટ જોઈએ?',
    'Do you need books of account?':
        'શું તમારે ચોપડા રાખવા પડશે?',
    'Do you need GST registration?':
        'શું તમારે GST નોંધણી જોઈએ?',
    'Presumptive tax':
        'અંદાજિત ટેક્સ',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'માની લીધું છે કે તમે નિવાસી વ્યક્તિ કે HUF છો, આંકડા ફક્ત ધંધા કે વ્યવસાયના છે, અને મૂળ છૂટ નવી વ્યવસ્થાની છે.',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'આ વર્ષે અત્યાર સુધીની આવક અને વર્ષના બાકીના સમયમાં અપેક્ષિત આવક લખો.',
    'Within':
        'મર્યાદાની અંદર',
    'Close: within 10%':
        'નજીક: 10%ની અંદર',
    'Crossed already: out of the scheme':
        'પાર થઈ ગઈ: યોજનાની બહાર',
    'Expected to cross: out of the scheme':
        'પાર થવાની શક્યતા: યોજનાની બહાર',
    'Audit needed':
        'ઑડિટ જરૂરી',
    'Audit probably needed':
        'ઑડિટ કદાચ જરૂરી',
    'Over, but excused while you declare the presumptive profit':
        'પાર, પણ માનેલો નફો જાહેર કરતા રહો ત્યાં સુધી છૂટ',
    'Always needed for a profession on the section 62(4) list':
        'કલમ 62(4)ની યાદીના વ્યવસાય માટે હંમેશાં જરૂરી',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'કદાચ જરૂરી: કાયદો અંદાજિત ટેક્સ યોજનાને સ્પષ્ટ છૂટ આપતો નથી',
    'Crossed: books from 2027-28':
        'પાર: 2027-28થી ચોપડા',
    'Crossed: books probably needed from 2027-28':
        'પાર: 2027-28થી ચોપડા કદાચ જરૂરી',
    'Enter your profit to check':
        'તપાસવા માટે તમારો નફો લખો',
    'Needed: you declare less than the presumptive profit':
        'જરૂરી: તમે માનેલા નફાથી ઓછું જાહેર કરો છો',
    'Crossed already: register within 30 days':
        'પાર થઈ ગઈ: 30 દિવસમાં નોંધણી કરાવો',
    'Expected to cross: register within 30 days of crossing':
        'પાર થવાની શક્યતા: પાર થયાના 30 દિવસમાં નોંધણી કરાવો',
    'Not open to this work':
        'આ કામ માટે ઉપલબ્ધ નથી',
    'Presumptive scheme (section 58)':
        'અંદાજિત ટેક્સ યોજના (કલમ 58)',
    'Tax audit (section 63)':
        'ટેક્સ ઑડિટ (કલમ 63)',
    'Books of account (section 62)':
        'ચોપડા (કલમ 62)',
    'Books: turnover (section 62)':
        'ચોપડા: ટર્નઓવર (કલમ 62)',
    'Books: income (section 62)':
        'ચોપડા: આવક (કલમ 62)',
    'Books this year (section 62(2)(c))':
        'આ વર્ષે ચોપડા (કલમ 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST નોંધણી (CGST અધિનિયમની કલમ 22)',
    '<em>No</em> limit crossed':
        '<em>કોઈ</em> મર્યાદા પાર નથી',
    'Receipts for the year':
        'વર્ષની આવક',
    'Next limit':
        'પછીની મર્યાદા',
    'Room left before it':
        'તે પહેલાં બાકી જગ્યા',
    'Limit':
        'મર્યાદા',
    'Limit amount':
        'મર્યાદાની રકમ',
    'Room left':
        'બાકી જગ્યા',
    'Your figure':
        'તમારો આંકડો',
    'Status':
        'સ્થિતિ',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>બે રીતે વાંચવામાં આવે છે.</b> મૂળ છૂટથી વધુ આવક સાથે માનેલા નફાથી ઓછું જાહેર કરો તો, સીધું વાંચતાં કલમ 58(3) હેઠળ ચોપડા અને ઑડિટ જોઈએ; કેટલાક તેને ફક્ત છેલ્લાં પાંચ વર્ષમાં યોજના લેનારા માટે માને છે. CAને પૂછો.',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>તમારા રાજ્યમાં GSTની મર્યાદા ઓછી છે.</b> અહીં ઓછી રકમ લીધી છે; તમારા રાજ્યની GST કચેરીથી ખાતરી કરો.',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>તમારું રાજ્ય પસંદ કરો.</b> કેટલાંક રાજ્યોમાં GSTની મર્યાદા ઓછી છે; ત્યાં સુધી સામાન્ય મર્યાદા લીધી છે.',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'બાકી જગ્યા = મર્યાદા બાદ આ વર્ષનો આંકડો (અત્યાર સુધીની અને અપેક્ષિત આવક); માઇનસ આંકડાનો અર્થ છે કે તમે મર્યાદા પાર કરી છે.',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'આ વર્ષે ચોપડાની કોઈ મર્યાદા પાર થાય તો આવતાં ત્રણ વર્ષ ચોપડા રાખવા પડે (કલમ 62(2)(a)); માનેલા નફાથી ઓછું જાહેર કરો તો આ જ વર્ષે (કલમ 62(2)(c)).',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST ટર્નઓવરમાં તમારા PAN હેઠળ આખા ભારતનો દરેક પુરવઠો ગણાય છે, છૂટવાળો અને નિકાસ પણ; કેટલાક કિસ્સામાં પહેલા રૂપિયાથી નોંધણી જોઈએ, જેમ કે બીજા રાજ્યમાં માલ વેચવો.',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'એકાઉન્ટ-પેયી ન હોય તેવો ચેક કે ડ્રાફ્ટ રોકડ ગણાય છે (કલમ 58(9) અને 63(5)(b)).',
    'So far plus expected':
        'અત્યાર સુધીની અને અપેક્ષિત',
    'Received in cash':
        'રોકડમાં મળેલું',
    'Presumptive profit':
        'માનેલો નફો',
    '6% of receipts by bank or UPI, 8% of cash':
        'બેંક કે UPIથી મળેલી આવકના 6%, રોકડના 8%',
    'Profit for the year':
        'વર્ષનો નફો',
    'As you entered':
        'તમે લખ્યા પ્રમાણે',
    'Taken as the presumptive profit':
        'માનેલો નફો લીધો',
    'Total income':
        'કુલ આવક',
    'Profit plus other income':
        'નફો અને બીજી આવક',
    'Basic exemption':
        'મૂળ છૂટ',
    'New regime':
        'નવી વ્યવસ્થા',
    'Result':
        'પરિણામ',
    'No limit crossed':
        'કોઈ મર્યાદા પાર નથી',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3માંથી $1$2$4 મર્યાદા પાર'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27ની આવક: $1 (અત્યાર સુધી $2 અને અપેક્ષિત $3), $4 રોકડમાં.'),
    (r"^" + RATE + r" of receipts$",
     'આવકના $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27માં ધંધાની મર્યાદાઓ: $2માંથી $1 પાર.'),
]
