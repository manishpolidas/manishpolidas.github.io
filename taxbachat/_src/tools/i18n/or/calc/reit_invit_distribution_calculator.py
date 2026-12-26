"""Odia page or/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT ଓ InvIT ପେଆଉଟରେ ଟିକସ',
    title='REIT ଓ InvIT ପେଆଉଟ୍ ଟିକସ କାଲକୁଲେଟର: ଟିକସଯୋଗ୍ୟ, ଛାଡ଼ପ୍ରାପ୍ତ ଅଂଶ ଓ ନୂଆ ଖର୍ଚ୍ଚ, ଓଡ଼ିଆରେ' + " | " + C.SITE_NAME,
    desc="REIT ବା InvIT ପେଆଉଟକୁ ସୁଧ, ଡିଭିଡେଣ୍ଡ, ଭଡ଼ା ଓ ଫେରସ୍ତରେ ଭାଗ କରନ୍ତୁ: କେଉଁଥିରେ ଟିକସ, କ'ଣ ଛାଡ଼ପ୍ରାପ୍ତ, TDS ଓ ପ୍ରତି ୟୁନିଟର ନୂଆ ଖର୍ଚ୍ଚ ଦେଖନ୍ତୁ।",
    blurb='REIT ବା InvIT ପେଆଉଟ୍ ଭାଗ କରନ୍ତୁ: ଟିକସଯୋଗ୍ୟ ଅଂଶ, ଛାଡ଼ପ୍ରାପ୍ତ ଅଂଶ, TDS ଓ ପ୍ରତି ୟୁନିଟର ନୂଆ ଖର୍ଚ୍ଚ।',
    h1='REIT ଓ InvIT ପେଆଉଟ୍: କେଉଁଥିରେ ଟିକସ ଲାଗେ ଆଉ କେଉଁଥିରେ ନାହିଁ',
    lede='REIT ବା InvIT ଆପଣଙ୍କୁ ଭାଗ ଭାଗ କରି ଟଙ୍କା ଦିଏ: ସୁଧ, ଡିଭିଡେଣ୍ଡ, ଭଡ଼ା ଓ ଋଣ ଫେରସ୍ତ। ପ୍ରତିଟି ଭାଗ ଟ୍ରଷ୍ଟରେ ଯେଉଁ ପ୍ରକୃତିର ଥିଲା ତାହା ହିଁ ରଖେ, ତେଣୁ କିଛିରେ ଟିକସ ଲାଗେ ଆଉ କିଛିରେ ନାହିଁ। ଟ୍ରଷ୍ଟର ଷ୍ଟେଟମେଣ୍ଟରୁ ଭାଗଗୁଡ଼ିକ ଲେଖନ୍ତୁ ଓ ଟିକସଯୋଗ୍ୟ ଓ ଛାଡ଼ପ୍ରାପ୍ତ ରାଶି, TDS, ଅତିରିକ୍ତ ଟିକସ ଓ ପ୍ରତି ୟୁନିଟର ନୂଆ ଖର୍ଚ୍ଚ ଦେଖନ୍ତୁ।',
    small='ପ୍ରତିଟି ଭାଗ ଟ୍ରଷ୍ଟରେ ଯେଉଁ ପ୍ରକୃତିର ଥିଲା ତାହା ହିଁ ରଖେ (ଆୟକର ଆଇନ, 2025ର ଧାରା 223(1))। ଟିକସଯୋଗ୍ୟ ଭାଗଗୁଡ଼ିକ ଅନ୍ୟ ଉତ୍ସରୁ ଆୟ, ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ; ଅତିରିକ୍ତ ଟିକସ ହେଉଛି ସେଗୁଡ଼ିକ ସହ ଓ ବିନା ବର୍ଷର ଟିକସର ତଫାତ, ସେସ୍ ସହ। ବାସିନ୍ଦାଙ୍କ ପାଇଁ, 2026-27 ହାରରେ।' + " " + SHORT,
    secs=[
        ('ହିସାବ କିପରି ହୁଏ', [
            'ପେଆଉଟର ପ୍ରତିଟି ଭାଗ ଟ୍ରଷ୍ଟରେ ଯେଉଁ ପ୍ରକୃତିର ଥିଲା ତାହା ହିଁ ରଖେ (ଆୟକର ଆଇନ, 2025ର ଧାରା 223(1))। ଟ୍ରଷ୍ଟ ତାର ପ୍ରକଳ୍ପ କମ୍ପାନୀଗୁଡ଼ିକଠାରୁ ପାଇଥିବା ସୁଧ, REIT ସିଧାସଳଖ ନିଜ ସମ୍ପତ୍ତିରୁ ପାଉଥିବା ଭଡ଼ା, ଓ ଧାରା 200ର କମ୍ ହାର ବାଛିଥିବା କମ୍ପାନୀର ଡିଭିଡେଣ୍ଡ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଟିକସଯୋଗ୍ୟ। ବାକି ଛାଡ଼ପ୍ରାପ୍ତ (Schedule V, Sl. 5)।',
            'ଋଣ ବା ପୁଞ୍ଜି ଫେରସ୍ତ ପ୍ରଥମେ ଆୟ ନୁହେଁ: ତାହା ପ୍ରତି ୟୁନିଟରେ ଆପଣଙ୍କ ଖର୍ଚ୍ଚରୁ କଟେ (ଧାରା 72(4))। ଜାରି ହେବା ପରଠାରୁ ଗୋଟିଏ ୟୁନିଟରେ ଫେରସ୍ତ ତାର ଇସ୍ୟୁ ଦର ପାର କଲେ, ଉପର ଅଂଶ ଟିକସଯୋଗ୍ୟ: ଧାରା 92(2)(k)ର ନିର୍ଦ୍ଦିଷ୍ଟ ରାଶି A − B − C।',
            'ଟ୍ରଷ୍ଟ ବାସିନ୍ଦାଙ୍କ ସୁଧ, ଭଡ଼ା ଓ ଟିକସଯୋଗ୍ୟ ଡିଭିଡେଣ୍ଡରେ {T}% TDS କାଟେ (ଧାରା 393(1), Table Sl. 4(ii))। ଅତିରିକ୍ତ ଟିକସ ହେଉଛି ଟିକସଯୋଗ୍ୟ ଭାଗ ସହ ଓ ବିନା ବର୍ଷର ଆପଣଙ୍କ ଟିକସର ତଫାତ।'.format(**_F),
        ]),
        ('ଏସବୁ ଯାଞ୍ଚ କରନ୍ତୁ', [
            'ଟ୍ରଷ୍ଟର ଷ୍ଟେଟମେଣ୍ଟ (Form 77) ବା ଆପଣଙ୍କ AIS ର ଭାଗ ବ୍ୟବହାର କରନ୍ତୁ; ଏହି ପୃଷ୍ଠା ତାହା ଉପରେ କେବଳ ନିୟମ ଲାଗୁ କରେ। ଜାରି ପରଠାରୁ ପ୍ରତି ୟୁନିଟରେ ଫେରସ୍ତ ଜଣା ନଥିଲେ ଟ୍ରଷ୍ଟକୁ ପଚାରନ୍ତୁ।',
            "ଯେଉଁ ଫେରସ୍ତରେ ଟିକସ ଲାଗିନାହିଁ ତାହା ଆପଣଙ୍କ ଖର୍ଚ୍ଚଠାରୁ ଅଧିକ ହେଲେ ଏହି ପୃଷ୍ଠା ଶୂନ ଦେଖାଏ; ବାକିର କ'ଣ ହୁଏ ଏଠାରେ ସ୍ଥିର ହୋଇନାହିଁ। ଏହି ପୃଷ୍ଠା ବାସିନ୍ଦାଙ୍କ ପାଇଁ; ଅଣବାସିନ୍ଦାଙ୍କ ପାଇଁ ଅନ୍ୟ ହାର।",
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'ଏହି ବର୍ଷର ପେଆଉଟ୍, ଆପଣଙ୍କ ସବୁ ୟୁନିଟ୍ ପାଇଁ',
    'Interest':
        'ସୁଧ',
    'From the trust’s statement (Form 77) or your AIS':
        'ଟ୍ରଷ୍ଟର ଷ୍ଟେଟମେଣ୍ଟ (Form 77) ବା ଆପଣଙ୍କ AIS ରୁ',
    'Dividend':
        'ଡିଭିଡେଣ୍ଡ (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ଡିଭିଡେଣ୍ଡ ଦେଉଥିବା କମ୍ପାନୀ ଧାରା 200ର କମ୍ ଟିକସ ହାର ବାଛିଛି କି?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ଡିଭିଡେଣ୍ଡ ଟିକସଯୋଗ୍ୟ କି ଛାଡ଼ପ୍ରାପ୍ତ, ତାହା ଟ୍ରଷ୍ଟର ଷ୍ଟେଟମେଣ୍ଟରେ ଲେଖାଥାଏ',
    'Rent':
        'ଭଡ଼ା',
    'REIT only: rent from property the trust owns directly':
        'କେବଳ REIT: ଟ୍ରଷ୍ଟର ସିଧାସଳଖ ନିଜ ସମ୍ପତ୍ତିର ଭଡ଼ା',
    'Other income, exempt':
        'ଅନ୍ୟ ଆୟ, ଛାଡ଼ପ୍ରାପ୍ତ',
    'Income the trust has already paid tax on':
        'ଯେଉଁ ଆୟରେ ଟ୍ରଷ୍ଟ ଆଗରୁ ଟିକସ ଦେଇସାରିଛି',
    'Repayment of debt or capital':
        'ଋଣ ବା ପୁଞ୍ଜି ଫେରସ୍ତ',
    'Also called return of capital or capital reduction':
        'ଏହାକୁ ପୁଞ୍ଜି ଫେରସ୍ତ (return of capital) ବା ପୁଞ୍ଜି ହ୍ରାସ ବି କୁହାଯାଏ',
    'Your units':
        'ଆପଣଙ୍କ ୟୁନିଟ୍',
    'Number of units':
        'ୟୁନିଟ୍ ସଂଖ୍ୟା',
    'Issue price per unit':
        'ପ୍ରତି ୟୁନିଟର ଇସ୍ୟୁ ଦର',
    'The price at which the trust first issued the unit (in the offer document)':
        'ଯେଉଁ ଦରରେ ଟ୍ରଷ୍ଟ ପ୍ରଥମେ ୟୁନିଟ୍ ଜାରି କରିଥିଲା (ଅଫର ଦଲିଲରେ)',
    'Repaid per unit in earlier years':
        'ପୂର୍ବ ବର୍ଷଗୁଡ଼ିକରେ ପ୍ରତି ୟୁନିଟରେ ଫେରସ୍ତ',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'ୟୁନିଟ୍ ଜାରି ହେବା ପରଠାରୁ ପ୍ରତି ୟୁନିଟରେ ଋଣ ବା ପୁଞ୍ଜି ଫେରସ୍ତ, ଆପଣଙ୍କୁ ବା ପୂର୍ବ ଧାରକମାନଙ୍କୁ',
    'Taxed per unit in earlier years':
        'ପୂର୍ବ ବର୍ଷଗୁଡ଼ିକରେ ପ୍ରତି ୟୁନିଟରେ ଟିକସ ଲାଗିଥିବା ରାଶି',
    'Specified sum on each unit already taxed in an earlier year':
        'ପ୍ରତି ୟୁନିଟର ନିର୍ଦ୍ଦିଷ୍ଟ ରାଶି (specified sum) ଯାହା ଉପରେ ପୂର୍ବ ବର୍ଷରେ ଟିକସ ଲାଗିସାରିଛି',
    'Your cost per unit now':
        'ବର୍ତ୍ତମାନ ପ୍ରତି ୟୁନିଟରେ ଆପଣଙ୍କ ଖର୍ଚ୍ଚ',
    'What you paid, less repayments already taken off it':
        'ଆପଣ ଯାହା ଦେଇଥିଲେ, ଆଗରୁ କଟିଥିବା ଫେରସ୍ତ ବାଦ୍ ଦେଇ',
    'Your other income':
        'ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ',
    'Other income for the year, after deductions':
        'ବର୍ଷର ଅନ୍ୟ ଆୟ, ଛାଡ଼ ପରେ',
    'Salary after the standard deduction, interest and the rest':
        'ଷ୍ଟାଣ୍ଡାର୍ଡ ଡିଡକ୍ସନ ପରର ଦରମା, ସୁଧ ଓ ବାକି',
    'Your payout, part by part':
        'ଆପଣଙ୍କ ପେଆଉଟ୍, ଭାଗ ଭାଗ କରି',
    'Enter the parts of your payout from the trust’s statement.':
        'ଟ୍ରଷ୍ଟର ଷ୍ଟେଟମେଣ୍ଟରୁ ଆପଣଙ୍କ ପେଆଉଟର ଭାଗଗୁଡ଼ିକ ଲେଖନ୍ତୁ।',
    'Tax on dividends from companies':
        'କମ୍ପାନୀର ଡିଭିଡେଣ୍ଡ ଉପରେ ଟିକସ',
    'Short-term or long-term gain when you sell':
        'ବିକ୍ରି ବେଳେ ଲାଭ ସ୍ୱଳ୍ପକାଳୀନ କି ଦୀର୍ଘକାଳୀନ',
    'The rules did not load. Reload the page.':
        'ନିୟମଗୁଡ଼ିକ ଲୋଡ୍ ହେଲା ନାହିଁ। ପୃଷ୍ଠାଟି ପୁଣି ଖୋଲନ୍ତୁ।',
    'The amount can’t be below zero.':
        'ରାଶି ଶୂନରୁ କମ୍ ହୋଇପାରିବ ନାହିଁ।',
    'Enter the number of units you hold.':
        'ଆପଣଙ୍କ ପାଖରେ କେତେ ୟୁନିଟ୍ ଅଛି ଲେଖନ୍ତୁ।',
    'Enter the issue price per unit.':
        'ପ୍ରତି ୟୁନିଟର ଇସ୍ୟୁ ଦର ଲେଖନ୍ତୁ।',
    'Dividend, taxable':
        'ଡିଭିଡେଣ୍ଡ, ଟିକସଯୋଗ୍ୟ',
    'Dividend, exempt':
        'ଡିଭିଡେଣ୍ଡ, ଛାଡ଼ପ୍ରାପ୍ତ',
    'Repayment taxed as specified sum':
        'ନିର୍ଦ୍ଦିଷ୍ଟ ରାଶି (specified sum) ଭାବେ ଟିକସଯୋଗ୍ୟ ଫେରସ୍ତ',
    'Repayment that cuts your cost':
        'ଆପଣଙ୍କ ଖର୍ଚ୍ଚ କମାଉଥିବା ଫେରସ୍ତ',
    'Taxable in your hands':
        'ଆପଣଙ୍କ ହାତରେ ଟିକସଯୋଗ୍ୟ',
    'Exempt':
        'ଛାଡ଼ପ୍ରାପ୍ତ',
    'TDS by the trust':
        'ଟ୍ରଷ୍ଟ କାଟିଥିବା TDS',
    'Extra tax, new regime':
        'ଅତିରିକ୍ତ ଟିକସ, ନୂଆ ବ୍ୟବସ୍ଥା',
    'Extra tax, old regime':
        'ଅତିରିକ୍ତ ଟିକସ, ପୁରୁଣା ବ୍ୟବସ୍ଥା',
    'Repaid per unit, earlier years and this year (A)':
        'ପ୍ରତି ୟୁନିଟରେ ଫେରସ୍ତ, ପୂର୍ବ ବର୍ଷ ଓ ଏହି ବର୍ଷ (A)',
    'Issue price per unit (B)':
        'ପ୍ରତି ୟୁନିଟର ଇସ୍ୟୁ ଦର (B)',
    'Taxed per unit in earlier years (C)':
        'ପୂର୍ବ ବର୍ଷଗୁଡ଼ିକରେ ପ୍ରତି ୟୁନିଟରେ ଟିକସ ଲାଗିଥିବା ରାଶି (C)',
    'Specified sum per unit (A − B − C)':
        'ପ୍ରତି ୟୁନିଟର ନିର୍ଦ୍ଦିଷ୍ଟ ରାଶି (A − B − C)',
    'Cost per unit, before':
        'ପ୍ରତି ୟୁନିଟର ଖର୍ଚ୍ଚ, ଆଗରୁ',
    'Cost per unit, after':
        'ପ୍ରତି ୟୁନିଟର ଖର୍ଚ୍ଚ, ପରେ',
    'Tax for the year':
        'ବର୍ଷର ଟିକସ',
    'Without the payout':
        'ପେଆଉଟ୍ ବିନା',
    'With the payout':
        'ପେଆଉଟ୍ ସହ',
    'Extra tax':
        'ଅତିରିକ୍ତ ଟିକସ',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        "ଯେଉଁ ଫେରସ୍ତରେ ଟିକସ ଲାଗିନାହିଁ ତାହା ଆପଣଙ୍କ ଖର୍ଚ୍ଚଠାରୁ ଅଧିକ, ତେଣୁ ନୂଆ ଖର୍ଚ୍ଚ ଶୂନ ଦେଖାଯାଇଛି। ବାକିର କ'ଣ ହୁଏ, ତାହା ଏହି ସାଇଟରେ ସ୍ଥିର ହୋଇନାହିଁ।",
    'Enter your cost per unit to see the new cost.':
        'ନୂଆ ଖର୍ଚ୍ଚ ଦେଖିବାକୁ ପ୍ରତି ୟୁନିଟରେ ଆପଣଙ୍କ ଖର୍ଚ୍ଚ ଲେଖନ୍ତୁ।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'କମ୍ପାନୀ ଧାରା 200 ବାଛିନଥିବାରୁ ଡିଭିଡେଣ୍ଡ ଛାଡ଼ପ୍ରାପ୍ତ। ଏଥିରେ TDS କଟାଯାଏ ନାହିଁ।',
    'The dividend is taxed because the company chose section 200.':
        'କମ୍ପାନୀ ଧାରା 200 ବାଛିଥିବାରୁ ଡିଭିଡେଣ୍ଡରେ ଟିକସ ଲାଗେ।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'ପ୍ରତି ୟୁନିଟରେ ଫେରସ୍ତ ଏବେ ବି ତାର ଇସ୍ୟୁ ଦର ଭିତରେ, ତେଣୁ ଏହି ବର୍ଷର ଫେରସ୍ତରେ ଟିକସ ନାହିଁ। ବଦଳରେ ତାହା ଆପଣଙ୍କ ଖର୍ଚ୍ଚରୁ କଟେ।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'ପ୍ରତି ୟୁନିଟରେ ଫେରସ୍ତ ତାର ଇସ୍ୟୁ ଦର ପାର ହୋଇଗଲାଣି। ତା ଉପରର ଅଂଶ ଅନ୍ୟ ଉତ୍ସରୁ ଆୟ ଭାବେ ଟିକସଯୋଗ୍ୟ (ଧାରା 92(2)(k)); ଆଇନର TDS ସାରଣୀରେ ଏହାର କୌଣସି ଧାଡ଼ି ନାହିଁ।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'ଆପଣଙ୍କ ହାତରେ ଟିକସଯୋଗ୍ୟ: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'ଛାଡ଼ପ୍ରାପ୍ତ: $1। ଆପଣଙ୍କ ଖର୍ଚ୍ଚ କମେ: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'ଛାଡ଼ପ୍ରାପ୍ତ: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'ସୁଧ, ଭଡ଼ା ଓ ଟିକସଯୋଗ୍ୟ ଡିଭିଡେଣ୍ଡରେ $1 TDS (ଧାରା 393(1), Table Sl. 4(ii)), ବାସିନ୍ଦାଙ୍କ ପାଇଁ। ଆପଣଙ୍କ ରିଟର୍ନରେ ଏହା ଦାବି କରନ୍ତୁ।'),
]
