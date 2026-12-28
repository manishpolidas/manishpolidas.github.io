"""Gujarati page gu/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="અંદાજિત ટેક્સ (presumptive tax) કેલ્ક્યુલેટર",
    title=f"અંદાજિત ટેક્સ કેલ્ક્યુલેટર: 44AD, 44ADA, 44AE, ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="નાના ધંધા, વ્યવસાય કે માલવાહક વાહનોની આવક નાખો: 44AD, 44ADA કે 44AEમાં માનેલો નફો, બંને વ્યવસ્થામાં ટેક્સ અને ખરેખરના નફા સાથે સરખામણી.",
    blurb="44AD, 44ADA કે 44AEમાં માનેલો નફો અને બંને વ્યવસ્થામાં ટેક્સ.",
    h1="અંદાજિત ટેક્સ (presumptive tax) કેલ્ક્યુલેટર",
    lede="નાના વેપારીઓ, નક્કી કરેલા વ્યવસાયિકો અને 10 સુધી માલવાહક વાહનોના માલિકો હિસાબી ચોપડા રાખવાને બદલે પોતાની આવકના નક્કી ભાગ પર ટેક્સ "
         "ભરી શકે છે. તમારી આવક નાખો અને જુઓ કે કાયદો કેટલો નફો માને છે, બંને વ્યવસ્થામાં તમારો ટેક્સ કેટલો છે, અને "
         "શું ખરેખરનો નફો જાહેર કરવામાં ઓછો ટેક્સ લાગશે.",
    small=f"એક વ્યક્તિ (individual) માટે, ટેક્સ વર્ષ {Y}ની આવક સાથે. ધંધાનું નુકસાન પગારમાંથી બાદ કર્યું નથી. " + SHORT,
    secs=[("અંદાજિત ટેક્સ કેવી રીતે કામ કરે છે", [
        "ચોપડા પરથી નફો ગણવાને બદલે તમે આવકનો નક્કી ભાગ નફા તરીકે જાહેર કરો છો: ધંધામાં 6% કે 8%, વ્યવસાયમાં 50%, "
        "અથવા દરેક માલવાહક વાહન માટે દર મહિને નક્કી રકમ. ખર્ચ અને ઘસારો (depreciation) પહેલેથી માની લીધેલા છે.",
        "ધંધો: બેંક, UPI કે કાર્ડથી આવેલી રકમના 6% અને બાકી (રોકડ)ના 8%. મર્યાદા ₹2 કરોડ, અથવા રોકડ 5% કે ઓછી હોય તો ₹3 કરોડ.",
        "વ્યવસાય (ડૉક્ટર, વકીલ, એન્જિનિયર, આર્કિટેક્ટ, એકાઉન્ટન્ટ વગેરે): આવકના 50%. મર્યાદા ₹50 લાખ, અથવા રોકડ 5% કે ઓછી હોય તો ₹75 લાખ.",
        "માલવાહક વાહનો: 12,000 કિલોથી ભારે વાહન માટે દર ટન દર મહિને ₹1,000, બાકીનાં દરેક વાહન માટે દર મહિને ₹7,500. વર્ષમાં ક્યારેય 10થી વધુ ન હોય.",
        "આ નફો તમારા પગાર અને બીજી આવકમાં ઉમેરાઈને સ્લેબના દરે કરપાત્ર છે. આવકવેરા અધિનિયમ, 2025માં ત્રણેય યોજનાઓ હવે કલમ 58માં છે."]),
          ("ધ્યાન રાખો", [
        "ધંધા કે વ્યવસાય પર અંદાજિત ટેક્સવાળા આખો એડવાન્સ ટેક્સ 15 માર્ચ 2027 સુધીમાં એક સાથે ભરી શકે છે; માલવાહક વાહનોવાળા ચાર હપ્તામાં ભરે છે.",
        "માનેલા નફાથી ઓછો જાહેર કરો અને કુલ આવક બેઝિક મુક્તિથી વધુ હોય, તો હિસાબી ચોપડા અને ટેક્સ ઑડિટ (tax audit) જરૂરી છે (કલમ 58(3)).",
        "ધંધાની આવક સાથે તમે નવી વ્યવસ્થામાં રહો છો, જ્યાં સુધી સમયસર ભરેલા રિટર્નમાં જૂની પસંદ ન કરો; નવીમાં પાછા આવવું ફક્ત એક જ વાર થઈ શકે.",
        "બિન-નિવાસી (non-resident) ધંધા અને વ્યવસાયની યોજના લઈ શકતા નથી; LLP અને કંપનીઓ પણ નહીં."])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "માનેલા નફા", "your actual profit": "તમારા ખરેખરના નફા",
    "not change your tax": "તમારો ટેક્સ નહીં બદલાય", "5% or less": "5% કે ઓછી", "more than 5%": "5%થી વધુ",
    "business": "ધંધા", "profession": "વ્યવસાય", "goods vehicles": "માલવાહક વાહનો", ", salary": ", પગાર", ", other income": ", બીજી આવક",
}

E = {
    # shared by the three pages
    "Tax with cess": "સેસ સાથે ટેક્સ", "new regime": "નવી વ્યવસ્થા", "old regime": "જૂની વ્યવસ્થા",
    "Step": "પગલું", "How": "કેવી રીતે", "Share": "હિસ્સો", "All of it": "આખું", "Advance tax": "એડવાન્સ ટેક્સ",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "તમારું કામ", "What you do": "તમે શું કરો છો",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "વ્યવસાય: ડૉક્ટર, વકીલ, એન્જિનિયર, આર્કિટેક્ટ, એકાઉન્ટન્ટ, ટેકનિકલ કન્સલ્ટન્ટ, ઇન્ટિરિયર ડેકોરેટર, IT પ્રોફેશનલ, ફિલ્મ કલાકાર, કંપની સેક્રેટરી",
    "Business": "ધંધો", "Profession": "વ્યવસાય", "Vehicles": "વાહનો",
    "Receipts for tax year 2026-27": "ટેક્સ વર્ષ 2026-27ની આવક",
    "Received by bank, UPI or card": "બેંક, UPI કે કાર્ડથી મળેલું",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "બેંક ટ્રાન્સફર, UPI, કાર્ડ અને એકાઉન્ટ-પેયી ચેક, વર્ષ દરમિયાન કે રિટર્નની છેલ્લી તારીખ સુધીમાં મળેલા",
    "Received in cash": "રોકડમાં મળેલું",
    "Cash, and cheques or drafts that aren’t account payee": "રોકડ, અને એકાઉન્ટ-પેયી ન હોય તેવા ચેક કે ડ્રાફ્ટ",
    "Your goods vehicles": "તમારાં માલવાહક વાહનો",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "તમારી માલિકીના, ભાડે આપેલા કે લીઝ પર આપેલા ટ્રક, ટેમ્પો અને બીજાં માલવાહક વાહનો. ટેક્સી કે બસ નહીં.",
    "Vehicle": "વાહન", "Type": "પ્રકાર", "Weight": "વજન", "Profit taken": "ગણેલો નફો",
    "Gross vehicle weight on the registration certificate": "રજિસ્ટ્રેશન સર્ટિફિકેટ પર લખેલું કુલ વાહન વજન",
    "Over 12,000 kg": "12,000 કિલોથી વધુ", "12,000 kg or less": "12,000 કિલો કે ઓછું",
    "Gross vehicle weight in tonnes": "ટનમાં કુલ વાહન વજન",
    "Heavy vehicles only, for example 16.2": "ફક્ત ભારે વાહનો માટે, જેમ કે 16.2",
    "Months you owned it in 2026-27": "2026-27માં કેટલા મહિના તમારી માલિકીનું રહ્યું",
    "A part of a month counts as a whole month": "મહિનાનો ભાગ આખો મહિનો ગણાય છે",
    "Add a vehicle": "વાહન ઉમેરો",
    "Your actual profit": "તમારો ખરેખરનો નફો",
    "Profit from your books, if you keep them": "તમારા ચોપડા પરથી નફો, જો રાખતા હો તો",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "આવક બાદ ધંધાના ખરેખરના ખર્ચ. નુકસાન નેગેટિવ સંખ્યા છે. ખબર ન હોય તો ખાલી રાખો",
    "Your other income, deductions and tax paid": "તમારી બીજી આવક, કપાતો અને ભરેલો ટેક્સ",
    "Salary for the year": "વર્ષનો પગાર",
    "Gross salary, before the standard deduction": "કુલ પગાર, સ્ટાન્ડર્ડ ડિડક્શન પહેલાં",
    "Interest, rent after its 30% deduction, and the rest": "વ્યાજ, 30% કપાત પછીનું ભાડું, અને બાકીનું",
    "Deductions, old regime only": "કપાતો, ફક્ત જૂની વ્યવસ્થા",
    "80C, 80D and the rest": "80C, 80D અને બાકીની",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D અને બાકીની (હવે કલમ 123થી 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "પહેલેથી ભરેલો TDS અને એડવાન્સ ટેક્સ",
    "From your AIS or Form 26AS": "તમારા AIS કે Form 26ASમાંથી",
    "Do you need a tax audit?": "શું તમારે ટેક્સ ઑડિટ જોઈએ?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "દરેક માલવાહક વાહન ઉમેરો: તેનો પ્રકાર, તેનું વજન અને 2026-27માં કેટલા મહિના તમારી માલિકીનું રહ્યું.",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27નું તમારું ટર્નઓવર નાખો: બેંક, UPI કે કાર્ડથી અને રોકડમાં જે આવ્યું.",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27ની તમારી ફી નાખો: બેંક, UPI કે કાર્ડથી અને રોકડમાં જે આવ્યું.",
    "Limit for presumptive tax": "અંદાજિત ટેક્સ: મર્યાદા", "Presumptive profit": "માનેલો નફો", "No turnover limit for goods vehicles": "માલવાહક વાહનો માટે ટર્નઓવરની કોઈ મર્યાદા નથી",
    "Up to 12 tonnes": "12 ટન સુધી", "Up to 10 vehicles at any time.": "કોઈ પણ સમયે 10 વાહનો સુધી.",
    "Not a heavy vehicle.": "ભારે વાહન નથી.",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 ટન કે ઓછા કુલ વજનનું વાહન મહિને ₹7,500 ગણાય છે, એટલે એ જ વાપર્યું છે.",
    "A year has 12 months, so months above 12 are left out.": "વર્ષમાં 12 મહિના હોય છે, એટલે 12થી વધુ મહિના ગણ્યા નથી.",
    "Turnover": "ટર્નઓવર", "Gross receipts": "કુલ આવક (gross receipts)",
    "6% of what came in by bank, UPI or card": "બેંક, UPI કે કાર્ડથી આવેલી રકમના 6%",
    "8% of what came in cash": "રોકડમાં આવેલી રકમના 8%", "The two added together": "બંનેનો સરવાળો",
    "Presumptive tax isn’t open to you": "અંદાજિત ટેક્સ તમારા માટે ઉપલબ્ધ નથી",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "ધંધા કે વ્યવસાયની યોજનાઓ ફક્ત નિવાસીઓ માટે છે; બિન-નિવાસીઓ ચોપડા પરથી ખરેખરના નફા પર ટેક્સ ભરે છે.",
    "Keep books instead.": "એના બદલે ચોપડા રાખો.",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "તમારો નફો એ છે જે તમારા હિસાબ બતાવે છે. તમારે ટેક્સ ઑડિટ પણ જોઈએ કે નહીં તે CA પાસે ચકાસો.",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "તમારો નફો એ છે જે તમારા હિસાબ બતાવે છે. ટર્નઓવર ₹1 કરોડથી વધુ હોય, અથવા રોકડ આવક અને ચુકવણી દરેક 5% કે ઓછી હોય ત્યારે ₹10 કરોડથી વધુ હોય, "
        "તો ટેક્સ ઑડિટ જરૂરી છે: ટેક્સ ઑડિટ ચેકરથી ચકાસો.",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "તમારો નફો એ છે જે તમારા હિસાબ બતાવે છે, અને ₹50 લાખથી વધુ આવક સાથે તમારે ટેક્સ ઑડિટ જોઈએ.",
    "Enter your actual profit to see the tax on it.": "ખરેખરના નફા પરનો ટેક્સ જોવા તમારો ખરેખરનો નફો નાખો.",
    "TDS and advance tax paid": "ભરેલો TDS અને એડવાન્સ ટેક્સ", "Advance tax still to pay": "હજી ભરવાનો એડવાન્સ ટેક્સ",
    "Tax still to pay, no advance tax needed": "હજી ભરવાનો ટેક્સ, એડવાન્સ ટેક્સ જરૂરી નથી",
    "Less TDS and advance tax paid": "બાદ: ભરેલો TDS અને એડવાન્સ ટેક્સ",
    "Advance tax to pay": "ભરવાનો એડવાન્સ ટેક્સ", "Left to pay with your return": "રિટર્ન સાથે ભરવાનો બાકી",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "અંદાજિત ટેક્સ પર 15 માર્ચ 2027 સુધીમાં ભરવાનો હતો; ઘટ પડે તો વ્યાજ લાગી શકે",
    "All by 15 March 2027 on presumptive tax": "અંદાજિત ટેક્સ પર આખો 15 માર્ચ 2027 સુધીમાં",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 જૂન, સપ્ટેમ્બર, ડિસેમ્બર અને માર્ચ સુધીમાં 15%, 45%, 75% અને 100%",
    "Under ₹10,000, so no advance tax": "₹10,000થી ઓછો, એટલે એડવાન્સ ટેક્સ નહીં",
    "TDS is more than the tax": "TDS ટેક્સ કરતાં વધુ છે",
    "The old regime costs less.": "જૂની વ્યવસ્થામાં ટેક્સ ઓછો છે.",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "ધંધાની આવક સાથે તમે નવી વ્યવસ્થામાં રહો છો, જ્યાં સુધી છેલ્લી તારીખ સુધીમાં ભરેલા રિટર્નમાં જૂની વ્યવસ્થા પસંદ ન કરો (જૂના નિયમોમાં Form 10-IEA; હવે પસંદગી રિટર્નમાં જ થાય છે), "
        "અને નવી વ્યવસ્થામાં ફક્ત એક જ વાર પાછા આવી શકો.",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "મોડો ભરેલો એડવાન્સ ટેક્સ 1% વ્યાજ લાવે છે; 31 માર્ચ પછી ભરો ત્યાં સુધી દર મહિને 1% લાગે છે.",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "વાહન $1"),
    (r"^Vehicle (\d+), heavy$", "વાહન $1, ભારે"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "વાહન $1, ભારે, $2 ટન"),
    (r"^Vehicle (\d+), not heavy$", "વાહન $1, ભારે નહીં"),
    (r"^([\d.]+) tonnes$", "$1 ટન"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 ટન × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "વાહન $1 $2માં કેટલા મહિના તમારી માલિકીનું રહ્યું તે નાખો."),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "વાહન $1નું કુલ વાહન વજન ટનમાં નાખો."),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "આ યોજના ફક્ત તેમના માટે છે જેમની પાસે વર્ષમાં દરેક સમયે 10 કે ઓછાં વાહનો હોય. આ $1 વાહનો બરાબર છે, જો એક સાથે ક્યારેય 10થી વધુ ન હતાં."),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "તમે $1 માલવાહક વાહનો લખ્યાં. આ યોજના ફક્ત તેમના માટે છે જેમની પાસે વર્ષમાં કોઈ પણ સમયે 10 કે ઓછાં વાહનો હોય, એટલે એક સાથે 10થી વધુ હતાં તો તે ઉપલબ્ધ નથી."),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "એમાં રોકડ $1 છે, $2, એટલે મર્યાદા $3 છે"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1ના 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "તમારું ટર્નઓવર $1 છે, જે $2ની મર્યાદાથી વધુ છે."),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "તમારું ટર્નઓવર $1 છે, જે $2ની મર્યાદાથી વધુ છે; આ મર્યાદા એટલે લાગુ પડે છે કારણ કે 5%થી વધુ રકમ રોકડમાં આવી."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "તમારી આવક $1 છે, જે $2ની મર્યાદાથી વધુ છે."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "તમારી આવક $1 છે, જે $2ની મર્યાદાથી વધુ છે; આ મર્યાદા એટલે લાગુ પડે છે કારણ કે 5%થી વધુ રકમ રોકડમાં આવી."),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 માટે અંદાજિત ટેક્સ (presumptive tax) મારા માટે ઉપલબ્ધ નથી."),
    (r"^Your tax: <em>" + A + r"</em>$", "તમારો ટેક્સ: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "તમારો ટેક્સ: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 પર, $3 વ્યવસ્થામાં, જે $5 વ્યવસ્થા કરતાં $4 ઓછો છે."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 પર, બંને વ્યવસ્થામાં સરખો."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 પર. કોઈ વ્યવસ્થામાં ટેક્સ નથી."),
    (r"^Tax, (new|old) regime$", "ટેક્સ, $1 વ્યવસ્થા"),
    (r"^Tax in the (new|old) regime$", "$1 વ્યવસ્થામાં ટેક્સ"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "તમારા $1નો નફો$2$3, સ્લેબના દરે"),
    (r"^Your books show less: " + A + r"\.$", "તમારા ચોપડા ઓછો બતાવે છે: $1."),
    (r"^cut your tax by " + A + r"$", "તમારો ટેક્સ $1 ઘટશે"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "તમારે હિસાબી ચોપડા રાખવા પડશે અને ટેક્સ ઑડિટ (tax audit) કરાવવું પડશે, કારણ કે તમારી કુલ આવક $1 છે, જે $2ની બેઝિક મુક્તિથી વધુ છે (કલમ 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "તમારે હિસાબી ચોપડા રાખવા પડશે; ઑડિટ નહીં, કારણ કે તમારી કુલ આવક $1ની બેઝિક મુક્તિની અંદર છે"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1ને બદલે એ જાહેર કરવાથી $2, પણ $3. જો તમે છેલ્લાં પાંચ વર્ષમાં કોઈ વર્ષે આ યોજના લીધી હતી, તો પછીનાં પાંચ વર્ષ પણ તે લઈ શકશો નહીં."),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1ને બદલે એ જાહેર કરવાથી $2, પણ $3."),
    (r"^Your books show more: " + A + r"\.$", "તમારા ચોપડા વધુ બતાવે છે: $1."),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "તમારી ખરેખરની કમાણી ગમે તે હોય, યોજના $1ને તમારો નફો માને છે; તમે ઇચ્છો તો વધુ જાહેર કરી શકો."),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 સુધીમાં: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 સુધીમાં"),
    (r"^(\d+%) in all$", "કુલ $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 સુધીમાં"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "મોડું: છેલ્લી તારીખ વીતી ગઈ છે, અને મોડું રિટર્ન $1 સુધી ભરી શકાય, ₹1,000ની ફી સાથે, અથવા આવક ₹5 લાખથી વધુ હોય તો ₹5,000 સાથે"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "ચોપડા કે ઑડિટની જરૂર નથી, શરત એ કે તમે ઓછામાં ઓછો $1 જાહેર કરો. $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "ચોપડા કે ઑડિટની જરૂર નથી. $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "જો તમારી કુલ આવક $1 સુધી છે, કોઈ ટૂંકા ગાળાનો કેપિટલ ગેઇન નથી, બેથી વધુ મકાન નથી અને ખેતીની આવક $2થી વધુ નથી, "
     "તો ITR-4 (સુગમ) ભરો (બાકીની શરતો $3ITR ફૉર્મ શોધક$4 ચકાસે છે); નહીંતર ITR-3, $5."),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 લાખથી વધુ ટર્નઓવર: $1GST રજિસ્ટ્રેશન ચેકર$2થી જુઓ કે તમારે GST રજિસ્ટ્રેશન જોઈએ કે નહીં."),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 લાખથી વધુ ટર્નઓવર: મણિપુર, મિઝોરમ, નાગાલેન્ડ અને ત્રિપુરામાં સેવાઓ આપતા ધંધાને ₹10 લાખથી GST રજિસ્ટ્રેશન જોઈએ; $1GST રજિસ્ટ્રેશન ચેકર$2થી ચકાસો."),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 માટે મારો માનેલો નફો $2 છે. મારો ઇન્કમ ટેક્સ: $4 વ્યવસ્થામાં $3."),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "મારો ઇન્કમ ટેક્સ: $2 વ્યવસ્થામાં $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "દુકાન, વેપાર, વર્કશોપ, ખાણીપીણીની લારી કે કોન્ટ્રાક્ટનું કામ: ધંધો પસંદ કરો. તમારા પોતાના ટ્રક કે ટેમ્પો: વાહનો પસંદ કરો.",
})
