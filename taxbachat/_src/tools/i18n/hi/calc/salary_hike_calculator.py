"""Hindi page hi/salary-hike-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pay.py (hike_form, with where_fields()), static/t/pay-hike.js with t/pay-core.js.
Amounts in PAGE are read from static/tax.js (taxjs.F), not typed."""
import re

import config as C
import taxjs

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_L12 = taxjs.rupees(taxjs.F.L["rebateNew"]).replace("lakh", "लाख")   # ₹12 लाख

PAGE = dict(
    name="वेतन बढ़ोतरी (हाइक) कैलकुलेटर",
    title=f"सैलरी हाइक कैलकुलेटर हिन्दी में: बढ़ोतरी से हाथ में कितना बढ़ेगा, {Y} | {C.SITE_NAME}",
    desc="अपना CTC और बढ़ोतरी डालें और देखें कि PF, पेशेवर कर और आयकर के बाद हर महीने हाथ में कितना बढ़ेगा।",
    blurb=f"बढ़ोतरी से PF, पेशेवर कर और आयकर के बाद हर महीने हाथ में असल में कितना बढ़ता है, और क्या आप {_L12} की रेखा पार करते हैं।",
    h1="सैलरी हाइक कैलकुलेटर",
    lede=f"अपना CTC और बढ़ोतरी डालें, प्रतिशत में या नए CTC के रूप में। आप देखेंगे कि हर महीने बैंक खाते में कितना ज़्यादा आएगा, "
         f"बढ़े हुए वेतन पर कितना कर लगेगा, और क्या बढ़ोतरी आपको {_L12} की उस रेखा के पार ले जाती है जहाँ छूट (rebate) ख़त्म होने लगती है।",
    small="मूल वेतन (basic) CTC का उतना ही हिस्सा रहता है, पूरी बढ़ोतरी तय वेतन में है, और PF, ग्रेच्युटी और पेशेवर कर पहले और बाद में "
          "एक ही तरह निकाले गए हैं। कर निवासी के लिए है, जिसकी और कोई आय नहीं, और बारह महीनों में बराबर बँटा है। पुरानी व्यवस्था में "
          "आपके डाले किराए से HRA छूट भी गिनी गई है। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "हर CTC में से नियोक्ता का PF और ग्रेच्युटी निकालकर वह तय वेतन मिलता है जो आपको दिया जाता है; फिर आपका अपना PF और पेशेवर कर घटता है। "
        "मूल वेतन का हिस्सा दोनों बार एक जैसा रखा गया है।",
        "दोनों वेतनों पर कर उन्हीं स्लैब, छूट (rebate), सरचार्ज और उपकर (cess) से निकलता है जो इस साइट पर हर जगह हैं, नई और पुरानी, दोनों व्यवस्थाओं में।",
        "हाथ में आने वाले वेतन का अंतर ही बढ़ोतरी की असली क़ीमत है। अतिरिक्त कर को अतिरिक्त वेतन से भाग देने पर बढ़ोतरी पर कर की दर मिलती है।"]),
          ("बढ़ोतरी दिखने से कम क्यों लगती है", [
        "CTC वेतन नहीं है: CTC की बढ़ोतरी का कुछ हिस्सा नियोक्ता के PF और ग्रेच्युटी में जाता है, क्योंकि वे मूल वेतन का हिस्सा हैं।",
        "मूल वेतन बढ़ने से आपका PF भी बढ़ता है। यह आपका ही पैसा है, जो PF खाते में जमा रहता है, पर हाथ में नहीं आता।",
        "स्लैब की रेखा के ऊपर की आय पर अगली दर लगती है।",
        f"नई व्यवस्था में {_L12} तक की कर योग्य आय पर कर नहीं। उसके ठीक ऊपर मार्जिनल रिलीफ़ (marginal relief) कर को {_L12} से ऊपर की आय तक सीमित रखता है; "
        "उस छोटे हिस्से में बढ़े वेतन पर कर बहुत ज़्यादा होता है, फिर स्लैब की दर पर लौट आता है।",
        "कुछ राज्यों में वेतन एक सीमा पार करने पर पेशेवर कर बढ़ जाता है।"])])

L = r"(₹[\d,.]+(?: lakh| crore)?)"     # T.lakh(): ₹13 lakh, ₹20.7 lakh, ₹100
PCT = r"(-?[\d.]+%)"


def _s(rx, hi):
    """A sentence alone, or followed by more sentences (translated in turn)."""
    n = re.compile(rx).groups + 1
    return [("^" + rx + "$", hi), ("^" + rx + " (.+)$", hi + " $" + str(n))]


