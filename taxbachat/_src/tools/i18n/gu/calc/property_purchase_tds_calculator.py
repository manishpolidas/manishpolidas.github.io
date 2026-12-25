"""Gujarati page gu/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "સ્ટેમ્પ ડ્યૂટી મૂલ્ય"   # stamp duty value

PAGE = dict(
    name="મિલકત ખરીદી પર TDS",
    title=f"મિલકત ખરીદી પર TDS કેલ્ક્યુલેટર (ખરીદનાર માટે), ગુજરાતીમાં | {C.SITE_NAME}",
    desc="નિવાસી પાસેથી મકાન, ફ્લેટ કે પ્લોટ ખરીદો છો? દરેક હપ્તા પર 1% TDS, દરેક ખરીદનારનો હિસ્સો, વેચનારને મળતી રકમ "
         "અને Form 141ની છેલ્લી તારીખ જુઓ.",
    blurb="નિવાસી પાસેથી મિલકત ખરીદો છો? દરેક હપ્તા પર 1% TDS, દરેક ખરીદનારનો હિસ્સો, વેચનારને મળતી રકમ અને Form 141ની "
          "છેલ્લી તારીખો.",
    h1="મિલકત ખરીદી પર TDS કેલ્ક્યુલેટર: ખરીદનાર માટે 1% TDS",
    lede=f"જો તમે કોઈ નિવાસી પાસેથી મકાન, ફ્લેટ કે પ્લોટ ખરીદો અને કિંમત કે {_SDV} ₹50 લાખ કે વધુ હોય, તો વેચનારને "
         "પૈસા આપતાં પહેલાં તમે બેમાંથી જે વધુ હોય તેના 1% કાપો છો. કિંમત, ખરીદનાર, વેચનાર અને દરેક ચુકવણી નાખો, અને TDS, "
         "વેચનારને મળતી રકમ અને જમા કરવાની છેલ્લી તારીખ જુઓ.",
    small=f"ટેક્સ વર્ષ {Y}, નિવાસી વેચનાર પાસેથી મકાન, ફ્લેટ કે બિન-ખેતીની જમીનની ખરીદી. મોડું કાપવા કે જમા કરવાનું વ્યાજ અને ફી અહીં "
          "ગણાતાં નથી. " + SHORT,
    secs=[("હિસાબ કેવી રીતે થાય છે", [
        f"<b>કિંમત અને {_SDV} ચકાસો.</b> TDS ત્યારે લાગે છે જ્યારે કિંમત કે {_SDV} ₹50 લાખ કે વધુ હોય, અને એ બેમાંથી જે વધુ "
        "હોય તેના 1% હોય છે, આખી રકમ પર, ફક્ત ₹50 લાખથી ઉપરના ભાગ પર નહીં. આવકવેરા અધિનિયમ, 2025ની કલમ 393(1), કોષ્ટક "
        "(Table) item 3(i) (જૂની કલમ 194IA) અને તેની Note 3; Finance Act, 2026ની કલમ 84(a) આ Noteને 1 એપ્રિલ 2026થી item "
        "3(i) પર લાગુ કરે છે. ગ્રામીણ વિસ્તારની ખેતીની જમીન પર નહીં; વેચનાર બિન-નિવાસી હોય તો પણ નહીં.",
        f"<b>દરેક ચુકવણી પર દર લગાવો.</b> દરેક હપ્તાના 1%, ટોકન અને એડવાન્સ પણ. જ્યાં {_SDV} વધુ છે, ત્યાં દરેક ચુકવણીનો TDS તેના "
        f"હિસાબે વધે છે: {_SDV}માં એ ચુકવણીનો હિસ્સો. કોઈ વેચનારનો PAN ન હોય કે નિષ્ક્રિય (inoperative) હોય, તો એ વેચનારના "
        "હિસ્સા પર 20% (કલમ 397).",
        "<b>વહેંચો.</b> દરેક ખરીદનાર પોતાના હિસ્સા પર TDS કાપે છે; દરેક વેચનારના હિસ્સા પર PAN અલગથી જોવાય છે.",
        "<b>જમા કરો.</b> કપાતનો મહિનો પૂરો થયાના 30 દિવસની અંદર, ઈ-ફાઇલિંગ પોર્ટલ પર Form 141 ચલણ-સહ-સ્ટેટમેન્ટથી. TAN "
        "જરૂરી નથી. વેચનાર TDS સર્ટિફિકેટ TRACES પોર્ટલ પરથી ડાઉનલોડ કરી શકે (Form 141 FAQs 11 અને 22)."]),
          ("ઉદાહરણ", [
        "₹75 લાખ, ₹25 લાખના ત્રણ હપ્તામાં. કિંમત ₹50 લાખથી વધુ છે, એટલે દરેક હપ્તા પર 1%: ₹25,000 કાપ્યા અને વેચનારને "
        "₹24,75,000 આપ્યા, કુલ ₹75,000 TDS. બે સરખા ખરીદનાર હોય તો દરેક હપ્તામાંથી દરેક ₹12,500 કાપે છે."]),
          ("ખાસ સ્થિતિઓ", [
        f"<b>કિંમત ₹49 લાખ, {_SDV} ₹52 લાખ.</b> {_SDV} ₹50 લાખ કે વધુ છે, એટલે TDS લાગે છે: ₹52 લાખના 1%, ₹52,000, "
        "ભલે તમે વેચનારને ₹49 લાખમાંથી ₹52,000 બાદ કરીને આપો.",
        f"<b>કિંમત ₹60 લાખ, {_SDV} ₹55 લાખ.</b> કિંમત વધુ છે, એટલે TDS ₹60 લાખના 1%, ₹60,000.",
        "<b>દરેક ખરીદનારનો હિસ્સો ₹50 લાખથી ઓછો, પણ કુલ તેનાથી વધુ.</b> મર્યાદા બધા ખરીદનારો તરફથી બધા વેચનારોને અપાયેલી કુલ "
        "રકમ પર જોવાય છે (Note 1), એટલે દરેક ખરીદનાર પોતાના હિસ્સા પર TDS કાપે છે.",
        "<b>બિન-નિવાસી (NRI) વેચનાર.</b> અલગ નિયમ, કેપિટલ ગેઇનના દરે: "
        "<a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI મિલકત TDS કેલ્ક્યુલેટર</a> (અંગ્રેજીમાં) જુઓ.",
        "<b>ગ્રામીણ વિસ્તારની ખેતીની જમીન</b> પર આ TDS લાગતો નથી.",
        "મોડું કાપવા કે જમા કરવાનું વ્યાજ અને લેટ ફી અહીં ગણાતાં નથી; જૂના દર મહિને 1% અને 1.5% હતા, હાલના નિયમ જુઓ."]),
          ("સવાલ", [
        "<b>શું TAN જોઈએ?</b> ના. વ્યક્તિઓ ઈ-ફાઇલિંગ પોર્ટલ પર Form 141 ચલણ-સહ-સ્ટેટમેન્ટ ભરે છે.",
        "<b>TDSનો બોજ કોના પર છે?</b> વેચનાર પર. તમે તેને કિંમતમાંથી TDS બાદ કરીને આપો છો, અને તે પોતાના રિટર્નમાં TDSનો દાવો કરે છે.",
        f"<b>TDS {_SDV} પર લાગે છે કે કિંમત પર?</b> જે વધુ હોય તેના પર (કલમ 393(1) Table item 3(i) અને Note 3). {_SDV} નાખો, "
        "આ કેલ્ક્યુલેટર વધુ હોય તે આંકડો લે છે."])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "દરેક ચુકવણીના 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN વિનાના વેચનાર પર 20%, બાકી પર 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "મિલકત",
    "Price you pay, in all": "તમે ચૂકવો છો તે કુલ કિંમત", "As in the agreement": "કરાર મુજબ",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "રજિસ્ટ્રેશનના કાગળો પરથી રાજ્યનું મૂલ્ય. એ કિંમત કરતાં વધુ હોય તો TDS એના પર. ખાલી: કિંમત જેટલું",
    "What is it?": "એ શું છે?", "House, flat, shop or plot": "મકાન, ફ્લેટ, દુકાન કે પ્લોટ",
    "Agricultural land in a rural area": "ગ્રામીણ વિસ્તારની ખેતીની જમીન",
    "Is the seller a resident?": "શું વેચનાર નિવાસી છે?", "Resident in India": "ભારતના નિવાસી", "Non-resident (NRI)": "બિન-નિવાસી (NRI)",
    "Sellers": "વેચનાર", "Seller": "વેચનાર", "Add a seller": "વેચનાર ઉમેરો",
    "Share of the price (%)": "કિંમતમાં હિસ્સો (%)", "Blank: shared equally": "ખાલી: સરખે ભાગે",
    "Valid PAN": "માન્ય PAN", "No PAN or inoperative": "PAN નથી કે નિષ્ક્રિય",
    "Buyers (you and co-buyers)": "ખરીદનાર (તમે અને સહ-ખરીદનાર)", "Buyer": "ખરીદનાર", "Add a buyer": "ખરીદનાર ઉમેરો",
    "Payments (instalments)": "ચુકવણી (હપ્તા)", "Payment": "ચુકવણી", "Add a payment": "ચુકવણી ઉમેરો",
    "Date": "તારીખ", "Amount": "રકમ",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "ટોકન, એડવાન્સ અને દરેક હપ્તો. ખાલી: આખી કિંમત એક સાથે, તારીખ વિના, ચૂકવાય છે.",
    f"Property TDS, tax year {Y}": f"મિલકત પર TDS, ટેક્સ વર્ષ {Y}",
    "Enter the price to see the TDS.": "TDS જોવા કિંમત નાખો.",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "તમે ચૂકવો છો તે કિંમત નાખો.",
    "No TDS on agricultural land in a rural area": "ગ્રામીણ વિસ્તારની ખેતીની જમીન પર TDS નથી",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "આ TDS મકાન, ફ્લેટ, દુકાન અને બીજી જમીન માટે છે. જમીન અધિનિયમની વ્યાખ્યા મુજબ ગ્રામીણ ખેતીની જમીન છે કે નહીં તે ચકાસો.",
    "An NRI seller is a different rule": "NRI વેચનારનો નિયમ જુદો છે",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% નહીં, કેપિટલ ગેઇનના દરે કાપો. NRI મિલકત TDS કેલ્ક્યુલેટર જુઓ.",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": "TDS નહીં: કિંમત અને સ્ટેમ્પ ડ્યૂટી મૂલ્ય ₹50 લાખથી ઓછાં છે",
    "No TDS: the price is under ₹50 lakh": "TDS નહીં: કિંમત ₹50 લાખથી ઓછી છે",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        "કિંમત કે સ્ટેમ્પ ડ્યૂટી મૂલ્ય ₹50 લાખ કે વધુ હોય ત્યારે TDS લાગે છે, બેમાંથી જે વધુ હોય તેના 1%.",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "આવકવેરા અધિનિયમ, 2025ની કલમ 393(1) Table item 3(i) અને તેની Note 3 (જૂની 194IA). આ માહિતી છે, સલાહ નથી.",
    "Information, not advice.": "આ માહિતી છે, સલાહ નથી.",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "દરેક ખરીદનારનો હિસ્સો ₹50 લાખથી ઓછો છે, પણ આખી કિંમત નહીં. મર્યાદા બધા ખરીદનારો બધા વેચનારોને મળીને જે ચૂકવે તેના પર જોવાય છે "
        "(Table item 3ની Note 1), એટલે દરેક ખરીદનાર કાપે છે.",
    # the payments table
    "Paid to seller": "વેચનારને ચૂકવ્યા", "Form 141 due": "Form 141 ભરવાની તારીખ", "Add the date": "તારીખ ઉમેરો",
    "Total": "કુલ",
    # result rows and working
    "Price": "કિંમત", "Stamp duty value (TDS worked on this)": "સ્ટેમ્પ ડ્યૂટી મૂલ્ય (TDS આના પર ગણ્યો)",
    "TDS rate": "TDSનો દર", "1% (20% for a seller with no PAN)": "1% (PAN વિનાના વેચનાર માટે 20%)",
    "Total TDS": "કુલ TDS", "Net paid to seller": "વેચનારને ચોખ્ખા ચૂકવ્યા",
    "Test": "શરત",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        "કિંમત કે સ્ટેમ્પ ડ્યૂટી મૂલ્ય ₹50 લાખ કે વધુ; TDS વધુ હોય તેના પર, સ્ટેમ્પ ડ્યૂટી મૂલ્ય",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        "કિંમત કે સ્ટેમ્પ ડ્યૂટી મૂલ્ય ₹50 લાખ કે વધુ; TDS વધુ હોય તેના પર, કિંમત",
    "Rate": "દર", "1%, 20% where the seller gave no PAN (section 397)": "1%, વેચનારે PAN ન આપ્યો હોય ત્યાં 20% (કલમ 397)",
    "Section 393(1) item 3(i)": "કલમ 393(1) item 3(i)",
    "Each payment, each seller’s share": "દરેક ચુકવણી, દરેક વેચનારનો હિસ્સો",
    # what to do (hint)
    "What to do.": "શું કરવું.",
    "Get each seller’s PAN before the first payment.": "પહેલી ચુકવણી પહેલાં દરેક વેચનારનો PAN લઈ લો.",
    "Deduct from every payment, the token and advances too.": "દરેક ચુકવણીમાંથી કાપો, ટોકન અને એડવાન્સમાંથી પણ.",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "કપાતનો મહિનો પૂરો થયાના 30 દિવસની અંદર ઈ-ફાઇલિંગ પોર્ટલ પર Form 141 ચલણ-સહ-સ્ટેટમેન્ટથી TDS જમા કરો. TAN જરૂરી નથી.",
    "Give the seller the certificate from the portal.": "વેચનારને પોર્ટલ પરથી મળેલું સર્ટિફિકેટ આપો.",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>શું કરવું.</b><ol><li>પહેલી ચુકવણી પહેલાં દરેક વેચનારનો PAN લઈ લો.</li><li>દરેક ચુકવણીમાંથી કાપો, ટોકન અને એડવાન્સમાંથી પણ.</li>"
        "<li>કપાતનો મહિનો પૂરો થયાના 30 દિવસની અંદર ઈ-ફાઇલિંગ પોર્ટલ પર Form 141 ચલણ-સહ-સ્ટેટમેન્ટથી TDS જમા કરો. TAN "
        "જરૂરી નથી.</li><li>વેચનારને પોર્ટલ પરથી મળેલું સર્ટિફિકેટ આપો.</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "હિસ્સાનો સરવાળો 100% થતો નથી: તેને 100%ના પ્રમાણમાં બદલ્યા છે.",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} પર ગણેલો TDS એક ચુકવણી કરતાં વધુ છે, એટલે તે આખી ચુકવણી જેટલો બતાવ્યો છે: તમે નાખેલું {_SDV} ચકાસી લો.",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141ની છેલ્લી તારીખો જોવા દરેક ચુકવણીની તારીખ નાખો.",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "મોડું કાપવા કે જમા કરવાનું વ્યાજ અને ફી અહીં ગણાતાં નથી. આ માહિતી છે, સલાહ નથી.",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     "1% નહીં, કેપિટલ ગેઇનના દરે કાપો. <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI મિલકત TDS "
     "કેલ્ક્યુલેટર</a> (અંગ્રેજીમાં) જુઓ."),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "ખરીદનાર $1નો TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "ખરીદનાર $1નો TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "વેચનાર $1ને મળે છે ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "કુલ TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 ચુકવણી, કુલ $2: વેચનારને $3 મળે છે. $4, {_SDV}ના હિસાબે વધારીને."),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 ચુકવણી, કુલ $2: વેચનારને $3 મળે છે. $4."),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, કિંમત કરતાં વધુ છે, એટલે TDS {_SDV}ના 1% છે: દરેક ચુકવણી પર, $2માં તેનો હિસ્સો. વેચનારને તો પણ કિંમતમાંથી "
     "આ TDS બાદ કરીને જ મળે છે."),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "ચુકવણીઓનો સરવાળો $1 થાય છે, કિંમત $2 નહીં: ચકાસો."),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"મિલકત પર TDS: $2ની કિંમત પર $1 ({_SDV} $3). વેચનારને $4 મળે છે."),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "મિલકત પર TDS: $2ની કિંમત પર $1. વેચનારને $3 મળે છે."),
]
