"""Gujarati page gu/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ક્રિપ્ટો ટેક્સ કેલ્ક્યુલેટર",
    title=f"ક્રિપ્ટો ટેક્સ કેલ્ક્યુલેટર: 30% ટેક્સ, 1% TDS, ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="ક્રિપ્ટોનું વેચાણ નાખો: દરેક નફા પર 30% ટેક્સ, ફક્ત કિંમત બાદ થાય, નુકસાનનું કોઈ સરભર નહીં, 1% TDSની ક્રેડિટ, અને સ્ટેકિંગ, માઇનિંગ, એરડ્રોપ અને ભેટ.",
    blurb="દરેક ક્રિપ્ટો નફા પર 30%, નુકસાનનું કોઈ સરભર નહીં, 1% TDSની ક્રેડિટ, સ્ટેકિંગ અને ભેટ.",
    h1="ક્રિપ્ટો ટેક્સ કેલ્ક્યુલેટર",
    lede="ક્રિપ્ટો અને બીજી વર્ચ્યુઅલ ડિજિટલ એસેટ (VDA)ના નફા પર સીધો 30% ટેક્સ લાગે છે, અને ફક્ત ખરીદીની કિંમત બાદ થાય છે. એક કૉઇનનું નુકસાન "
         "બીજા કૉઇનના નફામાંથી, કે બીજી કોઈ આવકમાંથી બાદ થતું નથી. તમારું વેચાણ નાખો અને જુઓ કે કેટલો ટેક્સ લાગે છે, કયું નુકસાન વેડફાય છે અને કેટલા TDSની ક્રેડિટ મળે છે.",
    small="એક નિવાસી વ્યક્તિ માટે જે ક્રિપ્ટોને રોકાણ ગણે છે (નફા પર 30%). સ્ટેકિંગ, માઇનિંગ અને એરડ્રોપને મળ્યા તે દિવસની કિંમતે "
          "સ્લેબ દરવાળી આવક ગણી છે; કાયદામાં તેનો અલગ નિયમ નથી અને કોઈ CA માઇનિંગને ધંધાની આવક ગણી શકે. 1% TDS કુલ વેચાણ પર "
          "અંદાજિત છે; એક્સચેન્જ દરેક સોદા પર અલગ કાપે છે. " + SHORT,
    secs=[("ક્રિપ્ટો પર ટેક્સ કેવી રીતે લાગે છે", [
        "નફા પર 30%: વર્ચ્યુઅલ ડિજિટલ એસેટ વેચવાની આવક પર 30% ટેક્સ (કલમ 115BBH, નવા અધિનિયમમાં પણ), સાથે 4% સેસ (cess) અને લાગુ પડે તો સરચાર્જ (surcharge). "
        "એ સ્લેબમાં ઉમેરાતો નથી, એટલે ₹12 લાખ સુધીનું રિબેટ (rebate) એને આવરી લેતું નથી.",
        "ફક્ત કિંમત બાદ થાય છે: નફો = જે મળ્યું બાદ જે ચૂકવ્યું, ખરીદીની ફી કિંમતમાં સામેલ. વેચવાની એક્સચેન્જ ફી, ગેસ ફી, ઇન્ટરનેટ અને વીજળી બાદ થતાં નથી.",
        "નુકસાન વેડફાય છે: કોઈ સોદાનું નુકસાન બીજી કોઈ આવકમાંથી, બીજા ક્રિપ્ટોના નફામાંથી પણ, બાદ થતું નથી, અને આગળ પણ જતું નથી. દરેક વેચાણ અલગ છે.",
        "વેચાણ પર 1% TDS: એક્સચેન્જ, કે સીધા સોદામાં ખરીદનાર, વેચાણની રકમના 1% કાપે છે (કલમ 194S, હવે 393(1)). એ ક્રેડિટ છે, અલગ ટેક્સ નહીં: "
        "એ તમારા ટેક્સમાંથી બાદ થાય છે કે રિફંડ થાય છે.",
        "Schedule VDAમાં બતાવો: ITR-2 કે ITR-3 ભરો. દરેક વેચાણની તારીખો, કિંમત, વેચાણની રકમ અને આવક બતાવવાની હોય છે. ITR-1 અને ITR-4 ચાલતાં નથી."]),
          ("સ્ટેકિંગ, માઇનિંગ, એરડ્રોપ અને ભેટ", [
        "સ્ટેકિંગ, માઇનિંગ અને એરડ્રોપ: એનો અલગ નિયમ નથી. સામાન્ય મત એ છે કે મળ્યા તે દિવસની કિંમત સ્લેબ દરે આવક છે, અને એ જ પછી વેચો ત્યારે તમારી કિંમત બને છે. "
        "રકમ મોટી હોય તો CAને પૂછો.",
        "ક્રિપ્ટોની ભેટ: સગાં પાસેથી મળેલી ભેટ પર ટેક્સ નથી. બીજા કોઈ પાસેથી મળેલો ક્રિપ્ટો બીજી મિલકત (જેમ કે ઘરેણાં કે શેર) ગણાય છે: વર્ષમાં "
        "એનો કુલ ₹50,000થી વધુ થાય તો આખો સ્લેબ દરે કરપાત્ર છે. પૈસાની ભેટની પોતાની ₹50,000ની મર્યાદા છે.",
        "એક કૉઇનને બીજા સાથે બદલવો એ દિવસની કિંમતે પહેલા કૉઇનનું વેચાણ છે.",
        "₹50,000ની TDS મર્યાદા છૂટ નથી: એનાથી ઉપર જ એક્સચેન્જ 1% કાપવાનું શરૂ કરે છે. 30% ટેક્સ નફાના પહેલા રૂપિયાથી લાગે છે, ભલે તમે એક દિવસ રાખ્યું હોય કે દસ વર્ષ."])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "તમે વેચેલી કે બીજા કૉઇન સાથે બદલેલી દરેક એસેટ માટે એક હરોળ.",
    "Add a sale": "વેચાણ ઉમેરો", "Asset": "એસેટ", "Bitcoin, an NFT or a token. Only for your own reference": "Bitcoin, NFT કે ટોકન. ફક્ત તમારી ઓળખ માટે",
    "Bought for": "ખરીદ કિંમત", "What you paid for what you sold": "તમે વેચ્યું તેના માટે ચૂકવેલું",
    "Sold for": "વેચાણ કિંમત", "What you got, before the fee": "ફી પહેલાં તમને જે મળ્યું",
    "Fee when buying": "ખરીદતી વખતની ફી", "Counts as part of the cost": "કિંમતના ભાગ તરીકે ગણાય છે",
    "Fee when selling": "વેચતી વખતની ફી", "Not deductible: shown so you can see it is left out": "બાદ મળતી નથી: ગણી નથી તે દેખાય એ માટે બતાવી છે",
    "Staking, mining, airdrops and gifts": "સ્ટેકિંગ, માઇનિંગ, એરડ્રોપ અને ભેટ",
    "Staking, mining and airdrop income": "સ્ટેકિંગ, માઇનિંગ અને એરડ્રોપની આવક",
    "The value in rupees on the day you got each reward, added up": "દરેક રિવૉર્ડ મળ્યો તે દિવસની રૂપિયામાં કિંમત, સરવાળો",
    "Gifts of crypto from people who are not relatives": "સગાં સિવાયના લોકો પાસેથી ક્રિપ્ટોની ભેટ",
    "The value on the day, added up. Gifts from relatives are not taxed": "એ દિવસની કિંમત, સરવાળો. સગાં પાસેથી મળેલી ભેટ પર ટેક્સ નથી",
    "Only if you have them": "ફક્ત જો તમારી પાસે હોય તો", "TDS already deducted": "પહેલેથી કપાયેલો TDS",
    "TDS limit that applies to you": "તમને લાગુ પડતી TDS મર્યાદા", "₹50,000 a year (most people)": "વર્ષે ₹50,000 (મોટા ભાગના લોકો)", "₹10,000 a year": "વર્ષે ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "ધંધાની આવક વિનાના, કે ₹1 કરોડ સુધીના ધંધાના ટર્નઓવર (વ્યવસાય ₹50 લાખ)વાળા વ્યક્તિઓ અને HUF માટે ₹50,000; બીજાઓ માટે ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS કે તમારા AISમાં દેખાતો TDS", "Blank: 1% of your sales is estimated": "ખાલી રાખો તો તમારા વેચાણનો 1% અંદાજ લેવાય છે",
    "Your other income": "તમારી બીજી આવક", "For the year, before the standard deduction. Blank if none": "વર્ષની, સ્ટાન્ડર્ડ ડિડક્શન પહેલાં. ન હોય તો ખાલી",
    "Interest, rent after its 30% deduction, business profit": "વ્યાજ, 30% કપાત પછીનું ભાડું, ધંધાનો નફો",
    "Your regime": "તમારી વ્યવસ્થા", "60 and 80 change the old regime only": "60 અને 80 ફક્ત જૂની વ્યવસ્થા બદલે છે",
    "Deductions in the old regime": "જૂની વ્યવસ્થામાં કપાતો", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D અને બાકીની. નવી વ્યવસ્થામાં ગણાતી નથી", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D અને બાકીની (હવે કલમ 123થી 154). નવી વ્યવસ્થામાં ગણાતી નથી",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "તમારા નફાને કયો ટેક્સ દર લાગે તે શોધવા વપરાય છે. તમને ભારતના નિવાસી ગણ્યા છે.",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "ટેક્સ જોવા તમારું ક્રિપ્ટો વેચાણ ઉમેરો.",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "ભેટમાં મળેલો ક્રિપ્ટો ઘરેણાં કે શેરની જેમ બીજી મિલકત ગણાય છે: સગાં સિવાયના લોકો પાસેથી વર્ષમાં ₹50,000 કે ઓછો મળે તો ટેક્સ નથી. પૈસાની ભેટની પોતાની ₹50,000ની મર્યાદા છે. "
        "ટેક્સ જોવા તમારા સોદા, કે સ્ટેકિંગ, માઇનિંગ કે એરડ્રોપની આવક ઉમેરો.",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "દરેક વેચાણ ઉમેરો: તમે શું ચૂકવ્યું અને શું મળ્યું. બંને વિનાનો સોદો કંઈ ઉમેરતો નથી. તમે સ્ટેકિંગ, માઇનિંગ કે એરડ્રોપની આવક પણ નાખી શકો.",
    "Cost is what you paid. Nothing else is deducted": "કિંમત એટલે તમે જે ચૂકવ્યું. બીજું કંઈ બાદ થતું નથી",
    "Gains that are taxed": "ટેક્સ લાગતો નફો", "Every trade that made money, added up. A trade that lost counts as nil": "નફો કરનારા દરેક સોદાનો સરવાળો. નુકસાનવાળો સોદો શૂન્ય ગણાય છે",
    "Losses ignored": "ન ગણાયેલું નુકસાન", "They can’t be set off against any gain or carried forward": "એ કોઈ નફા સામે સરભર થઈ શકતું નથી કે આગળ લઈ જઈ શકાતું નથી",
    "Tax on the gains at 30%": "નફા પર 30% ટેક્સ", "Flat rate, no slab, no exemption, no rebate": "સપાટ દર, ન સ્લેબ, ન મુક્તિ, ન રિબેટ",
    "Tax on staking, mining, airdrops and gifts": "સ્ટેકિંગ, માઇનિંગ, એરડ્રોપ અને ભેટ પર ટેક્સ",
    "Added to your other income and taxed at your slab rate": "તમારી બીજી આવકમાં ઉમેરાઈને તમારા સ્લેબ દરે ટેક્સ",
    "Total extra tax": "કુલ વધારાનો ટેક્સ",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "ક્રિપ્ટો સાથેનો ટેક્સ, બાદ એના વિનાનો ટેક્સ (સરચાર્જ અને 4% સેસ સહિત)",
    "Less TDS deducted (from your statement)": "બાદ: કપાયેલો TDS (તમારા સ્ટેટમેન્ટમાંથી)", "Less 1% TDS (estimated)": "બાદ: 1% TDS (અંદાજિત)",
    "As shown in Form 26AS or your AIS": "Form 26AS કે તમારા AISમાં દેખાય છે તે મુજબ", "Refund due": "મળવાપાત્ર રિફંડ",
    "Losses don’t offset gains.": "નુકસાન નફાને સરભર કરતું નથી.", "No tax, and no relief.": "ટેક્સ નહીં, અને રાહત પણ નહીં.",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>ટેક્સ નહીં, અને રાહત પણ નહીં.</b> ક્રિપ્ટોનું નુકસાન પગાર, શેર કે બીજા ક્રિપ્ટો સામે સરભર થઈ શકતું નથી, અને આગળ લઈ જઈ શકાતું નથી.",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "ક્રિપ્ટોનું નુકસાન પગાર, શેર કે બીજા ક્રિપ્ટો સામે સરભર થઈ શકતું નથી, અને આગળ લઈ જઈ શકાતું નથી.",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "વેચતી વખતે ચૂકવેલી ફી બાદ થતી નથી: ફક્ત ખરીદીની કિંમત ગણાય છે. TDS વેચાણની રકમ પર અને 30% નફા પર છે.",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "સોદો સંભાળતું એક્સચેન્જ 1% TDS કાપે છે અને Form 26AS અને તમારા AISમાં બતાવે છે. ત્યાંનો આંકડો વાપરો; દરેક સોદા પર અલગ કપાઈ શકે, એટલે ઉપરનો અંદાજ આશરે છે.",
    "No tax on your crypto this year": "આ વર્ષે તમારા ક્રિપ્ટો પર કોઈ ટેક્સ નથી", "Taxed at your slab rate, not 30%.": "30% નહીં, તમારા સ્લેબ દરે ટેક્સ.",
    "Advance tax on the gain": "નફા પર એડવાન્સ ટેક્સ", "Which ITR form to file": "કયું ITR ફૉર્મ ભરવું",
    "Tax on more than one house": "એકથી વધુ ઘર પર ટેક્સ", "Home loan tax benefit": "હોમ લોનનો ટેક્સ લાભ",
    "A rate above 100% is not allowed here, so we used 100%.": "અહીં 100%થી વધુ દર ચાલતો નથી, એટલે અમે 100% વાપર્યો.",
    "Trade": "સોદો", "Tax at 30%": "30% પર ટેક્સ", "Taxed gains": "ટેક્સ લાગતો નફો",
    "Tax on gains": "નફા પર ટેક્સ", "Tax on staking, mining, airdrops, gifts": "સ્ટેકિંગ, માઇનિંગ, એરડ્રોપ, ભેટ પર ટેક્સ", "TDS credit": "TDS ક્રેડિટ",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2માં વેચ્યું, બાદ કિંમત $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "કિંમત: તમે ચૂકવેલા $1 અને ખરીદીની ફી $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "વેચાણની રકમના 1%, જ્યારે વર્ષમાં વેચાણ $1થી વધે"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>નુકસાન નફાને સરભર કરતું નથી.</b> બીજા સોદામાં $2 ગુમાવ્યા છતાં તમે $1ના નફા પર 30% ભરો છો. નુકસાન સરભર થઈ શકતું હોત તો તમે $3 ભરત; આ નિયમ તમને $4માં પડે છે."),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "બીજા સોદામાં $2 ગુમાવ્યા છતાં તમે $1ના નફા પર 30% ભરો છો. નુકસાન સરભર થઈ શકતું હોત તો તમે $3 ભરત; આ નિયમ તમને $4માં પડે છે."),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "વેચતી વખતે ચૂકવેલી ફી, અહીં $1, બાદ થતી નથી: ફક્ત ખરીદીની કિંમત ગણાય છે. TDS વેચાણની રકમ પર અને 30% નફા પર છે."),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "સગાં સિવાયના લોકો પાસેથી ક્રિપ્ટોમાં મળેલી $1ની ભેટ વર્ષમાં ₹50,000 કે ઓછી છે, એટલે કોઈ ટેક્સ નહીં. ક્રિપ્ટો બીજી મિલકત ગણાય છે: વર્ષમાં તેમની પાસેથી મળેલાં ઘરેણાં, "
     "શેર કે એવી ભેટ આ સરવાળામાં ઉમેરો; પૈસાની ભેટની પોતાની ₹50,000ની મર્યાદા છે. સગાંની ભેટ પર ક્યારેય ટેક્સ નથી."),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "તમારી ક્રિપ્ટો આવક પર ટેક્સ: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "તમારા ક્રિપ્ટો પર ટેક્સ: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1ના નફા પર 30% ટેક્સ$2. $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1ના નફા પર 30% ટેક્સ$2."),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", અને તમારા સ્લેબ દરે $1ની સ્ટેકિંગ, માઇનિંગ, એરડ્રોપ કે ભેટની આવક પર ટેક્સ"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1ના TDS પછી તમે $2 ભરો છો."),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1નો TDS ટેક્સ કરતાં વધુ છે: $2નું રિફંડ મળવું જોઈએ."),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 માટે મારો ક્રિપ્ટો ટેક્સ: $2 ($3ના નફા પર 30%)."),
]
