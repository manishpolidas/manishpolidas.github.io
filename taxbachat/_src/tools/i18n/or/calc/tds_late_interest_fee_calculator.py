"""Odia page or/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS ବିଳମ୍ବର ସୁଧ ଓ ଲେଟ୍ ଫି",
    title=f"TDS ବିଳମ୍ବର ସୁଧ ଓ ଲେଟ୍ ଫି କାଲକୁଲେଟର, ଓଡ଼ିଆରେ | {C.SITE_NAME}",
    desc=f"TDS ଡେରିରେ କାଟିଲେ, କାଟିଲେ ହିଁ ନାହିଁ ବା ଡେରିରେ ଜମା କଲେ? {_R1} ଓ {_R15} ମାସିକ ସୁଧ ଓ ଡେରିରେ ଦାଖଲ ଷ୍ଟେଟମେଣ୍ଟର "
         f"{_FEE} ଦୈନିକ ଫି, ପ୍ରତ୍ୟେକ ପାଦ ସହ ଦେଖନ୍ତୁ।",
    blurb=f"TDS ଡେରିରେ କାଟିଲେ ବା ଜମା କଲେ {_R1} ଓ {_R15} ମାସିକ ସୁଧ, ଓ ଡେରିରେ ଦାଖଲ ଷ୍ଟେଟମେଣ୍ଟର {_FEE} ଦୈନିକ ଫି।",
    h1="TDS ବିଳମ୍ବର ସୁଧ ଓ ଲେଟ୍ ଫି କାଲକୁଲେଟର",
    lede="ନିଯୁକ୍ତିଦାତା, ବ୍ୟବସାୟ, ଭଡ଼ାରେ TDS କାଟୁଥିବା ଭଡ଼ାଟିଆ ବା ସମ୍ପତ୍ତି କିଣାଳିଙ୍କ ପାଇଁ। TDS ରାଶି, ତାହା କାଟିବାର ତାରିଖ, "
         "ଆପଣ କେବେ କାଟିଲେ ଓ କେବେ ଜମା କଲେ, ଏବଂ ଷ୍ଟେଟମେଣ୍ଟ କେବେ ଦାଖଲ କଲେ, ଏଗୁଡ଼ିକ ଲେଖନ୍ତୁ। ବିଳମ୍ବର ପ୍ରତ୍ୟେକ ମାସର ସୁଧ ଓ ଲେଟ୍ ଫି ଦେଖନ୍ତୁ, ହିସାବର "
         "ପ୍ରତ୍ୟେକ ପାଦ ସହ।",
    small="1 ଏପ୍ରିଲ 2026 ରୁ ଦେୟ TDS ପାଇଁ, ଆୟକର ଅଧିନିୟମ, 2025 ଅଧୀନରେ, ଏପରି ପୈଠକାରୀଙ୍କ ପାଇଁ ଯିଏ ସରକାରୀ ଅଫିସ ନୁହେଁ। TDS ର ଗୋଟିଏ "
          "ରାଶି, ଥରକେ ଜମା। ସୁଧ ଲେଖାଯାଇଥିବା TDS ରାଶି ଉପରେ, ନିକଟତମ ଟଙ୍କା ପର୍ଯ୍ୟନ୍ତ। ଏହା ଏକ କାର୍ଯ୍ୟପତ୍ର (worksheet): ମଗାଯିବା "
          "ରାଶି TRACES ରେ TDS ପ୍ରୋସେସିଂ ସ୍ଥିର କରେ। " + SHORT,
    secs=[("କ’ଣ ଲାଗେ, ଓ କେବେଠାରୁ", [
        f"TDS କଟାଗଲା ନାହିଁ, ବା ଡେରିରେ କଟାଗଲା: ଯେଉଁ ତାରିଖରେ କାଟିବାର ଥିଲା ସେଠାରୁ କାଟିବା ତାରିଖ ପର୍ଯ୍ୟନ୍ତ, ପ୍ରତି ମାସ ବା ମାସର ଅଂଶର {_R1} ସୁଧ "
        "(ଧାରା 398(3)(a)(i), ପୁରୁଣା 201(1A)(i))।",
        f"କଟାଗଲା, କିନ୍ତୁ ଡେରିରେ ଜମା ହେଲା: କାଟିବା ତାରିଖରୁ (ଜମାର ଶେଷ ତାରିଖରୁ ନୁହେଁ) ଜମା ତାରିଖ ପର୍ଯ୍ୟନ୍ତ, ପ୍ରତି ମାସ ବା ମାସର "
        f"ଅଂଶର {_R15} ସୁଧ (ଧାରା 398(3)(a)(ii), ପୁରୁଣା 201(1A)(ii))।",
        f"ଷ୍ଟେଟମେଣ୍ଟ ଡେରିରେ ଦାଖଲ: ଶେଷ ତାରିଖର ପରଦିନରୁ ଦାଖଲ ଦିନ ପର୍ଯ୍ୟନ୍ତ {_FEE} ଦୈନିକ, ଷ୍ଟେଟମେଣ୍ଟର TDS ପର୍ଯ୍ୟନ୍ତ ସୀମିତ (ଧାରା 427, ପୁରୁଣା 234E)।",
        "ସୁଧ ସରଳ ସୁଧ। ଗୋଟିଏ TDS ଉପରେ ଦୁଇଟି ଅଂଶ ଲାଗିପାରେ। ସୁଧ ଷ୍ଟେଟମେଣ୍ଟ ଦାଖଲ ପୂର୍ବରୁ ଦେବାକୁ ହୁଏ (ଧାରା 398(3)(b)), "
        "ଏବଂ ଫି ବି (ଧାରା 427(2)(b))।"]),
          ("ବ୍ୟବହୃତ ଶେଷ ତାରିଖ", [
        "ଜମା, Form 138, 140, 144: ପରବର୍ତ୍ତୀ ମାସର 7 ତାରିଖ ସୁଦ୍ଧା; ମାର୍ଚ୍ଚରେ କଟିଥିବା TDS 30 ଏପ୍ରିଲ ସୁଦ୍ଧା (ଆୟକର ନିୟମ, 2026 ର ନିୟମ 218(2))।",
        "ଜମା ଓ ଷ୍ଟେଟମେଣ୍ଟ, Form 141: କଟାଣ ମାସ ଶେଷ ହେବାର 30 ଦିନ ଭିତରେ (ନିୟମ 218(3) ଓ 219(5))।",
        "ତ୍ରୈମାସିକ ଷ୍ଟେଟମେଣ୍ଟ, Form 138, 140, 144: 31 ଜୁଲାଇ (ଏପ୍ରିଲରୁ ଜୁନ), 31 ଅକ୍ଟୋବର (ଜୁଲାଇରୁ ସେପ୍ଟେମ୍ବର), 31 ଜାନୁଆରୀ (ଅକ୍ଟୋବରରୁ "
        "ଡିସେମ୍ବର), 31 ମେ (ଜାନୁଆରୀରୁ ମାର୍ଚ୍ଚ) (ନିୟମ 219(4))।",
        "ଡେରିରେ କାଟିଥିଲେ ଜମା ଓ ଷ୍ଟେଟମେଣ୍ଟର ତାରିଖ ସେହି ମାସରୁ ଚାଲେ ଯେଉଁଥିରେ ଆପଣ ପ୍ରକୃତରେ କାଟିଲେ; କେବେ ନ କାଟିଥିଲେ ସେହି ମାସରୁ "
        "ଯେଉଁଥିରେ TDS ଦେୟ ଥିଲା। ଆପଣଙ୍କ ଷ୍ଟେଟମେଣ୍ଟର ଶେଷ ତାରିଖ ଅଲଗା ଥିଲେ, ଯେପରି ବଢ଼ାଯାଇଥିଲେ, ତାହା ଲେଖନ୍ତୁ।"]),
          ("ମାସ କିପରି ଗଣାଯାଏ", [
        "ମାସର ଅଂଶ ପୂରା ମାସ: ଧାରା 398(3)(a) ରେ “every month or part of a month” ଲେଖାଅଛି, ଏବଂ ନିୟମ 269(b) ରେ “any "
        "fraction of a month shall be deemed to be a full month”।",
        "କେଉଁ ମାସ, ଏହା ପାଠ ସ୍ଥିର କରେ ନାହିଁ। ଗୋଟିଏ ପଠନରେ ଅବଧି ଯେଉଁ କ୍ୟାଲେଣ୍ଡର ମାସ ଛୁଏଁ ସେସବୁ ଗଣାଯାଏ: 31 ମେ ରେ ଦେୟ, "
        "1 ଜୁନରେ କାଟିଲେ 2 ମାସ। ଅନ୍ୟଟିରେ ଆରମ୍ଭ ତାରିଖରୁ ମାସ ଗଣାଯାଏ: 31 ମେ ରୁ 1 ଜୁନ 1 ମାସ। ଏହି ପୃଷ୍ଠା କ୍ୟାଲେଣ୍ଡର ମାସ "
        "ନିଏ, ଯଦି ଆପଣ ଅନ୍ୟଟି ନ ବାଛନ୍ତି, ଏବଂ ଅନ୍ୟ ପଠନର ଫଳାଫଳ ବି ଦେଖାଏ। ଆପଣଙ୍କ ଆକାଉଣ୍ଟାଣ୍ଟ ବା TRACES ର ଡିଫଲ୍ଟ ସାରାଂଶ ସହ "
        "ଯାଞ୍ଚ କରନ୍ତୁ।",
        "ଗୋଲାକରଣ: ନିୟମ 269(c) “payable by the assessee” ସୁଧ ପାଇଁ ରାଶିକୁ ₹100 ର ଗୁଣିତକକୁ ତଳକୁ କରେ। TDS ର ପ୍ରୋସେସିଂ "
        "ପୈଠକାରୀଙ୍କ ଉପରେ ଏହା ଲଗାଏ କି ନାହିଁ, ଏହା ନିଶ୍ଚିତ ନୁହେଁ, ତେଣୁ ପୃଷ୍ଠା ପୂରା ରାଶି ଉପରେ ହିସାବ କରେ ଓ ଅଲଗା ହେଲେ ଗୋଲାକୃତ "
        "ଅଙ୍କ ନୋଟରେ ଦେଖାଏ।",
        "ଷ୍ଟେଟମେଣ୍ଟ ଡେରିରେ ଦାଖଲ କଲେ ଟିକସ ନିର୍ଦ୍ଧାରଣ ଅଧିକାରୀ (Assessing Officer) ₹10,000 ରୁ ₹1,00,000 ପର୍ଯ୍ୟନ୍ତ ଜୋରିମାନା ବି ଲଗାଇପାରନ୍ତି "
        "(ଧାରା 461, ପୁରୁଣା 271H); TDS, ଫି ଓ ସୁଧ ଦେଇ ଶେଷ ତାରିଖର ଏକ ମାସ ଭିତରେ ଷ୍ଟେଟମେଣ୍ଟ ଦାଖଲ କଲେ ବିଳମ୍ବର ଜୋରିମାନା "
        "ନାହିଁ।",
        "1 ଏପ୍ରିଲ 2026 ପୂର୍ବରୁ ଦେୟ TDS (ପୈଠ ବା କ୍ରେଡିଟ୍, ଯାହା ଆଗରୁ, 31 ମାର୍ଚ୍ଚ 2026 ବା ତା’ପୂର୍ବରୁ) ଉପରେ 1961 ଅଧିନିୟମ ଲାଗୁ "
        "(ଧାରା 201(1A) ଓ 234E)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "ଛୁଇଁଥିବା କ୍ୟାଲେଣ୍ଡର ମାସ", "months from the start date": "ଆରମ୍ଭ ତାରିଖରୁ ଗଣାଯାଇଥିବା ମାସ",
    "calendar months": "କ୍ୟାଲେଣ୍ଡର ମାସ", "months counted from the start date": "ଆରମ୍ଭ ତାରିଖରୁ ଗଣାଯାଇଥିବା ମାସ",
    "for deducting late": "ଡେରିରେ କାଟିବାର", "for not deducting": "ନ କାଟିବାର", "for depositing late": "ଡେରିରେ ଜମା କରିବାର",
    "late fee": "ଲେଟ୍ ଫି",
    ", the date you deducted it": " (ଯେଉଁ ଦିନ ଆପଣ କାଟିଲେ)", ", the date you deposited it": " (ଯେଉଁ ଦିନ ଆପଣ ଜମା କଲେ)",
    ", the date of the payee’s return (398(3)(c))": " (ପାଉଥିବା ବ୍ୟକ୍ତିଙ୍କ ରିଟର୍ନର ତାରିଖ, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS ରାଶି",
    "The tax that should have been deducted on this payment": "ଏହି ପୈଠରେ ଯେତିକି ଟିକସ କଟାଯିବା ଉଚିତ ଥିଲା",
    "Date it should have been deducted": "ଯେଉଁ ତାରିଖରେ କାଟିବାର ଥିଲା",
    "The date you paid or credited the amount, whichever came first": "ଯେଉଁ ଦିନ ଆପଣ ରାଶି ଦେଲେ ବା ଖାତାରେ ଜମା କଲେ, ଯାହା ଆଗରୁ ହେଲା",
    "Did you deduct it?": "ଆପଣ କାଟିଲେ କି?", "Yes, late": "ହଁ, ଡେରିରେ", "Yes, on time": "ହଁ, ସମୟରେ", "No, not deducted": "ନା, କାଟିନାହିଁ",
    "Date you actually deducted it": "ଯେଉଁ ଦିନ ଆପଣ ପ୍ରକୃତରେ କାଟିଲେ", "Only if you deducted it late": "କେବଳ ଯେତେବେଳେ ଆପଣ ଡେରିରେ କାଟିଲେ",
    "Date you deposited it": "ଯେଉଁ ଦିନ ଆପଣ ଜମା କଲେ", "Or the day you plan to deposit it": "ବା ଯେଉଁ ଦିନ ଜମା କରିବାର ଇଚ୍ଛା",
    "The statement": "ଷ୍ଟେଟମେଣ୍ଟ", "Statement or return": "ଷ୍ଟେଟମେଣ୍ଟ ବା ରିଟର୍ନ",
    "This also sets the deposit due date": "ଏଥିରୁ ହିଁ ଜମାର ଶେଷ ତାରିଖ ବି ସ୍ଥିର ହୁଏ",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ତ୍ରୈମାସିକ ଷ୍ଟେଟମେଣ୍ଟ, ବାସିନ୍ଦାଙ୍କୁ ପୈଠ (ପୁରୁଣା 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ତ୍ରୈମାସିକ ଷ୍ଟେଟମେଣ୍ଟ, ଦରମା (ପୁରୁଣା 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ତ୍ରୈମାସିକ ଷ୍ଟେଟମେଣ୍ଟ, ଅଣବାସିନ୍ଦାଙ୍କୁ ପୈଠ (ପୁରୁଣା 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: ଚାଲାନ-ସହ-ଷ୍ଟେଟମେଣ୍ଟ, ବ୍ୟକ୍ତିଙ୍କ ଭଡ଼ା ବା ସମ୍ପତ୍ତି କିଣା, 194M ପୈଠ, କ୍ରିପ୍ଟୋ",
    "Due date of the statement": "ଷ୍ଟେଟମେଣ୍ଟର ଶେଷ ତାରିଖ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "ଖାଲି ଛାଡ଼ିଲେ କଟାଣର ତ୍ରୈମାସ ବା ମାସରୁ, ନିୟମ ଅନୁସାରେ ବାହାର କରାଯାଏ",
    "Date you filed it": "ଯେଉଁ ଦିନ ଆପଣ ଦାଖଲ କଲେ",
    "Or the day you plan to file it. Blank: no late fee is worked out": "ବା ଯେଉଁ ଦିନ ଦାଖଲ କରିବାର ଇଚ୍ଛା। ଖାଲି ଛାଡ଼ିଲେ ଲେଟ୍ ଫି ହିସାବ ହୁଏ ନାହିଁ",
    "TDS in the whole statement": "ପୂରା ଷ୍ଟେଟମେଣ୍ଟର TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "ଫି ଏହାଠାରୁ ଅଧିକ ହୋଇପାରିବ ନାହିଁ। ଖାଲି ଛାଡ଼ିଲେ ଉପରର TDS ରାଶି",
    "Counting months, and the payee’s own return": "ମାସ କିପରି ଗଣିବେ, ଓ ପାଉଥିବା ବ୍ୟକ୍ତିଙ୍କ ନିଜ ରିଟର୍ନ",
    "Count part of a month as": "ମାସର ଅଂଶକୁ କିପରି ଗଣିବେ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ଅଧିନିୟମ “every month or part of a month” କହେ, କିନ୍ତୁ କେଉଁ ମାସ ତାହା କହେ ନାହିଁ। କ୍ୟାଲେଣ୍ଡର ମାସରୁ ସେତିକି ବା ଅଧିକ ହୁଏ।",
    "Each calendar month touched": "ଛୁଇଁଥିବା ପ୍ରତ୍ୟେକ କ୍ୟାଲେଣ୍ଡର ମାସ", "Months from the start date": "ଆରମ୍ଭ ତାରିଖରୁ ମାସ",
    "Payee filed their return on": "ପାଉଥିବା ବ୍ୟକ୍ତି ଏହି ଦିନ ରିଟର୍ନ ଦାଖଲ କଲେ",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "କେବଳ ଯେତେବେଳେ ଆପଣ କାଟିନାହାନ୍ତି, ଓ ପାଉଥିବା ବ୍ୟକ୍ତି ରିଟର୍ନ ଦାଖଲ କରି ଏହି ଆୟ ଗଣିଲେ ଓ ଟିକସ ଦେଲେ, ଏବଂ ଆକାଉଣ୍ଟାଣ୍ଟ Form 149 ରେ ଏହାର ପ୍ରମାଣପତ୍ର ଦିଅନ୍ତି",
    "Interest and fee on this TDS": "ଏହି TDS ଉପରେ ସୁଧ ଓ ଫି",
    "Keep a TDS ledger for the year": "ବର୍ଷସାରାର TDS ଖାତା ରଖନ୍ତୁ", "Check the TDS rate and limit": "TDS ର ହାର ଓ ସୀମା ଦେଖନ୍ତୁ",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "ହାର ଲୋଡ୍ ହେଲା ନାହିଁ। ପୃଷ୍ଠା ପୁଣି ଖୋଲନ୍ତୁ।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS ରାଶି ଓ ତାହା କାଟିବାର ତାରିଖ ଲେଖନ୍ତୁ।",
    "The TDS amount can’t be below zero.": "TDS ରାଶି ଶୂନରୁ କମ୍ ହୋଇପାରିବ ନାହିଁ।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS କାଟିବାର ତାରିଖ ଲେଖନ୍ତୁ: ଯେଉଁ ଦିନ ଆପଣ ରାଶି ଦେଲେ ବା ଖାତାରେ ଜମା କଲେ, ଯାହା ଆଗରୁ ହେଲା।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "ଯେଉଁ ଦିନ ଆପଣ ପ୍ରକୃତରେ TDS କାଟିଲେ ସେହି ତାରିଖ ଲେଖନ୍ତୁ, ବା “ହଁ, ସମୟରେ” କିମ୍ବା “ନା, କାଟିନାହିଁ” ବାଛନ୍ତୁ।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "କାଟିବା ତାରିଖ ସେହି ତାରିଖ ପୂର୍ବରୁ ହୋଇପାରିବ ନାହିଁ ଯେଉଁ ଦିନ କାଟିବାର ଥିଲା। ଆଗରୁ କାଟିଥିଲେ “ହଁ, ସମୟରେ” ବାଛନ୍ତୁ।",
    "Enter the date you deposited the TDS, or the day you plan to.": "ଯେଉଁ ଦିନ ଆପଣ TDS ଜମା କଲେ, ବା ଯେଉଁ ଦିନ ଜମା କରିବାର ଇଚ୍ଛା, ତାହା ଲେଖନ୍ତୁ।",
    "The deposit date can’t be before the date you deducted the TDS.": "ଜମା ତାରିଖ TDS କାଟିବା ତାରିଖ ପୂର୍ବରୁ ହୋଇପାରିବ ନାହିଁ।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "ଜମା ତାରିଖ ସେହି ତାରିଖ ପୂର୍ବରୁ ହୋଇପାରିବ ନାହିଁ ଯେଉଁ ଦିନ TDS କାଟିବାର ଥିଲା।",
    "No interest or fee <em>on these dates</em>": "<em>ଏହି ତାରିଖରେ</em> କୌଣସି ସୁଧ ବା ଫି ନାହିଁ",
    "No interest or fee on these dates": "ଏହି ତାରିଖରେ କୌଣସି ସୁଧ ବା ଫି ନାହିଁ",
    "No interest or fee on these dates.": "ଏହି ତାରିଖରେ କୌଣସି ସୁଧ ବା ଫି ନାହିଁ।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS ସମୟରେ କଟାଗଲା ଓ ଜମା ହେଲା, ଏବଂ ଷ୍ଟେଟମେଣ୍ଟ ଶେଷ ତାରିଖ ସୁଦ୍ଧା ଦାଖଲ ହେଲା।",
    "TDS deducted and deposited on time.": "TDS ସମୟରେ କଟାଗଲା ଓ ଜମା ହେଲା।",
    "Late statement fee": "ଡେରିରେ ଦାଖଲ ଷ୍ଟେଟମେଣ୍ଟର ଫି", "Days late": "କେତେ ଦିନ ଡେରି", "Not entered": "ଲେଖାଯାଇନାହିଁ",
    "Deposit was due by": "ଜମାର ଶେଷ ତାରିଖ", "Statement was due by": "ଷ୍ଟେଟମେଣ୍ଟର ଶେଷ ତାରିଖ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "ଷ୍ଟେଟମେଣ୍ଟ ଦାଖଲ ପୂର୍ବରୁ ସୁଧ ଦିଅନ୍ତୁ (ଧାରା 398(3)(b))। କୌଣସି ଲେଟ୍ ଫି ଦେଖିବା ପାଇଁ ଦାଖଲ ତାରିଖ ଲେଖନ୍ତୁ।",
    "Should have been deducted on": "ଏହି ଦିନ କାଟିବାର ଥିଲା", "The date of payment or credit, whichever came first": "ପୈଠ ବା କ୍ରେଡିଟ୍ ତାରିଖ, ଯାହା ଆଗରୁ",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "ଡେରିରେ କାଟିବାର ସୁଧ, 398(3)(a)(i), ପୁରୁଣା 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "ନ କାଟିବାର ସୁଧ, 398(3)(a)(i), ପୁରୁଣା 201(1A)",
    "Deducted on time, so nothing is charged": "ସମୟରେ କାଟିଲେ, ତେଣୁ କିଛି ଲାଗେ ନାହିଁ",
    "Deposit due date": "ଜମାର ଶେଷ ତାରିଖ",
    "The 7th of the next month after you deducted it (rule 218)": "ଯେଉଁ ମାସରେ ଆପଣ କାଟିଲେ, ତାହାର ପରବର୍ତ୍ତୀ ମାସର 7 ତାରିଖ (ନିୟମ 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "ଯେଉଁ ମାସରେ TDS ଦେୟ ଥିଲା, ତାହାର ପରବର୍ତ୍ତୀ ମାସର 7 ତାରିଖ (ନିୟମ 218)",
    "30 April, for March after you deducted it (rule 218)": "ମାର୍ଚ୍ଚରେ କାଟିଥିବା TDS ପାଇଁ 30 ଏପ୍ରିଲ (ନିୟମ 218)",
    "30 April, for March after the TDS fell due (rule 218)": "ମାର୍ଚ୍ଚରେ ଦେୟ TDS ପାଇଁ 30 ଏପ୍ରିଲ (ନିୟମ 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "ଯେଉଁ ମାସରେ ଆପଣ କାଟିଲେ, ତାହା ଶେଷ ହେବାର 30 ଦିନ (ନିୟମ 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "ଯେଉଁ ମାସରେ TDS ଦେୟ ଥିଲା, ତାହା ଶେଷ ହେବାର 30 ଦିନ (ନିୟମ 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "ଡେରିରେ ଜମା କରିବାର ସୁଧ, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "ଡେରିରେ ଜମା କରିବାର ସୁଧ, 398(3)(a)(ii), ପୁରୁଣା 201(1A)",
    "Nothing was deducted, so this part does not apply": "କିଛି କଟାଯାଇ ହିଁ ନାହିଁ, ତେଣୁ ଏହି ଅଂଶ ଲାଗୁ ନୁହେଁ",
    "Statement due date": "ଷ୍ଟେଟମେଣ୍ଟର ଶେଷ ତାରିଖ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: ମାସ ଶେଷ ହେବାର 30 ଦିନ (ନିୟମ 219(5))",
    "Late fee, section 427, old 234E": "ଲେଟ୍ ଫି, ଧାରା 427, ପୁରୁଣା 234E",
    "Enter the date you filed or plan to file to work it out": "ଏହା ହିସାବ କରିବା ପାଇଁ ଦାଖଲ ତାରିଖ, ବା ଯେଉଁ ଦିନ ଦାଖଲ କରିବାର ଇଚ୍ଛା, ଲେଖନ୍ତୁ",
    "Interest and fee in all": "ମୋଟ ସୁଧ ଓ ଫି",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% ପାଉଥିବା ବ୍ୟକ୍ତିଙ୍କ ରିଟର୍ନ ପର୍ଯ୍ୟନ୍ତ ସେତେବେଳେ ହିଁ ଚାଲେ ଯେତେବେଳେ ଆପଣଙ୍କୁ ଖିଲାପକାରୀ (in default) ଧରାଯାଏ ନାହିଁ: ପାଉଥିବା ବ୍ୟକ୍ତି ଆୟ ଗଣିଲେ, ଟିକସ ଦେଲେ, ଏବଂ ଆକାଉଣ୍ଟାଣ୍ଟ "
        "Form 149 ରେ ଏହାର ପ୍ରମାଣପତ୍ର ଦିଅନ୍ତି (ଧାରା 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "ଅଧିନିୟମ 1% କୁ ସେହି ତାରିଖ ପର୍ଯ୍ୟନ୍ତ ଚଳାଏ ଯେତେବେଳେ ଟିକସ “is deducted”। ଯେଉଁଠି କେବେ କଟାଯାଇ ହିଁ ନାହିଁ, ଆମେ ଜମା ତାରିଖ ପର୍ଯ୍ୟନ୍ତ ଗଣୁ। ଏହି ପଠନ "
        "ନିଶ୍ଚିତ ନୁହେଁ; ପାଉଥିବା ବ୍ୟକ୍ତି ରିଟର୍ନ ଦାଖଲ କରି ଟିକସ ଦେଇସାରିଥିଲେ, ପାଉଥିବା ବ୍ୟକ୍ତିଙ୍କ ରିଟର୍ନର ବୈକଳ୍ପିକ ଘର ଦେଖନ୍ତୁ।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "ଷ୍ଟେଟମେଣ୍ଟର ତାରିଖ ସେହି ମାସରୁ ଚାଲେ ଯେଉଁଥିରେ TDS ଦେୟ ଥିଲା। ଆପଣଙ୍କ ଷ୍ଟେଟମେଣ୍ଟ ଅନ୍ୟ କୌଣସି ତାରିଖ ସୁଦ୍ଧା ଦେୟ ଥିଲେ, ତାହା ଲେଖନ୍ତୁ।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "ସୁଧ ଓ ଫି: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। ମାସ ଗଣିବାର ଉପାୟ: $2।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 ଓ $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "ଡେରିରେ କାଟିବା, $1 ମାସ"),
    (r"^Depositing late, " + RATE + r" a month$", "ଡେରିରେ ଜମା କରିବା, $1 ମାସ"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>ଜୋରିମାନାର ବିପଦ।</b> $1 ର ଏକ ମାସରୁ ଅଧିକ ପରେ ଦାଖଲ କଲେ, ତେଣୁ ଟିକସ ନିର୍ଦ୍ଧାରଣ ଅଧିକାରୀ (Assessing Officer) $2 ରୁ $3 ପର୍ଯ୍ୟନ୍ତ ଜୋରିମାନା ବି "
     "ଲଗାଇପାରନ୍ତି (ଧାରା 461, ପୁରୁଣା 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>ବିଳମ୍ବର କୌଣସି ଜୋରିମାନା ନାହିଁ</b>, ଯଦି TDS, ଫି ଓ ସୁଧ ଦାଖଲ ପୂର୍ବରୁ ଦେଇଦିଆଯାଏ ଓ ଆପଣ $1 ସୁଦ୍ଧା ଦାଖଲ କରନ୍ତି (ଧାରା 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 ରୁ $2$3 ପର୍ଯ୍ୟନ୍ତ: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 ରେ ଜମା କଲେ, ଶେଷ ତାରିଖ ସୁଦ୍ଧା, ତେଣୁ କିଛି ଲାଗେ ନାହିଁ"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 ରେ ଜମା କଲେ, ଶେଷ ତାରିଖ ପରେ, ତେଣୁ ସୁଧ କାଟିବା ତାରିଖ $2 ରୁ ଚାଲେ: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ତ୍ରୈମାସର ଶେଷ ତାରିଖ (ନିୟମ 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 ରେ ଦାଖଲ କଲେ, ଶେଷ ତାରିଖ ସୁଦ୍ଧା, ତେଣୁ କୌଣସି ଫି ନାହିଁ"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 ରୁ $2 ପର୍ଯ୍ୟନ୍ତ: $3 × $4 = $5, କାଟିବାଯୋଗ୍ୟ ଟିକସ $6 ପର୍ଯ୍ୟନ୍ତ ସୀମିତ"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 ରୁ $2 ପର୍ଯ୍ୟନ୍ତ: $3 × $4 = $5, $6 ସୀମା ଭିତରେ"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>ଗଣିବାର ଅନ୍ୟ ଉପାୟ।</b> $1 ରୁ ସୁଧ $3 ବଦଳରେ $2 ହୁଏ ($4), ମୋଟ $5। ଅଧିନିୟମ କହେ ନାହିଁ କେଉଁ ମାସର ଅର୍ଥ।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 ଉପରେ $1, $4 ଉପରେ $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 ଉପରେ $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "ଯଦି TDS କୁ ପ୍ରଥମେ $1 ପର୍ଯ୍ୟନ୍ତ ତଳକୁ ଗୋଲାକୃତ କରାଯାଏ (ନିୟମ 269(c); TDS ସୁଧ ପାଇଁ ନିଶ୍ଚିତ ନୁହେଁ), ତେବେ ସୁଧ $2 ହୁଏ।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "ଜମା ଓ ଷ୍ଟେଟମେଣ୍ଟର ତାରିଖ $1 ରୁ ଚାଲେ, ଯେଉଁ ମାସରେ ଆପଣ କାଟିଲେ। ସେହି ପୈଠର ଷ୍ଟେଟମେଣ୍ଟ ଅନ୍ୟ କୌଣସି ତାରିଖ ସୁଦ୍ଧା ଦେୟ ଥିଲେ, ତାହା ଲେଖନ୍ତୁ।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "ପୂରା ଷ୍ଟେଟମେଣ୍ଟର TDS ଏହି TDS ଠାରୁ କମ୍ ହୋଇପାରିବ ନାହିଁ, ତେଣୁ ସୀମା $1।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "ଏହା ଆୟକର ଅଧିନିୟମ, 2025 ଅଧୀନରେ $1 ରୁ ଦେୟ TDS ପାଇଁ। ଯେଉଁଠି ପୈଠ ବା କ୍ରେଡିଟ୍ 31 ମାର୍ଚ୍ଚ 2026 ବା ତା’ପୂର୍ବରୁ ହେଲା, ସେଠାରେ 1961 ଅଧିନିୟମ ଲାଗୁ (ଧାରା 201(1A) ଓ 234E)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS ବିଳମ୍ବର ସୁଧ ଓ ଫି: $1 (ଡେରିରେ କାଟିବାର $2, ଡେରିରେ ଜମା କରିବାର $3, ଲେଟ୍ ଫି $4)। TaxBachat ରେ ହିସାବ କରାଗଲା; ପରାମର୍ଶ ନୁହେଁ।"),
]
