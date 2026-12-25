"""Hindi page hi/first-job-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pay.py (first_form), static/t/pay-first.js with t/pay-core.js.
Amounts in PAGE are read from static/tax.js (taxjs.F), not typed."""
import re

import config as C
import taxjs

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, EM as _EM, EM2 as _EM2, MONTHS, RS

Y = C.TAX_YEAR
_L12 = taxjs.rupees(taxjs.F.L["rebateNew"]).replace("lakh", "लाख")   # ₹12 लाख

PAGE = dict(
    name="पहली नौकरी का कर",
    title=f"पहली नौकरी का कर कैलकुलेटर हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="इस साल नौकरी शुरू की? देखें कि इस कर वर्ष में कितना वेतन मिलेगा, कितना कर बनेगा, कितना TDS कटेगा और रिटर्न भरना है या नहीं।",
    blurb=f"इस साल नौकरी शुरू की? कर वर्ष {Y} का वेतन, कर (अक्सर शून्य), नियोक्ता का TDS और रिटर्न भरना है या नहीं।",
    h1="पहली नौकरी का कर कैलकुलेटर",
    lede="अपना CTC और नौकरी शुरू करने का महीना डालें। आप देखेंगे कि इस कर वर्ष में कितना वेतन मिलेगा, उस पर कितना कर बनेगा (जो अक्सर शून्य होता है), "
         "नियोक्ता को कितना TDS काटना चाहिए, और फिर भी रिटर्न भरना चाहिए या नहीं।",
    small="माना गया है कि आप चुने गए महीने की पहली तारीख़ को जुड़ते हैं और कर वर्ष के अंत तक रहते हैं, सिर्फ़ यही वेतन (और जो आप डालें) कमाते हैं, "
          "और 60 से कम उम्र के निवासी हैं। CTC में नियोक्ता का PF और ग्रेच्युटी शामिल माने गए हैं। कर उन्हीं महीनों के वेतन पर है जिनमें आप काम करते हैं। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "महीने गिनें: कर वर्ष अप्रैल से मार्च तक चलता है। जुलाई में जुड़े तो उसके 9 महीने काम किया, इसलिए इस साल सिर्फ़ 9 महीने का वेतन कर योग्य है।",
        "CTC से वेतन: नियोक्ता का PF और ग्रेच्युटी CTC से निकलकर तय वेतन बनता है; साल के हिस्से का वेतन उन्हीं महीनों का तय वेतन है जिनमें आप काम करते हैं।",
        f"कर: मानक कटौती (standard deduction) घटती है, और बाक़ी स्लैब और छूट (rebate) तय करते हैं। नई व्यवस्था में निवासी को {_L12} तक की कर योग्य आय पर कोई कर नहीं।",
        "TDS और रिटर्न: नियोक्ता आयकर अधिनियम, 2025 की धारा 392 के तहत काम के महीनों में स्रोत पर कर (TDS) काटता है; रिटर्न से साल का हिसाब पूरा होता है।"]),
          ("कोई कर न बने, तब भी रिटर्न भरें?", [
        "ज़रूरी है, अगर कटौतियों से पहले आपकी आय मूल छूट सीमा से ज़्यादा है।",
        "भरना चाहिए, अगर कोई TDS कटा है: रिफ़ंड सिर्फ़ रिटर्न से मिलता है।",
        "आय के सबूत के लिए भी: वीज़ा, बैंक और मकान-मालिक ITR माँगते हैं।",
        "शुरुआत की सूची: PAN बनवाएँ और आधार से जोड़ें, UAN चालू करें, व्यवस्था जल्दी चुनकर payroll को बताएँ, और मार्च के बाद Form 130 (पहले Form 16) को AIS से मिलाएँ।"])])

_MON = "(" + "|".join(MONTHS) + ")"
_LATE_EN = r"a late return is possible until " + D + r", with a fee of " + A + r", or " + A + r" if your income is over " + RS
_LATE_HI = "देर से रिटर्न $1 तक, $2 की फ़ीस के साथ, भरा जा सकता है; आय $4 से ज़्यादा हो तो फ़ीस $3 है"


def _s(rx, hi):
    """A sentence alone, or followed by more sentences (translated in turn)."""
    n = re.compile(rx).groups + 1
    return [("^" + rx + "$", hi), ("^" + rx + " (.+)$", hi + " $" + str(n))]


def _late(n):
    """_LATE_HI with its $1..$4 moved up by n (when the sentence captures n pieces before it)."""
    return re.sub(r"\$(\d)", lambda m: "$" + str(int(m.group(1)) + n), _LATE_HI)


W = {}

