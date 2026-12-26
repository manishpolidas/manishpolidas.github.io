"""gu page gu/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27નું રિટર્ન: રસ્તા, ફી અને વ્યાજ',
    title='2026-27નું રિટર્ન રહી ગયું કે ખોટું? રસ્તા, ફી અને વ્યાજ' + " | " + C.SITE_NAME,
    desc='2026-27નું રિટર્ન રહી ગયું કે ખોટું છે? કોઈ તારીખે જુઓ: છેલ્લી તારીખ, મોડા, સુધારેલા અને અપડેટેડ રિટર્નનો સમય, લેટ ફી અને વ્યાજ.',
    blurb='2026-27નું રિટર્ન ભરવાનું રહી ગયું કે તેમાં ભૂલ મળી? એપ્રિલ 2027થી કોઈ તારીખે ખુલ્લા રસ્તા: મોડું, સુધારેલું કે અપડેટેડ રિટર્ન, ફી અને વ્યાજ.',
    h1='2026-27નું રિટર્ન રહી ગયું કે ખોટું? તમારા રસ્તા, ફી અને વ્યાજ',
    lede='કર વર્ષ 2026-27 આવકવેરા અધિનિયમ, 2025 હેઠળનું પહેલું વર્ષ છે, અને તેનું રિટર્ન એપ્રિલ 2027થી ભરી શકાશે. તમારી આવક કયા પ્રકારની છે, રિટર્ન ભર્યું છે કે નહીં, અને તેમાં ફેરફાર જોઈએ છે કે નહીં તે કહો. તે તારીખે ખુલ્લો રસ્તો, તેની છેલ્લી તારીખ, ફી અને ન ભરેલા ટેક્સ પર વ્યાજ દેખાશે.',
    small='માત્ર કર વર્ષ 2026-27 અને સામાન્ય કેસ માટે: જે વર્ષનું આકારણી (assessment), તપાસ કે સર્વે ચાલે છે તે નહીં, અને ટ્રાન્સફર પ્રાઇસિંગ રિપોર્ટવાળો કેસ નહીં. ' + SHORT,
    secs=[
        ('2026-27ના રસ્તા અને તારીખો', [
            'મૂળ રિટર્ન (કલમ 263(1)): 31 જુલાઈ 2027 સુધી; ઓડિટ વિનાની ધંધાની આવક હોય તો 31 ઑગસ્ટ 2027, ઓડિટ હોય તો 31 ઑક્ટોબર 2027. કોઈ ફી નહીં.',
            'મોડું રિટર્ન (કલમ 263(4)): 31 ડિસેમ્બર 2027 સુધી, એટલે કે કર વર્ષ પૂરું થયાના નવ મહિનામાં. લેટ ફી: કુલ આવક ₹5 લાખ સુધી હોય તો ₹1,000, તેથી વધુ હોય તો ₹5,000 (કલમ 428(a)), સાથે ન ભરેલા ટેક્સ પર મહિને 1% વ્યાજ (કલમ 423).',
            'સુધારેલું રિટર્ન (કલમ 263(5), નાણા અધિનિયમ, 2026થી બદલાયેલી): 31 માર્ચ 2028 સુધી, એટલે કે કર વર્ષ પૂરું થયાના બાર મહિનામાં. 31 ડિસેમ્બર 2027 પછી એ જ ફી લાગે છે (કલમ 428(b)).',
            'અપડેટેડ રિટર્ન (કલમ 263(6)): 31 માર્ચ 2032 સુધી, પછીના નાણાકીય વર્ષના અંતથી 48 મહિના, ટેક્સ અને વ્યાજના 25%થી 70% વધારાના ટેક્સ સાથે.',
        ]),
        ('કેવી રીતે વાપરવું', [
            'તમારી આવકનો પ્રકાર પસંદ કરો, રિટર્ન ભર્યું છે કે નહીં અને તેમાં ફેરફાર જોઈએ છે કે નહીં તે કહો.',
            'ઇચ્છો તો કુલ આવક અને ન ભરેલો ટેક્સ આપો: આવકથી ફી નક્કી થાય છે, બાકી ટેક્સથી વ્યાજ.',
            'તારીખ ખાલી રાખો તો ભારતની આજની તારીખ લેવાય છે; 31 માર્ચ 2027 પછીની કોઈ તારીખ પસંદ કરીને જુઓ કે ત્યારે શું ખુલ્લું હશે.',
        ]),
        ('ધ્યાન રાખો', [
            '2026-27નું રિટર્ન કર વર્ષ પૂરું થયા (31 માર્ચ 2027) પછી જ ભરી શકાય. 25 ડિસેમ્બર 2026 સુધી પોર્ટલ પર 2026-27નાં ફોર્મ આવ્યાં ન હતાં: ભરતાં પહેલાં તારીખો અને ફી ત્યાં ચકાસી લો.',
            'આ તારીખો અને રકમો અધિનિયમ અમારી સમજ પ્રમાણે વાંચીને આપી છે. કોઈ પણ રિટર્ન 30 દિવસમાં ઈ-વેરિફાય થાય તો જ ગણાય છે.',
            'આ પાનું કશું ભરતું નથી, વિલંબ માફીનો નિર્ણય કરતું નથી, અને 30 નવેમ્બરના ટ્રાન્સફર પ્રાઇસિંગ કેસ જોતું નથી.',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'તમારું 2026-27નું રિટર્ન',
    'Your income':
        'તમારી આવક',
    'Salary, pension or other income':
        'પગાર, પેન્શન કે બીજી આવક',
    'Business, no audit':
        'ધંધો, ઓડિટ નહીં',
    'Accounts audited':
        'હિસાબોનું ઓડિટ થાય છે',
    'Filed your 2026-27 return?':
        '2026-27નું રિટર્ન ભર્યું છે?',
    'Not yet':
        'હજી નહીં',
    'If filed: need to change something?':
        'ભર્યું હોય તો: કંઈ બદલવું છે?',
    'Correct a mistake or add income':
        'ભૂલ સુધારવી છે કે આવક ઉમેરવી છે',
    'Fee and interest':
        'ફી અને વ્યાજ',
    'Total income for 2026-27':
        '2026-27ની કુલ આવક',
    'Tax unpaid at the due date':
        'છેલ્લી તારીખે ન ભરેલો ટેક્સ',
    'Your tax less TDS and advance tax':
        'તમારો ટેક્સ, TDS અને એડવાન્સ ટેક્સ બાદ કરીને',
    'Check another date':
        'બીજી તારીખ તપાસો',
    'Blank is today; pick a date to plan ahead':
        'ખાલી રાખો તો આજની તારીખ; આગળના આયોજન માટે તારીખ પસંદ કરો',
    'Your routes':
        'તમારા રસ્તા',
    'Choose whether you filed your 2026-27 return.':
        'તમે 2026-27નું રિટર્ન ભર્યું છે કે નહીં તે પસંદ કરો.',
    'Work out the late fee and interest':
        'લેટ ફી અને વ્યાજ ગણો',
    'Work out the tax on an updated return':
        'અપડેટેડ રિટર્ન પર ટેક્સ ગણો',
    '1 day left':
        '1 દિવસ બાકી',
    'today is the last day':
        'આજે છેલ્લો દિવસ છે',
    'Every window for 2026-27 has closed.':
        '2026-27ના બધા રસ્તા બંધ થઈ ગયા છે.',
    'Enter the tax unpaid at the due date to see the interest.':
        'વ્યાજ જોવા માટે છેલ્લી તારીખે ન ભરેલો ટેક્સ આપો.',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'અપડેટેડ રિટર્ન માત્ર આવક કે ટેક્સ ઉમેરી શકે છે. જે ભૂલથી તમારો ટેક્સ ઘટે, તે આ રીતે સુધારી શકાતી નથી.',
    'Route':
        'રસ્તો',
    'On this date':
        'આ તારીખે',
    'Cost':
        'ખર્ચ',
    'Original return':
        'મૂળ રિટર્ન',
    'Belated return (not filed)':
        'મોડું રિટર્ન (ભર્યું નથી)',
    'Revised return (filed)':
        'સુધારેલું રિટર્ન (ભરેલું)',
    'Updated return':
        'અપડેટેડ રિટર્ન',
    'No fee':
        'કોઈ ફી નહીં',
    'Fee by income':
        'આવક પ્રમાણે ફી',
    'Fee by income, plus interest':
        'આવક પ્રમાણે ફી, સાથે વ્યાજ',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'આનાથી નક્કી થાય છે કે ફી $1 થશે કે $2'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 સુધીની આવક પર $1 અને તેથી વધુ પર $3 (રિટર્ન ભરવું ફરજિયાત ન હોય તો કોઈ ફી નહીં)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 સુધીની આવક પર $1 અને તેથી વધુ પર $3'),
    ('^(\\d+) days left$',
     '$1 દિવસ બાકી'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'કંઈ ભરવાનું નથી: $1તમારું રિટર્ન જેમ છે તેમ રહેશે$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27ના બધા રસ્તા બંધ થઈ ગયા છે: $1ચાર્ટર્ડ એકાઉન્ટન્ટ સાથે વાત કરો$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'કર વર્ષ 2026-27 $1ના રોજ પૂરું થાય છે: $2તમારું રિટર્ન $3 સુધીમાં ભરવાનું છે$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'તમારું રિટર્ન $1 સુધીમાં ભરવાનું છે: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'મોડું રિટર્ન $1 સુધી ખુલ્લું છે: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'મોડા રિટર્નનો સમય $1ના રોજ પૂરો થયો: $2અપડેટેડ રિટર્ન કે વિલંબ માફી$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'તમારું રિટર્ન સુધારો: $1$2 સુધી ખુલ્લું$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'સુધારાનો સમય $1ના રોજ પૂરો થયો: $2અપડેટેડ રિટર્ન$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27નું રિટર્ન કર વર્ષ પૂરું થયા પછી જ, ઈ-ફાઇલિંગ પોર્ટલ પર તેનાં ફોર્મ આવે ત્યારે ભરી શકાય. $1 સુધીમાં ભરો તો લેટ ફી નહીં અને મોડું ભરવાનું વ્યાજ પણ નહીં.'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 સુધીમાં ભરો તો લેટ ફી નહીં અને મોડું ભરવાનું વ્યાજ પણ નહીં.'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'છેલ્લી તારીખ $1 હતી. હવે ભરેલા રિટર્ન પર $2 લેટ ફી (કલમ 428(a)) લાગે છે, અને છેલ્લી તારીખે ન ભરેલા ટેક્સ પર દર મહિને કે તેના ભાગ માટે $3 વ્યાજ (કલમ 423). $4લેટ ફાઇલિંગ ફી કેલ્ક્યુલેટર$5 જુઓ.'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27નું અપડેટેડ રિટર્ન (કલમ 263(6)) $1 સુધી ખુલ્લું છે. તેમાં ટેક્સ વધવો જોઈએ: તે તમારો ટેક્સ ઘટાડી કે રિફંડ વધારી શકતું નથી, અને વર્ષમાં એક જ હોય છે. $2 સુધીમાં ભરો તો ટેક્સ અને વ્યાજનો $3 વધારાનો ટેક્સ લાગે છે (કલમ 267(5)). $4અપડેટેડ રિટર્ન કેલ્ક્યુલેટર$5 જુઓ.'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'વિલંબ માફી પછી રિટર્ન: રિફંડ લેવું હોય કે નુકસાન આગળ લઈ જવું હોય, અને સાચી મુશ્કેલી હોય, તો તમે વિલંબ માફી (condonation) માગી શકો અને મંજૂરી મળ્યા પછી જ રિટર્ન ભરી શકો. રિટર્ન ફાઇલિંગ માર્ગદર્શિકામાં $1વિલંબ માફી પછી ફાઇલિંગ$2 જુઓ.'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 સુધીમાં સુધારો તો કોઈ ફી નહીં; આ કર વર્ષ પૂરું થયાના નવ મહિનાની તારીખ છે. તે પછી ફી $2 છે (કલમ 428(b)).'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 પછી, એટલે કે કર વર્ષ પૂરું થયાના નવ મહિના પછી, સુધારેલા રિટર્ન પર $2 ફી લાગે છે (કલમ 428(b)).'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'સુધારેલું રિટર્ન તમે ભરેલા રિટર્નની જગ્યા લે છે: આવક, કપાત, TDS ક્રેડિટ કે વિગતો. $1સુધારેલા રિટર્નની તપાસ$2 જુઓ.'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'કોઈ ભૂલ મળે તો સુધારેલું રિટર્ન $1 સુધી ખુલ્લું છે. $2સુધારેલા રિટર્નની તપાસ$3 જુઓ.'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'સુધારાનો સમય $1ના રોજ પૂરો થયો. રહી ગયેલી આવક મળે તો અપડેટેડ રિટર્ન $2 સુધી ખુલ્લું છે.'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'અપડેટેડ રિટર્નનો સમય $1 સુધી હતો. તે પછી પણ વિભાગ ફરી આકારણી કરી શકે છે.'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'તારીખ ચૂકી જાઓ તો મોડું રિટર્ન $1 સુધી ખુલ્લું છે, $2 લેટ ફી (કલમ 428(a)) અને ન ભરેલા ટેક્સ પર મહિને $3 વ્યાજ (કલમ 423) સાથે.'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 બાકી ટેક્સ પર વ્યાજ: $4 સુધી $3 મહિનાનું $2, અને $6ના રોજ ભરો તો $5.'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 સુધી ખુલ્લું (ભરેલા રિટર્ન પછી કદાચ $2ના બીજા દિવસથી જ: પોર્ટલ પર તપાસો)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 સુધી ખુલ્લું'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1થી બંધ'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1ના બીજા દિવસથી'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 ફી, સાથે વ્યાજ'),
    ('^(₹[\\d,]+) fee$',
     '$1 ફી'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 સુધી કોઈ ફી નહીં'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1થી $2 વધારાનો ટેક્સ'),
    ('^(\\d+%) more tax$',
     '$1 વધારાનો ટેક્સ'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1ની તારીખે તપાસ્યું. કોઈ પણ રિટર્ન $2 દિવસમાં ઈ-વેરિફાય કરો, નહીં તો તે ન ભરેલું ગણાય છે. આ માહિતી છે, સલાહ નહીં: જે વર્ષની આકારણી ચાલે છે, તેના માટે ચાર્ટર્ડ એકાઉન્ટન્ટને પૂછો.'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27ના રિટર્ન માટે મારા રસ્તા: $1'),
]
