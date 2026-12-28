"""Odia page or/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "ଆପଣଙ୍କ ନିଯୁକ୍ତିଦାତା TDS ଅଲଗା ଭାବେ କାଟିପାରନ୍ତି।"

PAGE = dict(
    name="ଗ୍ରାଚୁଇଟି କାଲକୁଲେଟର",
    title=f"ଗ୍ରାଚୁଇଟି କାଲକୁଲେଟର ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="ଚାକିରି ଆରମ୍ଭ ତାରିଖ, ଶେଷ କାର୍ଯ୍ୟଦିବସ ଓ ଦରମା ଲେଖନ୍ତୁ: ଆପଣଙ୍କ ଗ୍ରାଚୁଇଟି କେତେ ହୁଏ, ସେଥିରୁ କେତେ ଟିକସମୁକ୍ତ ଓ ବାକି ଉପରେ କେତେ ଟିକସ ଲାଗିବ।",
    blurb="ଚାକିରି ଛାଡ଼ିଲେ ମିଳୁଥିବା ଗ୍ରାଚୁଇଟି, ତାହାର ଟିକସମୁକ୍ତ ଅଂଶ ଓ ବାକି ଉପରେ ଟିକସ।",
    h1="ଗ୍ରାଚୁଇଟି କାଲକୁଲେଟର",
    lede="ଚାକିରି ଆରମ୍ଭ ତାରିଖ, ଶେଷ କାର୍ଯ୍ୟଦିବସ ଓ ଦରମା ଲେଖନ୍ତୁ, ଏବଂ ଦେଖନ୍ତୁ ଆପଣଙ୍କ ଗ୍ରାଚୁଇଟି କେତେ ହେବା ଉଚିତ, ଆପଣ ଏହାର ହକଦାର ହେଲେ "
         "କି ନାହିଁ, ଏଥିରୁ କେତେ ଟିକସମୁକ୍ତ ଓ ବାକି ଉପରେ କେତେ ଟିକସ ଲାଗିବ।",
    small=f"ଟିକସ {Y} ର, ଏବଂ ଗ୍ରାଚୁଇଟିର ଟିକସଯୋଗ୍ୟ ଅଂଶ ଆପଣ ଲେଖିଥିବା ଦରମା ଉପରେ ଦରମା ଭାବେ ଯୋଡ଼ାଯାଇଛି। ଟିକସମୁକ୍ତ ସୀମା ମୂଳ ଦରମା ଓ "
          "ମହଙ୍ଗା ଭତ୍ତା (DA) ରୁ ବାହାରେ। ଆଇନଗତ ରାଶି ଶ୍ରମ ସଂହିତା (labour codes) ର ମଜୁରିରୁ ବାହାରେ, ଯାହା ଅଧିକ ହୋଇପାରେ। " + SHORT,
    secs=[("ଗ୍ରାଚୁଇଟି କିପରି ହିସାବ ହୁଏ", [
        "ଚାକିରି ଆରମ୍ଭ ତାରିଖରୁ ଶେଷ କାର୍ଯ୍ୟଦିବସ ପର୍ଯ୍ୟନ୍ତ ସେବା ଗଣନ୍ତୁ। ଛଅ ମାସରୁ ଅଧିକ ଅଧୁରା ବର୍ଷ ପୂରା ବର୍ଷ ଗଣାଯାଏ; ଛଅ ମାସ ବା କମ୍ ଛାଡ଼ିଦିଆଯାଏ।",
        "ଶେଷ ମାସର ମଜୁରି: ମୂଳ ଦରମା ଓ ମହଙ୍ଗା ଭତ୍ତା (DA)। ଶ୍ରମ ସଂହିତାରେ, ଯଦି ବାକି ଭତ୍ତା (HRA, ବିଶେଷ ଭତ୍ତା ଇତ୍ୟାଦି) ମୋଟ ଦରମାର ଅଧାରୁ "
        "ଅଧିକ ହୁଏ, ତେବେ ଅଧିକ ଅଂଶ ମଜୁରିରେ ଫେରି ଯୋଡ଼ାଯାଏ, ଯାହାଫଳରେ ମଜୁରି ମୋଟ ଦରମାର 50% ରୁ କମ୍ ନ ହୁଏ।",
        "ସୂତ୍ର: ପ୍ରତି ବର୍ଷ ପାଇଁ 15 ଦିନର ମଜୁରି, ଅର୍ଥାତ୍ ମାସିକ ମଜୁରି × 15 ÷ 26 × ସେବା ବର୍ଷ। 26 ହେଉଛି ମାସର କାର୍ଯ୍ୟଦିବସ।",
        "ଆଇନଗତ ସର୍ବାଧିକ ସୀମା ₹20 ଲକ୍ଷ। ନିଯୁକ୍ତିଦାତା ନିଜ ଇଚ୍ଛାରେ ଅଧିକ ଦେଇପାରନ୍ତି, କିନ୍ତୁ ପୂରା କ୍ୟାରିୟରରେ ₹20 ଲକ୍ଷରୁ ଅଧିକ କୌଣସି ଟିକସ-ଛାଡ଼ ନାହିଁ।"]),
          ("କିଏ ହକଦାର", [
        "ଅଧିକାଂଶ ଲୋକଙ୍କ ପାଇଁ ଲଗାତାର ପାଞ୍ଚ ବର୍ଷର ସେବା, ଯେତେବେଳେ ଆପଣ ଇସ୍ତଫା ଦିଅନ୍ତି, ଅବସର ନିଅନ୍ତି ବା ଚାକିରିରୁ ବାହାର କରାଯାଆନ୍ତି।",
        "ନିର୍ଦ୍ଦିଷ୍ଟ ଅବଧି (fixed-term) କର୍ମଚାରୀ ଏକ ବର୍ଷ ପରେ ହକଦାର: ସାମାଜିକ ସୁରକ୍ଷା ସଂହିତା, 2020 (21 ନଭେମ୍ବର 2025 ରୁ ଲାଗୁ) ସେମାନଙ୍କୁ କରିଥିବା ସେବା ଅନୁପାତରେ ଗ୍ରାଚୁଇଟି ଦିଏ।",
        "ମୃତ୍ୟୁ ବା ଅକ୍ଷମତାରେ କୌଣସି ସର୍ବନିମ୍ନ ସେବା ନାହିଁ: ଗ୍ରାଚୁଇଟି ଆପଣଙ୍କୁ ବା ଆପଣଙ୍କ ନାମିତ ବ୍ୟକ୍ତି (nominee)ଙ୍କୁ ମିଳେ।",
        "ଗୁରୁତର ଅସଦାଚରଣ ପାଇଁ ବରଖାସ୍ତରେ ଗ୍ରାଚୁଇଟି କମାଯାଇପାରେ ବା ଅଟକାଯାଇପାରେ। ଏହା ଆଇନଗତ ପ୍ରଶ୍ନ; ଜଣେ ଓକିଲଙ୍କୁ ପଚାରନ୍ତୁ।"]),
          ("ଟିକସ କିପରି ଲାଗେ", [
        "ସରକାରୀ କର୍ମଚାରୀ: ପୂରା ଗ୍ରାଚୁଇଟି ଟିକସମୁକ୍ତ।",
        "ଗ୍ରାଚୁଇଟି ଆଇନ ପରିସରଭୁକ୍ତ ଘରୋଇ ନିଯୁକ୍ତିଦାତା: ଏହି ତିନୋଟି ମଧ୍ୟରେ ସବୁଠାରୁ କମ୍ ଟିକସମୁକ୍ତ: ₹20 ଲକ୍ଷ (ପୂରା କ୍ୟାରିୟରରେ), 15 ÷ 26 × ଶେଷ ମାସର ମୂଳ ଦରମା ଓ DA × ବର୍ଷ, ଏବଂ ଯାହା ଆପଣ ପାଇଲେ।",
        "ପରିସର ବାହାରର ଘରୋଇ ନିଯୁକ୍ତିଦାତା: ₹20 ଲକ୍ଷ, ଗତ 10 ମାସର ହାରାହାରି ମୂଳ ଦରମା ଓ DA ର ଅଧା × ପୂରା କରିଥିବା ବର୍ଷ, ଏବଂ ଯାହା ମିଳିଲା, ଏଥିମଧ୍ୟରୁ ସବୁଠାରୁ କମ୍।",
        "ଟିକସମୁକ୍ତ ଅଂଶ ଆୟକର ଅଧିନିୟମ, 2025 ର ଧାରା 19 (ପୁରୁଣା ଧାରା 10(10)) ରେ ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଦରମାରୁ କମେ। ବାକି ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଦରମା ଭଳି ଟିକସଯୋଗ୍ୟ। "
        "ଚାକିରି ସମୟରେ ମିଳିଥିବା ଗ୍ରାଚୁଇଟି ପୂରା ଟିକସଯୋଗ୍ୟ।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "ଆପଣଙ୍କ ଚାକିରି",
    "Who is your employer": "ଆପଣଙ୍କ ନିଯୁକ୍ତିଦାତା କିଏ",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "ଦୋକାନ, କାରଖାନା, ଖଣି, ବଗିଚା, ବନ୍ଦର, ରେଳ ଓ 10 ବା ଅଧିକ କର୍ମଚାରୀ ଥିବା ଅଧିକାଂଶ ପ୍ରତିଷ୍ଠାନ ଏହାର ପରିସରରେ। ନିଶ୍ଚିତ ନଥିଲେ ପ୍ରଥମ ବିକଳ୍ପ ବାଛନ୍ତୁ।",
    "A private employer covered by the gratuity law": "ଗ୍ରାଚୁଇଟି ଆଇନ ପରିସରଭୁକ୍ତ ଘରୋଇ ନିଯୁକ୍ତିଦାତା",
    "A private employer not covered by it": "ଏହି ଆଇନ ପରିସର ବାହାରର ଘରୋଇ ନିଯୁକ୍ତିଦାତା",
    "Government (central, state or local body)": "ସରକାରୀ (କେନ୍ଦ୍ର, ରାଜ୍ୟ ବା ସ୍ଥାନୀୟ ସଂସ୍ଥା)",
    "How your service ends": "ଆପଣଙ୍କ ସେବା କିପରି ଶେଷ ହୁଏ",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "ଯଦି ଆପଣ ଏବେ ଚାକିରିରେ ଅଛନ୍ତି, ତେବେ କେବଳ ମିଳିଥିବା ଗ୍ରାଚୁଇଟି ଲେଖିବାକୁ ହେବ, “ଆପଣ ପ୍ରକୃତରେ କେତେ ପାଇଲେ” ତଳେ।",
    "Resignation, retirement or termination": "ଇସ୍ତଫା, ଅବସର ବା ଚାକିରିରୁ ବାହାର",
    "A fixed-term contract ends": "ନିର୍ଦ୍ଦିଷ୍ଟ ଅବଧି (fixed-term) ଚୁକ୍ତି ଶେଷ",
    "Death or disablement": "ମୃତ୍ୟୁ ବା ଅକ୍ଷମତା",
    "Still working (paid during the job)": "ଏବେ ଚାକିରିରେ (ଚାକିରି ସମୟରେ ମିଳିଥିବା)",
    "Date you joined": "ଚାକିରି ଆରମ୍ଭ ତାରିଖ",
    "Your last working day": "ଆପଣଙ୍କ ଶେଷ କାର୍ଯ୍ୟଦିବସ",
    "The gratuity runs to the end of this day": "ଗ୍ରାଚୁଇଟି ଏହି ଦିନ ଶେଷ ପର୍ଯ୍ୟନ୍ତ ଗଣାଯାଏ",
    "Your pay each month": "ଆପଣଙ୍କ ମାସିକ ଦରମା",
    "Per month, in the last month you were paid": "ମାସିକ, ଯେଉଁ ଶେଷ ମାସର ଦରମା ମିଳିଲା",
    "Dearness allowance": "ମହଙ୍ଗା ଭତ୍ତା (DA)",
    "Per month, if your pay has it": "ମାସିକ, ଯଦି ଆପଣଙ୍କ ଦରମାରେ ଅଛି",
    "Total monthly pay, all allowances included": "ମାସିକ ମୋଟ ଦରମା, ସମସ୍ତ ଭତ୍ତା ମିଶାଇ",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "ମୂଳ ଦରମା, DA, HRA, ବିଶେଷ ଭତ୍ତା, ନିଯୁକ୍ତିଦାତାଙ୍କ PF ଓ ବାକି ସବୁ, କୌଣସି କଟାଣ ପୂର୍ବରୁ। ତଳର 50% ନିୟମ ପାଇଁ।",
    "Apply the 50% rule of the labour codes": "ଶ୍ରମ ସଂହିତା (labour codes)ର 50% ନିୟମ ଲାଗୁ କରନ୍ତୁ",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "ସଂହିତାରେ ଗ୍ରାଚୁଇଟି ହିସାବ ବେଳେ ମୂଳ ଦରମା ଓ DA ଆପଣଙ୍କ ମୋଟ ଦରମାର ଅତିକମ୍ ଅଧା ହେବା ଦରକାର। କେବଳ ମୂଳ ଦରମା ଓ DA ନେବା ପାଇଁ ଚିହ୍ନ ହଟାନ୍ତୁ।",
    "Average monthly basic and DA of the last 10 months": "ଗତ 10 ମାସର ହାରାହାରି ମାସିକ ମୂଳ ଦରମା ଓ DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "କେବଳ ଆଇନ ପରିସର ବାହାରର ନିଯୁକ୍ତିଦାତାଙ୍କ ପାଇଁ। ଏହି ମାସର ମୂଳ ଦରମା ଓ DA ନେବା ପାଇଁ ଖାଲି ଛାଡ଼ନ୍ତୁ।",
    "What you actually received, and earlier gratuity": "ଆପଣ ପ୍ରକୃତରେ କେତେ ପାଇଲେ, ଓ ପୂର୍ବର ଗ୍ରାଚୁଇଟି",
    "Gratuity your employer paid or offered": "ନିଯୁକ୍ତିଦାତା ଦେଇଥିବା ବା ପ୍ରସ୍ତାବ କରିଥିବା ଗ୍ରାଚୁଇଟି",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "ଏଠାରେ ହିସାବ ହୋଇଥିବା ରାଶି ନେବା ପାଇଁ ଖାଲି ଛାଡ଼ନ୍ତୁ। ସରକାରୀ କର୍ମଚାରୀ ଏହା ନିଶ୍ଚୟ ଲେଖନ୍ତୁ।",
    "Gratuity already treated as tax-free earlier in your career": "କ୍ୟାରିୟରରେ ଆଗରୁ ଟିକସମୁକ୍ତ ଧରାଯାଇଥିବା ଗ୍ରାଚୁଇଟି",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "ପୂର୍ବ ନିଯୁକ୍ତିଦାତାଙ୍କଠାରୁ। ₹20 ଲକ୍ଷ ସୀମା ପୂରା କ୍ୟାରିୟର ପାଇଁ।",
    "Your tax this year": "ଏ ବର୍ଷ ଆପଣଙ୍କ ଟିକସ",
    "Your other salary this year": "ଏ ବର୍ଷ ଆପଣଙ୍କ ବାକି ଦରମା",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "ଏହି ଟିକସ ବର୍ଷରେ ସମସ୍ତ ନିଯୁକ୍ତିଦାତାଙ୍କଠାରୁ ମୋଟ ଦରମା, ମାନକ କଟାଣ ପୂର୍ବରୁ, ଗ୍ରାଚୁଇଟି ଛାଡ଼ି। ଯେଉଁ ମାସ ଆପଣ କାମ କରିସାରିଛନ୍ତି ସେହି ମାସର ଦରମା ବି ଯୋଡ଼ନ୍ତୁ।",
    "Over 60 or 80 changes the old regime only": "60 ବା 80 ରୁ ଅଧିକ ବୟସ କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥାର ଟିକସ ବଦଳାଏ",
    "Other income and deductions": "ଅନ୍ୟ ଆୟ ଓ କଟାଣ",
    "Interest, rent after 30%, and so on": "ସୁଧ, 30% କମାଇବା ପରେ ଭଡ଼ା, ଇତ୍ୟାଦି",
    "Deductions in the old regime": "ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ କଟାଣ",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D ଓ ବାକି; ନୂଆ ବ୍ୟବସ୍ଥାରେ ଏଗୁଡ଼ିକ ଗଣାଯାଏ ନାହିଁ",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D ଓ ବାକି (ଏବେ ଧାରା 123 ରୁ 154); ନୂଆ ବ୍ୟବସ୍ଥାରେ ଏଗୁଡ଼ିକ ଗଣାଯାଏ ନାହିଁ",  # R62 section numbers: add-only
    "Work out your full and final settlement": "ଆପଣଙ୍କ ଫୁଲ୍ ଆଣ୍ଡ ଫାଇନାଲ ସେଟଲମେଣ୍ଟ (ଚାକିରି ଛାଡ଼ିବା ବେଳର ଶେଷ ହିସାବ) ବାହାର କରନ୍ତୁ",
    "Leave encashment calculator": "ଛୁଟି ନଗଦୀକରଣ (leave encashment) କାଲକୁଲେଟର",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ଗ୍ରାଚୁଇଟି ଦେଖିବା ପାଇଁ ଚାକିରି ଆରମ୍ଭ ତାରିଖ ଓ ଶେଷ ଦିନ ଲେଖନ୍ତୁ।",
    "Enter the date you joined and your last working day.": "ଚାକିରି ଆରମ୍ଭ ତାରିଖ ଓ ଶେଷ କାର୍ଯ୍ୟଦିବସ ଲେଖନ୍ତୁ।",
    "Now enter your last working day to see your gratuity.": "ଏବେ ଗ୍ରାଚୁଇଟି ଦେଖିବା ପାଇଁ ଆପଣଙ୍କ ଶେଷ କାର୍ଯ୍ୟଦିବସ ଲେଖନ୍ତୁ।",
    "Your last working day must be on or after the day you joined.": "ଶେଷ କାର୍ଯ୍ୟଦିବସ ଚାକିରି ଆରମ୍ଭ ଦିନ ବା ତା’ପରେ ହେବା ଦରକାର।",
    "Enter your monthly basic pay.": "ଆପଣଙ୍କ ମାସିକ ମୂଳ ଦରମା ଲେଖନ୍ତୁ।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "ଚାକିରି ସମୟରେ ମିଳିଥିବା ଗ୍ରାଚୁଇଟି “ଆପଣ ପ୍ରକୃତରେ କେତେ ପାଇଲେ” ତଳେ ଲେଖନ୍ତୁ।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "ଆପଣ ପାଇଥିବା ଗ୍ରାଚୁଇଟି ଲେଖନ୍ତୁ। ସରକାରୀ ଗ୍ରାଚୁଇଟି ଆପଣଙ୍କ ସେବା ନିୟମରୁ ସ୍ଥିର ହୁଏ, ତେଣୁ ଏହି ପୃଷ୍ଠା ତାହା ହିସାବ କରିପାରେ ନାହିଁ।",
    "Gratuity paid": "ମିଳିଥିବା ଗ୍ରାଚୁଇଟି", "Gratuity received": "ମିଳିଥିବା ଗ୍ରାଚୁଇଟି",
    "Tax-free": "ଟିକସମୁକ୍ତ", "Taxable": "ଟିକସଯୋଗ୍ୟ", "Extra tax this year": "ଏ ବର୍ଷର ଅତିରିକ୍ତ ଟିକସ", "You keep": "ଆପଣଙ୍କ ହାତକୁ",
    "Your service": "ଆପଣଙ୍କ ସେବା", "Years counted": "ଗଣାଯାଇଥିବା ବର୍ଷ",
    "A part year over six months counts as a full year": "ଛଅ ମାସରୁ ଅଧିକ ଅଧୁରା ବର୍ଷ ପୂରା ବର୍ଷ ଗଣାଯାଏ",
    "Completed years only": "କେବଳ ପୂରା କରିଥିବା ବର୍ଷ",
    "Monthly wages": "ମାସିକ ମଜୁରି (wages)", "Average monthly salary": "ହାରାହାରି ମାସିକ ଦରମା",
    "Last 10 months’ basic and DA": "ଗତ 10 ମାସର ମୂଳ ଦରମା ଓ DA",
    "Gratuity by the formula": "ସୂତ୍ରରୁ ଗ୍ରାଚୁଇଟି",
    "Ceiling": "ସର୍ବାଧିକ ସୀମା", "The legal ceiling is ₹20 lakh": "ଆଇନଗତ ସର୍ବାଧିକ ସୀମା ₹20 ଲକ୍ଷ",
    "You have not qualified yet": "ଆପଣ ଏପର୍ଯ୍ୟନ୍ତ ହକଦାର ହୋଇନାହାନ୍ତି",
    "As above": "ଉପର ପରି", "The amount you entered": "ଆପଣ ଲେଖିଥିବା ରାଶି", "As you entered it": "ଯେମିତି ଆପଣ ଲେଖିଲେ",
    "Limit for tax-free": "ଟିକସମୁକ୍ତ ସୀମା", "₹20 lakh over your career": "ପୂରା କ୍ୟାରିୟରରେ ₹20 ଲକ୍ଷ",
    "Tax-free formula amount": "ଟିକସମୁକ୍ତ ସୂତ୍ରର ରାଶି",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × ମୂଳ ଦରମା ଓ DA × ବର୍ଷ",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × ହାରାହାରି ଦରମା × ପୂରା କରିଥିବା ବର୍ଷ",
    "Tax-free part": "ଟିକସମୁକ୍ତ ଅଂଶ",
    "The least of the limit, the formula amount and the amount paid": "ସୀମା, ସୂତ୍ରର ରାଶି ଓ ମିଳିଥିବା ରାଶି ମଧ୍ୟରେ ସବୁଠାରୁ କମ୍",
    "Taxable part": "ଟିକସଯୋଗ୍ୟ ଅଂଶ", "Added to your salary": "ଆପଣଙ୍କ ଦରମାରେ ଯୋଡ଼ାଯାଏ",
    "Extra tax": "ଅତିରିକ୍ତ ଟିକସ",
    "Tax with the gratuity less tax without it, cess included": "ଗ୍ରାଚୁଇଟି ସହ ଟିକସ ବିୟୋଗ ତାହା ବିନା ଟିକସ, ସେସ୍ (cess) ସହ",
    "Your gratuity": "ଆପଣଙ୍କ ଗ୍ରାଚୁଇଟି", "Tax-free part plus taxable part": "ଟିକସମୁକ୍ତ ଅଂଶ ଯୋଗ ଟିକସଯୋଗ୍ୟ ଅଂଶ",
    "No gratuity is due yet": "ଏବେ କୌଣସି ଗ୍ରାଚୁଇଟି ଦେୟ ନାହିଁ",
    "Government employees pay no tax on gratuity, under both regimes.": "ସରକାରୀ କର୍ମଚାରୀ ଗ୍ରାଚୁଇଟି ଉପରେ କୌଣସି ବ୍ୟବସ୍ଥାରେ ଟିକସ ଦିଅନ୍ତି ନାହିଁ।",
    "Tax on it": "ଏହା ଉପରେ ଟିକସ", "All of it for government staff": "ସରକାରୀ କର୍ମଚାରୀଙ୍କ ପାଇଁ ପୂରା",
    "None while you are still in the job": "ଚାକିରି ସମୟରେ କିଛି ନୁହେଁ", "All of it, added to your salary": "ପୂରା, ଆପଣଙ୍କ ଦରମାରେ ଯୋଡ଼ାଯାଏ",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“ଚାକିରି ସମୟରେ ମିଳିଥିବା ଗ୍ରାଚୁଇଟି ଉପରେ ଟିକସ ଲାଗେ।” ତେଣୁ ପୂରା ରାଶି ଉପରେ ଦରମା ଭଳି ଟିକସ ଲାଗେ।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>ଏବେ ଚାକିରିରେ।</b> ପାଞ୍ଚ ବର୍ଷ ସେବାର ସର୍ତ୍ତ, 15 ଦିନର ସୂତ୍ର ଓ ₹20 ଲକ୍ଷ ସୀମା ଚାକିରି ଛାଡ଼ିବା ବେଳେ ମିଳିଥିବା ଗ୍ରାଚୁଇଟି ଉପରେ ଲାଗୁ ହୁଏ, ତେଣୁ ଏଠାରେ ଏଗୁଡ଼ିକ ବ୍ୟବହାର ହୋଇନାହିଁ।",
    "Still in the job.": "ଏବେ ଚାକିରିରେ।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "ପାଞ୍ଚ ବର୍ଷ ସେବାର ସର୍ତ୍ତ, 15 ଦିନର ସୂତ୍ର ଓ ₹20 ଲକ୍ଷ ସୀମା ଚାକିରି ଛାଡ଼ିବା ବେଳେ ମିଳିଥିବା ଗ୍ରାଚୁଇଟି ଉପରେ ଲାଗୁ ହୁଏ, ତେଣୁ ଏଠାରେ ଏଗୁଡ଼ିକ ବ୍ୟବହାର ହୋଇନାହିଁ।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>ନିର୍ଦ୍ଦିଷ୍ଟ ଅବଧି ଚୁକ୍ତି।</b> ସାମାଜିକ ସୁରକ୍ଷା ସଂହିତାରେ ଗ୍ରାଚୁଇଟି ଏକ ବର୍ଷ ପରେ ଦେୟ, ଆପଣଙ୍କ ସେବା ଅନୁପାତରେ।",
    "Fixed-term contract.": "ନିର୍ଦ୍ଦିଷ୍ଟ ଅବଧି ଚୁକ୍ତି।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "ସାମାଜିକ ସୁରକ୍ଷା ସଂହିତାରେ ଗ୍ରାଚୁଇଟି ଏକ ବର୍ଷ ପରେ ଦେୟ, ଆପଣଙ୍କ ସେବା ଅନୁପାତରେ।",
    "The 50% rule.": "50% ନିୟମ।", "Ceiling.": "ସର୍ବାଧିକ ସୀମା।",
    "less than a day": "ଏକ ଦିନରୁ କମ୍",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 ବର୍ଷ"),
    (r"^(\d+) days?$", "$1 ଦିନ"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 ରୁ $2 ପର୍ଯ୍ୟନ୍ତ, ଶେଷ ଦିନ ମିଶାଇ"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "ମାସିକ ମଜୁରି × 15 ÷ 26 × $1 ବର୍ଷ"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "ହାରାହାରି ମାସିକ ଦରମା × 15 ÷ 30 × $1 ପୂରା କରିଥିବା ବର୍ଷ"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "ମୂଳ ଦରମା ଓ DA $1 ଆପଣଙ୍କ ମୋଟ ଦରମାର ଅଧାରୁ କମ୍, ତେଣୁ ମଜୁରି $2 ର 50%"),
    (r"^You need (\d+) years of service for this kind of exit$", "ଏହିପରି ସେବା ଶେଷ ହେଲେ $1 ବର୍ଷ ସେବା ଦରକାର"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "ପୂରା କ୍ୟାରିୟରରେ ₹20 ଲକ୍ଷ, ବିୟୋଗ ଆଗରୁ ବ୍ୟବହୃତ $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "ଆପଣଙ୍କ ଗ୍ରାଚୁଇଟି: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "ଏହି ଗ୍ରାଚୁଇଟିର ପୂରା $1$2$3 ଉପରେ ଟିକସ ଲାଗିବ"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "ଆପଣଙ୍କ $1$2$3 ଗ୍ରାଚୁଇଟି ପୂରା ଟିକସମୁକ୍ତ"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "ଚାକିରି ସମୟରେ ମିଳିଥିବା ଗ୍ରାଚୁଇଟିର କୌଣସି ଅଂଶ ଟିକସମୁକ୍ତ ନୁହେଁ। ଏହା ଆପଣଙ୍କ ଦରମାରେ ଯୋଡ଼ାଯାଏ, ଏବଂ ଏହା ଉପରେ ପାଖାପାଖି $1 ଟିକସ ଲାଗେ।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 ଟିକସମୁକ୍ତ ଓ $2 ଉପରେ ଟିକସ ଲାଗିବ, ପାଖାପାଖି $3। ଗଣାଯାଇଥିବା ସେବା: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "ପୂରା ଟିକସମୁକ୍ତ। ଗଣାଯାଇଥିବା ସେବା: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "ଆପଣଙ୍କ ସେବା $1, ଏବଂ ଏହିପରି ସେବା ଶେଷ ହେଲେ $2 ବର୍ଷ ଦରକାର। ଶେଷ ଦିନ ପର୍ଯ୍ୟନ୍ତ ସୂତ୍ରରୁ $3 ହୋଇଥାନ୍ତା। ଆପଣ ପାଖାପାଖି ଅଛନ୍ତି; HR ଙ୍କୁ ପଚାରନ୍ତୁ ସେମାନେ ଆପଣଙ୍କ ସେବା ପାଞ୍ଚ ବର୍ଷ ଗଣନ୍ତି କି।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "ଆପଣଙ୍କ ସେବା $1, ଏବଂ ଏହିପରି ସେବା ଶେଷ ହେଲେ $2 ବର୍ଷ ଦରକାର। ଶେଷ ଦିନ ପର୍ଯ୍ୟନ୍ତ ସୂତ୍ରରୁ $3 ହୋଇଥାନ୍ତା।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ଟିକସ ହେଉଛି ଟିକସଯୋଗ୍ୟ ଅଂଶ ସହ ଓ ବିନା ଆପଣଙ୍କ $1 ଟିକସର ଫରକ, $2 ବ୍ୟବସ୍ଥାର ହାରରେ। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ଟିକସ ହେଉଛି ଏହା ସହ ଓ ବିନା ଆପଣଙ୍କ $1 ଟିକସର ଫରକ, $2 ବ୍ୟବସ୍ଥାର ହାରରେ। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% ନିୟମ।</b> ଆପଣଙ୍କ ମୂଳ ଦରମା ଓ DA ମୋଟ ଦରମାର ଅଧାରୁ କମ୍, ତେଣୁ ଶ୍ରମ ସଂହିତା ଆପଣଙ୍କ ମଜୁରି ବଢ଼ାଇ $1 କରିଦିଏ। "
     "ଟିକସମୁକ୍ତ ଅଂଶ ତଥାପି କେବଳ ମୂଳ ଦରମା ଓ DA ($2) ରୁ ଗଣାଯାଏ, ତେଣୁ ଗ୍ରାଚୁଇଟିର $3 ଟିକସଯୋଗ୍ୟ।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "ଆପଣଙ୍କ ମୂଳ ଦରମା ଓ DA ମୋଟ ଦରମାର ଅଧାରୁ କମ୍, ତେଣୁ ଶ୍ରମ ସଂହିତା ଆପଣଙ୍କ ମଜୁରି ବଢ଼ାଇ $1 କରିଦିଏ। "
     "ଟିକସମୁକ୍ତ ଅଂଶ ତଥାପି କେବଳ ମୂଳ ଦରମା ଓ DA ($2) ରୁ ଗଣାଯାଏ, ତେଣୁ ଗ୍ରାଚୁଇଟିର $3 ଟିକସଯୋଗ୍ୟ।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>ସର୍ବାଧିକ ସୀମା।</b> ସୂତ୍ରରୁ $1 ହୁଏ, କିନ୍ତୁ ଆଇନରେ ଗ୍ରାଚୁଇଟି ₹20 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ସୀମିତ। ନିଯୁକ୍ତିଦାତା ଏହାଠାରୁ ଅଧିକ ଯାହା ଦିଅନ୍ତି ତାହା ତାଙ୍କ ଇଚ୍ଛା, ଏବଂ ସେଥିରେ ଟିକସ ଲାଗେ।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "ସୂତ୍ରରୁ $1 ହୁଏ, କିନ୍ତୁ ଆଇନରେ ଗ୍ରାଚୁଇଟି ₹20 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ସୀମିତ। ନିଯୁକ୍ତିଦାତା ଏହାଠାରୁ ଅଧିକ ଯାହା ଦିଅନ୍ତି ତାହା ତାଙ୍କ ଇଚ୍ଛା, ଏବଂ ସେଥିରେ ଟିକସ ଲାଗେ।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "ମୋ ଗ୍ରାଚୁଇଟି $1 ହୁଏ, ଯେଉଁଥିରୁ $2 ଟିକସମୁକ୍ତ।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "ଚାକିରି ସମୟରେ ମିଳିଥିବା ମୋ ଗ୍ରାଚୁଇଟି $1, ପୂରା ଟିକସଯୋଗ୍ୟ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>ଏକ ବର୍ଷରୁ କମ୍ କଥା ସ୍ଥିର ହୋଇନାହିଁ।</b> ନିର୍ଦ୍ଦିଷ୍ଟ ଅବଧି ଶେଷ ହେଲେ ଧାରା 53 ପାଞ୍ଚ ବର୍ଷର ସର୍ତ୍ତ ହଟାଏ ଏବଂ ଏକ ବର୍ଷର ସର୍ବନିମ୍ନ ସୀମା କହେ ନାହିଁ। କିନ୍ତୁ ସରକାରୀ ପ୍ରେସ୍ ନୋଟ୍ କହେ ଯେ ଗ୍ରାଚୁଇଟି “ଏକ ବର୍ଷର ଲଗାତାର ସେବା ପରେ” ଆରମ୍ଭ ହୁଏ। ନିଯୁକ୍ତିଦାତା ମନା କରିପାରନ୍ତି; କାରଣ ଲିଖିତ ଭାବେ ମାଗନ୍ତୁ।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "ଏହା ଶେଷ ତାରିଖ ପର୍ଯ୍ୟନ୍ତ ଚାଲିଥିବା ଲିଖିତ ଚୁକ୍ତି ପାଇଁ। ଆପଣ ଆଗରୁ ଇସ୍ତଫା ଦେଇଥିଲେ, ପାଞ୍ଚ ବର୍ଷର ସର୍ତ୍ତ ତଥାପି ଲାଗିପାରେ।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "ଅଧା ବର୍ଷ କିପରି ଗଣିବେ ସଂହିତା ସ୍ପଷ୍ଟ କହେ ନାହିଁ, ତେଣୁ ଏହାକୁ ଅନୁମାନ ଭାବନ୍ତୁ। ଏହି ପୃଷ୍ଠାରେ ଦେଖାଯାଇଥିବା ଟିକସ ମୁଖ୍ୟ ଫଳ ଉପରେ, ଏହି ଅଙ୍କ ଉପରେ ନୁହେଁ।",
    "Contract ended, death, still working, government job":
        "ଚୁକ୍ତି ଶେଷ, ମୃତ୍ୟୁ, ଏବେ ଚାକିରିରେ, ସରକାରୀ ଚାକିରି",
    "DA and total pay. Can raise your gratuity":
        "DA ଓ ମୋଟ ଦରମା। ଏଥିରେ ଗ୍ରାଚୁଇଟି ବଢ଼ିପାରେ",
    "Salary, regime and age":
        "ଦରମା, ବ୍ୟବସ୍ଥା ଓ ବୟସ",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "ଏକ ବର୍ଷରୁ କମ୍ କଥା ସ୍ଥିର ହୋଇନାହିଁ। ନିର୍ଦ୍ଦିଷ୍ଟ ଅବଧି ଶେଷ ହେଲେ ଧାରା 53 ପାଞ୍ଚ ବର୍ଷର ସର୍ତ୍ତ ହଟାଏ ଏବଂ ଏକ ବର୍ଷର ସର୍ବନିମ୍ନ ସୀମା କହେ ନାହିଁ। କିନ୍ତୁ ସରକାରୀ ପ୍ରେସ୍ ନୋଟ୍ କହେ ଯେ ଗ୍ରାଚୁଇଟି “ଏକ ବର୍ଷର ଲଗାତାର ସେବା ପରେ” ଆରମ୍ଭ ହୁଏ। ନିଯୁକ୍ତିଦାତା ମନା କରିପାରନ୍ତି; କାରଣ ଲିଖିତ ଭାବେ ମାଗନ୍ତୁ।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "ସେବାର ଠିକ୍ ସମୟ ଅନୁସାରେ: ପ୍ରାୟ $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ସାମାଜିକ ସୁରକ୍ଷା ସଂହିତା, 2020 କହେ ଯେ ନିର୍ଦ୍ଦିଷ୍ଟ ଅବଧି ଚୁକ୍ତିର ଗ୍ରାଚୁଇଟି “ଆନୁପାତିକ ଭିତ୍ତିରେ” ଦିଆଯାଏ: ଆପଣ ଯେତେ ସମୟ କାମ କରିଛନ୍ତି ସେହି ଅନୁପାତରେ। ଠିକ୍ $1 ଗଣିଲେ: $2 × 15 ÷ 26 × $3 ବର୍ଷ = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "କର୍ମଚାରୀଙ୍କ ମୃତ୍ୟୁ ହୋଇଥିଲେ, ସାମାଜିକ ସୁରକ୍ଷା ସଂହିତା, 2020 କହେ ଯେ ଗ୍ରାଚୁଇଟି “ଆନୁପାତିକ ଭିତ୍ତିରେ” ଦିଆଯାଏ: ଯେତେ ସମୟ କାମ କରିଛନ୍ତି ସେହି ଅନୁପାତରେ। ଅକ୍ଷମତା ପାଇଁ ଏହା ଏପରି କହେ ନାହିଁ। ଠିକ୍ $1 ଗଣିଲେ: $2 × 15 ÷ 26 × $3 ବର୍ଷ = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", ଯାହା $1 ର ସର୍ବାଧିକ ସୀମାରେ ସୀମିତ"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "ଏହି ପୃଷ୍ଠାର ମୁଖ୍ୟ ଫଳ $1 ଦେଖାଏ, କାରଣ ଏହା କେବଳ ପୂରା ବର୍ଷ ଗଣେ।"),
]