E = {
    # first-job-tax-calculator: the form (tools/pay.py first_form)
    "Your first job": "आपकी पहली नौकरी",
    "Yearly CTC from your offer letter": "ऑफ़र लेटर में लिखा सालाना CTC",
    "The total for a full year": "पूरे साल का कुल",
    "Joining bonus": "जॉइनिंग बोनस",
    "Paid in this tax year, if any": "इस कर वर्ष में मिला हो तो",
    "Other income this year": "इस साल की दूसरी आय",
    "An internship stipend or interest, before or alongside the job": "इंटर्नशिप का स्टाइपेंड या ब्याज, नौकरी से पहले या साथ में",
    "For professional tax": "पेशेवर कर के लिए",
    "Your employer uses the new regime unless you tell it otherwise": "जब तक आप कुछ और न बताएँ, नियोक्ता नई व्यवस्था ही इस्तेमाल करता है",
    "Old regime only": "सिर्फ़ पुरानी व्यवस्था में",
    "Your own PF already counts. Old regime only. 80C is now section 123":
        "आपका अपना PF पहले से गिना गया है। सिर्फ़ पुरानी व्यवस्था में। 80C अब धारा 123 है",
    "80D, education-loan interest (now sections 126 and 129)": "80D, शिक्षा लोन का ब्याज (अब धारा 126 और 129)",
    "Full basic pay": "पूरे मूल वेतन पर", "Wage ceiling only": "सिर्फ़ वेतन सीमा (wage ceiling) तक",
    # first-job-tax-calculator: what static/t/pay-first.js writes
    "Enter your CTC and the month you joined.": "अपना CTC और नौकरी शुरू करने का महीना डालें।",
    "Enter your yearly CTC from the offer letter.": "ऑफ़र लेटर से अपना सालाना CTC डालें।",
    "You owe <em>no tax</em> this year": "इस साल आप पर <em>कोई कर नहीं</em> बनता",
    "You owe no tax this year": "इस साल आप पर कोई कर नहीं बनता",
    "Your employer should cut no tax from your salary.": "नियोक्ता को आपके वेतन से कोई कर नहीं काटना चाहिए।",
    "Months you work this tax year": "इस कर वर्ष में काम के महीने",
    "Salary earned this year": "इस साल कमाया वेतन",
    "Deductions: PF, professional tax and others": "कटौतियाँ: PF, पेशेवर कर और दूसरी",
    "TDS your employer should cut a month": "नियोक्ता को हर महीने कितना TDS काटना चाहिए",
    "In your bank a month, after PF, professional tax and TDS": "PF, पेशेवर कर और TDS के बाद हर महीने बैंक में",
    "File a return.": "रिटर्न भरें।", "File anyway.": "फिर भी रिटर्न भरें।",
    "The new regime": "नई व्यवस्था", "The old regime": "पुरानी व्यवस्था",
    "Choose your state so professional tax is counted.": "अपना राज्य चुनें ताकि पेशेवर कर गिना जाए।",
    "With no tax due, any TDS on your payslips comes back as a refund.": "कोई कर देय नहीं है, इसलिए वेतन पर्ची में कटा कोई भी TDS रिफ़ंड बनकर लौटेगा।",
    "Fixed pay for a full year": "पूरे साल का तय वेतन",
    "Add the joining bonus": "जॉइनिंग बोनस जोड़ें",
    "Taxed as salary in the year you get it": "जिस साल मिले, उसी साल वेतन की तरह कर योग्य",
    "TDS a month": "हर महीने TDS",
    "Your starter checklist": "शुरुआत की आपकी सूची",
    "<b>PAN.</b> Your employer needs it for TDS. Without one, TDS is cut at a much higher rate. Link it to Aadhaar.":
        "<b>PAN।</b> TDS के लिए नियोक्ता को इसकी ज़रूरत है। इसके बिना TDS बहुत ऊँची दर से कटता है। इसे आधार से जोड़ें।",
    "Your employer needs it for TDS. Without one, TDS is cut at a much higher rate. Link it to Aadhaar.":
        "TDS के लिए नियोक्ता को इसकी ज़रूरत है। इसके बिना TDS बहुत ऊँची दर से कटता है। इसे आधार से जोड़ें।",
    "<b>UAN and PF.</b> Your employer creates your Universal Account Number. Activate it and keep it for life: your PF moves with you from job to job.":
        "<b>UAN और PF।</b> नियोक्ता आपका यूनिवर्सल अकाउंट नंबर (UAN) बनाता है। इसे चालू करें और हमेशा रखें: आपका PF एक नौकरी से दूसरी में आपके साथ जाता है।",
    "UAN and PF.": "UAN और PF।",
    "Your employer creates your Universal Account Number. Activate it and keep it for life: your PF moves with you from job to job.":
        "नियोक्ता आपका यूनिवर्सल अकाउंट नंबर (UAN) बनाता है। इसे चालू करें और हमेशा रखें: आपका PF एक नौकरी से दूसरी में आपके साथ जाता है।",
    "<b>Choose your regime.</b> The new regime is the default. If your savings, rent and loans add up to a lot, tell payroll you want the old one, with your investment declaration (Form 124).":
        "<b>अपनी व्यवस्था चुनें।</b> नई व्यवस्था अपने-आप लागू होती है। अगर आपकी बचत, किराया और लोन मिलाकर काफ़ी हैं, तो निवेश घोषणा (Form 124) के साथ payroll को बताएँ कि आप पुरानी व्यवस्था चाहते हैं।",
    "Choose your regime.": "अपनी व्यवस्था चुनें।",
    "The new regime is the default. If your savings, rent and loans add up to a lot, tell payroll you want the old one, with your investment declaration (Form 124).":
        "नई व्यवस्था अपने-आप लागू होती है। अगर आपकी बचत, किराया और लोन मिलाकर काफ़ी हैं, तो निवेश घोषणा (Form 124) के साथ payroll को बताएँ कि आप पुरानी व्यवस्था चाहते हैं।",
    "<b>Bank account.</b> Give payroll the account you want to be paid in and keep it active.":
        "<b>बैंक खाता।</b> payroll को वह खाता दें जिसमें वेतन चाहिए, और उसे चालू रखें।",
    "Bank account.": "बैंक खाता।",
    "Give payroll the account you want to be paid in and keep it active.": "payroll को वह खाता दें जिसमें वेतन चाहिए, और उसे चालू रखें।",
    "<b>Form 130.</b> After the year ends, your employer gives you Form 130 (earlier Form 16), the certificate of salary and TDS. Check it against the AIS in the e-filing portal.":
        "<b>Form 130।</b> साल ख़त्म होने के बाद नियोक्ता आपको Form 130 (पहले Form 16) देता है, जो वेतन और TDS का प्रमाणपत्र है। इसे ई-फ़ाइलिंग पोर्टल के AIS से मिलाएँ।",
    "After the year ends, your employer gives you Form 130 (earlier Form 16), the certificate of salary and TDS. Check it against the AIS in the e-filing portal.":
        "साल ख़त्म होने के बाद नियोक्ता आपको Form 130 (पहले Form 16) देता है, जो वेतन और TDS का प्रमाणपत्र है। इसे ई-फ़ाइलिंग पोर्टल के AIS से मिलाएँ।",
    "File your return": "अपना रिटर्न भरें",
    "TDS is an estimate: your employer works it on the pay you will earn in the year, and the standard deduction and rebate apply in full even in a part year.":
        "TDS एक अनुमान है: नियोक्ता इसे साल में मिलने वाले वेतन पर निकालता है, और साल के कुछ महीने ही काम करने पर भी मानक कटौती और छूट (rebate) पूरी मिलती है।",
}

