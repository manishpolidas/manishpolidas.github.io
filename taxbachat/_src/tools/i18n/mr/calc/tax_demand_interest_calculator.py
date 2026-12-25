"""Marathi page mr/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="कर मागणीवरील व्याज",
    title="कर मागणी व्याज कॅल्क्युलेटर (कलम 411), मराठीत" + " | " + C.SITE_NAME,
    desc=f"मागणी नोटीस (demand notice) आली? भरण्याची {_N} दिवसांची शेवटची तारीख, त्यानंतर महिन्याला {_R} व्याज, आणि हप्ते किंवा व्याजमाफी कधी मागायची, पाहा.",
    blurb=f"मागणी नोटिशीची शेवटची तारीख, त्यानंतर महिन्याला {_R} व्याज, आणि हप्ते व माफीचे मार्ग.",
    h1="कर मागणी व्याज कॅल्क्युलेटर",
    lede="आयकर विभागाकडून मागणी नोटीस (notice of demand) आली असेल तर. रक्कम, नोटीस मिळाल्याची तारीख आणि जे भरले ते भरा. भरण्याची शेवटची तारीख, त्यानंतर प्रत्येक महिन्याचे व्याज, आणि हप्ते, जास्त वेळ किंवा व्याजमाफी कधी मागता येते, ते पाहा.",
    small="1 एप्रिल 2026 पासून मिळालेल्या मागणी नोटिशीसाठी, आयकर कायदा, 2025 अंतर्गत. प्रत्येक भरणा नोटिशीच्या रकमेतून वजा होतो, आधीचा आधी. हे एक कार्यपत्रक (worksheet) आहे: भरायची रक्कम ई-फायलिंग पोर्टलवर दिसणारी मागणी आहे." + " " + SHORT,
    secs=[("कायदा काय सांगतो", [
        f"नोटीस मिळाल्यापासून {_N} दिवसांत भरा, किंवा नोटिशीत लिहिलेल्या कमी मुदतीत (कलम 411(1), जुने 220(1)).",
        f"त्यानंतर शेवटच्या तारखेच्या दुसऱ्या दिवसापासून भरण्याच्या दिवसापर्यंत, प्रत्येक महिन्याचे किंवा महिन्याच्या भागाचे {_R} साधे व्याज (कलम 411(3), जुने 220(2)). महिन्याचा भाग पूर्ण महिना धरला जातो (नियम 269(b)), आणि रक्कम खालच्या {_RS} च्या पटीत आणली जाते (नियम 269(c)).",
        "कोणता महिना, हे कायद्याचा मजकूर ठरवत नाही: हे पान मुदतीच्या सुरुवातीपासून महिने मोजते, तुम्ही कॅलेंडर महिने निवडले नाहीत तर, आणि दुसऱ्या पद्धतीचा निकालही दाखवते. प्रत्येक भरणा नोटिशीच्या रकमेतून वजा होतो, आधीचा आधी; विभाग भरणा कर आणि व्याजात कसा विभागतो, हे इथे निश्चित नाही.",
    ]), ("हप्ते, माफी आणि अपील", [
        "जास्त वेळ किंवा हप्ते: शेवटच्या तारखेपूर्वी कर निर्धारण अधिकाऱ्याकडे (Assessing Officer) अर्ज करा (कलम 411(5)). नंतर एखादा हप्ता चुकला, तर उरलेली पूर्ण रक्कम त्याच दिवसापासून थकबाकी (कलम 411(11)).",
        "व्याजमाफी: तिन्ही अटी पूर्ण झाल्यास अर्जावर व्याज कमी किंवा माफ होऊ शकते: भरण्याने खरी अडचण, उशीर तुमच्या हाताबाहेर, आणि तुम्ही कर निर्धारण व वसुलीत सहकार्य केले (कलम 411(7)). अर्ज मिळालेल्या महिन्याच्या शेवटापासून 12 महिन्यांत आदेश (कलम 411(8)).",
        "अपील केले असेल तर: अपील प्रलंबित असताना वादग्रस्त रकमेबाबत कर निर्धारण अधिकारी तुम्हाला कसूरदार न मानू शकतो (कलम 411(12)); त्याने वसुली थांबते, व्याज नाही. अपीलात मागणी कमी झाली तर व्याजही कमी होते आणि जास्तीचे परत मिळते (कलम 411(6)). कलम 439 च्या दंडाच्या मागणीवर अपील आदेशाच्या तारखेपर्यंत व्याज नाही (कलम 411(3)(b), वित्त कायदा, 2026).",
        "1 एप्रिल 2026 पूर्वी मिळालेली नोटीस 1961 च्या कायद्याखाली (कलम 220) येते; तिचा हिशोब इथे नाही.",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "स्पर्श केलेले कॅलेंडर महिने",
    "months from the start date": "सुरुवातीच्या तारखेपासून मोजलेले महिने",
    "calendar months": "कॅलेंडर महिने",
    "months counted from the start date": "सुरुवातीच्या तारखेपासून मोजलेले महिने",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "महिन्याचा भाग कसा मोजायचा",
    "Each calendar month touched":
        "स्पर्श केलेला प्रत्येक कॅलेंडर महिना",
    "Months from the start date":
        "सुरुवातीच्या तारखेपासून महिने",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "कायदा “every month or part of a month” म्हणतो, पण कोणता महिना हे नाही. कॅलेंडर महिन्यांनी तितकेच किंवा जास्त होते.",
    "The notice of demand":
        "मागणी नोटीस",
    "Amount in the notice":
        "नोटिशीतील रक्कम",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "मागणी नोटिशीत मागितलेला कर, व्याज किंवा दंड",
    "Date the notice was served on you":
        "नोटीस तुम्हाला मिळाल्याची तारीख",
    "The day you received it, not the date printed on it":
        "ज्या दिवशी मिळाली, त्यावर छापलेली तारीख नाही",
    "Days allowed to pay":
        "भरण्यासाठी दिलेले दिवस",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"रिकामे ठेवल्यास {_N}. कमी मुदत नोटिशीत दिली असेल तरच भरा",
    "What you have paid":
        "तुम्ही काय भरले",
    "Paid on":
        "भरल्याची तारीख",
    "Blank if nothing is paid yet":
        "अजून काही भरले नसेल तर रिकामे ठेवा",
    "Blank if nothing more was paid":
        "आणखी काही भरले नसेल तर रिकामे ठेवा",
    "Work out interest up to":
        "या तारखेपर्यंत व्याज काढा",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "उरलेल्या रकमेसाठी: ज्या दिवशी भरायचा विचार आहे. रिकामे ठेवल्यास आज",
    "Appeal, and counting months":
        "अपील, आणि महिने कसे मोजायचे",
    "Have you filed an appeal against this demand?":
        "या मागणीविरुद्ध तुम्ही अपील केले आहे का?",
    "Interest on this demand":
        "या मागणीवरील व्याज",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "व्याज पाहण्यासाठी नोटिशीतील रक्कम आणि ती मिळाल्याची तारीख भरा.",
    "Understand the notice":
        "नोटीस समजून घ्या",
    "Check a 143(1) intimation":
        "143(1) ची सूचना तपासा",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "दर लोड झाले नाहीत. पान पुन्हा उघडा.",
    "Enter the amount in the notice and the date it was served on you.":
        "नोटिशीतील रक्कम आणि ती तुम्हाला मिळाल्याची तारीख भरा.",
    "The amount can’t be below zero.":
        "रक्कम शून्यापेक्षा कमी असू शकत नाही.",
    "A payment can’t be below zero.":
        "भरणा शून्यापेक्षा कमी असू शकत नाही.",
    "Each payment needs both an amount and the date it was paid.":
        "प्रत्येक भरण्याची रक्कम आणि भरल्याची तारीख, दोन्ही हवेत.",
    "A payment can’t be dated before the notice was served.":
        "भरण्याची तारीख नोटीस मिळण्याआधीची असू शकत नाही.",
    "The payments add up to more than the amount in the notice.":
        "भरण्यांची बेरीज नोटिशीतील रकमेपेक्षा जास्त आहे.",
    "The date to work out interest up to can’t be before the notice was served.":
        "ज्या तारखेपर्यंत व्याज काढायचे, ती नोटीस मिळण्याआधीची असू शकत नाही.",
    "As you entered":
        "तुम्ही भरल्याप्रमाणे",
    "Last date to pay, section 411(1)":
        "भरण्याची शेवटची तारीख, कलम 411(1)",
    "Paid by the last date: no interest":
        "शेवटच्या तारखेपर्यंत भरले: व्याज नाही",
    "Interest in all, section 411(3)":
        "एकूण व्याज, कलम 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>अपील केले आहे.</b> अपील प्रलंबित असताना वादग्रस्त रकमेबाबत कर निर्धारण अधिकारी तुम्हाला कसूरदार न मानू शकतो (कलम 411(12)). त्याने वसुली थांबते, पण व्याज थांबत नाही. अपीलात मागणी कमी झाली तर व्याजही कमी होईल आणि जास्तीचे भरलेले परत मिळेल (कलम 411(6)).",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ही मागणी कलम 439 च्या दंडाची असेल, तर अपील आदेशाच्या तारखेपर्यंत कोणतेही व्याज लागत नाही (कलम 411(3)(b)).",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>माफी.</b> हे व्याज भरल्याने खरी अडचण होत असेल, उशीर तुमच्या हाताबाहेर असेल, आणि तुम्ही कर निर्धारण व वसुलीत सहकार्य केले असेल, तर ते कमी किंवा माफ करण्यासाठी अर्ज करू शकता (कलम 411(7)).",
    "No interest on these dates.":
        "या तारखांवर कोणतेही व्याज नाही.",
    "No interest <em>on these dates</em>":
        "<em>या तारखांवर</em> कोणतेही व्याज नाही",
    "No interest on these dates": "या तारखांवर कोणतेही व्याज नाही",
    "Last date to pay":
        "भरण्याची शेवटची तारीख",
    "Interest starts":
        "व्याज सुरू",
    "Paid":
        "भरलेले",
    "Still unpaid":
        "अजून बाकी",
    "Interest":
        "व्याज",
    "Total with the unpaid amount":
        "बाकी रकमेसह एकूण",
    "Step":
        "पायरी",
    "How":
        "कसे",
    "Amount":
        "रक्कम",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "भरणा $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "व्याज: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "भरण्याची शेवटची तारीख: $1. महिने मोजण्याची पद्धत: $2."),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "हे आयकर कायदा, 2025 अंतर्गत $1 पासून मिळालेल्या नोटिशीसाठी आहे. आधीच्या नोटिशीसाठी त्या तारखेपूर्वीच्या काळाला 1961 चा कायदा (कलम 220) लागू आहे."),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "भरण्यासाठी दिलेले दिवस $1 पेक्षा जास्त असू शकत नाहीत (कलम 411(1))."),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 पासून $1 दिवस, ज्या दिवशी नोटीस मिळाली"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 रोजी $1 भरले"),
    (r"^Still unpaid: " + A + r"$",
     "अजून बाकी: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 रोजी शेवटची तारीख उलटली नाही: व्याज नाही"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 ते $2: $3 ($4). $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>मोजण्याची दुसरी पद्धत.</b> $1 नुसार व्याज $3 ऐवजी $2 होते. कायदा कोणता महिना म्हणतो ते सांगत नाही."),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "व्याज काढण्यापूर्वी प्रत्येक रक्कम खालच्या $1 च्या पटीत आणली (नियम 269(c))."),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>जास्त वेळ किंवा हप्ते हवेत?</b> $1 पूर्वी कर निर्धारण अधिकाऱ्याकडे (Assessing Officer) अर्ज करा (कलम 411(5))."),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>शेवटची तारीख उलटली.</b> उरलेल्या रकमेवर महिन्याला $1 व्याज चालते, आणि तुम्हाला कसूरदार (in default) मानले जाते (कलम 411(10))."),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "कर मागणीवरील व्याज: $2 च्या नोटिशीवर $1, भरण्याची शेवटची तारीख $3. TaxBachat वर काढले; सल्ला नाही."),
]
