"""Odia page or/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='ବଣ୍ଡ ଓ ଡିବେଞ୍ଚର ଟିକସ କାଲକୁଲେଟର',
    title='ବଣ୍ଡ ଓ ଡିବେଞ୍ଚର ଟିକସ କାଲକୁଲେଟର: ତାଲିକାଭୁକ୍ତ, ତାଲିକାଭୁକ୍ତ ନଥିବା, ମାର୍କେଟ-ଲିଙ୍କଡ୍, ଓଡ଼ିଆରେ' + " | " + C.SITE_NAME,
    desc='ବଣ୍ଡ, ଡିବେଞ୍ଚର, ମାର୍କେଟ-ଲିଙ୍କଡ୍ ଡିବେଞ୍ଚର ବା ଜିରୋ-କୁପନ୍ ବଣ୍ଡ ବିକିଲେ ବା ରିଡିମ୍ କଲେ? ଲାଭ ସ୍ୱଳ୍ପକାଳୀନ ନା ଦୀର୍ଘକାଳୀନ, ତା ଉପରେ ଓ ସୁଧ ଉପରେ କେତେ ଟିକସ ଦେଖନ୍ତୁ।',
    blurb='ତାଲିକାଭୁକ୍ତ, ତାଲିକାଭୁକ୍ତ ନଥିବା, ମାର୍କେଟ-ଲିଙ୍କଡ୍ ବା ଜିରୋ-କୁପନ୍: ସ୍ୱଳ୍ପକାଳୀନ ନା ଦୀର୍ଘକାଳୀନ, ଲାଭ ଓ ସୁଧ ଉପରେ ଟିକସ, ଏବଂ TDS।',
    h1='ବଣ୍ଡ ଓ ଡିବେଞ୍ଚର ଟିକସ କାଲକୁଲେଟର',
    lede='ଆପଣଙ୍କ ପାଖରେ କ’ଣ ଥିଲା ବାଛନ୍ତୁ, କେତେ ଦେଲେ, କେତେ ପାଇଲେ, ତାରିଖ ଓ ବର୍ଷର ସୁଧ ଲେଖନ୍ତୁ। ଲାଭ ସ୍ୱଳ୍ପକାଳୀନ ନା ଦୀର୍ଘକାଳୀନ, ପ୍ରତି ବ୍ୟବସ୍ଥାରେ ତା ଉପରେ ଓ ସୁଧ ଉପରେ ଟିକସ, ଏବଂ ସୁଧରେ TDS ଦେଖନ୍ତୁ।',
    small='ନିବେଶ ଭାବେ ବଣ୍ଡ ରଖିଥିବା ବାସିନ୍ଦା ବ୍ୟକ୍ତିଙ୍କ ପାଇଁ, {CD} ଜୁଲାଇ {CY}ରୁ ଟିକସ ବର୍ଷ {TY} ଶେଷ ପର୍ଯ୍ୟନ୍ତ ବିକ୍ରିରେ। ଟିକସ ହେଉଛି ଲାଭ ସହ ଓ ବିନା, ତା’ପରେ ସୁଧ ଯୋଡ଼ି, ବର୍ଷରେ ଆପଣଙ୍କ ଟିକସର ଫରକ, ରିବେଟ୍, ସରଚାର୍ଜ ଓ ସେସ୍ ସହିତ।'.format(**_F) + " " + SHORT,
    secs=[
        ('ହିସାବ କିପରି ହୁଏ', [
            'ଲାଭ = ଯାହା ପାଇଲେ, ସେଥିରୁ ଦେଇଥିବା ଦାମ ଓ ବିକ୍ରି ଖର୍ଚ୍ଚ ବାଦ, ଇଣ୍ଡେକ୍ସେସନ୍ ବିନା (ଧାରା 72)। ତାଲିକାଭୁକ୍ତ ବଣ୍ଡ ବା ଡିବେଞ୍ଚର, ବା ଜିରୋ-କୁପନ୍ ବଣ୍ଡ, {M} ମାସରୁ ଅଧିକ ରଖିଲେ ଦୀର୍ଘକାଳୀନ (ଧାରା 2(101)) ଏବଂ ତା ଉପରେ {R} ଟିକସ (ଧାରା 197)।'.format(**_F),
            'ମାର୍କେଟ-ଲିଙ୍କଡ୍ ଡିବେଞ୍ଚର, ଏବଂ {CD} ଜୁଲାଇ {CY}ରୁ ବିକ୍ରି, ରିଡିମ୍ ବା ମିଆଦ ପୂରଣ ହୋଇଥିବା ତାଲିକାଭୁକ୍ତ ନଥିବା ବଣ୍ଡ ବା ଡିବେଞ୍ଚର, ସବୁବେଳେ ସ୍ୱଳ୍ପକାଳୀନ (ଧାରା 76)। ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ ଆପଣଙ୍କ ଆୟରେ ଯୋଡ଼ାଯାଏ ଏବଂ ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଲାଗେ।'.format(**_F),
            'ସୁଧ ଉପରେ ଯେଉଁ ବର୍ଷ ମିଳେ ସେହି ବର୍ଷ ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଲାଗେ। ବର୍ଷରେ {X}ରୁ ଅଧିକ ହେଲେ ଦେଉଥିବା ବ୍ୟକ୍ତି {T} TDS କାଟନ୍ତି (ଧାରା 393(1)), PAN ନଥିଲେ {N}; ଏହା ଆପଣଙ୍କ ଟିକସରେ ହିଁ ଗଣାଯାଏ।'.format(**_F),
        ]),
        ('ଧ୍ୟାନ ଦିଅନ୍ତୁ', [
            'ଏଠାରେ ଜିରୋ-କୁପନ୍ ବଣ୍ଡ ମାନେ କେନ୍ଦ୍ର ସରକାର ବିଜ୍ଞପ୍ତି କରିଥିବା ବଣ୍ଡ (ଧାରା 2(112))। ଏହି ପୃଷ୍ଠା ଧାରା 76କୁ ତାଲିକାଭୁକ୍ତ ନଥିବା ଜିରୋ-କୁପନ୍ ବଣ୍ଡରେ ମଧ୍ୟ ଲାଗୁ ବୋଲି ପଢ଼େ; ଟିକସ ବିଶେଷଜ୍ଞଙ୍କୁ ପଚାରନ୍ତୁ।',
            'ଟିକସମୁକ୍ତ ବଣ୍ଡର ସୁଧ ଛାଡ଼ରେ ଅଛି: ସୁଧ ଖାଲି ରଖନ୍ତୁ। ଦୁଇ କୁପନ୍ ତାରିଖ ମଝିରେ ବିକିଥିବା ତାଲିକାଭୁକ୍ତ ବଣ୍ଡର ଦାମ କଣ୍ଟ୍ରାକ୍ଟ ନୋଟ୍ ଅନୁଯାୟୀ ଲେଖନ୍ତୁ; ଦାମରେ ଥିବା ସୁଧର ଟିକସ ଏଠାରେ ହିସାବ ହୁଏ ନାହିଁ।',
            'କ୍ଷତି ପୁଞ୍ଜିଗତ ଲାଭରୁ ବାଦ ଦିଆଯାଇପାରେ (ଦୀର୍ଘକାଳୀନ କ୍ଷତି କେବଳ ଦୀର୍ଘକାଳୀନ ଲାଭରୁ) ଏବଂ {Y} ଟିକସ ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ ଆଗକୁ ନିଆଯାଇପାରେ। ଟିକସ ବର୍ଷ {TY} ପୂର୍ବର ବିକ୍ରିରେ ଏହି ନିୟମ ଆୟକର ଅଧିନିୟମ, 1961ରେ ଥିଲା।'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'ବଣ୍ଡ ବା ଡିବେଞ୍ଚର',
    'What you held':
        'ଆପଣଙ୍କ ପାଖରେ କ’ଣ ଥିଲା',
    'Listed bond or debenture':
        'ତାଲିକାଭୁକ୍ତ ବଣ୍ଡ ବା ଡିବେଞ୍ଚର',
    'Unlisted bond or debenture':
        'ତାଲିକାଭୁକ୍ତ ନଥିବା ବଣ୍ଡ ବା ଡିବେଞ୍ଚର',
    'Market-linked debenture':
        'ମାର୍କେଟ-ଲିଙ୍କଡ୍ ଡିବେଞ୍ଚର',
    'Zero-coupon bond, listed':
        'ଜିରୋ-କୁପନ୍ ବଣ୍ଡ, ତାଲିକାଭୁକ୍ତ',
    'Zero-coupon bond, not listed':
        'ଜିରୋ-କୁପନ୍ ବଣ୍ଡ, ତାଲିକାଭୁକ୍ତ ନୁହେଁ',
    'Date you bought it':
        'କିଣିବା ତାରିଖ',
    'The day it was allotted to you, or the day you bought it':
        'ଯେଉଁ ଦିନ ଆପଣଙ୍କୁ ଆବଣ୍ଟନ ହେଲା, ବା ଯେଉଁ ଦିନ ଆପଣ କିଣିଲେ',
    'What you paid':
        'ଆପଣ କେତେ ଦେଲେ',
    'The price, plus brokerage when you bought':
        'ଦାମ, ଏବଂ କିଣିବା ବେଳର ବ୍ରୋକରେଜ୍',
    'Date you sold it, or it was redeemed or matured':
        'ବିକ୍ରି, ରିଡିମ୍ ବା ମିଆଦ ପୂରଣର ତାରିଖ',
    'What you got':
        'ଆପଣ କେତେ ପାଇଲେ',
    'The sale price or the redemption amount, without the interest':
        'ବିକ୍ରି ଦାମ ବା ରିଡିମ୍ ରାଶି, ସୁଧ ବିନା',
    'Costs of selling':
        'ବିକ୍ରି ଖର୍ଚ୍ଚ',
    'Brokerage and charges':
        'ବ୍ରୋକରେଜ୍ ଓ ଶୁଳ୍କ',
    'Interest you got in that tax year':
        'ସେହି ଟିକସ ବର୍ଷରେ ମିଳିଥିବା ସୁଧ',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'ବର୍ଷରେ ଏହି ବଣ୍ଡ ବା ଡିବେଞ୍ଚରରେ ମିଳିଥିବା କୁପନ୍; ନ ମିଳିଲେ ଖାଲି ରଖନ୍ତୁ',
    'Tax on your bond':
        'ଆପଣଙ୍କ ବଣ୍ଡ ଉପରେ ଟିକସ',
    'Pick what you held and enter the dates and the amounts.':
        'ଆପଣଙ୍କ ପାଖରେ କ’ଣ ଥିଲା ବାଛନ୍ତୁ ଏବଂ ତାରିଖ ଓ ରାଶି ଲେଖନ୍ତୁ।',
    'TDS rates on interest and more':
        'ସୁଧ ଓ ଅନ୍ୟ ପେମେଣ୍ଟରେ TDS ହାର',
    'Short or long-term, any asset':
        'ସ୍ୱଳ୍ପକାଳୀନ ନା ଦୀର୍ଘକାଳୀନ, ଯେକୌଣସି ସମ୍ପତ୍ତିରେ',
    'Enter both dates, what you paid and what you got.':
        'ଦୁଇଟି ତାରିଖ, ଆପଣ କେତେ ଦେଲେ ଓ କେତେ ପାଇଲେ, ଲେଖନ୍ତୁ।',
    'The sale date is before the purchase date. Check both dates.':
        'ବିକ୍ରି ତାରିଖ କିଣିବା ତାରିଖ ପୂର୍ବରୁ ଅଛି। ଦୁଇଟି ତାରିଖ ଯାଞ୍ଚ କରନ୍ତୁ।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'ମାର୍କେଟ-ଲିଙ୍କଡ୍ ଡିବେଞ୍ଚରର ଲାଭ ସବୁବେଳେ ସ୍ୱଳ୍ପକାଳୀନ (ଧାରା 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ ଆପଣଙ୍କ ଆୟରେ ଯୋଡ଼ାଯାଏ ଏବଂ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଲାଗେ।',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'ଜିରୋ-କୁପନ୍ ବଣ୍ଡରେ ସୁଧ ମିଳେ ନାହିଁ: ମିଆଦ ପୂରଣରେ ମିଳୁଥିବା ପୂରା ଫରକ ପୁଞ୍ଜିଗତ ଲାଭ। କେବଳ କେନ୍ଦ୍ର ସରକାର ବିଜ୍ଞପ୍ତି କରିଥିବା ବଣ୍ଡ ଗଣାଯାଏ (ଧାରା 2(112))।',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'ଏହି ପୃଷ୍ଠା ଧାରା 76କୁ ତାଲିକାଭୁକ୍ତ ନଥିବା ଜିରୋ-କୁପନ୍ ବଣ୍ଡରେ ମଧ୍ୟ ଲାଗୁ ବୋଲି ପଢ଼େ। ଟିକସ ବିଶେଷଜ୍ଞଙ୍କୁ ପଚାରନ୍ତୁ।',
    'No gain and no loss':
        'ଲାଭ ନାହିଁ, କ୍ଷତି ନାହିଁ',
    'Long-term loss':
        'ଦୀର୍ଘକାଳୀନ କ୍ଷତି',
    'Short-term loss':
        'ସ୍ୱଳ୍ପକାଳୀନ କ୍ଷତି',
    'Gain':
        'ଲାଭ',
    'Loss':
        'କ୍ଷତି',
    'Tax on the gain, new regime':
        'ଲାଭ ଉପରେ ଟିକସ, ନୂଆ ବ୍ୟବସ୍ଥା',
    'Tax on the gain, old regime':
        'ଲାଭ ଉପରେ ଟିକସ, ପୁରୁଣା ବ୍ୟବସ୍ଥା',
    'Tax on the interest, new regime':
        'ସୁଧ ଉପରେ ଟିକସ, ନୂଆ ବ୍ୟବସ୍ଥା',
    'Tax on the interest, old regime':
        'ସୁଧ ଉପରେ ଟିକସ, ପୁରୁଣା ବ୍ୟବସ୍ଥା',
    'TDS on the interest':
        'ସୁଧରେ TDS',
    'On the gain':
        'ଲାଭ ଉପରେ',
    'On the interest':
        'ସୁଧ ଉପରେ',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'ଏହି କାଲକୁଲେଟର $1ରୁ ହୋଇଥିବା ବିକ୍ରି ପାଇଁ, ଯେତେବେଳେ ବର୍ତ୍ତମାନର ନିୟମ ଆରମ୍ଭ ହେଲା।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'ଏହି କାଲକୁଲେଟର ଟିକସ ବର୍ଷ $1 ଶେଷ ପର୍ଯ୍ୟନ୍ତ ବିକ୍ରି ପାଇଁ।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1ରୁ ବିକ୍ରି ବା ରିଡିମ୍ ହୋଇଥିବା ତାଲିକାଭୁକ୍ତ ନଥିବା ବଣ୍ଡ ବା ଡିବେଞ୍ଚର ସବୁବେଳେ ସ୍ୱଳ୍ପକାଳୀନ (ଧାରା 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 ମାସରୁ ଅଧିକ ରଖିଲେ, ତେଣୁ ଦୀର୍ଘକାଳୀନ (ଧାରା 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 ମାସ ବା କମ୍ ରଖିଲେ, ତେଣୁ ସ୍ୱଳ୍ପକାଳୀନ (ଧାରା 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'ବଣ୍ଡ ବା ଡିବେଞ୍ଚରର ଦୀର୍ଘକାଳୀନ ଲାଭରେ ଇଣ୍ଡେକ୍ସେସନ୍ ନାହିଁ; ତା ଉପରେ $1 ଟିକସ (ଧାରା 197)।'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'ସ୍ୱଳ୍ପକାଳୀନ କ୍ଷତି ଯେକୌଣସି ପୁଞ୍ଜିଗତ ଲାଭରୁ ବାଦ ଦିଆଯାଇପାରେ, ଦୀର୍ଘକାଳୀନ କ୍ଷତି କେବଳ ଦୀର୍ଘକାଳୀନ ଲାଭରୁ। ବାକି $1 ଟିକସ ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ ଆଗକୁ ନିଆଯାଇପାରେ (ଧାରା 108 ଓ 111)।'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'ଜଣେ ଦାତାଙ୍କଠାରୁ ବର୍ଷରେ ସୁଧ $2ରୁ ଅଧିକ ହେଲେ $1 TDS କଟାଯାଏ (ଧାରା 393(1)), PAN ବିନା $3। ଏହା ଆପଣଙ୍କ ଟିକସର ଅଂଶ, ଅତିରିକ୍ତ ନୁହେଁ: ରିଟର୍ନରେ କ୍ଲେମ୍ କରନ୍ତୁ।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'ଦୀର୍ଘକାଳୀନ ଲାଭ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'ଦୀର୍ଘକାଳୀନ କ୍ଷତି: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'ସ୍ୱଳ୍ପକାଳୀନ କ୍ଷତି: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ପୂର୍ବର ଟିକସ ବର୍ଷ ପାଇଁ ଏହି ନିୟମ ଆୟକର ଅଧିନିୟମ, $2 ରେ ଥିଲା।'),
]