P = [
    (r"^Deductions: PF, professional tax and others: (.+)$", "कटौतियाँ: PF, पेशेवर कर और दूसरी: $1"),
    # first-job-tax-calculator: the form and what static/t/pay-first.js writes
    (r"^Month you joined, in tax year (\d{4}-\d{2})$", "नौकरी शुरू करने का महीना, कर वर्ष $1 में"),
    (r"^" + _MON + r" (\d{4}) to " + _MON + r" (\d{4})$", "$1 $2 से $3 $4 तक"),
    (r"^" + _MON + r" (\d{4})$", "$1 $2"),
    (r"^Your first tax year, (\d{4}-\d{2})$", "आपका पहला कर वर्ष, $1"),
    (r"^You owe about " + _EM + A + _EM2 + r" in tax this year$", "इस साल आप पर लगभग $1$2$3 कर बनता है"),
    (r"^You work (\d+) months? of tax year (\d{4}-\d{2}), from " + _MON + r" (\d{4}), and earn " + A + r" in that time\. (.+)$",
     "आप कर वर्ष $2 के $1 महीने काम करते हैं, $3 $4 से, और इस दौरान $5 कमाते हैं। $6"),
    (r"^Your employer should cut about " + A + r" a month\.$", "नियोक्ता को हर महीने लगभग $1 काटना चाहिए।"),
    (r"^(\d+) of (\d+)$", "$2 में से $1"),
    (r"^Tax, (new|old) regime, with cess$", "कर, $1 व्यवस्था, उपकर (cess) समेत"),
    (r"^Tax, (new|old) regime$", "कर, $1 व्यवस्था"),
    (r"^<b>File a return\.</b> (.+)$", "<b>रिटर्न भरें।</b> $1"),
    (r"^<b>File anyway\.</b> (.+)$", "<b>फिर भी रिटर्न भरें।</b> $1"),
    (r"^<b>The (new|old) regime</b> (.+)$", "<b>$1 व्यवस्था</b> $2"),
    (r"^CTC " + A + r" less employer PF " + A + r" and gratuity " + A + r"$", "CTC $1, घटा नियोक्ता का PF $2 और ग्रेच्युटी $3"),
    (r"^(\d+) ÷ 12 of the year, as you join in " + _MON + r" (\d{4})$", "साल का $1 ÷ 12, क्योंकि आप $2 $3 में जुड़ते हैं"),
    (r"^Your employer spreads the year’s tax over the (\d+) months? you are employed$", "नियोक्ता साल का कर आपकी नौकरी के $1 महीनों में बाँटता है"),
    (r"^<b>File your return</b> by " + D + r", even if you owe nothing\.$", "<b>अपना रिटर्न भरें</b>, $1 तक, भले ही कोई कर न बनता हो।"),
    (r"^by " + D + r", even if you owe nothing\.$", "$1 तक, भले ही कोई कर न बनता हो।"),
    (r"^<b>File your return</b>, even if you owe nothing\. The due date, " + D + r", has passed: " + _LATE_EN + r"\.$",
     "<b>अपना रिटर्न भरें</b>, भले ही कोई कर न बनता हो। अंतिम तारीख़ $1 निकल चुकी है: " + _late(1) + "।"),
    (r"^, even if you owe nothing\. The due date, " + D + r", has passed: " + _LATE_EN + r"\.$",
     ", भले ही कोई कर न बनता हो। अंतिम तारीख़ $1 निकल चुकी है: " + _late(1) + "।"),
    (r"^The sum assumes you earn only this salary, a CTC with employer PF and gratuity inside, and that you stay employed to " + D + r"\.$",
     "गणना मानती है कि आपकी आय सिर्फ़ यही वेतन है, CTC में नियोक्ता का PF और ग्रेच्युटी शामिल हैं, और आप $1 तक नौकरी में रहते हैं।"),
    (r"^My first job: tax this year " + A + r", and I need to file a return\.$", "मेरी पहली नौकरी: इस साल कर $1, और मुझे रिटर्न भरना है।"),
    (r"^My first job: tax this year " + A + r", return optional but worth filing\.$", "मेरी पहली नौकरी: इस साल कर $1, रिटर्न ज़रूरी नहीं पर भरना फ़ायदेमंद है।"),
]
P += _s(r"Your income before deductions, " + A + r", is above the " + A + r" the (new|old) regime lets you earn tax-free, so filing is compulsory, even if you owe nothing\.",
        "कटौतियों से पहले आपकी आय, $1, उस $2 से ज़्यादा है जितनी $3 व्यवस्था में बिना कर के कमाई जा सकती है, इसलिए रिटर्न भरना ज़रूरी है, भले ही कोई कर न बनता हो।")
