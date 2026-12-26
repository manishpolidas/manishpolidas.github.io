"""Odia page or/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="ବକେୟା ଭଡ଼ା ଉପରେ ଟିକସ".format(P=_P, K=_K),
    title="ବକେୟା ଭଡ଼ା ଟିକସ କାଲକୁଲେଟର (ଧାରା 23, ପୁରୁଣା 25A), ଓଡ଼ିଆରେ".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="ଭଡ଼ାଟିଆଙ୍କଠାରୁ ପୁରୁଣା ବକେୟା ଭଡ଼ା ବା ଆଦାୟ ହୋଇନଥିବା ଭଡ଼ା ଫେରି ପାଇଲେ? ସିଧା {P} କଟାଣ ପରେ ଟିକସଯୋଗ୍ୟ {K} ଅଂଶ ଓ ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଅତିରିକ୍ତ ଟିକସ ଦେଖନ୍ତୁ।".format(P=_P, K=_K),
    blurb="ପୁରୁଣା ବକେୟା ବା ଆଦାୟ ହୋଇନଥିବା ଭଡ଼ା ପାଇଲେ? {P} କାଟି ଟିକସଯୋଗ୍ୟ ଅଂଶ ଓ ପ୍ରତି ବ୍ୟବସ୍ଥାରେ ଅତିରିକ୍ତ ଟିକସ ଦେଖନ୍ତୁ।".format(P=_P, K=_K),
    h1="ବକେୟା ଭଡ଼ା ଟିକସ କାଲକୁଲେଟର".format(P=_P, K=_K),
    lede="ଯେଉଁ ଘର ମାଲିକ ପୁରୁଣା ଭଡ଼ା ଡେରିରେ ପାଆନ୍ତି ସେମାନଙ୍କ ପାଇଁ: ଭଡ଼ା ବୃଦ୍ଧି ବା ବିବାଦ ପରର ବକେୟା, କିମ୍ବା ଆଦାୟ ହେବ ନାହିଁ ଭାବି ଛାଡ଼ିଥିବା ଓ ପରେ ଆଦାୟ ହୋଇଥିବା ଭଡ଼ା। ରାଶି ଓ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ ଦିଅନ୍ତୁ, କେତେ ଉପରେ ଟିକସ ଲାଗିବ ଓ ପ୍ରତି ବ୍ୟବସ୍ଥାରେ କେତେ ଅତିରିକ୍ତ ଟିକସ ହେବ ଦେଖନ୍ତୁ।".format(P=_P, K=_K),
    small="ଯେଉଁ ଟିକସ ବର୍ଷରେ ଟଙ୍କା ମିଳିଲା ସେହି ବର୍ଷରେ ଏହି ରାଶି ଉପରେ ଟିକସ ଲାଗେ, ଗୃହ ସମ୍ପତ୍ତିରୁ ଆୟ ଭାବେ, ସିଧା {P} କଟାଣ ପରେ (ଧାରା 23)। ଅତିରିକ୍ତ ଟିକସ ହେଉଛି ଏହି ରାଶି ସହ ଓ ବିନା ଆପଣଙ୍କ ଟିକସର ପାର୍ଥକ୍ୟ, ରିବେଟ୍, ସରଚାର୍ଜ ଓ ସେସ୍ ସମେତ।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("ହିସାବ କିପରି ହୁଏ", [
            "ବକେୟା ଭଡ଼ା, କିମ୍ବା ପରେ ଆଦାୟ ହୋଇଥିବା ଆଦାୟ ହୋଇନଥିବା ଭଡ଼ା, ଯେଉଁ ଟିକସ ବର୍ଷରେ ଟଙ୍କା ମିଳିଲା ସେହି ବର୍ଷର ଆୟ, ଭଡ଼ା ଯେଉଁ ବର୍ଷର ସେ ବର୍ଷର ନୁହେଁ (ଆୟକର ଆଇନ, 2025ର ଧାରା 23(1), ପୁରୁଣା 25A)।".format(P=_P, K=_K),
            "କୌଣସି ବିଲ୍ ବିନା {P} କଟାଯାଏ (ଧାରା 23(3)); ଆଉ କିଛି କଟାଯାଏ ନାହିଁ, ଋଣ ସୁଧ କି ପୌର ଟିକସ ନୁହେଁ। ବାକି {K} ଉପରେ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଟିକସ।".format(P=_P, K=_K),
            "ସମ୍ପତ୍ତି ଏବେ ଆପଣଙ୍କର ନ ହେଲେ ବି ଟିକସ ଆପଣଙ୍କ ଉପରେ (ଧାରା 23(2))। {P} କଟାଣ ନୂଆ ବ୍ୟବସ୍ଥାରେ ବି ମିଳେ: ଧାରା 202(2) ଏହାକୁ ହଟାଏ ନାହିଁ।".format(P=_P, K=_K),
        ]),
        ("ଏହା ଯାଞ୍ଚ କରନ୍ତୁ", [
            "ନ ମିଳିଥିବା ଭଡ଼ା ସେହି ବର୍ଷର ଆୟରୁ ସେତେବେଳେ ବାଦ୍ ପଡ଼େ ଯେତେବେଳେ ଆୟକର ନିୟମ, 2026ର ନିୟମ 21ର ସର୍ତ୍ତ ପୂରଣ ହୁଏ: ପ୍ରକୃତ ଭଡ଼ା ଚୁକ୍ତି, ଭଡ଼ାଟିଆ ଘର ଛାଡ଼ିଛନ୍ତି ବା ଛଡ଼ାଇବା ପାଇଁ ପଦକ୍ଷେପ ନିଆଯାଇଛି, ଓ ଆଦାୟ ପାଇଁ ଆଇନଗତ ପଦକ୍ଷେପ ନିଆଯାଇଛି ବା ତାହା ବୃଥା। ସେତେବେଳେ ଟିକସ ଲାଗିସାରିଥିବା ଭଡ଼ା ପୁଣି ଗଣନ୍ତୁ ନାହିଁ।".format(P=_P, K=_K),
            "ଏହି ରାଶି ରିଟର୍ନର Schedule HPରେ ଦେଖାନ୍ତୁ, ଓ ଭଡ଼ାଟିଆଙ୍କ ପେମେଣ୍ଟ ରେକର୍ଡ ଓ କୋର୍ଟ ବା ବୁଝାମଣା କାଗଜ ରଖନ୍ତୁ।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "ଡେରିରେ ମିଳିଥିବା ଭଡ଼ା",
    "Arrears of rent received":
        "ମିଳିଥିବା ବକେୟା ଭଡ଼ା",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "ପୂର୍ବ ସମୟର ଭଡ଼ା ଯାହା ଭଡ଼ାଟିଆ ଡେରିରେ ଦେଲେ, ଯେପରି ଭଡ଼ା ବୃଦ୍ଧି ପରର ବକେୟା",
    "Unpaid rent recovered":
        "ଆଦାୟ ହୋଇଥିବା ଅନାଦାୟୀ ଭଡ଼ା",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "ଯେଉଁ ଭଡ଼ା ପୂର୍ବ ବର୍ଷର ଆୟରୁ ଅନାଦାୟୀ ଭାବି ବାଦ୍ ଦେଇଥିଲେ ଓ ଏବେ ଫେରି ପାଇଲେ",
    "Do you still own the property?":
        "ସମ୍ପତ୍ତି ଏବେ ବି ଆପଣଙ୍କର କି?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "ବିକି ଦେଲେ ବା ଉପହାର ଦେଲେ? ତଥାପି ଏହି ରାଶି ଉପରେ ଟିକସ ଆପଣଙ୍କ ଉପରେ।",
    "Tax on rent received late":
        "ଡେରିରେ ମିଳିଥିବା ଭଡ଼ା ଉପରେ ଟିକସ",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "ଟିକସ ଦେଖିବାକୁ ମିଳିଥିବା ବକେୟା ବା ଅନାଦାୟୀ ଭଡ଼ା ଦିଅନ୍ତୁ।",
    "Tax on this year’s rent":
        "ଏହି ବର୍ଷର ଭଡ଼ା ଉପରେ ଟିକସ",
    "With this rent, your tax for the year is the same in both regimes.":
        "ଏହି ଭଡ଼ା ସହ, ବର୍ଷର ଆପଣଙ୍କ ଟିକସ ଦୁଇ ବ୍ୟବସ୍ଥାରେ ସମାନ।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "ସମ୍ପତ୍ତି ଏବେ ଆପଣଙ୍କର ନୁହେଁ, ତଥାପି ଏହି ରାଶି ଆପଣଙ୍କ ଆୟ (ଧାରା 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "ଏହି ରାଶିରୁ ଆଉ କିଛି କଟାଯାଏ ନାହିଁ: ଋଣ ସୁଧ କି ପୌର ଟିକସ ନୁହେଁ।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "ଅନାଦାୟୀ ଭଡ଼ା ଏଠାରେ ସେତେବେଳେ ଗଣନ୍ତୁ ଯଦି ତାହା ନିୟମ 21 ଅନୁଯାୟୀ ପୂର୍ବ ବର୍ଷର ଆୟରୁ ବାଦ୍ ରଖାଯାଇଥିଲା। ସେତେବେଳେ ତା ଉପରେ ଟିକସ ଲାଗିଥିଲେ, ପୁଣି ଗଣନ୍ତୁ ନାହିଁ।",
    "Received":
        "ମିଳିଲା",
    "Arrears and unpaid rent recovered":
        "ବକେୟା ଓ ଆଦାୟ ହୋଇଥିବା ଅନାଦାୟୀ ଭଡ଼ା",
    "Section 23(3), no bills needed":
        "ଧାରା 23(3), ବିଲ୍ ଦରକାର ନାହିଁ",
    "Taxed as income from house property":
        "ଗୃହ ସମ୍ପତ୍ତିରୁ ଆୟ ଭାବେ ଟିକସଯୋଗ୍ୟ",
    "Extra tax, new regime":
        "ଅତିରିକ୍ତ ଟିକସ, ନୂଆ ବ୍ୟବସ୍ଥା",
    "Extra tax, old regime":
        "ଅତିରିକ୍ତ ଟିକସ, ପୁରୁଣା ବ୍ୟବସ୍ଥା",
    "Without this rent":
        "ଏହି ଭଡ଼ା ବିନା",
    "With this rent":
        "ଏହି ଭଡ଼ା ସହ",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 କଟାଣ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "ଗୃହ ସମ୍ପତ୍ତିରୁ ଆୟ ଭାବେ ଟିକସଯୋଗ୍ୟ: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "ଟିକସ ବର୍ଷ $2ରେ $1 ମିଳିଲା, $3 କାଟି (ଧାରା 23(3))। ଅତିରିକ୍ତ ଟିକସ: ନୂଆ ବ୍ୟବସ୍ଥାରେ $4, ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "ଏହି ଭଡ଼ା ସହ, ବର୍ଷର ଆପଣଙ୍କ ଟିକସ ନୂଆ ବ୍ୟବସ୍ଥାରେ $1 କମ୍।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "ଏହି ଭଡ଼ା ସହ, ବର୍ଷର ଆପଣଙ୍କ ଟିକସ ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ $1 କମ୍।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "ଆୟକର ଆଇନ, 2025ର ଧାରା 23 ଏହି ରାଶି ଉପରେ ଏହା ମିଳିଥିବା ଟିକସ ବର୍ଷରେ ଟିକସ ଲଗାଏ, ଗୃହ ସମ୍ପତ୍ତିରୁ ଆୟ ଭାବେ, ସିଧା $1 କଟାଣ ପରେ।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "ଆୟକର ଆଇନ, 2025ର ଧାରା 23 ଏହି ରାଶି ଉପରେ ଏହା ମିଳିଥିବା ଟିକସ ବର୍ଷରେ ଟିକସ ଲଗାଏ, ଗୃହ ସମ୍ପତ୍ତିରୁ ଆୟ ଭାବେ, ସିଧା $1 କଟାଣ ପରେ। 2026-27 ପୂର୍ବର ଟିକସ ବର୍ଷ ପାଇଁ ସେହି ନିୟମ ଆୟକର ଆଇନ, 1961ର ଧାରା 25Aରେ ଅଛି।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "ଟିକସ ବର୍ଷ $1ର ଆପଣଙ୍କ ଆୟରେ ଯୋଡ଼ାଗଲା"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "ଏହା ସହ ଟିକସ $1, ବିନା $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "ଡେରିରେ ମିଳିଥିବା ଭଡ଼ା $1, ଟିକସ ବର୍ଷ $2: $4 କାଟି $3 ଉପରେ ଟିକସ। ଅତିରିକ୍ତ ଟିକସ $5 (ନୂଆ ବ୍ୟବସ୍ଥା), $6 (ପୁରୁଣା ବ୍ୟବସ୍ଥା)।"),
]
