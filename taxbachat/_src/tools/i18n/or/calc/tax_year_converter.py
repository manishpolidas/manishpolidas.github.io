"""Odia page or/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="କେଉଁ ବର୍ଷ? ଟିକସ ବର୍ଷ ଓ ନିର୍ଦ୍ଧାରଣ ବର୍ଷ",
    title=f"କେଉଁ ବର୍ଷ? ଟିକସ ବର୍ଷ, ଆର୍ଥିକ ବର୍ଷ ଓ ନିର୍ଦ୍ଧାରଣ ବର୍ଷ (AY), ଓଡ଼ିଆରେ | {C.SITE_NAME}",
    desc="କୌଣସି ତାରିଖ ବା ଆର୍ଥିକ ବର୍ଷ ଲେଖନ୍ତୁ: ସେହି ଆୟ କେଉଁ ବର୍ଷର, ତାହାର ପୁରୁଣା ନିର୍ଦ୍ଧାରଣ ବର୍ଷ (AY) କ’ଣ, ଏବଂ କେଉଁ ଆୟକର ଅଧିନିୟମ ଲାଗୁ ହୁଏ।",
    blurb="ତାରିଖରୁ ଆର୍ଥିକ ବର୍ଷ, ପୁରୁଣା ନିର୍ଦ୍ଧାରଣ ବର୍ଷ (AY) ଓ ଲାଗୁ ହେଉଥିବା ଅଧିନିୟମ।",
    h1="କେଉଁ ବର୍ଷ? ଟିକସ ବର୍ଷ ଓ ନିର୍ଦ୍ଧାରଣ ବର୍ଷ",
    lede="ଯେଉଁ ତାରିଖରେ ଆୟ ହେଲା ତାହା ଲେଖନ୍ତୁ, ବା କୌଣସି ଆର୍ଥିକ ବର୍ଷ। ଆପଣ ଦେଖିବେ ଆୟ କେଉଁ ବର୍ଷର, ତାହାର ପୁରୁଣା ନିର୍ଦ୍ଧାରଣ ବର୍ଷ (assessment year) "
         "କ’ଣ ଯଦି ଥାଏ, ଏବଂ କେଉଁ ଅଧିନିୟମ ଲାଗୁ ହୁଏ। 1 ଏପ୍ରିଲ 2026 ରୁ ଆୟକର ଅଧିନିୟମ, 2025 କେବଳ ଟିକସ ବର୍ଷ (tax year) କଥା କହେ: "
         "ସେଥିରେ ନିର୍ଦ୍ଧାରଣ ବର୍ଷ ନାହିଁ।",
    small=f"ଆର୍ଥିକ ବର୍ଷ 1 ଏପ୍ରିଲରୁ 31 ମାର୍ଚ୍ଚ ପର୍ଯ୍ୟନ୍ତ ଚାଲେ। ଏହି ପୃଷ୍ଠା 2000-01 ରୁ {Y} ପର୍ଯ୍ୟନ୍ତ ବର୍ଷ କହେ। ବର୍ଷ ମଝିରେ ଆରମ୍ଭ ହୋଇଥିବା ବ୍ୟବସାୟର ପ୍ରଥମ "
          "ଟିକସ ବର୍ଷ ଛୋଟ ହୁଏ, କିନ୍ତୁ ନାମ ସେହି ରହେ। " + SHORT,
    secs=[("ନିୟମ", [
        "1 ଏପ୍ରିଲ 2025 ରୁ 31 ମାର୍ଚ୍ଚ 2026 ପର୍ଯ୍ୟନ୍ତ ଆୟ: ଆର୍ଥିକ ବର୍ଷ 2025-26 (ପୂର୍ବ ବର୍ଷ, previous year), ନିର୍ଦ୍ଧାରଣ ବର୍ଷ 2026-27, ଆୟକର ଅଧିନିୟମ, 1961।",
        "1 ଏପ୍ରିଲ 2026 ରୁ 31 ମାର୍ଚ୍ଚ 2027 ପର୍ଯ୍ୟନ୍ତ ଆୟ: ଟିକସ ବର୍ଷ 2026-27, କୌଣସି ନିର୍ଦ୍ଧାରଣ ବର୍ଷ ନାହିଁ, ଆୟକର ଅଧିନିୟମ, 2025।",
        "1961 ଅଧିନିୟମରେ ଏକ ଆର୍ଥିକ ବର୍ଷ (ପୂର୍ବ ବର୍ଷ)ର ଆୟ ଉପରେ ପରବର୍ତ୍ତୀ ବର୍ଷ, ଅର୍ଥାତ୍ ନିର୍ଦ୍ଧାରଣ ବର୍ଷରେ ଟିକସ ଲାଗୁଥିଲା: 2025-26 ଆୟର ନିର୍ଦ୍ଧାରଣ ବର୍ଷ 2026-27।",
        "2025 ଅଧିନିୟମ ଏହି ଦୁଇ ଶବ୍ଦ ବଦଳରେ ଟିକସ ବର୍ଷ ରଖେ: ସେହି ଆର୍ଥିକ ବର୍ଷ ଯେଉଁଥିରେ ଆୟ ହେଲା। ଆୟକର ବିଭାଗର FAQ ଅନୁସାରେ "
        "1 ଏପ୍ରିଲ 2026 ପୂର୍ବରୁ ଆରମ୍ଭ ହୋଇଥିବା ସମସ୍ତ ଟିକସ ବର୍ଷରେ 1961 ଅଧିନିୟମର ବ୍ୟବସ୍ଥା ଲାଗୁ ରହିବ।"]),
          ("ମନେରଖନ୍ତୁ", [
        "2026 ରେ 2025-26 ଆୟର ରିଟର୍ନ ଦାଖଲ କରୁଥିଲେ 1961 ଅଧିନିୟମ ଲାଗୁ: ଆର୍ଥିକ ବର୍ଷ 2025-26, ନିର୍ଦ୍ଧାରଣ ବର୍ଷ 2026-27।",
        "“ଟିକସ ବର୍ଷ 2026-27” ଓ “AY 2026-27” ଏକା ନୁହେଁ। AY 2026-27 ଆର୍ଥିକ ବର୍ଷ 2025-26 ଆୟର ପୁରୁଣା ନାମ; ଟିକସ ବର୍ଷ 2026-27 "
        "1 ଏପ୍ରିଲ 2026 ରୁ 31 ମାର୍ଚ୍ଚ 2027 ପର୍ଯ୍ୟନ୍ତ ଆୟ।",
        "ପ୍ରତ୍ୟେକ ବର୍ଷର ରିଟର୍ନର ସମୟସୀମା ଅଛି: ପ୍ରଥମେ ବିଳମ୍ବିତ (belated) ଓ ସଂଶୋଧିତ (revised) ରିଟର୍ନ, ତା’ପରେ ଅଦ୍ୟତନ ରିଟର୍ନ (ITR-U)। "
        "ଏଗୁଡ଼ିକ ବିତିଗଲେ ସେହି ବର୍ଷ କେବଳ ନୋଟିସ ବା ବିଳମ୍ବ କ୍ଷମା (condonation) ରେ ଖୋଲେ।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "ଆୟ କେବେ ହେଲା?",
    "Look up by": "କେଉଁଥିରୁ ଖୋଜିବେ", "A date": "ଗୋଟିଏ ତାରିଖ", "A financial year": "ଗୋଟିଏ ଆର୍ଥିକ ବର୍ଷ",
    "Date the income was earned": "ଯେଉଁ ତାରିଖରେ ଆୟ ହେଲା",
    "A salary month, a sale date, the day interest was credited": "ଦରମାର ମାସ, ବିକ୍ରିର ତାରିଖ, ବା ଯେଉଁ ଦିନ ସୁଧ ଖାତାକୁ ଆସିଲା",
    "Or a financial year": "ବା କୌଣସି ଆର୍ଥିକ ବର୍ଷ",
    "Like 2021-22; used when you pick “A financial year”": "ଯେପରି 2021-22; ଆପଣ “ଗୋଟିଏ ଆର୍ଥିକ ବର୍ଷ” ବାଛିଲେ କାମରେ ଆସେ",
    "Your year": "ଆପଣଙ୍କ ବର୍ଷ",
    "Enter a date or a financial year.": "କୌଣସି ତାରିଖ ବା ଆର୍ଥିକ ବର୍ଷ ଲେଖନ୍ତୁ।",
    "Enter a financial year, like 2021-22.": "କୌଣସି ଆର୍ଥିକ ବର୍ଷ ଲେଖନ୍ତୁ, ଯେପରି 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "ଏହା ଆର୍ଥିକ ବର୍ଷ ନୁହେଁ। ଏହାକୁ 2021-22 ଭଳି ଲେଖନ୍ତୁ: ଲଗାତାର ଦୁଇ ବର୍ଷ।",
    "Enter the date the income was earned.": "ଯେଉଁ ତାରିଖରେ ଆୟ ହେଲା ତାହା ଲେଖନ୍ତୁ।",
    "That isn’t a real date. Pick it from the calendar.": "ଏହା ପ୍ରକୃତ ତାରିଖ ନୁହେଁ। କ୍ୟାଲେଣ୍ଡରରୁ ବାଛନ୍ତୁ।",
    "Date or year": "ତାରିଖ ବା ବର୍ଷ", "Year": "ବର୍ଷ", "Law": "ଆଇନ", "Assessment year": "ନିର୍ଦ୍ଧାରଣ ବର୍ଷ (assessment year)",
    "Financial year (previous year)": "ଆର୍ଥିକ ବର୍ଷ (ପୂର୍ବ ବର୍ଷ, previous year)",
    "Income-tax Act, 2025": "ଆୟକର ଅଧିନିୟମ, 2025", "Income-tax Act, 1961": "ଆୟକର ଅଧିନିୟମ, 1961",
    "None: the 2025 Act dropped the term": "କିଛି ନୁହେଁ: 2025 ଅଧିନିୟମ ଏହି ଶବ୍ଦ ହଟାଇଦେଲା",
    "The belated and revised windows have closed; an updated return may still be open.":
        "ବିଳମ୍ବିତ (belated) ଓ ସଂଶୋଧିତ (revised) ରିଟର୍ନର ସମୟସୀମା ବିତିଯାଇଛି; ଅଦ୍ୟତନ ରିଟର୍ନ (updated return) ଏବେ ବି ଖୋଲା ଥାଇପାରେ।",
}

P = [
    # tax-year-converter
    # "Copy result" / WhatsApp: a whole "label: value" line of the result table (TB.msg tries the line first)
    (r"^(Date or year|Year|Assessment year|Financial year \(previous year\)|Law): (.+)$", "$1: $2"),
    (r"^Financial year (\d{4}-\d{2})$", "ଆର୍ଥିକ ବର୍ଷ $1"),
    (r"^Earned on " + D + r"$", "$1 ରେ ଆୟ ହେଲା"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "ଟିକସ ବର୍ଷ $1: <em>ଏପର୍ଯ୍ୟନ୍ତ ଯୋଡ଼ାଯାଇନାହିଁ</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "ଏହି ସାଇଟ୍ ଟିକସ ବର୍ଷ $1 ($2 ପର୍ଯ୍ୟନ୍ତ) ପର୍ଯ୍ୟନ୍ତ ଆୟ କହେ। $3 ର ହାର ଓ ତାରିଖ ଘୋଷଣା ହେଲେ ଯୋଡ଼ାଯିବ।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "ଆର୍ଥିକ ବର୍ଷ $1: <em>ଏହି ପୃଷ୍ଠାର ସୀମାଠାରୁ ପୁରୁଣା</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "ଏହି ପୃଷ୍ଠା $1 ପର୍ଯ୍ୟନ୍ତ ପଛକୁ ଯାଏ। 1961 ଅଧିନିୟମରେ ନିର୍ଦ୍ଧାରଣ ବର୍ଷ ପରବର୍ତ୍ତୀ ବର୍ଷ ହୁଏ: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "ଟିକସ ବର୍ଷ <em>$1</em>, ଆୟକର ଅଧିନିୟମ, 2025 ଅଧୀନରେ"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 ଅଧିନିୟମରେ ନିର୍ଦ୍ଧାରଣ ବର୍ଷ ନାହିଁ: $1 ରୁ $2 ପର୍ଯ୍ୟନ୍ତ ଆୟ ଟିକସ ବର୍ଷ $3 ର, ଏବଂ ତାହାର ରିଟର୍ନରେ ଏହି ନାମ ହିଁ ଥାଏ।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "ଟିକସ ବର୍ଷ $1 ($2 ରୁ $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 ରୁ $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "ଅଧିକାଂଶ ଲୋକଙ୍କ ପାଇଁ $1 ର ରିଟର୍ନ $2 ସୁଦ୍ଧା ଦାଖଲ କରିବାକୁ ହେବ।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "ଟିକସ ହିସାବ କରନ୍ତୁ: $1ଆୟକର କାଲକୁଲେଟର$2, $3ପୁରୁଣା ବା ନୂଆ ବ୍ୟବସ୍ଥା$4 ଓ $5ଅଗ୍ରିମ ଟିକସ କାଲକୁଲେଟର$6।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "ଆର୍ଥିକ ବର୍ଷ $1: <em>ନିର୍ଦ୍ଧାରଣ ବର୍ଷ $2</em>, ଆୟକର ଅଧିନିୟମ, 1961 ଅଧୀନରେ"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 ପୂର୍ବର ଆର୍ଥିକ ବର୍ଷର ଆୟ ଉପରେ 1961 ଅଧିନିୟମ ଅଧୀନରେ ପରବର୍ତ୍ତୀ ବର୍ଷ, ଅର୍ଥାତ୍ ନିର୍ଦ୍ଧାରଣ ବର୍ଷରେ ଟିକସ ଲାଗେ। ତାହାର ରିଟର୍ନ ଓ ନୋଟିସରେ AY $1 ଲେଖାଥାଏ, ସେଗୁଡ଼ିକ 1 ଏପ୍ରିଲ 2026 ପରେ ଦାଖଲ ବା ପଠାଯାଉ ପଛେ।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 ର ବିଳମ୍ବିତ (belated) ରିଟର୍ନ $1 ସୁଦ୍ଧା ଦାଖଲ କରାଯାଇପାରେ; ଦାଖଲ ହୋଇଥିବା ରିଟର୍ନକୁ $2 ସୁଦ୍ଧା ସଂଶୋଧନ (revise) କରାଯାଇପାରେ।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "ବିଳମ୍ବିତ (belated) ରିଟର୍ନର ସମୟସୀମା $1 ରେ ବିତିଗଲା; ଦାଖଲ ହୋଇଥିବା ରିଟର୍ନକୁ $2 ସୁଦ୍ଧା ସଂଶୋଧନ (revise) କରାଯାଇପାରେ।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "ଦେଖନ୍ତୁ: $1ଆଜି 2025-26 ପାଇଁ ଆପଣଙ୍କ ବିକଳ୍ପ$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 ର ବିଳମ୍ବିତ (belated) ଓ ସଂଶୋଧିତ (revised) ରିଟର୍ନର ସମୟସୀମା ବିତିଯାଇଛି। ଅଦ୍ୟତନ ରିଟର୍ନ (ITR-U) $2 ସୁଦ୍ଧା ଖୋଲା, ଅତିରିକ୍ତ ଟିକସ ସହ।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 ର ରିଟର୍ନ ଦାଖଲ ବା ବଦଳାଇବାର ସମସ୍ତ ସମୟସୀମା ବିତିଯାଇଛି: ବିଳମ୍ବିତ, ସଂଶୋଧିତ ଓ ଅଦ୍ୟତନ (ITR-U, ଯାହା $2 ସୁଦ୍ଧା ଖୋଲା ଥିଲା)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 ର ରିଟର୍ନ ଦାଖଲ ବା ବଦଳାଇବାର ସମସ୍ତ ସମୟସୀମା ବିତିଯାଇଛି: ବିଳମ୍ବିତ, ସଂଶୋଧିତ ଓ ଅଦ୍ୟତନ ରିଟର୍ନ।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "ଦେଖନ୍ତୁ: $1ସଂଶୋଧିତ ରିଟର୍ନ ଯାଞ୍ଚ$2 ଓ $3ଅଦ୍ୟତନ ରିଟର୍ନ କାଲକୁଲେଟର$4।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "ଏହି ବର୍ଷର କୌଣସି ନୋଟିସ ପାଇଁ $1ନୋଟିସର ବ୍ୟାଖ୍ୟା$2 ଦେଖନ୍ତୁ।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 ସୁଦ୍ଧା ସ୍ଥିତି ଅନୁସାରେ। ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "ଆର୍ଥିକ ବର୍ଷ $1 ର ନିର୍ଦ୍ଧାରଣ ବର୍ଷ $2 (ଆୟକର ଅଧିନିୟମ, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 ରୁ ଆୟ ଟିକସ ବର୍ଷ $2 ର (ଆୟକର ଅଧିନିୟମ, 2025, କୌଣସି ନିର୍ଦ୍ଧାରଣ ବର୍ଷ ନାହିଁ)।"),
]