P += _s(r"The deadline is " + D + r"\.", "अंतिम तारीख़ $1 है।")
P += _s(r"The due date, " + D + r", has passed: " + _LATE_EN + r"\.", "अंतिम तारीख़ $1 निकल चुकी है: " + _late(1) + "।")
P += _s(r"Your income, " + A + r", is under the " + A + r" limit, so the law does not force you\. File a return all the same if TDS was cut \(to get it back\), and because an ITR is the proof of income that visa officers and banks ask for\.",
        "आपकी आय, $1, $2 की सीमा से कम है, इसलिए क़ानूनन रिटर्न ज़रूरी नहीं। फिर भी रिटर्न भरें, अगर TDS कटा है (उसे वापस पाने के लिए), और इसलिए भी कि ITR "
        "आय का वह सबूत है जो वीज़ा अधिकारी और बैंक माँगते हैं।")
P += _s(r"With no tax due, any TDS on your payslips comes back as a refund\.", "कोई कर देय नहीं है, इसलिए वेतन पर्ची में कटा कोई भी TDS रिफ़ंड बनकर लौटेगा।")
P += _s(r"would leave you " + A + r" better off here\.", "में यहाँ आपके हाथ में $1 ज़्यादा बचेंगे।")
P += _s(r"Choose your state so professional tax is counted\.", "अपना राज्य चुनें ताकि पेशेवर कर गिना जाए।")
