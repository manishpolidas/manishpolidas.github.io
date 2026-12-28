"""Gujarati page gu/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="વરિષ્ઠ નાગરિક ટેક્સ કેલ્ક્યુલેટર",
    title=f"વરિષ્ઠ નાગરિક ટેક્સ કેલ્ક્યુલેટર ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="60 કે વધુ વર્ષના લોકો માટે: પેન્શન, વ્યાજ, SCSS અને ભાડા પર બંને વ્યવસ્થામાં ટેક્સ, 80TTB, TDS, એડવાન્સ ટેક્સ અને 75 વર્ષે રિટર્ન ન ભરવાનો નિયમ.",
    blurb="60 વર્ષ અને વધુ: પેન્શન, વ્યાજ અને ભાડા પર બંને વ્યવસ્થામાં ટેક્સ, 80TTB સાથે.",
    h1="વરિષ્ઠ નાગરિક ટેક્સ કેલ્ક્યુલેટર",
    lede="તમારું પેન્શન, વ્યાજ, SCSS અને ભાડું નાખો. બંને વ્યવસ્થામાં તમારો ટેક્સ જુઓ, જૂનીમાં 80TTBથી શું બચે છે, TDS ક્યારે કપાય છે, "
         "અને શું 75 વર્ષે તમારે રિટર્ન ભરવાની જરૂર નથી.",
    small=f"ધારી લીધું છે કે {Y}માં કોઈ પણ સમયે તમારી ઉંમર 60 કે વધુ વર્ષ છે. ભાડું 30%ની કપાત પછી બતાવ્યું છે, મ્યુનિસિપલ ટેક્સ વિના. "
          "SCSSનું વ્યાજ કરપાત્ર છે અને 80TTBમાં તમારી બીજી ડિપોઝિટના વ્યાજ સાથે, એ જ ₹50,000ની એક મર્યાદામાં ગણાય છે. " + SHORT,
    secs=[("આ કેવી રીતે કામ કરે છે", [
        "જૂના એમ્પ્લોયર પાસેથી મળતું પેન્શન પગારની જેમ કરપાત્ર છે, એટલે તેના પર સ્ટાન્ડર્ડ ડિડક્શન મળે છે: નવી વ્યવસ્થામાં ₹75,000, જૂનીમાં ₹50,000, "
        "પેન્શનથી વધુ નહીં. એન્યુઇટી (annuity) અને ફેમિલી પેન્શન પગાર નથી.",
        "ડિપોઝિટનું વ્યાજ, SCSSનું વ્યાજ અને ભાડું (30% બાદ કરીને) સ્લેબના દરે ઉમેરાય છે.",
        "નવી વ્યવસ્થા: કોઈ પણ ઉંમરે ₹4 લાખ સુધી શૂન્ય, અને રિબેટ (rebate) ₹12 લાખ સુધીની આવકને ટેક્સ-ફ્રી કરે છે. જૂની વ્યવસ્થા: નિવાસીઓ માટે "
        "60થી ₹3 લાખ અને 80થી ₹5 લાખ સુધી શૂન્ય, ડિપોઝિટના વ્યાજના ₹50,000 સુધી 80TTB, અને તમારી બીજી કપાતો.",
        "ધંધાની આવક ન હોય તો તમે દર વર્ષે રિટર્ન ભરતી વખતે વ્યવસ્થા પસંદ કરો છો."]),
          ("TDS, એડવાન્સ ટેક્સ અને રિટર્ન", [
        "બેંક, સહકારી બેંક કે પોસ્ટ ઓફિસ વરિષ્ઠ નાગરિકના વ્યાજ પર TDS ત્યારે જ કાપે છે જ્યારે એ બેંકમાં વ્યાજ વર્ષે ₹1 લાખથી વધુ થાય. વર્ષનો ટેક્સ શૂન્ય હોય તો "
        "દરેક બેંકને Form 121 આપો (તેણે Form 15G અને 15Hની જગ્યા લીધી છે).",
        "60 કે વધુ વર્ષના નિવાસી જેમની ધંધા કે વ્યવસાયની કોઈ આવક નથી, એડવાન્સ ટેક્સ ભરતા નથી. બાકીનો ટેક્સ રિટર્ન ભરતાં પહેલાં સેલ્ફ-એસેસમેન્ટ ટેક્સ (self-assessment tax) તરીકે ભરો.",
        "75 કે વધુ વર્ષના નિવાસી જેમની આવક ફક્ત પેન્શન અને પેન્શન આપતી એ જ બેંકનું વ્યાજ છે, એ બેંકને Form 125 (જૂનું Form 12BBA) આપે છે અને "
        "બેંક ટેક્સ કાપી લે છે. ત્યારે રિટર્ન ભરવું જરૂરી નથી; રિફંડ માટે કે બીજી આવક હોય તો ભરો."])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSSના વ્યાજ સહિત", "60 to 79": "60થી 79", "80 or older": "80 કે વધુ",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "તમારા વિશે", "60 to 79, or 80 and over": "60થી 79, કે 80 અને વધુ",
    "Only residents get the higher old-regime limit and 80TTB": "જૂની વ્યવસ્થાની ઊંચી મર્યાદા અને 80TTB ફક્ત નિવાસીઓને મળે છે",
    "Your income for the year": "વર્ષની તમારી આવક",
    "Pension from a former employer": "જૂના એમ્પ્લોયર પાસેથી પેન્શન",
    "Taxed as salary; the standard deduction comes off": "પગારની જેમ ટેક્સ; સ્ટાન્ડર્ડ ડિડક્શન બાદ મળે છે",
    "Interest on bank, co-operative bank and post office deposits": "બેંક, સહકારી બેંક અને પોસ્ટ ઓફિસની ડિપોઝિટ પર વ્યાજ",
    "Savings, fixed and recurring deposits": "બચત, ફિક્સ્ડ અને રિકરિંગ ડિપોઝિટ",
    "Senior Citizens Savings Scheme interest": "સિનિયર સિટિઝન્સ સેવિંગ્સ સ્કીમ (SCSS)નું વ્યાજ",
    "Taxable; counts for 80TTB with your deposit interest": "કરપાત્ર; ડિપોઝિટના વ્યાજ સાથે 80TTBમાં ગણાય છે",
    "Annuity and other income": "એન્યુઇટી અને બીજી આવક",
    "Annuity from an insurer, dividends and the like": "વીમા કંપની પાસેથી એન્યુઇટી, ડિવિડન્ડ વગેરે",
    "Rent received a year": "વર્ષે મળતું ભાડું", "30% comes off automatically": "30% આપોઆપ બાદ થાય છે",
    "Deductions and other facts": "કપાતો અને બીજી વિગતો", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB વગેરે",
    "I have business or professional income": "મારી ધંધા કે વ્યવસાયની આવક છે",
    "No advance tax exemption then": "ત્યારે એડવાન્સ ટેક્સમાં છૂટ નથી",
    "My pension and interest are all with the one bank that pays my pension": "મારું પેન્શન અને વ્યાજ બધું પેન્શન આપતી એક જ બેંકમાં છે",
    "For the 75-and-over no-return rule": "75 અને વધુ વર્ષ માટેના રિટર્ન ન ભરવાના નિયમ માટે",
    "Can you file Form 15H?": "શું તમે Form 15H ભરી શકો?",
    "Senior Citizens Savings Scheme": "સિનિયર સિટિઝન્સ સેવિંગ્સ સ્કીમ",
    "Health insurance deduction (80D)": "આરોગ્ય વીમાની કપાત (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "વર્ષનું તમારું પેન્શન, વ્યાજ કે ભાડું નાખો.",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 માર્ચ 2027ના રોજ તમારી ઉંમર નાખો. જૂની વ્યવસ્થાની ઊંચી ટેક્સ-ફ્રી મર્યાદા 60થી શરૂ થાય છે અને 80એ ફરી વધે છે.",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "આ કેલ્ક્યુલેટર વર્ષમાં કોઈ પણ સમયે 60 કે વધુ વર્ષના લોકો માટે છે. નાની ઉંમરના કરદાતાઓ માટે ઇન્કમ ટેક્સ કેલ્ક્યુલેટર વાપરો.",
    "Check the age: it should be your age in years.": "ઉંમર ચકાસો: એ તમારી વર્ષોમાં ઉંમર હોવી જોઈએ.",
    "Both regimes give the same tax.": "બંને વ્યવસ્થામાં ટેક્સ સરખો છે.",
    "Non-resident.": "બિન-નિવાસી.",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "બિન-નિવાસી માટે ઊંચી ટેક્સ-ફ્રી મર્યાદા, 80TTB કે રિબેટ નથી, એટલે જૂની વ્યવસ્થા ₹2.5 લાખથી શરૂ થાય છે.",
    "80TTB.": "80TTB.", "TDS.": "TDS.", "Form 121.": "Form 121.",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "વર્ષનો તમારો ટેક્સ શૂન્ય છે, એટલે તમારા વ્યાજ પર TDS રોકવા તમે દરેક બેંકને Form 121 ડિક્લેરેશન (જૂનું Form 15H) આપી શકો.",
    "No advance tax.": "એડવાન્સ ટેક્સ નહીં.",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "તમે ધંધાની આવક વિનાના 60 કે વધુ વર્ષના નિવાસી છો, એટલે ભરવાનો ટેક્સ રિટર્ન ભરતાં પહેલાં એક સાથે ભરી શકો.",
    "Advance tax applies.": "એડવાન્સ ટેક્સ લાગુ પડે છે.",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ધંધા કે વ્યવસાયની આવક હોય તો વરિષ્ઠ નાગરિકની છૂટ મળતી નથી, એટલે TDS પછી બાકી ટેક્સ ₹10,000 કે વધુ હોય તો હપ્તામાં ભરો.",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "બિન-નિવાસી તરીકે, TDS પછી બાકી ટેક્સ ₹10,000 કે વધુ હોય તો હપ્તામાં ભરો.",
    "You may not need to file a return.": "તમારે કદાચ રિટર્ન ભરવાની જરૂર નથી.",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 કે વધુ વર્ષે, ફક્ત પેન્શન અને વ્યાજ હોય અને બધું પેન્શન આપતી એક જ બેંકમાં હોય, તો તમે એ બેંકને Form 125 (જેણે Form 12BBAની જગ્યા લીધી) આપી શકો અને બેંક તમારો ટેક્સ કાપે છે. "
        "વધારાના ટેક્સનું રિફંડ જોઈએ કે બીજી આવક હોય તો તમારે રિટર્ન ભરવું પડે.",
    "The no-return rule for age 75 and over does not apply yet.": "75 અને વધુ વર્ષ માટેનો રિટર્ન ન ભરવાનો નિયમ હજી લાગુ પડતો નથી.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "એ માટે ફક્ત પેન્શન અને વ્યાજ જોઈએ, વ્યાજ પેન્શન આપતી એ જ બેંકમાંથી, અને ભાડું, SCSS કે એન્યુઇટી જેવી બીજી કોઈ આવક નહીં.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "એ માટે ફક્ત પેન્શન અને વ્યાજ જોઈએ, વ્યાજ પેન્શન આપતી એ જ બેંકમાંથી, અને ભાડું, SCSS કે એન્યુઇટી જેવી બીજી કોઈ આવક નહીં. "
        "તમારું પેન્શન અને વ્યાજ એક જ બેંકમાં હોય તો ખાનામાં ટિક કરો.",
    "Taxed as salary": "પગારની જેમ ટેક્સ", "Standard deduction on it": "તેના પર સ્ટાન્ડર્ડ ડિડક્શન",
    "Bank, co-operative and post office deposit interest": "બેંક, સહકારી બેંક અને પોસ્ટ ઓફિસ ડિપોઝિટનું વ્યાજ",
    "SCSS interest": "SCSSનું વ્યાજ", "No standard deduction": "સ્ટાન્ડર્ડ ડિડક્શન નહીં",
    "Rent after the 30% deduction": "30% કપાત પછીનું ભાડું",
    "New regime: income taxed at slab rates": "નવી વ્યવસ્થા: સ્લેબના દરે ટેક્સવાળી આવક",
    "New regime: tax with cess": "નવી વ્યવસ્થા: સેસ સાથે ટેક્સ",
    "Old regime: income before deductions": "જૂની વ્યવસ્થા: કપાત પહેલાંની આવક",
    "Less 80TTB": "બાદ: 80TTB", "Less other old-regime deductions": "બાદ: જૂની વ્યવસ્થાની બીજી કપાતો",
    "80C, 80D and the like": "80C, 80D વગેરે",
    "Old regime: income taxed at slab rates": "જૂની વ્યવસ્થા: સ્લેબના દરે ટેક્સવાળી આવક",
    "Old regime: tax with cess": "જૂની વ્યવસ્થા: સેસ સાથે ટેક્સ", "The cheaper regime": "સસ્તી વ્યવસ્થા",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "TDS કપાયો હોય કે નહીં, વ્યાજ કરપાત્ર છે; તમારું Form 26AS અને AIS ચકાસો. ભાડું 30% કપાત પછી બતાવ્યું છે, મ્યુનિસિપલ ટેક્સ વિના; "
        "હોમ લોનના વ્યાજની કપાત જૂની વ્યવસ્થાની કપાતોમાં ઉમેરો.",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "તમારો ટેક્સ: $2 વ્યવસ્થામાં <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "તમારો ટેક્સ: $2 વ્યવસ્થામાં $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "કોઈ ટેક્સ નહીં: $1 વ્યવસ્થામાં <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "કોઈ ટેક્સ નહીં: $1 વ્યવસ્થામાં ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 વ્યવસ્થા $2 સસ્તી છે."),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "બેંક, સહકારી બેંક અને પોસ્ટ ઓફિસ ડિપોઝિટના તમારા વ્યાજમાંથી $1 જૂની વ્યવસ્થામાં બાદ મળી શકે$2. એન્યુઇટી અને બીજી આવક ગણાતી નથી."),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "જો ડિપોઝિટનું તમારું આખું $1 વ્યાજ એક જ બેંકમાં હોય, તો એ બેંક તેના પર 10% TDS ($2) કાપે છે કારણ કે તે ₹1 લાખથી વધુ છે, સિવાય કે તમે Form 121 આપો. "
     "ઘણી બેંકોનું વ્યાજ દરેક બેંકમાં અલગ ગણાય છે."),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "દરેક બેંક, પોસ્ટ ઓફિસ કે સહકારી બેંકમાં વ્યાજ વર્ષે ₹1 લાખ કે ઓછું રહે ત્યાં સુધી ડિપોઝિટના તમારા $1ના વ્યાજ પર TDS કપાતો નથી."),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "નવી વ્યવસ્થામાં $1, જૂનીમાં $2, પેન્શનથી વધુ નહીં"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 સુધી શૂન્ય; રિબેટ (rebate) $2 સુધીની આવકને ટેક્સ-ફ્રી કરે છે"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "ડિપોઝિટ અને SCSSના વ્યાજના $1 સુધી"),
    (r"^Nil up to " + A + r" for your age$", "તમારી ઉંમર માટે $1 સુધી શૂન્ય"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 વર્ષની ઉંમરે તમે $2 જૂથમાં છો: જૂની વ્યવસ્થામાં આવકના પહેલા $3 ટેક્સ-ફ્રી છે."),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 વર્ષની ઉંમરે તમે $2 જૂથમાં છો: જૂની વ્યવસ્થામાં આવકના પહેલા $3 ફક્ત નિવાસીઓ માટે ટેક્સ-ફ્રી છે, એટલે બિન-નિવાસીઓ પર ટેક્સ ₹2.5 લાખથી ઉપર શરૂ થાય છે."),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "વરિષ્ઠ નાગરિક તરીકે $1 માટે મારો ટેક્સ: $3 વ્યવસ્થામાં $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, એન્યુઇટી કે ભાડું",
    "Open if you have any other income":
        "બીજી કોઈ આવક હોય તો ખોલો",
})
