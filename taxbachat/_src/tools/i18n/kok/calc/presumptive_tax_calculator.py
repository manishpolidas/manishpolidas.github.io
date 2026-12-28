"""Konkani page kok/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="अनुमानीत कर (presumptive tax) कॅल्क्युलेटर",
    title=f"अनुमानीत कर कॅल्क्युलेटर: 44AD, 44ADA, 44AE, कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="ल्हान धंदो, वेवसाय वा माल वाहनांचें येणें घालात: 44AD, 44ADA वा 44AE खाला मानिल्लो नफो, दोनूय पद्दतींनी कर आनी खऱ्या नफ्या कडेन तुळा.",
    blurb="44AD, 44ADA वा 44AE खाला मानिल्लो नफो आनी दोनूय पद्दतींनी कर.",
    h1="अनुमानीत कर (presumptive tax) कॅल्क्युलेटर",
    lede="ल्हान धंदेवाले, वळेरेंतले वेवसायीक आनी 10 मेरेन माल वाहनांचे मालक हिशोबाचीं बुकां दवरचे बदला आपल्या येण्याच्या थारायिल्ल्या भागाचेर कर भरूं शकतात. तुमचें येणें घालात आनी कायदो कितलो नफो मानता, दोनूय पद्दतींनी तुमचो कर कितलो, आनी खरो नफो जाहीर केल्यार उणो कर लागतलो काय तें पळयात.",
    small=f"एका व्यक्ती (individual) खातीर, कर वर्स {Y} च्या येण्या सयत. धंद्याचें लुकसाण पगारांतल्यान वजा करूंक ना. " + SHORT,
    secs=[("अनुमानीत कर कसो काम करता", [
        "हिशोबाच्या बुकां वयल्यान नफो काडचे बदला तुमी येण्याचो थारायिल्लो भाग नफो म्हूण जाहीर करतात: धंद्यांत 6% वा 8%, वेवसायांत 50%, वा दर एका माल वाहना खातीर दर म्हयन्याक थारायिल्ली रकम. खर्च आनी घसारो (depreciation) आदींच मानला.",
        "धंदो: बँक, UPI वा कार्डा वरवीं आयिल्ल्या रकमेचे 6% आनी उरिल्ल्याचे (रोख) 8%. मर्यादा ₹2 कोटी, वा रोख 5% वा उणी आसल्यार ₹3 कोटी.",
        "वेवसाय (दोतोर, वकील, इंजिनियर, आर्किटॅक्ट, अकाउंटंट आदी): येण्याचे 50%. मर्यादा ₹50 लाख, वा रोख 5% वा उणी आसल्यार ₹75 लाख.",
        "माल वाहनां: 12,000 किलो परस जड वाहना खातीर दर टनाक दर म्हयन्याक ₹1,000, हेर दर एका वाहना खातीर दर म्हयन्याक ₹7,500. वर्सांत केन्नाच 10 परस चड आसूंक फावनात.",
        "हो नफो तुमच्या पगारांत आनी हेर उत्पन्नांत जोडून स्लॅब दरांनी ताचेर कर लागता. आयकर कायदो, 2025 त तिनूय येवजणो आतां कलम 58 त आसात."]),
          ("लक्षांत दवरात", [
        "धंदो वा वेवसायाचेर अनुमानीत कर भरपी सगळो आगाव कर 15 मार्च 2027 मेरेन एकाच फावटीं भरूं शकतात; माल वाहनां आशिल्ले चार हप्त्यांनी भरतात.",
        "मानिल्ल्या नफ्या परस उणो जाहीर केलो आनी एकूण उत्पन्न मूळ सुटे परस चड आसल्यार हिशोबाचीं बुकां आनी कर ऑडिट (tax audit) गरजेचें (कलम 58(3)).",
        "धंद्याचें उत्पन्न आसल्यार तुमी नव्या पद्दतींत उरतात, जो मेरेन वेळार भरिल्ल्या रिटर्नांत पोरणी पद्दत वेंचना; नव्या पद्दतींत परत येवप फकत एकदांच जावंक शकता.",
        "अनिवासी (non-resident) धंदो आनी वेवसायाची येवजण घेवंक शकनात; LLP आनी कंपनीय न्हय."])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "मानिल्लो नफो", "your actual profit": "तुमचो खरो नफो",
    "not change your tax": "तुमचो कर बदलचो ना", "5% or less": "5% वा उणी", "more than 5%": "5% परस चड",
    "business": "धंदो", "profession": "वेवसाय", "goods vehicles": "माल वाहनां", ", salary": ", पगार", ", other income": ", हेर उत्पन्न",
}

E = {
    # shared by the three pages
    "Tax with cess": "उपकर (cess) धरून कर", "new regime": "नवी पद्दत", "old regime": "पोरणी पद्दत",
    "Step": "पावल", "How": "कशें", "Share": "वांटो", "All of it": "सगळें", "Advance tax": "आगाव कर",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "तुमचें काम", "What you do": "तुमी कितें करतात",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "वेवसाय: दोतोर, वकील, इंजिनियर, आर्किटॅक्ट, अकाउंटंट, तांत्रीक सल्लागार, इंटिरियर डेकोरेटर, IT वेवसायीक, फिल्म कलाकार, कंपनी सचीव",
    "Business": "धंदो", "Profession": "वेवसाय", "Vehicles": "माल वाहनां",
    "Receipts for tax year 2026-27": "कर वर्स 2026-27 चें येणें",
    "Received by bank, UPI or card": "बँक, UPI वा कार्डा वरवीं मेळिल्लें",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "बँक ट्रान्सफर, UPI, कार्ड आनी अकाउंट-पेयी चेक, जे वर्सांत वा रिटर्नाच्या निमण्या तारखे मेरेन मेळ्ळे",
    "Received in cash": "रोख मेळिल्लें",
    "Cash, and cheques or drafts that aren’t account payee": "रोख, आनी अकाउंट-पेयी नाशिल्ले चेक वा ड्राफ्ट",
    "Your goods vehicles": "तुमचीं माल वाहनां",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ट्रक, टॅम्पो आनी हेर माल वाहनां जीं तुमचीं आसात, वा जीं तुमी भाड्यान वा लीजार दितात. टॅक्सी वा बसी न्हय.",
    "Vehicle": "वाहन", "Type": "प्रकार", "Weight": "वजन", "Profit taken": "मानिल्लो नफो",
    "Gross vehicle weight on the registration certificate": "नोंदणी दाखल्यार (RC) बरयल्लें एकूण वाहन वजन",
    "Over 12,000 kg": "12,000 किलो परस चड", "12,000 kg or less": "12,000 किलो वा उणें",
    "Gross vehicle weight in tonnes": "एकूण वाहन वजन, टनांनी",
    "Heavy vehicles only, for example 16.2": "फकत जड वाहनां खातीर, देखीक 16.2",
    "Months you owned it in 2026-27": "2026-27 त कितले म्हयने तें तुमचें आशिल्लें",
    "A part of a month counts as a whole month": "म्हयन्याचो थोडो भाग लेगीत पुराय म्हयनो म्हूण मेजतात",
    "Add a vehicle": "वाहन जोडात",
    "Your actual profit": "तुमचो खरो नफो",
    "Profit from your books, if you keep them": "तुमच्या हिशोबाच्या बुकांतलो नफो, तुमी दवरतात जाल्यार",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "येणें वजा खरो धंद्याचो खर्च. लुकसाण उण्या (मायनस) आंकड्यांत घालात. खबर ना जाल्यार रितें दवरात",
    "Your other income, deductions and tax paid": "तुमचें हेर उत्पन्न, वजावटी आनी भरिल्लो कर",
    "Salary for the year": "वर्साचो पगार",
    "Gross salary, before the standard deduction": "एकूण पगार, प्रमाणीत वजावटी आदीं",
    "Interest, rent after its 30% deduction, and the rest": "व्याज, 30% वजावटी उपरांतचें भाडें, आनी हेर",
    "Deductions, old regime only": "वजावटी, फकत पोरणी पद्दत",
    "80C, 80D and the rest": "80C, 80D आनी हेर",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D आनी हेर (आतां कलम 123 ते 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "आदींच भरिल्लो TDS आनी आगाव कर",
    "From your AIS or Form 26AS": "तुमच्या AIS वा Form 26AS वयल्यान",
    "Do you need a tax audit?": "तुमकां कर ऑडिट (tax audit) जाय काय?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "दर एक माल वाहन जोडात: ताचो प्रकार, ताचें वजन आनी 2026-27 त कितले म्हयने तें तुमचें आशिल्लें.",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 चो तुमचो टर्नओव्हर घालात: बँक, UPI वा कार्डा वरवीं कितलें आयलें, आनी रोख कितलें.",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 ची तुमची फी घालात: बँक, UPI वा कार्डा वरवीं कितली आयली, आनी रोख कितली.",
    "Limit for presumptive tax": "अनुमानीत कर: मर्यादा", "Presumptive profit": "मानिल्लो नफो", "No turnover limit for goods vehicles": "माल वाहनां खातीर टर्नओव्हराची मर्यादा ना",
    "Up to 12 tonnes": "12 टनां मेरेन", "Up to 10 vehicles at any time.": "खंयच्याय वेळार 10 वाहनां मेरेन.",
    "Not a heavy vehicle.": "जड वाहन न्हय.",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 टन वा उण्या एकूण वजनाचें वाहन दर म्हयन्याक ₹7,500 चेर मानतात, देखून तेंच घेतलां.",
    "A year has 12 months, so months above 12 are left out.": "वर्सांत 12 म्हयने आसतात, देखून 12 परस चड म्हयने सोडल्यात.",
    "Turnover": "टर्नओव्हर", "Gross receipts": "एकूण येणें",
    "6% of what came in by bank, UPI or card": "बँक, UPI वा कार्डा वरवीं आयिल्ल्या रकमेचे 6%",
    "8% of what came in cash": "रोख आयिल्ल्या रकमेचे 8%", "The two added together": "दोगांची बेरीज",
    "Presumptive tax isn’t open to you": "अनुमानीत कर (presumptive tax) तुमकां मेळना",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "धंदो वा वेवसायाच्यो येवजणो फकत निवासीं खातीर; अनिवासी हिशोबाच्या बुकांतल्या खऱ्या नफ्याचेर कर भरतात.",
    "Keep books instead.": "ताचे बदला हिशोबाचीं बुकां दवरात.",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "तुमचो नफो म्हळ्यार तुमचीं खातीं दाखयतात तो. तुमकां कर ऑडिट (tax audit) लेगीत जाय काय तें CA क विचारात.",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "तुमचो नफो म्हळ्यार तुमचीं खातीं दाखयतात तो. टर्नओव्हर ₹1 कोटी परस चड आसल्यार कर ऑडिट (tax audit) गरजेचें, वा रोख येणें आनी रोख पेमेंट दोनूय 5% वा उणे आसल्यार ₹10 कोटी परस चड: कर ऑडिट तपासणी वरवीं पळयात.",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "तुमचो नफो म्हळ्यार तुमचीं खातीं दाखयतात तो, आनी ₹50 लाखां परस चड येण्याचेर कर ऑडिट (tax audit) गरजेचें.",
    "Enter your actual profit to see the tax on it.": "ताचेर कर पळोवंक तुमचो खरो नफो घालात.",
    "TDS and advance tax paid": "भरिल्लो TDS आनी आगाव कर", "Advance tax still to pay": "अजून भरपाचो आगाव कर",
    "Tax still to pay, no advance tax needed": "भरपाचो उरिल्लो कर, आगाव कराची गरज ना",
    "Less TDS and advance tax paid": "वजा: भरिल्लो TDS आनी आगाव कर",
    "Advance tax to pay": "भरपाचो आगाव कर", "Left to pay with your return": "रिटर्ना वांगडा भरपाचो उरला",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "अनुमानीत कराचेर हो 15 मार्च 2027 मेरेन भरपाचो आशिल्लो; उणाव आसल्यार व्याज लागूं येता",
    "All by 15 March 2027 on presumptive tax": "अनुमानीत कराचेर सगळो 15 मार्च 2027 मेरेन",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 जून, सप्टेंबर, डिसेंबर आनी मार्च मेरेन 15%, 45%, 75% आनी 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 परस उणो, देखून आगाव कर ना",
    "TDS is more than the tax": "TDS करा परस चड आसा",
    "The old regime costs less.": "पोरणी पद्दत स्वस्त.",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "धंद्याचें उत्पन्न आसल्यार तुमी नव्या पद्दतींत उरतात, जो मेरेन निमण्या तारखे मेरेन भरिल्ल्या रिटर्नांत पोरणी पद्दत वेंचना (पोरण्या नेमांनी Form 10-IEA; आतां ही निवड रिटर्नांतूच जाता), आनी नव्या पद्दतींत तुमी फकत एकदांच परत येवंक शकतात.",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "उशिरा भरिल्ल्या आगाव कराचेर 1% व्याज लागता; 31 मार्चा उपरांत भरसर दर म्हयन्याक 1% लागता.",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "वाहन $1"),
    (r"^Vehicle (\d+), heavy$", "वाहन $1, जड"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "वाहन $1, जड, $2 टन"),
    (r"^Vehicle (\d+), not heavy$", "वाहन $1, जड न्हय"),
    (r"^([\d.]+) tonnes$", "$1 टन"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 टन × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "वाहन $1 $2 त कितले म्हयने तुमचें आशिल्लें तें घालात."),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "वाहन $1 चें एकूण वाहन वजन टनांनी घालात."),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "ही येवजण फकत वर्सांत सदांच 10 वा उणीं वाहनां आशिल्ल्यां खातीर. हीं $1 वाहनां बरीं, जर एकाच वेळार केन्नाच 10 परस चड नाशिल्लीं."),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "तुमी $1 माल वाहनां बरयल्यांत. ही येवजण फकत वर्सांत खंयच्याय वेळार 10 वा उणीं वाहनां आशिल्ल्यां खातीर, देखून एकाच वेळार 10 परस चड आशिल्लीं जाल्यार ही मेळना."),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "हातूंत रोख $1, म्हळ्यार $2, देखून मर्यादा $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 चे 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "तुमचो टर्नओव्हर $1, जो $2 च्या मर्यादे परस चड आसा."),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "तुमचो टर्नओव्हर $1, जो $2 च्या मर्यादे परस चड आसा; ही मर्यादा लागू जाता कारण 5% परस चड रकम रोख आयल्या."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "तुमचें येणें $1, जें $2 च्या मर्यादे परस चड आसा."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "तुमचें येणें $1, जें $2 च्या मर्यादे परस चड आसा; ही मर्यादा लागू जाता कारण 5% परस चड रकम रोख आयल्या."),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 खातीर अनुमानीत कर (presumptive tax) म्हाका मेळना."),
    (r"^Your tax: <em>" + A + r"</em>$", "तुमचो कर: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "तुमचो कर: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1: $2. $3 पद्दत स्वस्त; $5 पद्दत घेतल्यार $4 चड कर लागता."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1: $2, दोनूय पद्दतींनी सारको कर."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1: $2. खंयच्याच पद्दतींत कर ना."),
    (r"^Tax, (new|old) regime$", "कर, $1 पद्दत"),
    (r"^Tax in the (new|old) regime$", "कर ($1 पद्दत)"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "तुमचो नफो ($1)$2$3, स्लॅब दरांनी"),
    (r"^Your books show less: " + A + r"\.$", "तुमचीं खातीं उणो दाखयतात: $1."),
    (r"^cut your tax by " + A + r"$", "तुमचो कर $1 न उणो जातलो"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "तुमकां हिशोबाचीं बुकां दवरचीं पडटलीं आनी कर ऑडिट (tax audit) करचें पडटलें, कारण तुमचें एकूण उत्पन्न $1, जें $2 च्या मूळ सुटे परस चड आसा (कलम 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "तुमकां हिशोबाचीं बुकां दवरचीं पडटलीं; ऑडिट ना, कारण तुमचें एकूण उत्पन्न $1 च्या मूळ सुटे भितर उरता"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 बदला तें जाहीर केल्यार $2, पूण $3. तुमी फाटल्या पांच वर्सांतल्या खंयच्याय वर्सा ही येवजण घेतिल्ली जाल्यार, फुडलीं पांच वर्सां लेगीत ती घेवंक मेळची ना."),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 बदला तें जाहीर केल्यार $2, पूण $3."),
    (r"^Your books show more: " + A + r"\.$", "तुमचीं खातीं चड दाखयतात: $1."),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "तुमची खरी कमाय कितलीय आसूं, येवजण $1 तुमचो नफो म्हूण मानता; तुमकां जाय जाल्यार तुमी चड जाहीर करूं येता."),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 मेरेन: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 मेरेन"),
    (r"^(\d+%) in all$", "एकूण $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 मेरेन"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "उशिरा: निमणी तारीक सोंपल्या, आनी उशिरां रिटर्न $1 मेरेन भरूं येता, ₹1,000 शुल्का सयत, वा उत्पन्न ₹5 लाखां परस चड आसल्यार ₹5,000 सयत"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "हिशोबाचीं बुकां वा ऑडिटाची गरज ना, जर तुमी उण्यांत उणे $1 जाहीर करतात. $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "हिशोबाचीं बुकां वा ऑडिटाची गरज ना. $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "तुमचें एकूण उत्पन्न $1 मेरेन आसल्यार, अल्प मुदतीचो भांडवली फायदो नासल्यार, दोन परस चड घरां नासल्यार आनी शेतीचें उत्पन्न $2 परस चड नासल्यार ITR-4 (सुगम) भरात (हेर अटी $3ITR फॉर्म सोदपी$4 तपासता); ना जाल्यार ITR-3, $5."),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 लाखां परस चड टर्नओव्हर: तुमकां GST नोंदणी जाय काय तें $1GST नोंदणी तपासणी$2 वरवीं पळयात."),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 लाखां परस चड टर्नओव्हर: मणिपूर, मिझोराम, नागालँड आनी त्रिपुरांत सेवा दिवपी धंद्याक ₹10 लाखां सावन GST नोंदणी जाय; $1GST नोंदणी तपासणी$2 वरवीं पळयात."),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 खातीर म्हजो मानिल्लो नफो $2. म्हजो आयकर: $3 ($4 पद्दत)."),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "म्हजो आयकर: $1 ($2 पद्दत)."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "दुकान, वेपार, वर्कशॉप, खाणाचो गाडो वा कंत्राटाचें काम: धंदो वेंचात. तुमचे स्वताचे ट्रक वा टॅम्पो: माल वाहनां वेंचात.",
})
