"""Odia page or/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name="ଟିକସ ଦାବି ଉପରେ ସୁଧ",
    title="ଟିକସ ଦାବି ସୁଧ କାଲକୁଲେଟର (ଧାରା 411), ଓଡ଼ିଆରେ" + " | " + C.SITE_NAME,
    desc=f"ଦାବି ନୋଟିସ (demand notice) ପାଇଛନ୍ତି? ଦେବାର {_N} ଦିନର ଶେଷ ତାରିଖ, ତା ପରେ ମାସକୁ {_R} ସୁଧ, ଏବଂ କିସ୍ତି ବା ସୁଧ ଛାଡ଼ କେବେ ମାଗିବେ, ଦେଖନ୍ତୁ।",
    blurb=f"ଦାବି ନୋଟିସର ଶେଷ ତାରିଖ, ତା ପରେ ମାସକୁ {_R} ସୁଧ, ଏବଂ କିସ୍ତି ଓ ଛାଡ଼ର ବାଟ।",
    h1="ଟିକସ ଦାବି ସୁଧ କାଲକୁଲେଟର",
    lede="ଆୟକର ବିଭାଗରୁ ଦାବି ନୋଟିସ (notice of demand) ପାଇଥିଲେ। ରାଶି, ନୋଟିସ ପାଇବା ତାରିଖ ଏବଂ ଯାହା ଦେଇଛନ୍ତି ତାହା ଲେଖନ୍ତୁ। ଦେବାର ଶେଷ ତାରିଖ, ତା ପରେ ପ୍ରତି ମାସର ସୁଧ, ଏବଂ କିସ୍ତି, ଅଧିକ ସମୟ ବା ସୁଧ ଛାଡ଼ କେବେ ମାଗିପାରିବେ, ଦେଖନ୍ତୁ।",
    small="1 ଏପ୍ରିଲ 2026 ରୁ ପାଇଥିବା ଦାବି ନୋଟିସ ପାଇଁ, ଆୟକର ଆଇନ, 2025 ଅନୁଯାୟୀ। ପ୍ରତ୍ୟେକ ପେମେଣ୍ଟ ନୋଟିସ ରାଶିରୁ କଟେ, ପୂର୍ବଟି ପ୍ରଥମେ। ଏହା ଏକ ୱର୍କସିଟ୍ (worksheet): ଦେବାକୁ ଥିବା ରାଶି ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ ଦେଖାଯାଉଥିବା ଦାବି।" + " " + SHORT,
    secs=[("ଆଇନ କ’ଣ କହେ", [
        f"ନୋଟିସ ପାଇବା ଦିନଠାରୁ {_N} ଦିନ ଭିତରେ ଦିଅନ୍ତୁ, ବା ନୋଟିସରେ ଲେଖାଥିବା କମ୍ ଅବଧି ଭିତରେ (ଧାରା 411(1), ପୁରୁଣା 220(1))।",
        f"ତା ପରେ ଶେଷ ତାରିଖର ପରଦିନଠାରୁ ଦେବା ଦିନ ପର୍ଯ୍ୟନ୍ତ, ପ୍ରତି ମାସ ବା ମାସର ଅଂଶ ପାଇଁ {_R} ସରଳ ସୁଧ (ଧାରା 411(3), ପୁରୁଣା 220(2))। ମାସର ଅଂଶ ପୂରା ମାସ ଗଣାଯାଏ (ନିୟମ 269(b)), ଏବଂ ରାଶି {_RS} ର ଗୁଣିତକୁ ତଳକୁ କରାଯାଏ (ନିୟମ 269(c))।",
        "କେଉଁ ମାସ, ତାହା ଆଇନର ପାଠ ସ୍ଥିର କରେ ନାହିଁ: ଏହି ପୃଷ୍ଠା ଅବଧିର ଆରମ୍ଭରୁ ମାସ ଗଣେ, ଯଦି ଆପଣ କ୍ୟାଲେଣ୍ଡର ମାସ ନ ବାଛନ୍ତି, ଏବଂ ଅନ୍ୟ ଉପାୟର ଫଳ ମଧ୍ୟ ଦେଖାଏ। ପ୍ରତ୍ୟେକ ପେମେଣ୍ଟ ନୋଟିସ ରାଶିରୁ କଟେ, ପୂର୍ବଟି ପ୍ରଥମେ; ବିଭାଗ ପେମେଣ୍ଟକୁ ଟିକସ ଓ ସୁଧରେ କିପରି ବାଣ୍ଟେ, ତାହା ଏଠାରେ ନିଶ୍ଚିତ ନୁହେଁ।",
    ]), ("କିସ୍ତି, ଛାଡ଼ ଓ ଅପିଲ", [
        "ଅଧିକ ସମୟ ବା କିସ୍ତି: ଶେଷ ତାରିଖ ପୂର୍ବରୁ ଟିକସ ନିର୍ଦ୍ଧାରଣ ଅଧିକାରୀ (Assessing Officer) ଙ୍କ ପାଖରେ ଆବେଦନ କରନ୍ତୁ (ଧାରା 411(5))। ପରେ କୌଣସି କିସ୍ତି ଛାଡ଼ିଲେ, ବାକି ପୂରା ରାଶି ସେହି ଦିନଠାରୁ ଖିଲାପ (ଧାରା 411(11))।",
        "ସୁଧ ଛାଡ଼: ତିନୋଟି ସର୍ତ୍ତ ପୂରଣ ହେଲେ ଆବେଦନରେ ସୁଧ କମ୍ ବା ଛାଡ଼ କରାଯାଇପାରେ: ଦେବାରେ ପ୍ରକୃତ କଷ୍ଟ, ବିଳମ୍ବ ଆପଣଙ୍କ ହାତ ବାହାରେ, ଏବଂ ଆପଣ ଟିକସ ନିର୍ଦ୍ଧାରଣ ଓ ଆଦାୟରେ ସହଯୋଗ କରିଛନ୍ତି (ଧାରା 411(7))। ଆବେଦନ ପାଇବା ମାସ ଶେଷରୁ 12 ମାସ ଭିତରେ ଆଦେଶ (ଧାରା 411(8))।",
        "ଅପିଲ କରିଥିଲେ: ଅପିଲ ବାକି ଥିବା ବେଳେ ବିବାଦୀୟ ରାଶି ପାଇଁ ଟିକସ ନିର୍ଦ୍ଧାରଣ ଅଧିକାରୀ ଆପଣଙ୍କୁ ଖିଲାପକାରୀ ନ ଧରିପାରନ୍ତି (ଧାରା 411(12)); ଏଥିରେ ଆଦାୟ ଅଟକେ, ସୁଧ ନୁହେଁ। ଅପିଲରେ ଦାବି କମିଲେ ସୁଧ ମଧ୍ୟ କମେ, ଅଧିକ ଦିଆଯାଇଥିବା ଫେରସ୍ତ ହୁଏ (ଧାରା 411(6))। ଧାରା 439 ଜୋରିମାନା ଦାବି ଉପରେ ଅପିଲ ଆଦେଶ ତାରିଖ ପର୍ଯ୍ୟନ୍ତ ସୁଧ ନାହିଁ (ଧାରା 411(3)(b), ଅର୍ଥ ଆଇନ, 2026)।",
        "1 ଏପ୍ରିଲ 2026 ପୂର୍ବରୁ ପାଇଥିବା ନୋଟିସ 1961 ଆଇନ (ଧାରା 220) ଅଧୀନରେ ଆସେ; ତାହାର ହିସାବ ଏଠାରେ ନାହିଁ।",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "ଛୁଇଁଥିବା କ୍ୟାଲେଣ୍ଡର ମାସ",
    "months from the start date": "ଆରମ୍ଭ ତାରିଖରୁ ଗଣାଯାଇଥିବା ମାସ",
    "calendar months": "କ୍ୟାଲେଣ୍ଡର ମାସ",
    "months counted from the start date": "ଆରମ୍ଭ ତାରିଖରୁ ଗଣାଯାଇଥିବା ମାସ",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "ମାସର ଅଂଶକୁ କିପରି ଗଣିବେ",
    "Each calendar month touched":
        "ଛୁଇଁଥିବା ପ୍ରତ୍ୟେକ କ୍ୟାଲେଣ୍ଡର ମାସ",
    "Months from the start date":
        "ଆରମ୍ଭ ତାରିଖରୁ ମାସ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ଅଧିନିୟମ “every month or part of a month” କହେ, କିନ୍ତୁ କେଉଁ ମାସ ତାହା କହେ ନାହିଁ। କ୍ୟାଲେଣ୍ଡର ମାସରୁ ସେତିକି ବା ଅଧିକ ହୁଏ।",
    "The notice of demand":
        "ଦାବି ନୋଟିସ",
    "Amount in the notice":
        "ନୋଟିସର ରାଶି",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ଦାବି ନୋଟିସରେ ମାଗାଯାଇଥିବା ଟିକସ, ସୁଧ ବା ଜୋରିମାନା",
    "Date the notice was served on you":
        "ନୋଟିସ ଆପଣଙ୍କୁ ମିଳିବା ତାରିଖ",
    "The day you received it, not the date printed on it":
        "ଯେଉଁ ଦିନ ମିଳିଲା, ସେଥିରେ ଛପା ତାରିଖ ନୁହେଁ",
    "Days allowed to pay":
        "ଦେବା ପାଇଁ ଦିଆଯାଇଥିବା ଦିନ",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"ଖାଲି ରଖିଲେ {_N}। ନୋଟିସରେ କମ୍ ଅବଧି ଦିଆଯାଇଥିଲେ ହିଁ ଲେଖନ୍ତୁ",
    "What you have paid":
        "ଆପଣ କ’ଣ ଦେଇଛନ୍ତି",
    "Paid on":
        "ଦେବା ତାରିଖ",
    "Blank if nothing is paid yet":
        "ଏପର୍ଯ୍ୟନ୍ତ କିଛି ନ ଦେଇଥିଲେ ଖାଲି ରଖନ୍ତୁ",
    "Blank if nothing more was paid":
        "ଆଉ କିଛି ନ ଦେଇଥିଲେ ଖାଲି ରଖନ୍ତୁ",
    "Work out interest up to":
        "ଏହି ତାରିଖ ପର୍ଯ୍ୟନ୍ତ ସୁଧ ହିସାବ କରନ୍ତୁ",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "ବାକି ରାଶି ପାଇଁ: ଯେଉଁ ଦିନ ଦେବାକୁ ଚାହୁଁଛନ୍ତି। ଖାଲି ରଖିଲେ ଆଜି",
    "Appeal, and counting months":
        "ଅପିଲ, ଏବଂ ମାସ ଗଣିବା",
    "Have you filed an appeal against this demand?":
        "ଏହି ଦାବି ବିରୋଧରେ ଆପଣ ଅପିଲ କରିଛନ୍ତି କି?",
    "Interest on this demand":
        "ଏହି ଦାବି ଉପରେ ସୁଧ",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "ସୁଧ ଦେଖିବା ପାଇଁ ନୋଟିସର ରାଶି ଓ ତାହା ମିଳିବା ତାରିଖ ଲେଖନ୍ତୁ।",
    "Understand the notice":
        "ନୋଟିସ ବୁଝନ୍ତୁ",
    "Check a 143(1) intimation":
        "143(1) ସୂଚନା ଯାଞ୍ଚ କରନ୍ତୁ",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "ହାର ଲୋଡ୍ ହେଲା ନାହିଁ। ପୃଷ୍ଠା ପୁଣି ଖୋଲନ୍ତୁ।",
    "Enter the amount in the notice and the date it was served on you.":
        "ନୋଟିସର ରାଶି ଓ ତାହା ଆପଣଙ୍କୁ ମିଳିବା ତାରିଖ ଲେଖନ୍ତୁ।",
    "The amount can’t be below zero.":
        "ରାଶି ଶୂନରୁ କମ୍ ହୋଇପାରିବ ନାହିଁ।",
    "A payment can’t be below zero.":
        "ପେମେଣ୍ଟ ଶୂନରୁ କମ୍ ହୋଇପାରିବ ନାହିଁ।",
    "Each payment needs both an amount and the date it was paid.":
        "ପ୍ରତ୍ୟେକ ପେମେଣ୍ଟର ରାଶି ଓ ଦେବା ତାରିଖ, ଦୁଇଟି ଦରକାର।",
    "A payment can’t be dated before the notice was served.":
        "ପେମେଣ୍ଟ ତାରିଖ ନୋଟିସ ମିଳିବା ପୂର୍ବର ହୋଇପାରିବ ନାହିଁ।",
    "The payments add up to more than the amount in the notice.":
        "ପେମେଣ୍ଟଗୁଡ଼ିକର ମୋଟ ନୋଟିସର ରାଶିଠାରୁ ଅଧିକ।",
    "The date to work out interest up to can’t be before the notice was served.":
        "ଯେଉଁ ତାରିଖ ପର୍ଯ୍ୟନ୍ତ ସୁଧ ହିସାବ ହେବ, ତାହା ନୋଟିସ ମିଳିବା ପୂର୍ବର ହୋଇପାରିବ ନାହିଁ।",
    "As you entered":
        "ଆପଣ ଲେଖିଥିବା ପରି",
    "Last date to pay, section 411(1)":
        "ଦେବାର ଶେଷ ତାରିଖ, ଧାରା 411(1)",
    "Paid by the last date: no interest":
        "ଶେଷ ତାରିଖ ଭିତରେ ଦିଆଗଲା: ସୁଧ ନାହିଁ",
    "Interest in all, section 411(3)":
        "ମୋଟ ସୁଧ, ଧାରା 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>ଅପିଲ କରାଯାଇଛି।</b> ଅପିଲ ବାକି ଥିବା ବେଳେ ବିବାଦୀୟ ରାଶି ପାଇଁ ଟିକସ ନିର୍ଦ୍ଧାରଣ ଅଧିକାରୀ ଆପଣଙ୍କୁ ଖିଲାପକାରୀ ନ ଧରିପାରନ୍ତି (ଧାରା 411(12))। ଏଥିରେ ଆଦାୟ ଅଟକେ, କିନ୍ତୁ ସୁଧ ଅଟକେ ନାହିଁ। ଅପିଲରେ ଦାବି କମିଲେ ସୁଧ ମଧ୍ୟ କମିବ ଏବଂ ଅଧିକ ଦିଆଯାଇଥିବା ଫେରସ୍ତ ହେବ (ଧାରା 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ଏହି ଦାବି ଧାରା 439 ଜୋରିମାନାର ହୋଇଥିଲେ, ଅପିଲ ଆଦେଶ ତାରିଖ ପର୍ଯ୍ୟନ୍ତ କୌଣସି ସୁଧ ଲାଗେ ନାହିଁ (ଧାରା 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>ଛାଡ଼।</b> ଏହି ସୁଧ ଦେବାରେ ପ୍ରକୃତ କଷ୍ଟ ହେଉଥିଲେ, ବିଳମ୍ବ ଆପଣଙ୍କ ହାତ ବାହାରେ ଥିଲେ, ଏବଂ ଆପଣ ଟିକସ ନିର୍ଦ୍ଧାରଣ ଓ ଆଦାୟରେ ସହଯୋଗ କରିଥିଲେ, ଏହାକୁ କମ୍ ବା ଛାଡ଼ କରିବାକୁ ଆବେଦନ କରିପାରିବେ (ଧାରା 411(7))।",
    "No interest on these dates.":
        "ଏହି ତାରିଖରେ କୌଣସି ସୁଧ ନାହିଁ।",
    "No interest <em>on these dates</em>":
        "<em>ଏହି ତାରିଖରେ</em> କୌଣସି ସୁଧ ନାହିଁ",
    "No interest on these dates": "ଏହି ତାରିଖରେ କୌଣସି ସୁଧ ନାହିଁ",
    "Last date to pay":
        "ଦେବାର ଶେଷ ତାରିଖ",
    "Interest starts":
        "ସୁଧ ଆରମ୍ଭ",
    "Paid":
        "ଦିଆଯାଇଛି",
    "Still unpaid":
        "ଏବେ ବି ବାକି",
    "Interest":
        "ସୁଧ",
    "Total with the unpaid amount":
        "ବାକି ରାଶି ସହ ମୋଟ",
    "Step":
        "ପାଦ",
    "How":
        "କିପରି",
    "Amount":
        "ରାଶି",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "ପେମେଣ୍ଟ $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "ସୁଧ: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "ଦେବାର ଶେଷ ତାରିଖ: $1। ମାସ ଗଣିବାର ଉପାୟ: $2।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "ଏହା ଆୟକର ଆଇନ, 2025 ଅନୁଯାୟୀ $1 ରୁ ମିଳିଥିବା ନୋଟିସ ପାଇଁ। ପୂର୍ବ ନୋଟିସରେ ସେହି ତାରିଖ ପୂର୍ବର ସମୟ ପାଇଁ 1961 ଆଇନ (ଧାରା 220) ଲାଗୁ।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "ଦେବା ପାଇଁ ଦିଆଯାଇଥିବା ଦିନ $1 ରୁ ଅଧିକ ହୋଇପାରିବ ନାହିଁ (ଧାରା 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 ରୁ $1 ଦିନ, ଯେଉଁ ଦିନ ନୋଟିସ ମିଳିଲା"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 ରେ $1 ଦିଆଗଲା"),
    (r"^Still unpaid: " + A + r"$",
     "ଏବେ ବି ବାକି: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 ରେ ଶେଷ ତାରିଖ ପାର ହୋଇନାହିଁ: ସୁଧ ନାହିଁ"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 ରୁ $2 ପର୍ଯ୍ୟନ୍ତ: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>ଗଣିବାର ଅନ୍ୟ ଉପାୟ।</b> $1 ଅନୁସାରେ ସୁଧ $3 ବଦଳରେ $2 ହୁଏ। ଆଇନ କେଉଁ ମାସ କହୁଛି ତାହା କହେ ନାହିଁ।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "ସୁଧ ହିସାବ ପୂର୍ବରୁ ପ୍ରତ୍ୟେକ ରାଶି $1 ର ଗୁଣିତକୁ ତଳକୁ କରାଗଲା (ନିୟମ 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>ଅଧିକ ସମୟ ବା କିସ୍ତି ଦରକାର?</b> $1 ପୂର୍ବରୁ ଟିକସ ନିର୍ଦ୍ଧାରଣ ଅଧିକାରୀ (Assessing Officer) ଙ୍କ ପାଖରେ ଆବେଦନ କରନ୍ତୁ (ଧାରା 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>ଶେଷ ତାରିଖ ପାର ହୋଇଗଲା।</b> ବାକି ରାଶି ଉପରେ ମାସକୁ $1 ସୁଧ ଚାଲେ, ଏବଂ ଆପଣଙ୍କୁ ଖିଲାପକାରୀ (in default) ଧରାଯାଏ (ଧାରା 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ଟିକସ ଦାବି ଉପରେ ସୁଧ: $2 ନୋଟିସ ଉପରେ $1, ଦେବାର ଶେଷ ତାରିଖ $3। TaxBachat ରେ ହିସାବ କରାଗଲା; ପରାମର୍ଶ ନୁହେଁ।"),
]
