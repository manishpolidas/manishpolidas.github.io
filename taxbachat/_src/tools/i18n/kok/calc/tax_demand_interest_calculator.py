"""Konkani page kok/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name="कर मागणेचेर व्याज",
    title="कर मागणी व्याज कॅल्क्युलेटर (कलम 411), कोंकणींत" + " | " + C.SITE_NAME,
    desc=f"मागणी नोटीस (demand notice) आयल्या? भरपाची {_N} दिसांची निमाणी तारीक, उपरांत म्हयन्याक {_R} व्याज, आनी हप्ते वा व्याज माफी केन्ना मागची, पळयात.",
    blurb=f"मागणी नोटिशीची निमाणी तारीक, उपरांत म्हयन्याक {_R} व्याज, आनी हप्ते आनी माफीच्यो वाटो.",
    h1="कर मागणी व्याज कॅल्क्युलेटर",
    lede="आयकर विभागाकडल्यान मागणी नोटीस (notice of demand) आयल्या जाल्यार. रकम, नोटीस मेळ्ळ्याची तारीक आनी जें भरलां तें घालात. भरपाची निमाणी तारीक, उपरांत दर म्हयन्याचें व्याज, आनी हप्ते, चड वेळ वा व्याज माफी केन्ना मागूं येता, तें पळयात.",
    small="1 एप्रिल 2026 सावन मेळिल्ल्या मागणी नोटिशीखातीर, आयकर कायदो, 2025 खाला. दर भरणो नोटिशीच्या रकमेंतल्यान उणो जाता, आदलो पयलीं. हें एक कार्यपत्रक (worksheet): भरपाची रकम ई-फायलिंग पोर्टलाचेर दिसपी मागणी." + " " + SHORT,
    secs=[("कायदो कितें सांगता", [
        f"नोटीस मेळ्ळ्या दिसा सावन {_N} दिसां भितर भरात, वा नोटिशींत बरयल्ल्या उण्या मुदती भितर (कलम 411(1), पोरनें 220(1)).",
        f"उपरांत निमाण्या तारखेच्या दुसऱ्या दिसा सावन भरपाच्या दिसा मेरेन, दर म्हयन्याचें वा म्हयन्याच्या वांट्याचें {_R} सादें व्याज (कलम 411(3), पोरनें 220(2)). म्हयन्याचो वांटो पुराय म्हयनो मेजतात (नेम 269(b)), आनी रकम {_RS} च्या पटींत सकयल हाडटात (नेम 269(c)).",
        "खंयचो म्हयनो, तें कायद्याचो मजकूर थारायना: हें पान मुदतीच्या सुरवाती सावन म्हयने मेजता, तुमी कॅलेंडर म्हयने वेंचिनात जाल्यार, आनी दुसऱ्या पद्दतीचो निकालूय दाखयता. दर भरणो नोटिशीच्या रकमेंतल्यान उणो जाता, आदलो पयलीं; विभाग भरणो कर आनी व्याजांत कसो वांटता, तें हांगा निश्चीत ना.",
    ]), ("हप्ते, माफी आनी अपील", [
        "चड वेळ वा हप्ते: निमाण्या तारखे आदीं कर मूल्यांकन अधिकाऱ्याकडेन (Assessing Officer) अर्ज करात (कलम 411(5)). उपरांत एक हप्तो चुकलो जाल्यार, उरिल्ली पुराय रकम त्याच दिसा सावन थकबाकी (कलम 411(11)).",
        "व्याज माफी: तिनूय अटी आसल्यार अर्जाचेर व्याज उणें वा माफ जावंक शकता: भरपाक खरी अडचण, उशीर तुमच्या हाता भायर, आनी तुमी कर मूल्यांकन आनी वसुलींत सहकार्य केलें (कलम 411(7)). अर्ज मेळ्ळ्या म्हयन्याच्या अखेरी सावन 12 म्हयन्यां भितर आदेश (कलम 411(8)).",
        "अपील केल्लें जाल्यार: अपील प्रलंबित आसतना वादांतल्या रकमेचेर कर मूल्यांकन अधिकारी तुमकां चुकपी मानूंक ना अशें थारावंक शकता (कलम 411(12)); हाचे वरवीं वसुली थांबता, व्याज न्हय. अपिलांत मागणी उणी जाल्यार व्याजूय उणें जाता आनी चड भरिल्लें परत मेळटा (कलम 411(6)). कलम 439 च्या दंडाच्या मागणेचेर अपील आदेशाच्या तारखे मेरेन व्याज ना (कलम 411(3)(b), वित्त कायदो, 2026).",
        "1 एप्रिल 2026 आदीं मेळिल्ली नोटीस 1961 च्या कायद्या (कलम 220) खाला येता; तिचो हिशोब हांगा ना.",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "शिविल्ले कॅलेंडर म्हयने",
    "months from the start date": "सुरवातेच्या तारखे सावन म्हयने",
    "calendar months": "कॅलेंडर म्हयन्यां",
    "months counted from the start date": "सुरवातेच्या तारखे सावन मेजिल्ल्या म्हयन्यां",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "म्हयन्याचो भाग कसो मेजचो",
    "Each calendar month touched":
        "शिविल्लो दर एक कॅलेंडर म्हयनो",
    "Months from the start date":
        "सुरवातेच्या तारखे सावन म्हयने",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "कायदो “every month or part of a month” सांगता, पूण खंयचो म्हयनो तें न्हय. कॅलेंडर म्हयन्यांनी तितलेंच वा चड जाता.",
    "The notice of demand":
        "मागणी नोटीस",
    "Amount in the notice":
        "नोटिशींतली रकम",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "मागणी नोटिशींत मागिल्लो कर, व्याज वा दंड",
    "Date the notice was served on you":
        "नोटीस तुमकां मेळ्ळ्याची तारीक",
    "The day you received it, not the date printed on it":
        "जे दिसा मेळ्ळी, तिचेर छापिल्ली तारीक न्हय",
    "Days allowed to pay":
        "भरपाखातीर दिल्ले दीस",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"रितें दवरल्यार {_N}. उणी मुदत नोटिशींत दिल्या जाल्यारूच घालात",
    "What you have paid":
        "तुमी कितें भरलां",
    "Paid on":
        "भरिल्ली तारीक",
    "Blank if nothing is paid yet":
        "अजून कांयच भरूंक ना जाल्यार रितें दवरात",
    "Blank if nothing more was paid":
        "आनीक कांयच भरूंक ना जाल्यार रितें दवरात",
    "Work out interest up to":
        "ह्या तारखे मेरेन व्याज काडात",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "उरिल्ल्या रकमेखातीर: जे दिसा भरपाचो विचार आसा. रितें दवरल्यार आयज",
    "Appeal, and counting months":
        "अपील, आनी म्हयने कशे मेजचे",
    "Have you filed an appeal against this demand?":
        "ह्या मागणे आड तुमी अपील केलां?",
    "Interest on this demand":
        "ह्या मागणेचेर व्याज",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "व्याज पळोवंक नोटिशींतली रकम आनी ती मेळ्ळ्याची तारीक घालात.",
    "Understand the notice":
        "नोटीस समजून घेयात",
    "Check a 143(1) intimation":
        "143(1) ची सुचोवणी तपासात",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "दर लोड जावंक नात. पान परत उगडात.",
    "Enter the amount in the notice and the date it was served on you.":
        "नोटिशींतली रकम आनी ती तुमकां मेळ्ळ्याची तारीक घालात.",
    "The amount can’t be below zero.":
        "रकम शून्या परस उणी आसूंक शकना.",
    "A payment can’t be below zero.":
        "भरणो शून्या परस उणो आसूंक शकना.",
    "Each payment needs both an amount and the date it was paid.":
        "दर भरण्याची रकम आनी भरिल्ली तारीक, दोनूय जाय.",
    "A payment can’t be dated before the notice was served.":
        "भरण्याची तारीक नोटीस मेळचे आदलीं आसूंक शकना.",
    "The payments add up to more than the amount in the notice.":
        "भरण्यांची बेरीज नोटिशींतल्या रकमे परस चड आसा.",
    "The date to work out interest up to can’t be before the notice was served.":
        "जे तारखे मेरेन व्याज काडपाचें, ती नोटीस मेळचे आदलीं आसूंक शकना.",
    "As you entered":
        "तुमी घाल्ल्या प्रमाण",
    "Last date to pay, section 411(1)":
        "भरपाची निमाणी तारीक, कलम 411(1)",
    "Paid by the last date: no interest":
        "निमाण्या तारखे मेरेन भरलें: व्याज ना",
    "Interest in all, section 411(3)":
        "एकूण व्याज, कलम 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>अपील केलां.</b> अपील प्रलंबित आसतना वादांतल्या रकमेचेर कर मूल्यांकन अधिकारी तुमकां चुकपी मानूंक ना अशें थारावंक शकता (कलम 411(12)). हाचे वरवीं वसुली थांबता, पूण व्याज थांबना. अपिलांत मागणी उणी जाल्यार व्याजूय उणें जातलें आनी चड भरिल्लें परत मेळटलें (कलम 411(6)).",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ही मागणी कलम 439 च्या दंडाची जाल्यार, अपील आदेशाच्या तारखे मेरेन खंयचेंच व्याज लागना (कलम 411(3)(b)).",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>माफी.</b> हें व्याज भरपाक खरी अडचण जाता, उशीर तुमच्या हाता भायर आशिल्लो, आनी तुमी कर मूल्यांकन आनी वसुलींत सहकार्य केलां जाल्यार, तें उणें वा माफ करपाखातीर अर्ज करूं येता (कलम 411(7)).",
    "No interest on these dates.":
        "ह्या तारखांचेर व्याज ना.",
    "No interest <em>on these dates</em>":
        "<em>ह्या तारखांचेर</em> व्याज ना",
    "No interest on these dates": "ह्या तारखांचेर व्याज ना",
    "Last date to pay":
        "भरपाची निमाणी तारीक",
    "Interest starts":
        "व्याज सुरू",
    "Paid":
        "भरलें",
    "Still unpaid":
        "अजून उरलां",
    "Interest":
        "व्याज",
    "Total with the unpaid amount":
        "उरिल्ल्या रकमे सयत एकूण",
    "Step":
        "पावल",
    "How":
        "कशें",
    "Amount":
        "रकम",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "भरणो $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "व्याज: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "भरपाची निमाणी तारीक: $1. म्हयने मेजपाची पद्दत: $2."),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "हें आयकर कायदो, 2025 खाला $1 सावन मेळिल्ल्या नोटिशीखातीर. आदल्या नोटिशीक त्या तारखे आदल्या काळाक 1961 चो कायदो (कलम 220) लागू जाता."),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "भरपाखातीर दिल्ले दीस $1 परस चड आसूंक शकनात (कलम 411(1))."),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 सावन $1 दीस, जे दिसा नोटीस मेळ्ळी"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 दिसा $1 भरले"),
    (r"^Still unpaid: " + A + r"$",
     "अजून उरलां: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 दिसा निमाणी तारीक सोंपूंक ना: व्याज ना"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 ते $2: $3 ($4). $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>मेजपाची दुसरी पद्दत.</b> $1 प्रमाण व्याज $3 बदला $2 जाता. कायदो खंयचो म्हयनो म्हणटा तें सांगना."),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "व्याज काडचे आदीं दर रकम $1 च्या पटींत सकयल हाडली (नेम 269(c))."),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>चड वेळ वा हप्ते जाय?</b> $1 आदीं कर मूल्यांकन अधिकाऱ्याकडेन (Assessing Officer) अर्ज करात (कलम 411(5))."),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>निमाणी तारीक सोंपली.</b> उरिल्ल्या रकमेचेर म्हयन्याक $1 व्याज चलता, आनी तुमकां चुकपी (in default) मानतात (कलम 411(10))."),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "कर मागणेचेर व्याज: $2 च्या नोटिशीचेर $1, भरपाची निमाणी तारीक $3. TaxBachat चेर काडलें; सल्लो न्हय."),
]
