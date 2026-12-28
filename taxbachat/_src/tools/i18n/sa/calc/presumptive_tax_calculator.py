"""Sanskrit page sa/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="अनुमितकर-(presumptive tax)-गणकम्",
    title=f"अनुमितकरगणकम्: 44AD, 44ADA, 44AE, संस्कृते, {Y} | {C.SITE_NAME}",
    desc="लघुव्यापारस्य, वृत्तेः, मालवाहनानां वा प्राप्तीः लिखतु: 44AD, 44ADA, 44AE वा मध्ये मतः लाभः, उभयोः व्यवस्थयोः करः, वास्तविकलाभेन तुलना च।",
    blurb="44AD, 44ADA, 44AE वा मध्ये मतः लाभः उभयोः व्यवस्थयोः करः च।",
    h1="अनुमितकर-(presumptive tax)-गणकम्",
    lede="लघुव्यापारिणः, सूचीबद्धवृत्तिकाः, 10 पर्यन्तं मालवाहनानां स्वामिनः च लेखपुस्तकानि रक्षणस्य स्थाने स्वप्राप्तीनां निश्चितभागे करं "
         "दातुं शक्नुवन्ति। स्वप्राप्तीः लिखतु पश्यतु च विधिः कियन्तं लाभं मन्यते, उभयोः व्यवस्थयोः भवतः करः कियान्, "
         "किं वास्तविकलाभघोषणे न्यूनः करः भविष्यति इति च।",
    small=f"एकस्मै व्यक्तये (individual), करवर्षस्य {Y} प्राप्तिभिः सह। व्यापारहानिः वेतनात् न न्यूनीकृता। " + SHORT,
    secs=[("अनुमितकरः कथं कार्यं करोति", [
        "लेखपुस्तकेभ्यः लाभगणनायाः स्थाने भवान् प्राप्तीनां निश्चितभागं लाभं घोषयति: व्यापारे 6% 8% वा, वृत्तौ 50%, "
        "अथवा प्रत्येकमालवाहनाय प्रतिमासं निश्चितं धनम्। व्ययः मूल्यह्रासः (depreciation) च पूर्वम् एव मतौ।",
        "व्यापारः: वित्तकोष-UPI-कार्ड-द्वारा आगतस्य धनस्य 6% अवशिष्टस्य (नगदस्य) 8% च। सीमा ₹2 कोटिः, अथवा ₹3 कोटिः यदि नगदं 5% न्यूनं वा।",
        "वृत्तिः (वैद्यः, अधिवक्ता, अभियन्ता, वास्तुकारः, लेखाकारः इत्यादि): प्राप्तीनां 50%। सीमा ₹50 लक्षम्, अथवा ₹75 लक्षं यदि नगदं 5% न्यूनं वा।",
        "मालवाहनानि: 12,000 किलो तः गुरुतरवाहनाय प्रतिटनं प्रतिमासं ₹1,000, अन्यस्मै प्रत्येकवाहनाय प्रतिमासं ₹7,500। वर्षे कदापि 10 तः अधिकानि न भवेयुः।",
        "अयं लाभः भवतः वेतने अन्याये च योजयित्वा स्लैब-दरैः करयोग्यः। आयकर-अधिनियम, 2025 मध्ये तिस्रः योजनाः अधुना धारा 58 मध्ये।"]),
          ("अवधेयम्", [
        "व्यापारे वृत्तौ वा अनुमितकरवन्तः सम्पूर्णम् अग्रिमकरं 15 मार्च 2027 पर्यन्तम् एकवारं दातुं शक्नुवन्ति; मालवाहनवन्तः चतुर्षु किस्तेषु ददति।",
        "मतलाभात् न्यूनं घोषयति सकलायः च मूलमुक्तेः उपरि चेत्, लेखपुस्तकानि करलेखापरीक्षा (tax audit) च आवश्यके (धारा 58(3))।",
        "व्यापारायेण सह भवान् नूतनव्यवस्थायां तिष्ठति, यावत् समये पूरिते विवरणपत्रे पुरातनीं न चिनोति; नूतनायां प्रत्यागमनं केवलम् एकवारं सम्भवति।",
        "अनिवासी (non-resident) व्यापारस्य वृत्तेः च योजनां ग्रहीतुं न शक्नोति; LLP संस्थाः च अपि न।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "अनुमितलाभः", "your actual profit": "भवतः वास्तविकलाभः",
    "not change your tax": "भवतः करः न परिवर्तिष्यते", "5% or less": "5% न्यूनं वा", "more than 5%": "5% तः अधिकम्",
    "business": "व्यापार", "profession": "वृत्ति", "goods vehicles": "मालवाहन", ", salary": ", वेतनम्", ", other income": ", अन्यः आयः",
}

E = {
    # shared by the three pages
    "Tax with cess": "उपकर-(cess)-सहितः करः", "new regime": "नूतनव्यवस्था", "old regime": "पुरातनव्यवस्था",
    "Step": "पदम्", "How": "कथम्", "Share": "भागः", "All of it": "सम्पूर्णम्", "Advance tax": "अग्रिमकरः",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "भवतः कार्यम्", "What you do": "भवान् किं करोति",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "वृत्तिः: वैद्यः, अधिवक्ता, अभियन्ता, वास्तुकारः, लेखाकारः, तान्त्रिकपरामर्शदाता, आन्तरिकसज्जाकारः, IT वृत्तिकः, चलच्चित्रकलाकारः, संस्थासचिवः",
    "Business": "व्यापार", "Profession": "वृत्तिः", "Vehicles": "मालवाहनानि",
    "Receipts for tax year 2026-27": "करवर्षस्य 2026-27 प्राप्तयः",
    "Received by bank, UPI or card": "वित्तकोष-UPI-कार्ड-द्वारा प्राप्तम्",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "वित्तकोषस्थानान्तरणं, UPI, कार्ड, खातादेय-धनादेशाः च, ये वर्षे विवरणपत्रान्तिमतिथिपर्यन्तं वा प्राप्ताः",
    "Received in cash": "नगदं प्राप्तम्",
    "Cash, and cheques or drafts that aren’t account payee": "नगदं, ये धनादेशाः ड्राफ्ट वा खातादेयाः न सन्ति ते च",
    "Your goods vehicles": "भवतः मालवाहनानि",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ट्रक, टेम्पो, अन्यानि मालवाहनानि च यानि भवदीयानि, यानि वा भवान् भाटकेन पट्टेन वा ददाति। टैक्सी बस वा न।",
    "Vehicle": "वाहनम्", "Type": "प्रकारः", "Weight": "भारः", "Profit taken": "मतः लाभः",
    "Gross vehicle weight on the registration certificate": "पञ्जीकरणप्रमाणपत्रे (RC) लिखितः सकलवाहनभारः",
    "Over 12,000 kg": "12,000 किलो तः अधिकम्", "12,000 kg or less": "12,000 किलो न्यूनं वा",
    "Gross vehicle weight in tonnes": "सकलवाहनभारः, टनेषु",
    "Heavy vehicles only, for example 16.2": "केवलं गुरुवाहनेभ्यः, यथा 16.2",
    "Months you owned it in 2026-27": "2026-27 मध्ये कति मासान् एतत् भवदीयम् आसीत्",
    "A part of a month counts as a whole month": "मासस्य कश्चित् भागः अपि पूर्णमासः गण्यते",
    "Add a vehicle": "वाहनं योजयतु",
    "Your actual profit": "भवतः वास्तविकलाभः",
    "Profit from your books, if you keep them": "भवतः लेखपुस्तकेभ्यः लाभः, यदि भवान् रक्षति",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "प्राप्तयः न्यूनं वास्तविकव्यापारव्ययः। हानिम् ऋणात्मकरूपेण लिखतु। न ज्ञातं चेत् रिक्तं त्यजतु",
    "Your other income, deductions and tax paid": "भवतः अन्यः आयः, कर्तनानि, दत्तः करः च",
    "Salary for the year": "वर्षस्य वेतनम्",
    "Gross salary, before the standard deduction": "सकलवेतनं, मानककर्तनात् पूर्वम्",
    "Interest, rent after its 30% deduction, and the rest": "व्याजः, 30% कर्तनानन्तरं भाटकम्, अन्यत् च",
    "Deductions, old regime only": "कर्तनानि, केवलं पुरातनव्यवस्था",
    "80C, 80D and the rest": "80C, 80D अन्यानि च",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D अन्यानि च (अधुना धारा 123 तः 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "पूर्वम् एव दत्तं TDS अग्रिमकरः च",
    "From your AIS or Form 26AS": "स्वस्य AIS तः Form 26AS तः वा",
    "Do you need a tax audit?": "किं भवते करलेखापरीक्षा (tax audit) आवश्यकी?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "प्रत्येकं मालवाहनं योजयतु: तस्य प्रकारः, तस्य भारः, 2026-27 मध्ये कति मासान् तत् भवदीयम् आसीत् च।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 स्वावर्तं (turnover) लिखतु: वित्तकोष-UPI-कार्ड-द्वारा कियत् आगतं, नगदं कियत् च।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 स्वशुल्कं लिखतु: वित्तकोष-UPI-कार्ड-द्वारा कियत् आगतं, नगदं कियत् च।",
    "Limit for presumptive tax": "अनुमितकरः: सीमा", "Presumptive profit": "मतः लाभः", "No turnover limit for goods vehicles": "मालवाहनेभ्यः आवर्तसीमा नास्ति",
    "Up to 12 tonnes": "12 टनपर्यन्तम्", "Up to 10 vehicles at any time.": "कस्मिन् अपि समये 10 वाहनपर्यन्तम्।",
    "Not a heavy vehicle.": "गुरुवाहनं न।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 टनं न्यूनं वा सकलभारयुक्तं वाहनं प्रतिमासं ₹7,500 मन्यते, अतः तत् एव गृहीतम्।",
    "A year has 12 months, so months above 12 are left out.": "वर्षे 12 मासाः भवन्ति, अतः 12 तः अधिकाः मासाः त्यक्ताः।",
    "Turnover": "आवर्तः (turnover)", "Gross receipts": "सकलप्राप्तयः",
    "6% of what came in by bank, UPI or card": "वित्तकोष-UPI-कार्ड-द्वारा आगतस्य धनस्य 6%",
    "8% of what came in cash": "नगदरूपेण आगतस्य धनस्य 8%", "The two added together": "द्वयोः योगः",
    "Presumptive tax isn’t open to you": "अनुमितकरः (presumptive tax) भवते न उपलभ्यते",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "व्यापारस्य वृत्तेः च योजनाः केवलं निवासिभ्यः; अनिवासिनः लेखपुस्तकानां वास्तविकलाभे करं ददति।",
    "Keep books instead.": "तस्य स्थाने लेखपुस्तकानि रक्षतु।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "भवतः लाभः स एव यं भवतः लेखाः दर्शयन्ति। कञ्चित् CA पृच्छतु किं भवते करलेखापरीक्षा (tax audit) अपि आवश्यकी।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "भवतः लाभः स एव यं भवतः लेखाः दर्शयन्ति। आवर्तः ₹1 कोटितः अधिकः चेत् करलेखापरीक्षा (tax audit) आवश्यकी, अथवा ₹10 कोटितः अधिकः, "
        "यदि नगदप्राप्तयः नगदभुगतानानि च उभे 5% न्यूने वा: करलेखापरीक्षा-परीक्षया पश्यतु।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "भवतः लाभः स एव यं भवतः लेखाः दर्शयन्ति, ₹50 लक्षात् अधिकासु प्राप्तिषु करलेखापरीक्षा (tax audit) आवश्यकी।",
    "Enter your actual profit to see the tax on it.": "तस्मिन् करं द्रष्टुं स्ववास्तविकलाभं लिखतु।",
    "TDS and advance tax paid": "दत्तं TDS अग्रिमकरः च", "Advance tax still to pay": "अधुना देयः अवशिष्टः अग्रिमकरः",
    "Tax still to pay, no advance tax needed": "देयः अवशिष्टः करः, अग्रिमकरः न आवश्यकः",
    "Less TDS and advance tax paid": "न्यूनम्: दत्तं TDS अग्रिमकरः च",
    "Advance tax to pay": "देयः अग्रिमकरः", "Left to pay with your return": "विवरणपत्रेण सह देयम् अवशिष्टम्",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "अनुमितकरे एषः 15 मार्च 2027 पर्यन्तं देयः आसीत्; न्यूनतायां व्याजः भवितुम् अर्हति",
    "All by 15 March 2027 on presumptive tax": "अनुमितकरे सम्पूर्णः 15 मार्च 2027 पर्यन्तम्",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 जून, सितंबर, दिसंबर, मार्च च पर्यन्तं 15%, 45%, 75%, 100% च",
    "Under ₹10,000, so no advance tax": "₹10,000 तः न्यूनम्, अतः अग्रिमकरः नास्ति",
    "TDS is more than the tax": "TDS करात् अधिकम्",
    "The old regime costs less.": "पुरातनव्यवस्था न्यूनव्यया।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "व्यापारायेण सह भवान् नूतनव्यवस्थायां तिष्ठति, यावत् अन्तिमतिथिपर्यन्तं पूरिते विवरणपत्रे पुरातनव्यवस्थां न चिनोति (पुरातननियमेषु Form 10-IEA; "
        "अधुना एतत् चयनं विवरणपत्रे एव भवति), नूतनव्यवस्थायां भवान् केवलम् एकवारं प्रत्यागन्तुं शक्नोति।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "विलम्बेन दत्ते अग्रिमकरे 1% व्याजः भवति; 31 मार्च अनन्तरं भुगतानपर्यन्तं प्रतिमासं 1% भवति।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "वाहनम् $1"),
    (r"^Vehicle (\d+), heavy$", "वाहनम् $1, गुरु"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "वाहनम् $1, गुरु, $2 टनम्"),
    (r"^Vehicle (\d+), not heavy$", "वाहनम् $1, गुरु न"),
    (r"^([\d.]+) tonnes$", "$1 टनम्"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 टनम् × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "वाहनं $1 $2 मध्ये कति मासान् भवदीयम् आसीत्, तत् लिखतु।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "वाहनस्य $1 सकलवाहनभारं टनेषु लिखतु।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "इयं योजना केवलं तेभ्यः येषां वर्षे सर्वदा 10 न्यूनानि वा वाहनानि। एतानि $1 वाहनानि उचितानि, यदि युगपत् कदापि 10 तः अधिकानि न आसन्।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "भवता $1 मालवाहनानि लिखितानि। इयं योजना केवलं तेभ्यः येषां वर्षे कस्मिन् अपि समये 10 न्यूनानि वा वाहनानि, अतः युगपत् 10 तः अधिकानि आसन् चेत् एषा न उपलभ्यते।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "अस्मिन् नगदं $1, $2, अतः सीमा $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 इत्यस्य 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "भवतः आवर्तः $1, यः $2 सीमायाः अधिकः।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "भवतः आवर्तः $1, यः $2 सीमायाः अधिकः; इयं सीमा प्रवर्तते यतः 5% तः अधिकं धनं नगदरूपेण आगतम्।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "भवतः प्राप्तयः $1, याः $2 सीमायाः अधिकाः।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "भवतः प्राप्तयः $1, याः $2 सीमायाः अधिकाः; इयं सीमा प्रवर्तते यतः 5% तः अधिकं धनं नगदरूपेण आगतम्।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 कृते अनुमितकरः (presumptive tax) मह्यं न उपलभ्यते।"),
    (r"^Your tax: <em>" + A + r"</em>$", "भवतः करः: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "भवतः करः: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$2 इत्यत्र $1, $3-व्यवस्थायाम्, यत् $5-व्यवस्थायाः $4 न्यूनम्।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$2 इत्यत्र $1, उभयोः व्यवस्थयोः समानम्।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$2 इत्यत्र $1। कस्याम् अपि व्यवस्थायां करः नास्ति।"),
    (r"^Tax, (new|old) regime$", "करः, $1-व्यवस्था"),
    (r"^Tax in the (new|old) regime$", "$1-व्यवस्थायां करः"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "भवतः $1-लाभः$2$3, स्लैब-दरैः"),
    (r"^Your books show less: " + A + r"\.$", "भवतः लेखाः न्यूनं दर्शयन्ति: $1।"),
    (r"^cut your tax by " + A + r"$", "भवतः करः $1 न्यूनीभविष्यति"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "भवता लेखपुस्तकानि रक्षणीयानि करलेखापरीक्षा (tax audit) च कारणीया, यतः भवतः सकलायः $1, यः $2 मूलमुक्तेः अधिकः (धारा 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "भवता लेखपुस्तकानि रक्षणीयानि; लेखापरीक्षा न, यतः भवतः सकलायः $1 मूलमुक्तेः अन्तः"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 इत्यस्य स्थाने एतत् घोषयित्वा $2, किन्तु $3। यदि भवान् गतपञ्चवर्षेषु कस्मिंश्चित् वर्षे इमां योजनां गृहीतवान्, तर्हि अग्रिमपञ्चवर्षाणि अपि तां ग्रहीतुं न शक्ष्यति।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 इत्यस्य स्थाने एतत् घोषयित्वा $2, किन्तु $3।"),
    (r"^Your books show more: " + A + r"\.$", "भवतः लेखाः अधिकं दर्शयन्ति: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "भवतः वास्तविकम् अर्जनं यत् किमपि भवतु, योजना $1 भवतः लाभं मन्यते; इच्छति चेत् भवान् अधिकं घोषयितुं शक्नोति।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 पर्यन्तम्: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 पर्यन्तम्"),
    (r"^(\d+%) in all$", "सकलम् $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 पर्यन्तम्"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "विलम्बः: अन्तिमतिथिः अतीता, विलम्बितं विवरणपत्रं $1 पर्यन्तं पूरयितुं शक्यते, ₹1,000 शुल्केन, अथवा आयः ₹5 लक्षात् अधिकः चेत् ₹5,000 शुल्केन"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "लेखपुस्तकानां लेखापरीक्षायाः वा आवश्यकता नास्ति, यदि भवान् न्यूनातिन्यूनं $1 घोषयति। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "लेखपुस्तकानां लेखापरीक्षायाः वा आवश्यकता नास्ति। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "यदि भवतः सकलायः $1 पर्यन्तं, अल्पकालिकमूलधनलाभः नास्ति, द्वाभ्यां गृहाभ्याम् अधिकानि न, कृष्यायः च $2 तः अधिकः न, "
     "तर्हि ITR-4 (सुगम) पूरयतु (अन्यप्रतिबन्धान् $3ITR प्रपत्रान्वेषकम्$4 परीक्षते); अन्यथा ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 लक्षात् अधिकः आवर्तः: $1GST पञ्जीकरणपरीक्षया$2 पश्यतु किं भवते GST पञ्जीकरणम् आवश्यकम्।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 लक्षात् अधिकः आवर्तः: मणिपुर, मिजोरम, नागालैण्ड, त्रिपुरा इत्यत्र सेवाः ददतः व्यापारस्य ₹10 लक्षात् GST पञ्जीकरणम् आवश्यकम्; $1GST पञ्जीकरणपरीक्षया$2 पश्यतु।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 कृते मम मतः लाभः $2। मम आयकरः: $4-व्यवस्थायां $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "मम आयकरः: $2-व्यवस्थायां $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "आपणः, वाणिज्यं, कार्यशाला, खाद्यापणः, अनुबन्धकार्यं वा: व्यापार इति चिनोतु। भवतः स्वकीयाः ट्रक टेम्पो वा: मालवाहनानि इति चिनोतु।",
})