W = {}

E = {
    # salary-hike-calculator: the form (tools/pay.py hike_form)
    "Your pay and the hike": "आपका वेतन और बढ़ोतरी",
    "Current yearly CTC": "अभी का सालाना CTC",
    "The total your employer spends on you in a year": "नियोक्ता साल भर में आप पर जो कुल ख़र्च करता है",
    "The hike is given as": "बढ़ोतरी किस रूप में है",
    "A percentage": "प्रतिशत में",
    "A new CTC": "नया CTC",
    "Hike, in per cent": "बढ़ोतरी, प्रतिशत में",
    "For example 10 for 10%. A minus sign is not needed for a cut: use the new CTC":
        "जैसे 10% के लिए 10 लिखें। वेतन घटा हो तो माइनस न लगाएँ: नया CTC डालें",
    "New yearly CTC": "नया सालाना CTC",
    "Used when you choose ‘A new CTC’": "तब लिया जाता है जब आप ‘नया CTC’ चुनें",
    "The ceiling is ₹25,000 a month since 17 September 2026": "17 सितंबर 2026 से यह सीमा ₹25,000 महीना है",
    "Overrides the table": "राज्य की तालिका की जगह यही लिया जाएगा",
    "Your own PF already counts. Old regime only. 80C is now section 123":
        "आपका अपना PF पहले से गिना गया है। सिर्फ़ पुरानी व्यवस्था में। 80C अब धारा 123 है",
    "80D, home-loan interest, NPS 80CCD(1B); now sections 126, 22 and 124":
        "80D, होम लोन का ब्याज, NPS 80CCD(1B); अब धारा 126, 22 और 124",
    "auto": "अपने-आप",
    "Your new in-hand salary": "आपका नया इन-हैंड वेतन",
    "Compare job offers": "नौकरी के ऑफ़र की तुलना",
    # salary-hike-calculator: what static/t/pay-hike.js writes (and pay-core.js's errors)
    "Enter your CTC and the hike to see what you keep.": "अपना CTC और बढ़ोतरी डालें, और देखें कि हाथ में कितना आता है।",
    "Enter your current yearly CTC.": "अपना अभी का सालाना CTC डालें।",
    "Enter the new CTC you have been offered.": "आपको जो नया CTC ऑफ़र हुआ है, वह डालें।",
    "Enter the hike as a percentage, or switch to ‘New CTC’.": "बढ़ोतरी प्रतिशत में डालें, या ‘नया CTC’ चुनें।",
    "The new CTC is the same as your current one, so nothing changes.": "नया CTC आपके अभी के CTC जितना ही है, इसलिए कुछ नहीं बदलता।",
    "Enter your CTC to start.": "शुरू करने के लिए अपना CTC डालें।",
    "After employer PF, gratuity and variable pay nothing is left to pay you each month. Check the figures.":
        "नियोक्ता के PF, ग्रेच्युटी और परिवर्तनशील वेतन के बाद हर महीने देने को कुछ नहीं बचता। आँकड़े जाँचें।",
    "In hand a month": "हर महीने हाथ में",
    "Tax on the extra pay": "बढ़े वेतन पर कर", "Tax on the less pay": "घटे वेतन पर कर",
    "Tax as a share of the extra pay": "बढ़े वेतन में कर का हिस्सा", "Tax as a share of the less pay": "घटे वेतन में कर का हिस्सा",
    "Taken by PF and professional tax": "PF और पेशेवर कर में गया",
    "Now": "अभी", "After": "बाद में", "Change": "बदलाव",
    "Fixed pay you receive": "आपको मिलने वाला तय वेतन",
    "Your PF": "आपका PF",
    "The change in CTC": "CTC में बदलाव",
    "Your PF changes by": "आपके PF में बदलाव",
    "Professional tax changes by": "पेशेवर कर में बदलाव",
    "Tax before the change": "बदलाव से पहले कर", "Tax after the change": "बदलाव के बाद कर",
    "The difference": "अंतर",
    "Take-home extra each year": "हर साल हाथ में ज़्यादा", "Take-home less each year": "हर साल हाथ में कम",
    "Take-home extra each month": "हर महीने हाथ में ज़्यादा", "Take-home less each month": "हर महीने हाथ में कम",
    "Extra pay less PF, professional tax and tax": "बढ़ा वेतन, घटा PF, पेशेवर कर और कर",
    "A twelfth of that, on fixed pay (tax spread evenly)": "उसका बारहवाँ हिस्सा, तय वेतन पर (कर बराबर बँटा हुआ)",
    "The hike is assumed to be all fixed pay, with basic pay, HRA share and PF treated the same before and after. Variable pay is left out. Tax is spread evenly over twelve months.":
        "पूरी बढ़ोतरी तय वेतन में मानी गई है, और मूल वेतन, HRA का हिस्सा और PF पहले और बाद में एक ही तरह गिने गए हैं। "
        "परिवर्तनशील वेतन छोड़ दिया गया है। कर बारह महीनों में बराबर बँटा है।",
    "Part of the hike goes to your employer’s PF and gratuity, which are in your CTC but not in your pay.":
        "बढ़ोतरी का कुछ हिस्सा नियोक्ता के PF और ग्रेच्युटी में जाता है, जो आपके CTC में हैं पर वेतन में नहीं।",
    "Choose your state": "अपना राज्य चुनें",
    "for professional tax; it is left out for now.": "ताकि पेशेवर कर गिना जाए; अभी यह छोड़ा गया है।",
    "<b>Choose your state</b> for professional tax; it is left out for now.": "पेशेवर कर के लिए <b>अपना राज्य चुनें</b>; अभी यह छोड़ा गया है।",
    "You are in the marginal relief stretch": "आप मार्जिनल रिलीफ़ वाले हिस्से में हैं",
}

