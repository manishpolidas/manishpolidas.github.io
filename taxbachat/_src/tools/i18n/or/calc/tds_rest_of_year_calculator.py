"""Odia page or/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "ସାଧାରଣତଃ ଏମିତି ହୁଏ; ଆପଣଙ୍କ ନିଯୁକ୍ତିଦାତାଙ୍କ ପେରୋଲ ଅଲଗା ହୋଇପାରେ।"

PAGE = dict(
    name="ବର୍ଷର ବାକି TDS",
    title=f"ବର୍ଷର ବାକି TDS: ଜାନୁଆରୀରୁ ମାର୍ଚ୍ଚ ଦରମା ସ୍ଲିପ୍, ଓଡ଼ିଆରେ | {C.SITE_NAME}",
    desc="ବର୍ଷର ଟିକସ ଓ ଏପର୍ଯ୍ୟନ୍ତ କଟିଥିବା TDS ଲେଖନ୍ତୁ: ମାର୍ଚ୍ଚ ପର୍ଯ୍ୟନ୍ତ ବାକି ମାସରେ ପ୍ରତି ମାସ ଦରମାରୁ କେତେ TDS କଟିବ, ଏବଂ ଆପଣ ଆଗରୁ ଅଧିକ ଦେଇସାରିଛନ୍ତି କି।",
    blurb="ମାର୍ଚ୍ଚ ପର୍ଯ୍ୟନ୍ତ ବାକି ମାସରେ ଆପଣଙ୍କ ଦରମା ସ୍ଲିପରୁ ପ୍ରତି ମାସ କେତେ TDS କଟିବ।",
    h1="ବର୍ଷର ବାକି TDS",
    lede="ବର୍ଷର ଆପଣଙ୍କ ଟିକସ ଓ ନିଯୁକ୍ତିଦାତା ଏପର୍ଯ୍ୟନ୍ତ କାଟିଥିବା TDS ଲେଖନ୍ତୁ। ଦେଖନ୍ତୁ ଦରମାରୁ ଏବେ କେତେ ଟିକସ କଟିବାକୁ ବାକି, ମାର୍ଚ୍ଚ ପର୍ଯ୍ୟନ୍ତ ପ୍ରତି ମାସ "
         "ଏହା କେତେ ହୁଏ, ଏବଂ ଆପଣ ଆଗରୁ ଦରକାରଠାରୁ ଅଧିକ ଦେଇସାରିଛନ୍ତି କି।",
    small=f"ଗୋଟିଏ ନିଯୁକ୍ତିଦାତାଙ୍କଠାରୁ ଦରମା ପାଉଥିବା ବାସିନ୍ଦାଙ୍କ ପାଇଁ, ଟିକସ ବର୍ଷ {Y}। ବାକି ଟିକସ ବାକି ମାସରେ ସମାନ ଭାବେ ବଣ୍ଟାଯାଇଛି, ନିକଟତମ ଟଙ୍କା ପର୍ଯ୍ୟନ୍ତ, "
          "ଏବଂ ବାକି ଏକ-ଦୁଇ ଟଙ୍କା ଶେଷ ମାସକୁ ଯାଏ। ସାଧାରଣତଃ ଏମିତି ହିଁ ହୁଏ; ଆପଣଙ୍କ ନିଯୁକ୍ତିଦାତାଙ୍କ ପେରୋଲ ଅଲଗା ହୋଇପାରେ, "
          "ଯେପରି ବୋନସ, ଡେରିରେ ଦିଆଯାଇଥିବା ଘୋଷଣା ବା ଗ୍ରହଣ ହୋଇନଥିବା ପ୍ରମାଣ ପରେ। " + SHORT,
    secs=[("ଏହା କିପରି କାମ କରେ", [
        "ନିଯୁକ୍ତିଦାତା ଦରମା ଦେବା ବେଳେ TDS କାଟନ୍ତି (ଆୟକର ଅଧିନିୟମ, 2025 ର ଧାରା 392(1)), ବର୍ଷର ଅନୁମାନିତ ଆୟ, କଟାଣ ଓ ବ୍ୟବସ୍ଥା ଆଧାରରେ।",
        "ପ୍ରତି ମାସ ପେରୋଲ ପୂରା ବର୍ଷର ଟିକସ ହିସାବ କରେ, ଏପର୍ଯ୍ୟନ୍ତ କଟିଥିବା TDS କମାଏ ଓ ବାକିକୁ ବାକି ମାସ ଦ୍ୱାରା ଭାଗ କରେ। ଏହି ପୃଷ୍ଠା ଆପଣଙ୍କ ଅଙ୍କରୁ ଏହା ହିଁ କରେ।",
        "ଏହି ମାସ ବି ଗଣାଯାଏ: ଜାନୁଆରୀରେ 3 ମାସ ବାକି (ଜାନୁଆରୀ, ଫେବୃଆରୀ, ମାର୍ଚ୍ଚ), ଫେବୃଆରୀରେ 2 ଓ ମାର୍ଚ୍ଚରେ 1। ଏପ୍ରିଲରୁ ଡିସେମ୍ବର ପର୍ଯ୍ୟନ୍ତ, "
        "ମାର୍ଚ୍ଚ ପର୍ଯ୍ୟନ୍ତ ମାସ, ଏହି ମାସ ମିଶାଇ: ଏପ୍ରିଲରେ 12, ଡିସେମ୍ବରରେ 4। ତାରିଖ ଭାରତର ଧରାଯାଏ।",
        "ଏପର୍ଯ୍ୟନ୍ତର TDS ବର୍ଷର ଟିକସଠାରୁ ଅଧିକ ହେଲେ ପେରୋଲ ସାଧାରଣତଃ ଆଉ କିଛି କାଟେ ନାହିଁ। ଅଧିକ କଟିଥିବା ଟଙ୍କା ରିଟର୍ନ ଦାଖଲ କଲେ ରିଫଣ୍ଡ ଭାବେ ଫେରେ।",
        "କୌଣସି ମାସ ବାକି ନଥିଲେ ବାକି ଟିକସ ଏ ବର୍ଷର ଦରମାରୁ କଟିପାରିବ ନାହିଁ: ରିଟର୍ନ ଦାଖଲ ପୂର୍ବରୁ ତାହା ନିଜେ ଦିଅନ୍ତୁ।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "ଏହି ଅଙ୍କଗୁଡ଼ିକ ଏକ ଲିଙ୍କରୁ ଆସିଛି, ତେଣୁ ସେଭ୍ ହୋଇନାହିଁ ଏବଂ ଆପଣଙ୍କ ନିଜ ସେଭ୍ କରିଥିବା ଅଙ୍କ ଯେମିତି ଥିଲା ସେମିତି ଅଛି।",
    "Keep these": "ଏଗୁଡ଼ିକ ରଖନ୍ତୁ",
    "March": "ମାର୍ଚ୍ଚ", "Information, not advice.": "ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "ଆପଣଙ୍କ ଟିକସ ଓ TDS",
    "Tax for the year, estimated": "ବର୍ଷର ଟିକସ, ଅନୁମାନିତ",
    "TDS deducted so far": "ଏପର୍ଯ୍ୟନ୍ତ କଟିଥିବା TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "ଏପ୍ରିଲରୁ ଆପଣଙ୍କ ଦରମା ସ୍ଲିପ୍ (payslips)ର TDS ଯୋଡ଼ନ୍ତୁ, ବା ଆପଣଙ୍କ ଶେଷ ଦରମା ସ୍ଲିପରୁ ପଢ଼ନ୍ତୁ",
    "Months left, this month included": "ବାକି ମାସ, ଏହି ମାସ ମିଶାଇ",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "ଖାଲି ଛାଡ଼ିଲେ ଗଣନା ଭାରତର ଆଜିର ତାରିଖରୁ ହୁଏ: ଜାନୁଆରୀରେ 3, ଫେବୃଆରୀରେ 2, ମାର୍ଚ୍ଚରେ 1; ଏପ୍ରିଲରୁ ଡିସେମ୍ବର ପର୍ଯ୍ୟନ୍ତ, ମାର୍ଚ୍ଚ ପର୍ଯ୍ୟନ୍ତ ମାସ, ଏହି ମାସ ମିଶାଇ",
    "Your TDS to March": "ମାର୍ଚ୍ଚ ପର୍ଯ୍ୟନ୍ତ ଆପଣଙ୍କ TDS",
    "Enter your tax for the year to see the months left.": "ବାକି ମାସର ହିସାବ ଦେଖିବା ପାଇଁ ବର୍ଷର ଆପଣଙ୍କ ଟିକସ ଲେଖନ୍ତୁ।",
    "Check your figures": "ଆପଣଙ୍କ ଅଙ୍କ ଯାଞ୍ଚ କରନ୍ତୁ",
    "The tax for the year and the TDS so far can’t be below zero.": "ବର୍ଷର ଟିକସ ଓ ଏପର୍ଯ୍ୟନ୍ତର TDS ଶୂନରୁ କମ୍ ହୋଇପାରିବ ନାହିଁ।",
    "Check the months left": "ବାକି ମାସ ଯାଞ୍ଚ କରନ୍ତୁ",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "ବାକି ମାସ 0 ରୁ 12 ପର୍ଯ୍ୟନ୍ତ ପୂର୍ଣ୍ଣ ସଂଖ୍ୟା ହେବା ଦରକାର। ଭାରତର ଆଜିର ତାରିଖରୁ ଗଣିବା ପାଇଁ ଏହାକୁ ଖାଲି ଛାଡ଼ନ୍ତୁ।",
    "No months are left in this tax year": "ଏହି ଟିକସ ବର୍ଷରେ କୌଣସି ମାସ ବାକି ନାହିଁ",
    "The TDS so far matches the tax for the year.": "ଏପର୍ଯ୍ୟନ୍ତର TDS ବର୍ଷର ଟିକସ ସହ ଠିକ୍ ସମାନ।",
    "No more TDS is needed": "ଆଉ TDS ଦରକାର ନାହିଁ", "Nothing to deduct": "କାଟିବାକୁ କିଛି ନାହିଁ",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "ଯଦି ନିଯୁକ୍ତିଦାତାଙ୍କ ହିସାବରେ ବର୍ଷର ଟିକସ ଅଧିକ, ତେବେ ସେ ତଥାପି TDS କାଟିପାରନ୍ତି। ଆପଣଙ୍କୁ ଏହା ଅଧିକ ଲାଗିଲେ ପେରୋଲରୁ ତାହାର ହିସାବ ମାଗନ୍ତୁ।",
    "Tax for the year": "ବର୍ଷର ଟିକସ", "Paid over the tax for the year": "ବର୍ଷର ଟିକସଠାରୁ ଅଧିକ ଦେଇଛନ୍ତି",
    "Tax left": "ବାକି ଟିକସ", "Months left": "ବାକି ମାସ", "TDS each month from now": "ଏବେଠାରୁ ପ୍ରତି ମାସ TDS",
    "In March, with the rupees left over": "ମାର୍ଚ୍ଚରେ, ବାକି ଟଙ୍କା ସହ", "Average a month so far": "ଏପର୍ଯ୍ୟନ୍ତର ମାସିକ ହାରାହାରି",
    "Refund when you file, on these figures": "ରିଟର୍ନ ଦାଖଲ କଲେ ରିଫଣ୍ଡ, ଏହି ଅଙ୍କରେ",
    "As you entered": "ଯେମିତି ଆପଣ ଲେଖିଲେ", "Less TDS so far": "ବିୟୋଗ: ଏପର୍ଯ୍ୟନ୍ତର TDS", "Paid over": "ଅଧିକ ଦିଆଯାଇଛି",
    "TDS so far minus the tax for the year": "ଏପର୍ଯ୍ୟନ୍ତର TDS ବିୟୋଗ ବର୍ଷର ଟିକସ",
    "Tax for the year minus TDS so far": "ବର୍ଷର ଟିକସ ବିୟୋଗ ଏପର୍ଯ୍ୟନ୍ତର TDS",
    "Each month": "ପ୍ରତି ମାସ", "Average so far": "ଏପର୍ଯ୍ୟନ୍ତର ହାରାହାରି", "Each month from now": "ଏବେଠାରୁ ପ୍ରତି ମାସ",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ। ସମାନ ଭାବେ ବାଣ୍ଟିବା ପେରୋଲର ସାଧାରଣ ଉପାୟ; ଆପଣଙ୍କ ନିଯୁକ୍ତିଦାତା ଶେଷ TDS ନିଜ ରେକର୍ଡ, ଗ୍ରହଣ ହୋଇଥିବା ପ୍ରମାଣ ଓ କୌଣସି ବୋନସ ଆଧାରରେ ହିସାବ କରନ୍ତି।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "ବାକି ମାସ, ଏହି ମାସ ମିଶାଇ: ଜାନୁଆରୀରେ 3, ଫେବୃଆରୀରେ 2, ମାର୍ଚ୍ଚରେ 1; ଏପ୍ରିଲରୁ ଡିସେମ୍ବର ପର୍ଯ୍ୟନ୍ତ, ମାର୍ଚ୍ଚ ପର୍ଯ୍ୟନ୍ତ ମାସ। ନିକଟତମ ଟଙ୍କା ପର୍ଯ୍ୟନ୍ତ ଗୋଲାକୃତ; ଯାହା ବାକି ରହେ ତାହା ଶେଷ ମାସକୁ ଯାଏ।",
    "I worked out my TDS for the rest of the year.": "ମୁଁ ବର୍ଷର ବାକି TDS ହିସାବ କଲି।",
    "Cut the tax before 31 March": "31 ମାର୍ଚ୍ଚ ପୂର୍ବରୁ ଟିକସ କମାନ୍ତୁ",
    "Check your declaration and proofs": "ଆପଣଙ୍କ ଘୋଷଣା ଓ ପ୍ରମାଣ ଯାଞ୍ଚ କରନ୍ତୁ",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 ରୁ ମାର୍ଚ୍ଚ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "ଟିକସ ବର୍ଷ $1 ର ଆପଣଙ୍କ ପୂରା ଟିକସ, ସେସ୍ (cess) ସହ"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "ବର୍ଷର ଆପଣଙ୍କ ଟିକସ ଜଣା ନାହିଁ? ତାହା $1ଆୟକର କାଲକୁଲେଟର$2 ରେ ହିସାବ କରି ଏଠାକୁ ଫେରନ୍ତୁ।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 ଟିକସ ଏବେ ବାକି। ଏହା ଆଉ ଏ ବର୍ଷର ଦରମାରୁ କଟିପାରିବ ନାହିଁ: ରିଟର୍ନ ଦାଖଲ ପୂର୍ବରୁ ଏହା ନିଜେ ଦିଅନ୍ତୁ।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "ଆପଣ ବର୍ଷର ଟିକସଠାରୁ $1 ଅଧିକ ଦେଇଛନ୍ତି। ଏହା ରିଟର୍ନ ଦାଖଲ କଲେ ରିଫଣ୍ଡ ଭାବେ ଫେରେ।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "ଆଉ TDS ନାହିଁ: ଆପଣ <em>$1</em> ଅଧିକ ଦେଇସାରିଛନ୍ତି"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "ଏପର୍ଯ୍ୟନ୍ତର TDS ବର୍ଷର ଟିକସଠାରୁ ଅଧିକ, ତେଣୁ ପେରୋଲ ସାଧାରଣତଃ $1 ପର୍ଯ୍ୟନ୍ତ ଆଉ କିଛି କାଟେ ନାହିଁ। ଅଧିକ କଟିଥିବା $2 ରିଟର୍ନ ଦାଖଲ କଲେ ରିଫଣ୍ଡ ଭାବେ ଫେରେ। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "ଏପର୍ଯ୍ୟନ୍ତର TDS ବର୍ଷର ଟିକସକୁ ଆଗରୁ ପୂରଣ କରିଦିଏ, ତେଣୁ ପେରୋଲ ସାଧାରଣତଃ $1 ପର୍ଯ୍ୟନ୍ତ କିଛି କାଟେ ନାହିଁ। " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "ବର୍ଷର କୌଣସି ଟିକସ ନାହିଁ, ତେଣୁ $1 ପର୍ଯ୍ୟନ୍ତ କାଟିବାକୁ କୌଣସି TDS ନାହିଁ।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 ପର୍ଯ୍ୟନ୍ତ ପ୍ରତି ମାସ ପାଖାପାଖି <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "ମାର୍ଚ୍ଚରେ ପାଖାପାଖି <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "ବାକି ଟିକସ $1, $2 ରେ ସମାନ ଭାବେ ବଣ୍ଟାଗଲା, ମାର୍ଚ୍ଚରେ $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "ବାକି ଟିକସ $1, $2 ରେ ସମାନ ଭାବେ ବଣ୍ଟାଗଲା। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ଆଗଠାରୁ ଅଧିକ:</b> ଏପର୍ଯ୍ୟନ୍ତର ଆପଣଙ୍କ ମାସିକ ହାରାହାରି $2 ଠାରୁ ପ୍ରତି ମାସ $1 ଅଧିକ ($4 ରେ $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ଆଗଠାରୁ କମ୍:</b> ଏପର୍ଯ୍ୟନ୍ତର ଆପଣଙ୍କ ମାସିକ ହାରାହାରି $2 ଠାରୁ ପ୍ରତି ମାସ $1 କମ୍ ($4 ରେ $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "ଏପର୍ଯ୍ୟନ୍ତର ଆପଣଙ୍କ ମାସିକ ହାରାହାରି $1 ସହ ସମାନ।"),
    (r"^" + _N + r" as you entered$", "$1, ଯେମିତି ଆପଣ ଲେଖିଲେ"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "ଭାରତର ଆଜିର ତାରିଖ ($2) ରୁ $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, ନିକଟତମ ଟଙ୍କା ପର୍ଯ୍ୟନ୍ତ ଗୋଲାକୃତ"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 ପର୍ଯ୍ୟନ୍ତ ମୋ TDS: ପ୍ରତି ମାସ ପାଖାପାଖି $2।"),
]
