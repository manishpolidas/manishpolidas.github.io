"""Konkani page kok/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "सादारणपणान अशें जाता; तुमच्या मालकाचो पेरोल वेगळो आसूं येता."

PAGE = dict(
    name="उरिल्ल्या वर्साचो TDS",
    title=f"उरिल्ल्या वर्साचो TDS: जानेवारी ते मार्चाची पगार पावती, कोंकणींत | {C.SITE_NAME}",
    desc="वर्साचो कर आनी आतां मेरेन कापिल्लो TDS घालात: मार्चा मेरेन उरिल्ल्या म्हयन्यांनी दर म्हयन्याक पगारांतल्यान कितलो TDS कापतले, आनी तुमी आदींच चड भरला काय.",
    blurb="मार्चा मेरेन उरिल्ल्या म्हयन्यांनी तुमच्या पगार पावतेंतल्यान दर म्हयन्याक कितलो TDS कापतले.",
    h1="उरिल्ल्या वर्साचो TDS",
    lede="वर्साचो तुमचो कर आनी मालकान आतां मेरेन कापिल्लो TDS घालात. पगारांतल्यान अजून कितलो कर कापपाचो उरला, मार्चा मेरेन दर म्हयन्याक तो कितलो जाता, आनी तुमी आदींच गरजे परस चड भरला काय तें पळयात.",
    small=f"एकाच मालका कडल्यान पगार मेळपी निवासी खातीर, कर वर्स {Y}. उरिल्लो कर उरिल्ल्या म्हयन्यांनी सारको वांटला, लागींच्या रुपया मेरेन, "
          "आनी उरिल्ले एक-दोन रुपये निमण्या म्हयन्यांत वतात. सादारणपणान अशेंच जाता; तुमच्या मालकाचो पेरोल वेगळो आसूं येता, "
          "देखीक बोनस, उशिरा दिल्ली घोशणा वा मानूंक नाशिल्ले पुरावे हांचे उपरांत. " + SHORT,
    secs=[("हें कशें काम करता", [
        "मालक पगार दितना TDS कापता (आयकर कायदो, 2025 चें कलम 392(1)), वर्साचें अदमासाचें उत्पन्न, वजावटी आनी पद्दती प्रमाण.",
        "दर म्हयन्याक पेरोल पुराय वर्साचो कर काडटा, आतां मेरेन कापिल्लो TDS वजा करता आनी उरिल्ल्याक उरिल्ल्या म्हयन्यांनी भागता. हें पान तुमच्या आंकड्यां वयल्यान हेंच करता.",
        "हो म्हयनोय मेजतात: जानेवारींत 3 म्हयने उरतात (जानेवारी, फेब्रुवारी, मार्च), फेब्रुवारींत 2 आनी मार्चांत 1. एप्रील ते डिसेंबर, मार्चा मेरेनचे म्हयने, हो म्हयनो धरून: एप्रीलांत 12, डिसेंबरांत 4. तारीक भारताची मानतात.",
        "आतां मेरेनचो TDS वर्साच्या करा परस चड आसल्यार पेरोल सादारणपणान आनीक कांयच कापना. चड कापिल्ले पयशे रिटर्न भरतना परतावो (refund) म्हूण परत येतात.",
        "एकूय म्हयनो उरूंक ना जाल्यार उरिल्लो कर ह्या वर्साच्या पगारांतल्यान कापूंक जायना: रिटर्न भरचे आदीं तो स्वता भरात."])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "हे आंकडे एका लिंका वरवीं आयल्यात, देखून सेव्ह केल्ले नात आनी तुमचे स्वताचे सेव्ह केल्ले आंकडे जशेच्या तशे आसात.",
    "Keep these": "हे दवरात",
    "March": "मार्च", "Information, not advice.": "ही म्हायती, सल्लो न्हय.",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "तुमचो कर आनी TDS",
    "Tax for the year, estimated": "वर्साचो कर, अदमासान",
    "TDS deducted so far": "आतां मेरेन कापिल्लो TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "एप्रील सावनच्या तुमच्या पगार पावत्यांचो (payslips) TDS जोडात, वा तुमच्या निमण्या पगार पावतेंतल्यान वाचात",
    "Months left, this month included": "उरिल्ले म्हयने, हो म्हयनो धरून",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "रितें दवरल्यार भारताच्या आयच्या तारखे वयल्यान मेजतात: जानेवारींत 3, फेब्रुवारींत 2, मार्चांत 1; एप्रील ते डिसेंबर, मार्चा मेरेनचे म्हयने, हो म्हयनो धरून",
    "Your TDS to March": "मार्चा मेरेन तुमचो TDS",
    "Enter your tax for the year to see the months left.": "उरिल्ल्या म्हयन्यांचो हिशोब पळोवंक वर्साचो तुमचो कर घालात.",
    "Check your figures": "तुमचे आंकडे तपासात",
    "The tax for the year and the TDS so far can’t be below zero.": "वर्साचो कर आनी आतां मेरेनचो TDS शून्या परस उणो आसूंक शकना.",
    "Check the months left": "उरिल्ले म्हयने तपासात",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "उरिल्ले म्हयने 0 ते 12 मेरेनचो पुराय आंकडो आसूंक जाय. भारताच्या आयच्या तारखे वयल्यान मेजपाक तो रितो दवरात.",
    "No months are left in this tax year": "ह्या कर वर्सांत एकूय म्हयनो उरूंक ना",
    "The TDS so far matches the tax for the year.": "आतां मेरेनचो TDS वर्साच्या करा इतलोच आसा.",
    "No more TDS is needed": "आनीक TDS ची गरज ना", "Nothing to deduct": "कापपाक कांयच ना",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "मालकाच्या हिशोबान वर्साचो कर चड आसल्यार तो तरी लेगीत TDS कापूं शकता. तुमकां तो चड दिसलो जाल्यार पेरोला कडल्यान ताचो हिशोब मागात.",
    "Tax for the year": "वर्साचो कर", "Paid over the tax for the year": "वर्साच्या करा परस चड भरलो",
    "Tax left": "उरिल्लो कर", "Months left": "उरिल्ले म्हयने", "TDS each month from now": "आतां सावन दर म्हयन्याक TDS",
    "In March, with the rupees left over": "मार्चांत, उरिल्ल्या रुपयां सयत", "Average a month so far": "आतां मेरेनची म्हयन्याची सरासरी",
    "Refund when you file, on these figures": "रिटर्न भरतना परतावो (refund), ह्या आंकड्यांचेर",
    "As you entered": "तुमी घाल्ला तशें", "Less TDS so far": "वजा: आतां मेरेनचो TDS", "Paid over": "चड भरलो",
    "TDS so far minus the tax for the year": "आतां मेरेनचो TDS वजा वर्साचो कर",
    "Tax for the year minus TDS so far": "वर्साचो कर वजा आतां मेरेनचो TDS",
    "Each month": "दर म्हयन्याक", "Average so far": "आतां मेरेनची सरासरी", "Each month from now": "आतां सावन दर म्हयन्याक",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "ही म्हायती, सल्लो न्हय. सारको वांटप ही पेरोलाची सादारण पद्दत; तुमचो मालक निमणो TDS आपल्या रेकॉर्ड, मानिल्ले पुरावे आनी खंयचोय बोनस हांचे वयल्यान काडटा.",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "उरिल्ले म्हयने, हो म्हयनो धरून: जानेवारींत 3, फेब्रुवारींत 2, मार्चांत 1; एप्रील ते डिसेंबर, मार्चा मेरेनचे म्हयने. लागींच्या रुपया मेरेन पुराय केल्लें; उरता तें निमण्या म्हयन्यांत वता.",
    "I worked out my TDS for the rest of the year.": "हांवें उरिल्ल्या वर्साचो म्हजो TDS काडलो.",
    "Cut the tax before 31 March": "31 मार्चा आदीं कर उणो करात",
    "Check your declaration and proofs": "तुमची घोशणा आनी पुरावे तपासात",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 ते मार्च"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "कर वर्स $1 चो तुमचो सगळो कर, उपकर (cess) धरून"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "वर्साचो तुमचो कर खबर ना? तो $1आयकर कॅल्क्युलेटर$2 चेर काडात आनी परत हांगा येयात."),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 चो कर अजून उरला. तो आतां ह्या वर्साच्या पगारांतल्यान कापूंक जायना: रिटर्न भरचे आदीं तो स्वता भरात."),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "तुमी वर्साच्या करा परस $1 चड भरला. तो रिटर्न भरतना परतावो (refund) म्हूण परत येता."),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "आनीक TDS ना: तुमी <em>$1</em> चड भरला"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "आतां मेरेनचो TDS वर्साच्या करा परस चड, देखून पेरोल सादारणपणान $1 मेरेन आनीक कांयच कापना. चड कापिल्ले $2 रिटर्न भरतना परतावो (refund) म्हूण परत येतात." + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "आतां मेरेनचो TDS वर्साचो कर आदींच पुराय करता, देखून पेरोल सादारणपणान $1 मेरेन कांयच कापना." + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "वर्साचो कर ना, देखून $1 मेरेन कापपाक TDS ना."),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 मेरेन दर म्हयन्याक सुमार <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "मार्चांत सुमार <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "उरिल्लो कर $1, $2 त सारको वांटला, मार्चांत $3." + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "उरिल्लो कर $1, $2 त सारको वांटला." + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>आदल्या परस चड:</b> आतां मेरेनच्या तुमच्या म्हयन्याच्या सरासरी $2 परस दर म्हयन्याक $1 चड ($4 त $3)."),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>आदल्या परस उणो:</b> आतां मेरेनच्या तुमच्या म्हयन्याच्या सरासरी $2 परस दर म्हयन्याक $1 उणो ($4 त $3)."),
    (r"^The same as your average so far of " + A + r" a month\.$", "आतां मेरेनच्या तुमच्या म्हयन्याच्या सरासरी $1 इतलोच."),
    (r"^" + _N + r" as you entered$", "$1, तुमी घाल्ला तशें"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "भारताच्या आयच्या तारखे ($2) वयल्यान $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, लागींच्या रुपया मेरेन पुराय केल्लें"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 मेरेन म्हजो TDS: दर म्हयन्याक सुमार $2."),
]