P = [
    # salary-hike-calculator: what static/t/pay-hike.js writes
    (r"^What your hike adds, (\d{4}-\d{2})$", "आपकी बढ़ोतरी से क्या बढ़ता है, $1"),
    (r"^You take home " + _EM + A + _EM2 + r" more a month$", "आपके हाथ में हर महीने $1$2$3 ज़्यादा आएँगे"),
    (r"^You take home " + _EM + A + _EM2 + r" less a month$", "आपके हाथ में हर महीने $1$2$3 कम आएँगे"),
    (r"^A " + PCT + r" hike from " + L + r" to " + L + r" CTC leaves you " + A + r" better off a year in the (new|old) regime: about ₹(\d+) of every ₹100 of hike in CTC reaches your bank account\.$",
     "CTC में $1 की बढ़ोतरी ($2 से $3) से $5 व्यवस्था में आपके हाथ में साल में $4 ज़्यादा आते हैं: CTC की हर ₹100 की बढ़ोतरी में से लगभग ₹$6 आपके बैंक खाते तक पहुँचते हैं।"),
    (r"^A " + PCT + r" cut from " + L + r" to " + L + r" CTC leaves you " + A + r" worse off a year in the (new|old) regime: about ₹(\d+) of every ₹100 of cut in CTC reaches your bank account\.$",
     "CTC में $1 की कटौती ($2 से $3) से $5 व्यवस्था में आपके हाथ में साल में $4 कम आते हैं: CTC की हर ₹100 की कटौती में से लगभग ₹$6 आपके बैंक खाते पर असर डालते हैं।"),
    (r"^Income tax, (new|old) regime$", "आयकर, $1 व्यवस्था"),
    (r"^" + A + r" to " + A + r"$", "$1 से $2"),
    (r"^" + PCT + r" hike: " + A + r" to " + A + r"$", "$1 बढ़ोतरी: $2 से $3"),
    (r"^" + PCT + r" cut: " + A + r" to " + A + r"$", "$1 कटौती: $2 से $3"),
    (r"^CTC less employer PF, gratuity at ([\d.]+%) of basic; basic is " + PCT + r" of CTC$",
     "CTC में से नियोक्ता का PF और ग्रेच्युटी (मूल वेतन का $1) घटाकर; मूल वेतन CTC का $2 है"),
    (r"^" + PCT + r" of basic pay$", "मूल वेतन का $1"),
    (r"^" + PCT + r" of basic pay up to the wage ceiling$", "मूल वेतन का $1, वेतन सीमा (wage ceiling) तक"),
    (r"^Current CTC: (.+)$", "अभी का CTC: $1"),
    (r"^New CTC: (.+)$", "नया CTC: $1"),
    (r"^Basic pay of " + A + r" is more than the " + A + r" your fixed pay leaves after PF, gratuity and variable pay\. Lower the basic share\.$",
     "मूल वेतन $1, PF, ग्रेच्युटी और परिवर्तनशील वेतन के बाद बचे तय वेतन $2 से ज़्यादा है। मूल वेतन का हिस्सा कम करें।"),
    (r"^A " + PCT + r" hike adds about " + A + r" a month to my take-home\.$", "$1 की बढ़ोतरी से मेरे हाथ में हर महीने लगभग $2 ज़्यादा आते हैं।"),
    # the hint: a bold heading, then sentences
    (r"^<b>Still under the " + L + r" line\.</b> (.+)$", "<b>अब भी $1 की रेखा से नीचे।</b> $2"),
    (r"^Still under the " + L + r" line\.$", "अब भी $1 की रेखा से नीचे।"),
    (r"^<b>This crosses the " + L + r" line\.</b> (.+)$", "<b>इससे आप $1 की रेखा पार करते हैं।</b> $2"),
    (r"^This crosses the " + L + r" line\.$", "इससे आप $1 की रेखा पार करते हैं।"),
    (r"^<b>This takes you under the " + L + r" line\.</b> (.+)$", "<b>इससे आप $1 की रेखा से नीचे आ जाते हैं।</b> $2"),
    (r"^This takes you under the " + L + r" line\.$", "इससे आप $1 की रेखा से नीचे आ जाते हैं।"),
    (r"^<b>Tax on the extra pay\.</b> (.+)$", "<b>बढ़े वेतन पर कर।</b> $1"),
    (r"^<b>Tax on the less pay\.</b> (.+)$", "<b>घटे वेतन पर कर।</b> $1"),
    (r"^Tax on the extra pay\.$", "बढ़े वेतन पर कर।"), (r"^Tax on the less pay\.$", "घटे वेतन पर कर।"),
    (r"^<b>You are in the marginal relief stretch</b> (.+)$", "<b>आप मार्जिनल रिलीफ़ (marginal relief) वाले हिस्से में हैं</b>, $1"),
]
P += _s(r"Taxable income stays at or below " + L + r" \(" + L + r" after the hike\), so the rebate keeps your tax at nil\.",
        "कर योग्य आय $1 या उससे कम रहती है (बढ़ोतरी के बाद $2), इसलिए छूट (rebate) से आपका कर शून्य रहता है।")
