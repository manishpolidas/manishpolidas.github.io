"""Odia page or/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from ..ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "ଲକ୍ଷ")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP ଟିକସ କାଲକୁଲେଟର",
    title=f"SWP ଟିକସ କାଲକୁଲେଟର: ଫଣ୍ଡରୁ ପ୍ରତି ମାସର ଉଠାଣ ଉପରେ ଟିକସ | {C.SITE_NAME}",
    desc="ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡରୁ ପ୍ରତି ମାସର ଉଠାଣ (SWP) ରେ କେବଳ ଲାଭ ଉପରେ ଟିକସ ଲାଗେ। ପ୍ରତି ବର୍ଷର ଲାଭ, ଟିକସ ଓ ହାତରେ ବାକି ଟଙ୍କା "
         "ଦେଖନ୍ତୁ, FD ସହ ତୁଳନା ସହିତ।",
    blurb="SWP ର ପ୍ରତ୍ୟେକ ଉଠାଣରେ ଲାଭ, ସ୍ୱଳ୍ପକାଳୀନ ବା ଦୀର୍ଘକାଳୀନ, ଟିକସ ଓ ପ୍ରତି ବର୍ଷ ହାତରେ ବାକି ଟଙ୍କା, FD ସହ ତୁଳନା ସହିତ।",
    h1="SWP ଟିକସ କାଲକୁଲେଟର",
    lede="ସିଷ୍ଟେମାଟିକ ଉଇଥଡ୍ରଲ ପ୍ଲାନ (SWP) ରେ ପୂରା ଉଠାଣ ଉପରେ ନୁହେଁ, କେବଳ ତାହା ଭିତରର ଲାଭ ଉପରେ ଟିକସ ଲାଗେ। ନିବେଶ ରାଶି, ପ୍ରତି ମାସର "
         "ଉଠାଣ ଓ ଏକ ଅନୁମାନିତ ରିଟର୍ନ ଲେଖନ୍ତୁ, ଏବଂ ବର୍ଷ ପରେ ବର୍ଷ ଲାଭ, ଟିକସ ଓ ହାତକୁ ଆସିଥିବା ଟଙ୍କା ଦେଖନ୍ତୁ, ପ୍ଲାନ ଶେଷ ହେବା ବା ଟଙ୍କା ଶେଷ "
         "ହେବା ପର୍ଯ୍ୟନ୍ତ।",
    small=f"ରିଟର୍ନ ଆପଣଙ୍କ ଅନୁମାନ। ପ୍ରକୃତ ଫଣ୍ଡର NAV ପ୍ରତିଦିନ ବଦଳେ, ତେଣୁ ପ୍ରତ୍ୟେକ ଉଠାଣର ଲାଭ ଓ ଟିକସ ଅଲଗା ହେବ। {Y} ପରର ବର୍ଷ "
          f"{Y} ର ହାରରେ ଗଣାଯାଇଛି, ଏବଂ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ ପ୍ରତି ବର୍ଷ ସମାନ ଧରାଯାଇଛି। ଏକ୍ଜିଟ୍ ଲୋଡ୍ ଓ STT ସାମିଲ ନାହିଁ। " + SHORT,
    secs=[("SWP ଉପରେ ଟିକସ କିପରି ଲାଗେ", [
        "ପ୍ରତ୍ୟେକ ଉଠାଣ ଏକ ବିକ୍ରି (redemption): ଆପଣଙ୍କୁ ଟଙ୍କା ଦେବା ପାଇଁ ଫଣ୍ଡ ସେହି ଦିନର NAV ରେ ଦରକାରୀ ୟୁନିଟ୍ ବିକେ। ୟୁନିଟ୍ × NAV "
        "= ଆପଣ ପାଇଥିବା ରାଶି।",
        "ସବୁଠାରୁ ପୁରୁଣା ୟୁନିଟ୍ ପ୍ରଥମେ ବିକାଯାଏ, ଅର୍ଥାତ୍ ଯାହା ପ୍ରଥମେ କିଣାଗଲା, ତାହା ପ୍ରଥମେ ବିକାଗଲା (ଆୟକର ଅଧିନିୟମ, 2025 ର ଧାରା 67(7)(c))। SIP ରେ ପ୍ରତ୍ୟେକ "
        "କିସ୍ତି ଏକ ଅଲଗା ଖେପ।",
        "ପ୍ରତ୍ୟେକ ଉଠାଣରେ ବିକାଯାଇଥିବା ୟୁନିଟର ଖର୍ଚ୍ଚ ଆପଣଙ୍କ ନିଜ ଟଙ୍କା ଯାହା ଫେରୁଛି; ସେଥିରେ ଟିକସ ନାହିଁ। କେବଳ ବାକି ଅଂଶ ପୁଞ୍ଜିଗତ ଲାଭ "
        "(capital gain)।",
        "ଇକ୍ୱିଟି-ଭିତ୍ତିକ ଫଣ୍ଡ: 12 ମାସରୁ ଅଧିକ ରଖିଥିବା ୟୁନିଟ୍ ଦୀର୍ଘକାଳୀନ। ଅନ୍ୟ ହାଇବ୍ରିଡ୍ ଫଣ୍ଡ: 24 ମାସରୁ ଅଧିକ। 1 ଏପ୍ରିଲ 2023 "
        "ରୁ କିଣିଥିବା ଡେଟ୍ ଫଣ୍ଡ ୟୁନିଟ୍: ଯେତେ ଦିନ ରଖନ୍ତୁ, ସ୍ୱଳ୍ପକାଳୀନ (ଧାରା 76)।",
        f"ବର୍ଷର ସମସ୍ତ ଲାଭ ଯୋଡ଼ି ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ ଉପରେ ଟିକସ ଲାଗେ: ଇକ୍ୱିଟି ଫଣ୍ଡରେ ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ {_ST}, ଦୀର୍ଘକାଳୀନ ଲାଭ ବର୍ଷକୁ "
        f"{_EX} ରୁ ଅଧିକରେ {_LT}; ଅନ୍ୟ ହାଇବ୍ରିଡ୍ ଫଣ୍ଡରେ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାର ବା {_LT}; ଡେଟ୍ ଫଣ୍ଡରେ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାର।"]),
          ("SWP ଉପରେ ଟିକସ କାହିଁକି କମ୍ ଲାଗିପାରେ", [
        "ଆରମ୍ଭର ଉଠାଣରେ ଅଧିକାଂଶ ଆପଣଙ୍କ ନିଜ ଟଙ୍କା: ୟୁନିଟ୍ କମ୍ ବଢ଼ିଥିଲେ ପ୍ରତ୍ୟେକ ଉଠାଣର ବଡ଼ ଅଂଶ ବିକାଯାଇଥିବା ୟୁନିଟର "
        "ଖର୍ଚ୍ଚ, ଯେଉଁଥିରେ ଟିକସ ନାହିଁ।",
        f"{_EX} ସୀମା ବର୍ଷସାରାର: ଇକ୍ୱିଟି ଫଣ୍ଡ ଓ ତାଲିକାଭୁକ୍ତ ସେୟାରରେ ଦୀର୍ଘକାଳୀନ ଲାଭ, ମିଶାଇ, ବର୍ଷକୁ {_EX} ପର୍ଯ୍ୟନ୍ତ ଟିକସମୁକ୍ତ। "
        "12 ଉଠାଣରେ ବଣ୍ଟି ଏକ ଛୋଟ SWP ଏହା ଭିତରେ ରହିପାରେ।",
        "FD ର ପୂରା ସୁଧ ପ୍ରତି ବର୍ଷ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଟିକସଯୋଗ୍ୟ, ଆପଣ ଉଠାନ୍ତୁ ବା ନାହିଁ। SWP ରେ କେବଳ ଉଠାଯାଇଥିବା ରାଶିର ଲାଭ ଉପରେ ଟିକସ ଲାଗେ।",
        f"ଇକ୍ୱିଟି ଫଣ୍ଡର ପ୍ରଥମ 12 ମାସ ମହଙ୍ଗା: 12 ମାସ ବା କମ୍ ରଖିଥିବା ୟୁନିଟର ଲାଭ ଉପରେ {_ST} ଟିକସ। ନିବେଶର 12 ମାସ ପରେ SWP ଆରମ୍ଭ କଲେ "
        "ଏହା ବଞ୍ଚେ।"]),
          ("ଏଥିରେ କ’ଣ ସାମିଲ ନାହିଁ", [
        "ପ୍ରକୃତ NAV ପ୍ରତିଦିନ ବଦଳେ; ଏଠାରେ ରିଟର୍ନ ଆପଣଙ୍କ ଅନୁମାନ ଏବଂ ପ୍ରତି ବର୍ଷ ସମାନ।",
        f"{Y} ପରର ଟିକସ ନିୟମ ଏବେ ଜଣା ନାହିଁ; ପରବର୍ତ୍ତୀ ବର୍ଷ {Y} ର ସ୍ଲାବ୍ ଓ ହାରରେ ଗଣାଯାଇଛି।",
        "ଏକ୍ଜିଟ୍ ଲୋଡ୍, STT ଓ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ, ଏବଂ ଗତ ବର୍ଷଗୁଡ଼ିକରୁ ଆଗକୁ ଆଣାଯାଇଥିବା କ୍ଷତି।",
        "1 ଫେବୃଆରୀ 2018 ପୂର୍ବରୁ କିଣିଥିବା ୟୁନିଟ୍ (31 ଜାନୁଆରୀ 2018 ମୂଲ୍ୟ ନିୟମ), ଏବଂ 1 ଏପ୍ରିଲ 2023 ପୂର୍ବରୁ କିଣିଥିବା, ଦୀର୍ଘକାଳୀନ ରଖିଥିବା "
        "ଡେଟ୍ ୟୁନିଟ୍: ଏଗୁଡ଼ିକ ପାଇଁ ଇଂରାଜୀ ପୃଷ୍ଠାର ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ ଟିକସ କାଲକୁଲେଟର ଦେଖନ୍ତୁ।",
        "TDS: ବାସିନ୍ଦାଙ୍କ ବିକ୍ରିରେ ଫଣ୍ଡ ହାଉସ୍ ଟିକସ କାଟେ ନାହିଁ; ଅଣବାସିନ୍ଦା (non-resident)ଙ୍କ ବିକ୍ରିରେ ଉତ୍ସରେ ଟିକସ କଟେ।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: ସୁଧ ପ୍ରତି ମାସ ଆପଣ ଲେଖିଥିବା ହାରରେ ଯୋଡ଼ାଯାଏ ଏବଂ ପ୍ରତି ବର୍ଷ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଟିକସଯୋଗ୍ୟ; TDS ସାମିଲ ନାହିଁ।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "ଆପଣଙ୍କ ନିବେଶ", "Amount you invested": "ଆପଣ କେତେ ନିବେଶ କଲେ",
    "The total you put in, in rupees": "ଆପଣ ନିବେଶ କରିଥିବା ମୋଟ ରାଶି, ଟଙ୍କାରେ",
    "How you put it in": "କିପରି ନିବେଶ କଲେ", "All at once": "ଏକାଥରକେ", "Monthly SIP": "ପ୍ରତି ମାସ SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP ରେ ରାଶି ପ୍ରତି ମାସର ସମାନ କିସ୍ତିରେ ବଣ୍ଟା ହୁଏ",
    "Invested on": "ନିବେଶ ତାରିଖ", "For a SIP, the date of the first instalment": "SIP ପାଇଁ, ପ୍ରଥମ କିସ୍ତିର ତାରିଖ",
    "SIP instalments": "SIP କିସ୍ତି", "Only for a SIP: how many months it ran (1 to 120)": "କେବଳ SIP ପାଇଁ: କେତେ ମାସ ଚାଲିଲା (1 ରୁ 120)",
    "Type of fund": "ଫଣ୍ଡର ପ୍ରକାର",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "ଫଣ୍ଡର ଫ୍ୟାକ୍ଟସିଟ୍ ଦେଖନ୍ତୁ: ଆଇନ ଫଣ୍ଡର ନାମରୁ ନୁହେଁ, ସେଥିରେ ରଖାଯାଇଥିବା ଜିନିଷରୁ ଚାଲେ",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ଇକ୍ୱିଟି-ଭିତ୍ତିକ ଫଣ୍ଡ: 65% ବା ଅଧିକ ଭାରତୀୟ ସେୟାରରେ (ଇକ୍ୱିଟି, ଇଣ୍ଡେକ୍ସ, ଆଗ୍ରେସିଭ୍ ହାଇବ୍ରିଡ୍)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ଡେଟ୍ ଫଣ୍ଡ: 65% ରୁ ଅଧିକ ଡେଟ୍ ଓ ମନି ମାର୍କେଟରେ (ନିର୍ଦ୍ଦିଷ୍ଟ ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "ଅନ୍ୟ ହାଇବ୍ରିଡ୍: 65% ରୁ କମ୍ ଭାରତୀୟ ସେୟାରରେ ଓ 65% ରୁ ଅଧିକ ଡେଟରେ ନୁହେଁ",
    "The withdrawals": "ଉଠାଣ", "First withdrawal on": "ପ୍ରଥମ ଉଠାଣ ତାରିଖ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "ତା’ପରେ ପ୍ରତି ମାସ ସେହି ଦିନ ଉଠାଣ ହୁଏ। ଖାଲି ଛାଡ଼ିଲେ ପରବର୍ତ୍ତୀ ମାସର 1 ତାରିଖ।",
    "Monthly withdrawal": "ପ୍ରତି ମାସର ଉଠାଣ", "₹ taken out each month": "ପ୍ରତି ମାସ ଉଠାଯାଇଥିବା ₹",
    "For how many years": "କେତେ ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ", "Up to 40": "40 ପର୍ଯ୍ୟନ୍ତ",
    "Assumed return a year, %": "ଅନୁମାନିତ ବାର୍ଷିକ ରିଟର୍ନ, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "ଏହା ଅନୁମାନ, ଭବିଷ୍ୟବାଣୀ ନୁହେଁ: ଫଣ୍ଡର ମୂଲ୍ୟ କମେ ବଢ଼େ। 0 ଚାଲିପାରେ; 50 ରୁ ଅଧିକ 50 ହିଁ ଧରାଯାଏ।",
    "Compare with a fixed deposit": "ସ୍ଥାୟୀ ଜମା (FD) ସହ ତୁଳନା କରନ୍ତୁ", "FD interest rate, % a year": "FD ର ସୁଧ ହାର, % ବାର୍ଷିକ",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "ପ୍ରଥମ ଉଠାଣ ତାରିଖରେ ଫଣ୍ଡର ମୂଲ୍ୟ FD ରେ, ପ୍ରତି ମାସ ସେତିକି ଉଠାଣ ସହ",
    "Your SWP, year by year": "ଆପଣଙ୍କ SWP, ବର୍ଷ ପରେ ବର୍ଷ",
    "Tax on a one-off redemption": "ଥରକର ବିକ୍ରି (redemption) ଉପରେ ଟିକସ",
    "FD, debt fund or arbitrage fund after tax": "ଟିକସ ପରେ FD, ଡେଟ୍ ଫଣ୍ଡ ବା ଆର୍ବିଟ୍ରେଜ୍ ଫଣ୍ଡ",
    "Advance tax on the gains": "ଲାଭ ଉପରେ ଅଗ୍ରିମ ଟିକସ",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "ନିବେଶ ରାଶି ଲେଖନ୍ତୁ।",
    "Add the date you invested (for a SIP, the first instalment).": "ନିବେଶ ତାରିଖ ଲେଖନ୍ତୁ (SIP ପାଇଁ, ପ୍ରଥମ କିସ୍ତିର)।",
    "Enter the monthly withdrawal.": "ପ୍ରତି ମାସର ଉଠାଣ ଲେଖନ୍ତୁ।",
    "Enter for how many years you will withdraw.": "କେତେ ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ ଉଠାଣ କରିବେ, ତାହା ଲେଖନ୍ତୁ।",
    "Enter how many monthly SIP instalments you made.": "SIP ର କେତେ ମାସିକ କିସ୍ତି ଦେଲେ, ତାହା ଲେଖନ୍ତୁ।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 ଫେବୃଆରୀ 2018 ପୂର୍ବର କିଣା ଏଠାରେ ସାମିଲ ନାହିଁ: ସେଗୁଡ଼ିକରେ 31 ଜାନୁଆରୀ 2018 ମୂଲ୍ୟ ନିୟମ ଲାଗେ। ସେହି ୟୁନିଟ୍ ପାଇଁ ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ "
        "ଟିକସ କାଲକୁଲେଟର ବ୍ୟବହାର କରନ୍ତୁ।",
    "The first withdrawal must come after the date you invested.": "ପ୍ରଥମ ଉଠାଣ ନିବେଶ ତାରିଖ ପରେ ହେବା ଦରକାର।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "ପ୍ରଥମ ଉଠାଣ 23 ଜୁଲାଇ 2024 ପୂର୍ବରୁ, ଯେତେବେଳେ ପୁଞ୍ଜିଗତ ଲାଭର ଆଜିର ହାର ଆରମ୍ଭ ହେଲା। ଏହି କାଲକୁଲେଟର ସେହି ତାରିଖରୁ ହୋଇଥିବା ଉଠାଣ ପାଇଁ।",
    "<em>No tax</em> on these withdrawals": "ଏହି ଉଠାଣରେ <em>କୌଣସି ଟିକସ ନାହିଁ</em>",
    "No tax on these withdrawals": "ଏହି ଉଠାଣରେ କୌଣସି ଟିକସ ନାହିଁ",
    "SWP from the fund: tax": "ଫଣ୍ଡରୁ SWP: ଟିକସ", "Taken out": "ଉଠାଗଲା", "Left at the end": "ଶେଷରେ ବାକି",
    "Tax on interest": "ସୁଧ ଉପରେ ଟିକସ",
    "Withdrawals made": "କେତେ ଥର ଉଠାଣ ହେଲା", "Total withdrawn": "ମୋଟ ଉଠାଣ", "Of which your money back": "ଏଥିରେ ଆପଣଙ୍କ ନିଜ ଟଙ୍କା ଫେରସ୍ତ",
    "Of which gain": "ଏଥିରେ ଲାଭ", "Short-term gains, all years": "ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ, ସମସ୍ତ ବର୍ଷ", "Long-term gains, all years": "ଦୀର୍ଘକାଳୀନ ଲାଭ, ସମସ୍ତ ବର୍ଷ",
    "Tax, all years": "ଟିକସ, ସମସ୍ତ ବର୍ଷ", "In hand after tax": "ଟିକସ ପରେ ହାତକୁ", "Left in the fund at the end": "ଶେଷରେ ଫଣ୍ଡରେ ବାକି",
    "Withdrawn": "ଉଠାଗଲା", "Your money back": "ଆପଣଙ୍କ ଟଙ୍କା ଫେରସ୍ତ", "Short-term gain": "ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ", "Long-term gain": "ଦୀର୍ଘକାଳୀନ ଲାଭ",
    "FD: tax on interest": "FD: ସୁଧ ଉପରେ ଟିକସ",
    "NAV path": "NAV ର ଗତି", "Units bought": "କିଣାଯାଇଥିବା ୟୁନିଟ୍", "Value on the first withdrawal date": "ପ୍ରଥମ ଉଠାଣ ତାରିଖରେ ମୂଲ୍ୟ",
    "Withdrawals": "ଉଠାଣ", "Less your money back": "ବିୟୋଗ: ଆପଣଙ୍କ ଟଙ୍କା ଫେରସ୍ତ", "What the units sold cost": "ବିକାଯାଇଥିବା ୟୁନିଟର ଖର୍ଚ୍ଚ",
    "Gains": "ଲାଭ",
    "Extra tax on these gains on top of your other income, cess included": "ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ ଉପରେ ଏହି ଲାଭରେ ଅତିରିକ୍ତ ଟିକସ, ସେସ୍ (cess) ସହ",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% ରିଟର୍ନରେ କୌଣସି ଲାଭ ନାହିଁ: ପ୍ରତ୍ୟେକ ଉଠାଣ ଆପଣଙ୍କ ନିଜ ଟଙ୍କା ଯାହା ଫେରୁଛି, ତେଣୁ କୌଣସି ଟିକସ ନାହିଁ।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 ଏପ୍ରିଲ 2023 ରୁ କିଣିଥିବା ଡେଟ୍ ଫଣ୍ଡ ୟୁନିଟ୍</b> ଉପରେ, ଯେତେ ଦିନ ରଖନ୍ତୁ, ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଲାଗେ (ଆୟକର ଅଧିନିୟମ, 2025 ର ଧାରା 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat ରୁ: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "ଆପଣଙ୍କ ଉଠାଣ ଉପରେ ଟିକସ: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "ଆପଣ $2 ଥରରେ ମୋଟ $1 ଉଠାନ୍ତି; ଏଥିରେ $3 ଆପଣଙ୍କ ନିଜ ଟଙ୍କା ଫେରସ୍ତ ଓ $4 ଲାଭ।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "ଟିକସ ଆପଣ ଉଠାଇଥିବା ରାଶିର $1।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 ଉଠାଣ ସହ ଟଙ୍କା ଶେଷ ହୋଇଯାଏ।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 ର ଶେଷ ଉଠାଣ ପରେ ଫଣ୍ଡରେ ପାଖାପାଖି $2 ବାକି ରହେ।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 ମାସ)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 ମାସ)"),
    (r"^FD at " + RATE + r": tax$", "$1 ରେ FD: ଟିକସ"),
    (r"^(\d+) \(money runs out\)$", "$1 (ଟଙ୍କା ଶେଷ)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 ଥର ଉଠାଣରେ 12 ମାସ ବା କମ୍ ରଖିଥିବା ୟୁନିଟ୍ ବିକାଯାଏ</b>, ଯାହା ଉପରେ $2 ଟିକସ ଲାଗେ। 12 ମାସରୁ ଅଧିକ ରଖିଥିବା ୟୁନିଟ୍ ଦୀର୍ଘକାଳୀନ।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 ଥର ଉଠାଣରେ 24 ମାସ ବା କମ୍ ରଖିଥିବା ୟୁନିଟ୍ ବିକାଯାଏ</b>, ଯାହା ଉପରେ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଲାଗେ। ଅଧିକ ସମୟ ରଖିଲେ ଲାଭ ଉପରେ $2 ଟିକସ।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ଇକ୍ୱିଟି ଫଣ୍ଡ ଓ ତାଲିକାଭୁକ୍ତ ସେୟାରରେ ଦୀର୍ଘକାଳୀନ ଲାଭ, ମିଶାଇ, ବର୍ଷକୁ $1 ପର୍ଯ୍ୟନ୍ତ ଟିକସମୁକ୍ତ। ସେହି ବର୍ଷ ବିକିଥିବା ସେୟାର ବା ଅନ୍ୟ ଫଣ୍ଡର ଲାଭ ବି ଏହି ସୀମାରେ ଗଣାଯାଏ।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>ଏଠାରେ FD ଉପରେ ଟିକସ କମ୍।</b> FD ସୁଧ ସ୍ଲାବ୍ ହାରରେ ଟିକସଯୋଗ୍ୟ, ଯେଉଁଠି ମୂଳ ଛାଡ଼ ଓ ରିହାତି (rebate; ଧାରା 156, ପୂର୍ବରୁ 87A) ତାହାକୁ ଶେଷ କରିପାରେ; "
     "ନୂଆ ବ୍ୟବସ୍ଥାରେ ରିହାତି କେବଳ ସ୍ଲାବ୍ ହାରର ଟିକସ ପର୍ଯ୍ୟନ୍ତ (ଧାରା 156(3)), ତେଣୁ ଏହା $1 ଓ $2 ଲାଭର ଟିକସ ଉପରେ ଲାଗେ ନାହିଁ।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "ଉଠାଣ $1 ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ ଗଣାଯାଇଛି, ଯେତିକି ଏହି କାଲକୁଲେଟର ଗଣେ।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "ବର୍ଷକୁ $1% ରୁ ଅଧିକ ରିଟର୍ନ ବାସ୍ତବ ନୁହେଁ; $2% ନିଆଯାଇଛି।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 କିସ୍ତି ପର୍ଯ୍ୟନ୍ତ SIP ଗଣାଯାଏ; $2 ନିଆଯାଇଛି।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "ପ୍ରଥମ ଉଠାଣ ତାରିଖ ଦିଆଯାଇନାହିଁ: $1 ନିଆଯାଇଛି।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "ପ୍ରଥମ ଉଠାଣ SIP ର ଶେଷ କିସ୍ତି ($1) ପରେ ହେବା ଦରକାର।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 ରେ ୟୁନିଟ୍ ପିଛା $1 ରୁ ଆରମ୍ଭ, ଦୈନିକ ହିସାବରେ ବର୍ଷକୁ $3 ବଢ଼େ"),
    (r"^All on " + _SD + r"$", "ସବୁ $1 ରେ"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 ର $1 କିସ୍ତି, $3 ରୁ ପ୍ରତି ମାସ ଗୋଟିଏ"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 ଉଠାଣ, ପ୍ରତ୍ୟେକ $2 ପର୍ଯ୍ୟନ୍ତ, ସବୁଠାରୁ ପୁରୁଣା ୟୁନିଟ୍ ପ୍ରଥମେ ବିକାଗଲା"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "ସ୍ୱଳ୍ପକାଳୀନ $1, ଦୀର୍ଘକାଳୀନ $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 ର ଟିକସ"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 ର ସ୍ଲାବ୍ ଓ ହାରରୁ। ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ ଉପରେ ଏହି ଲାଭରେ ଅତିରିକ୍ତ ଟିକସ, ସେସ୍ (cess) ସହ"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "ରିଟର୍ନ ଆପଣଙ୍କ ଅନୁମାନ: ପ୍ରକୃତ ଫଣ୍ଡର NAV ପ୍ରତିଦିନ ବଦଳେ, ତେଣୁ ଲାଭ ଓ ଟିକସ ଅଲଗା ହେବ। $1 ପରର ବର୍ଷ $2 ର ସ୍ଲାବ୍ ଓ ହାରରେ ଗଣାଯାଇଛି, "
     "ଏବଂ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ ପ୍ରତି ବର୍ଷ ସମାନ ଧରାଯାଇଛି।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "ମୋ SWP: $1 ଉଠାଇଲି, 1 ଟିକସ ବର୍ଷରେ $2 ଟିକସ।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "ମୋ SWP: $1 ଉଠାଇଲି, $3 ଟିକସ ବର୍ଷରେ $2 ଟିକସ।"),
]