P += _s(r"Taxable income stays at or below " + L + r" \(" + L + r" after the change\), so the rebate keeps your tax at nil\.",
        "कर योग्य आय $1 या उससे कम रहती है (बदलाव के बाद $2), इसलिए छूट (rebate) से आपका कर शून्य रहता है।")
P += _s(r"Your taxable income goes from " + L + r" to " + L + r"\. Above " + L + r" the rebate fades out through marginal relief: your tax is capped at the income above the line, so almost all of the part over " + L + r" goes in tax for now\.",
        "आपकी कर योग्य आय $1 से $2 हो जाती है। $3 से ऊपर छूट (rebate) मार्जिनल रिलीफ़ के ज़रिए धीरे-धीरे ख़त्म होती है: आपका कर रेखा से ऊपर की आय तक सीमित रहता है, "
        "इसलिए अभी $4 से ऊपर का लगभग पूरा हिस्सा कर में चला जाता है।")
P += _s(r"Your taxable income goes from " + L + r" to " + L + r"\. Above " + L + r" the rebate fades out through marginal relief: your tax is capped at the income above the line\.",
        "आपकी कर योग्य आय $1 से $2 हो जाती है। $3 से ऊपर छूट (rebate) मार्जिनल रिलीफ़ के ज़रिए धीरे-धीरे ख़त्म होती है: आपका कर रेखा से ऊपर की आय तक सीमित रहता है।")
P += _s(r"just above " + L + r", where most of each extra rupee goes in tax\. The effect fades out by about " + L + r" of taxable income\.",
        "$1 के ठीक ऊपर, जहाँ हर अतिरिक्त रुपये का ज़्यादातर हिस्सा कर में जाता है। यह असर लगभग $2 की कर योग्य आय तक ख़त्म हो जाता है।")
P += _s(r"Your taxable income falls from " + L + r" to " + L + r", so the rebate brings the tax to nil\.",
        "आपकी कर योग्य आय $1 से घटकर $2 हो जाती है, इसलिए छूट (rebate) से कर शून्य हो जाता है।")
P += _s(r"Taxable income goes from " + L + r" to " + L + r"\. The extra pay is taxed at " + PCT + r" on average\.",
        "कर योग्य आय $1 से $2 हो जाती है। बढ़े वेतन पर औसतन $3 कर लगता है।")
P += _s(r"Professional tax also moves, from " + A + r" to " + A + r" a year\.", "पेशेवर कर भी बदलता है, साल में $1 से $2।")
