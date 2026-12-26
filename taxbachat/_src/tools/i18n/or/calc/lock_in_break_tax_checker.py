"""Odia page or/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='ଲକ୍-ଇନ୍ ଭାଙ୍ଗିଲେ ଟିକସ',
    title='ଆଗରୁ ବିକିଲେ ବା ବନ୍ଦ କଲେ? ଲକ୍-ଇନ୍ ଭାଙ୍ଗିଲେ ଟିକସ (Schedule XV), ଓଡ଼ିଆରେ' + " | " + C.SITE_NAME,
    desc='ଘର {H} ବର୍ଷ ଭିତରେ ବିକିଲେ, ପଲିସି ବନ୍ଦ କଲେ, SCSS ବା ଡାକଘର ଜମା ଆଗରୁ ଭାଙ୍ଗିଲେ? ପୁଣି ଯୋଡ଼ାଯାଉଥିବା କଟିହେବା, ଅତିରିକ୍ତ ଟିକସ ଓ ସୁରକ୍ଷିତ ତାରିଖ ଦେଖନ୍ତୁ।'.format(**_F),
    blurb='ଘର, ପଲିସି ବା ଜମା ଆଗରୁ ଭାଙ୍ଗିଲେ? କେତେ ପୁଣି ଟିକସରେ ଆସେ, ଅତିରିକ୍ତ ଟିକସ ଓ ସୁରକ୍ଷିତ ତାରିଖ ଦେଖନ୍ତୁ।',
    h1='ଆଗରୁ ବିକିଲେ ବା ବନ୍ଦ କଲେ? କଣ ପୁଣି ଟିକସରେ ଆସେ',
    lede='ପୁରୁଣା ବ୍ୟବସ୍ଥାର କିଛି ଟିକସ ସଞ୍ଚୟ ସର୍ତ୍ତ ସହ ଆସେ: ଘର ବହୁତ ଶୀଘ୍ର ବିକିଲେ, ପଲିସି ବନ୍ଦ କଲେ ବା ଜମା ଭାଙ୍ଗିଲେ, ନେଇଥିବା କଟିହେବା ଆୟ ହୋଇ ଫେରିଆସେ। ଆପଣ କଣ କଲେ ବାଛନ୍ତୁ, ତାରିଖ ଓ ରାଶି ଦିଅନ୍ତୁ, ଏବଂ କେତେ ପୁଣି ଯୋଡ଼ାଯାଏ, ପ୍ରତି ବ୍ୟବସ୍ଥାରେ ଅତିରିକ୍ତ ଟିକସ, ଆଉ କେଉଁ ତାରିଖରୁ ଏହା ସୁରକ୍ଷିତ ହୋଇଥାନ୍ତା ଦେଖନ୍ତୁ।',
    small='କଟିହେବା ବା ଛାଡ଼, ଆପଣ ବିକିଥିବା, ବନ୍ଦ କରିଥିବା ବା ଟଙ୍କା ଉଠାଇଥିବା ଟିକସ ବର୍ଷର ଆୟ ହୋଇ ଫେରେ (Schedule XV, ଅନୁଚ୍ଛେଦ 4 ଓ 5; ଧାରା 82 ଓ 86)। ଅତିରିକ୍ତ ଟିକସ ହେଉଛି ସେହି ବର୍ଷ ଏହି ରାଶି ସହ ଓ ବିନା ଆପଣଙ୍କ ଟିକସର ଫରକ, ରିବେଟ, ସରଚାର୍ଜ ଓ ସେସ ସମେତ।' + " " + SHORT,
    secs=[
        ('ହିସାବ କିପରି ହୁଏ', [
            'ଯାହା ଫେରେ ତାହା ସେହି ଟିକସ ବର୍ଷର ଆୟ ଯେଉଁ ବର୍ଷ ଆପଣ ବିକିଲେ, ବନ୍ଦ କଲେ ବା ଟଙ୍କା ଉଠାଇଲେ (ଆୟକର ଅଧିନିୟମ, 2025 ର Schedule XV, ଅନୁଚ୍ଛେଦ 4 ଓ 5)। ଦଖଲ ମିଳିଥିବା ଟିକସ ବର୍ଷ ଶେଷରୁ {H} ବର୍ଷ ପୂରିବା ଆଗରୁ ଘର ବିକିଲେ, ସେଥିରେ ନେଇଥିବା ଧାରା 123 (ପୁରୁଣା 80C) ର ପ୍ରତ୍ୟେକ କଟିହେବା ଫେରେ।'.format(**_F),
            'ଜୀବନ ବୀମା ପଲିସି: ଆରମ୍ଭରୁ {L} ବର୍ଷ ଭିତରେ ବନ୍ଦ (ଏକକ ପ୍ରିମିୟମ) ବା {L} ବର୍ଷର ପ୍ରିମିୟମ ଦେବା ଆଗରୁ। UTI ବା LIC Mutual Fund ର ULIP: {U} ବର୍ଷର ଅବଦାନ ଆଗରୁ। ଅନୁମୋଦିତ eligible issue ର ସେୟାର: {S} ବର୍ଷ ଭିତରେ ବିକିଲେ। SCSS ବା ପାଞ୍ଚ ବର୍ଷର ଡାକଘର ଜମା: {D} ବର୍ଷ ଆଗରୁ ଉଠାଇଥିବା ଟଙ୍କାରେ ଟିକସ, ଆଗରୁ ଟିକସ ଲାଗିଥିବା ସୁଧ ବାଦ ଦେଇ। ବୀମା କମ୍ପାନୀର ପେନସନ ଯୋଜନା (ପୁରୁଣା 80CCC): ଯାହା ମିଳେ ସବୁରେ ଟିକସ।'.format(**_F),
            'ଧାରା 82 ବା 86 ର ଛାଡ଼ରେ କିଣିଥିବା ନୂଆ ଘର {G} ବର୍ଷ ଭିତରେ ବିକିଲେ: ଛାଡ଼ ପୁଞ୍ଜି ଲାଭ ହୋଇ ଫେରେ। ଅତିରିକ୍ତ ଟିକସ ହେଉଛି ପ୍ରତି ବ୍ୟବସ୍ଥାରେ ଏହି ରାଶି ସହ ଓ ବିନା ଆପଣଙ୍କ ଟିକସର ଫରକ।'.format(**_F),
        ]),
        ('ଧ୍ୟାନ ଦିଅନ୍ତୁ', [
            'ଏହି କଟିହେବା କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ମିଳେ (ଧାରା 202(2))। ଆପଣ କେବେ କଟିହେବା ନେଇନଥିଲେ କିଛି ଫେରେ ନାହିଁ। ନୂଆ ବ୍ୟବସ୍ଥାରେ ଏହି ରାଶି ବାଦ ପଡ଼େ ବୋଲି ଅଧିନିୟମ କହେ ନାହିଁ, ତେଣୁ ଦୁଇଟି ବ୍ୟବସ୍ଥା ଦେଖାଯାଇଛି।',
            'ବୀମା କମ୍ପାନୀର ULIP, Schedule XV ରେ ଜୀବନ ବୀମା ପଲିସି, ତେଣୁ ପାଠ {L} ବର୍ଷର ନିୟମକୁ ସୂଚାଏ; ଆପଣଙ୍କ ବୀମା କମ୍ପାନୀ ବା ଟିକସ ବିଶେଷଜ୍ଞଙ୍କୁ ପଚାରନ୍ତୁ।'.format(**_F),
            'ଘର ବିକିଲେ ଗୃହ ଋଣର ସୁଧ ଫେରାଇ ନିଆଯାଏ ନାହିଁ। 2026-27 ପୂର୍ବର ଟିକସ ବର୍ଷ ପାଇଁ ଏହି ନିୟମ ଆୟକର ଅଧିନିୟମ, 1961 ରେ ଥିଲା।',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'ଆପଣ କଣ ବିକିଲେ, ବନ୍ଦ କଲେ ବା ଉଠାଇଲେ',
    'What was it?':
        'ତାହା କଣ ଥିଲା?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'ଗୃହ ଋଣରେ କିଣିଥିବା ଘର (ମୂଳଧନ ବା ଷ୍ଟାମ୍ପ ଡ୍ୟୁଟି କଟିହେବା ନେଇଥିବା)',
    'Life insurance policy, regular premiums':
        'ଜୀବନ ବୀମା ପଲିସି, ନିୟମିତ ପ୍ରିମିୟମ',
    'Life insurance policy, single premium':
        'ଜୀବନ ବୀମା ପଲିସି, ଏକକ ପ୍ରିମିୟମ',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 ଯୋଜନା) ବା LIC Mutual Fund ର ULIP',
    'Shares or debentures of an approved eligible issue':
        'ଅନୁମୋଦିତ eligible issue ର ସେୟାର ବା ଡିବେଞ୍ଚର',
    'Senior Citizens’ Savings Scheme deposit':
        'ବରିଷ୍ଠ ନାଗରିକ ସଞ୍ଚୟ ଯୋଜନା (SCSS) ଜମା',
    'Five-year post office time deposit':
        'ପାଞ୍ଚ ବର୍ଷର ଡାକଘର ମିଆଦି ଜମା',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC ବା ଅନ୍ୟ ବୀମା କମ୍ପାନୀର ପେନସନ ଯୋଜନା (ପୁରୁଣା 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'ଘର ବିକ୍ରିର ଟିକସ ବଞ୍ଚାଇବାକୁ କିଣିଥିବା ନୂଆ ଘର (ଧାରା 82)',
    'New house bought to save tax on another sale (section 86)':
        'ଅନ୍ୟ ବିକ୍ରିର ଟିକସ ବଞ୍ଚାଇବାକୁ କିଣିଥିବା ନୂଆ ଘର (ଧାରା 86)',
    'Start date':
        'ଆରମ୍ଭ ତାରିଖ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'ଘର: ଯେଉଁ ଦିନ ଦଖଲ ମିଳିଲା। ପଲିସି, ଯୋଜନା ବା ଜମା: ଯେଉଁ ଦିନ ଆରମ୍ଭ ହେଲା। ସେୟାର: ଯେଉଁ ଦିନ ରେଜିଷ୍ଟରରେ ଆପଣଙ୍କ ନାମ ଲେଖାଗଲା। ନୂଆ ଘର: ଯେଉଁ ଦିନ କିଣିଲେ ବା ତିଆରି ସରିଲା।',
    'Date you sold, stopped or withdrew':
        'ବିକିବା, ବନ୍ଦ କରିବା ବା ଉଠାଇବାର ତାରିଖ',
    'Leave it blank to see what happens if you do it today.':
        'ଖାଲି ଛାଡ଼ିଲେ ଆଜି କଲେ କଣ ହେବ ଦେଖାଇବ।',
    'Years of premiums paid':
        'କେତେ ବର୍ଷର ପ୍ରିମିୟମ ଦେଲେ',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'ନିୟମିତ ପ୍ରିମିୟମ ଜୀବନ ବୀମା ପଲିସି ବା ULIP: ଆପଣ କେତେ ବର୍ଷର ପ୍ରିମିୟମ ଦେଇଛନ୍ତି',
    'The money':
        'ରାଶି',
    'Deduction or exemption you claimed on it':
        'ଏଥିରେ ନେଇଥିବା କଟିହେବା ବା ଛାଡ଼',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'ଘର, ପଲିସି, ULIP ବା ସେୟାର: ବର୍ଷ ବର୍ଷ ଧରି ଧାରା 123 (ପୁରୁଣା 80C) ରେ ନେଇଥିବା ମୋଟ କଟିହେବା। ନୂଆ ଘର: ଯେଉଁ ପୁଞ୍ଜି ଲାଭରେ ଟିକସ ଦେଇନାହାନ୍ତି।',
    'Amount you received or withdrew':
        'ମିଳିଥିବା ବା ଉଠାଇଥିବା ରାଶି',
    'Deposit or pension plan: what you got, interest included':
        'ଜମା ବା ପେନସନ ଯୋଜନା: ଯାହା ମିଳିଲା, ସୁଧ ସମେତ',
    'Interest already taxed in earlier years':
        'ଆଗ ବର୍ଷଗୁଡ଼ିକରେ ଟିକସ ଲାଗିଥିବା ସୁଧ',
    'Deposit: interest you showed in earlier returns':
        'ଜମା: ଆଗ ରିଟର୍ନରେ ଦେଖାଇଥିବା ସୁଧ',
    'Did you claim the deduction on what you put in?':
        'ଜମା କରିଥିବା ଟଙ୍କାରେ କଟିହେବା ନେଇଥିଲେ କି?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'ଜମା ବା ପେନସନ ଯୋଜନା: ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଧାରା 123 (ପୁରୁଣା 80C ବା 80CCC) କଟିହେବା',
    'Your other income that year':
        'ସେହି ବର୍ଷ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ',
    'What is taxed back':
        'କଣ ପୁଣି ଟିକସରେ ଆସେ',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'ଆପଣ କଣ ବିକିଲେ, ବନ୍ଦ କଲେ ବା ଉଠାଇଲେ ବାଛନ୍ତୁ, ଆଉ ତାର ଆରମ୍ଭ ତାରିଖ ଦିଅନ୍ତୁ।',
    'When each tax saver unlocks':
        'ପ୍ରତ୍ୟେକ ଟିକସ ସଞ୍ଚୟ କେବେ ଖୋଲେ',
    'SCSS interest and tax':
        'SCSS ସୁଧ ଓ ଟିକସ',
    'The rules did not load. Reload the page.':
        'ନିୟମ ଲୋଡ ହେଲା ନାହିଁ। ପୃଷ୍ଠାଟି ପୁଣି ଖୋଲନ୍ତୁ।',
    'Enter the start date.':
        'ଆରମ୍ଭ ତାରିଖ ଦିଅନ୍ତୁ।',
    'The date you sold, stopped or withdrew is before the start date.':
        'ବିକିବା, ବନ୍ଦ କରିବା ବା ଉଠାଇବାର ତାରିଖ ଆରମ୍ଭ ତାରିଖ ଆଗରୁ ଅଛି।',
    'Enter the deduction or exemption you claimed on it.':
        'ଏଥିରେ ନେଇଥିବା କଟିହେବା ବା ଛାଡ଼ ଦିଅନ୍ତୁ।',
    'Enter the amount you received or withdrew.':
        'ମିଳିଥିବା ବା ଉଠାଇଥିବା ରାଶି ଦିଅନ୍ତୁ।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'ବିକ୍ରି ବା ଉଠାଣର ତାରିଖ ଦିଆଯାଇନାହିଁ, ତେଣୁ ଆଜିର ତାରିଖ ନିଆଯାଇଛି।',
    'Amount you received':
        'ମିଳିଥିବା ରାଶି',
    'Less interest already taxed':
        'ବାଦ: ଆଗରୁ ଟିକସ ଲାଗିଥିବା ସୁଧ',
    'Deduction or exemption you claimed':
        'ନେଇଥିବା କଟିହେବା ବା ଛାଡ଼',
    'Safe date':
        'ସୁରକ୍ଷିତ ତାରିଖ',
    'Safe after':
        'ସୁରକ୍ଷିତ, ଏହା ପରେ',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'ଏହି ଯୋଜନାର କୌଣସି ସୁରକ୍ଷିତ ତାରିଖ ନାହିଁ: ଏଥିରୁ ଯାହା ମିଳେ, ସରେଣ୍ଡରରେ ବା ପେନସନ ଭାବେ, ମିଳିଥିବା ବର୍ଷରେ ହିଁ ଟିକସ ଲାଗେ।',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'କିଛି ପୁଣି ଟିକସରେ ଆସେ ନାହିଁ: ଜମା କରିଥିବା ଟଙ୍କାରେ ଆପଣ କଟିହେବା ନେଇନାହାନ୍ତି।',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'କିଛି ପୁଣି ଟିକସରେ ଆସେ ନାହିଁ: ଆଗରୁ ଟିକସ ଲାଗିଥିବା ସୁଧ ଏହି ରାଶି ସମାନ ବା ବେଶି।',
    'Nothing is taxed back: you are past the safe date.':
        'କିଛି ପୁଣି ଟିକସରେ ଆସେ ନାହିଁ: ଆପଣ ସୁରକ୍ଷିତ ତାରିଖ ପାର କରିସାରିଛନ୍ତି।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'ସୁଧରେ ପ୍ରତି ବର୍ଷ ପରି ଟିକସ ଲାଗେ; କେବଳ ମିଆଦ ଆଗରୁ ଉଠାଣରେ ଏହିପରି ଟିକସ ଲାଗେ।',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'ଆପଣ ଧାରା 123 (ପୁରୁଣା 80C) ରେ କଟିହେବା ନେଇଥିବା ମୂଳଧନ, ଷ୍ଟାମ୍ପ ଡ୍ୟୁଟି ଓ ରେଜିଷ୍ଟ୍ରେସନ କେବଳ ଫେରେ। ଗୃହ ଋଣର ସୁଧ ଫେରେ ନାହିଁ।',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'ଏହି ନିୟମ UTI ଓ LIC Mutual Fund ଯୋଜନା ପାଇଁ ଲେଖାଯାଇଛି। ବୀମା କମ୍ପାନୀର ULIP ଅଧିନିୟମରେ ଜୀବନ ବୀମା ପଲିସି: ଆପଣଙ୍କ ଯୋଜନାରେ କେଉଁ ନିୟମ ଲାଗେ ଯାଞ୍ଚ କରନ୍ତୁ।',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'ତିନି ବର୍ଷ ସେହି ଦିନଠାରୁ ଗଣାଯାଏ ଯେଉଁ ଦିନ ସଦସ୍ୟ ବା ଡିବେଞ୍ଚରଧାରୀଙ୍କ ରେଜିଷ୍ଟରରେ ଆପଣଙ୍କ ନାମ ଲେଖାଗଲା।',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'ଜମାକର୍ତ୍ତାଙ୍କ ମୃତ୍ୟୁରେ ନମିନି ବା ଆଇନଗତ ଉତ୍ତରାଧିକାରୀ ପାଉଥିବା ରାଶିରେ ଏହିପରି ଟିକସ ଲାଗେ ନାହିଁ, ଆଗରୁ ଟିକସ ନଲାଗିଥିବା ସୁଧ ଛଡ଼ା।',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'ଧାରା 82 ଛାଡ଼ ରାଶିକୁ ନୂଆ ଘରର ଖର୍ଚ୍ଚରୁ ବାଦ ଦିଏ, ତେଣୁ ସେଥିରେ ଆପଣଙ୍କ ଲାଭ ସେତିକି ବଢ଼େ। କ୍ଷତିରେ ବିକିଲେ କ୍ଷତି ସେତିକି କମେ।',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'ଅଧିନିୟମ ଏହାକୁ ସେହି ବର୍ଷର ଆୟ ଧରେ ଯେଉଁ ବର୍ଷ ଆପଣ ବିକିଲେ, ବନ୍ଦ କଲେ ବା ଉଠାଇଲେ। ନୂଆ ବ୍ୟବସ୍ଥାରେ ଏହା ବାଦ ପଡ଼େ ବୋଲି ତାହା କହେ ନାହିଁ, ତେଣୁ ଦୁଇଟି ବ୍ୟବସ୍ଥା ଦେଖାଯାଇଛି।',
    'Added to your capital gains':
        'ଆପଣଙ୍କ ପୁଞ୍ଜି ଲାଭରେ ଯୋଡ଼ାଗଲା',
    'Added back to your income':
        'ଆପଣଙ୍କ ଆୟରେ ପୁଣି ଯୋଡ଼ାଗଲା',
    'Without it':
        'ଏହା ବିନା',
    'With it':
        'ଏହା ସହ',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 ବର୍ଷର ପ୍ରିମିୟମ'),
    (r"^Safe from " + D + r"\.$",
     '$1 ଠାରୁ ସୁରକ୍ଷିତ।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 ବର୍ଷର ପ୍ରିମିୟମ ଦେବା ପରେ ସୁରକ୍ଷିତ। ଏଯାଏଁ ଦେଇଥିବା ବର୍ଷ: $2।'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'ଆପଣଙ୍କ ପୁଞ୍ଜି ଲାଭରେ ଯୋଡ଼ାଗଲା: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'ଆପଣଙ୍କ ଆୟରେ ପୁଣି ଯୋଡ଼ାଗଲା: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'ଟିକସ ବର୍ଷ $1। ଅତିରିକ୍ତ ଟିକସ: ନୂଆ ବ୍ୟବସ୍ଥାରେ $2, ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ $3।'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'ଆପଣ ନୂଆ ଘର $1 ମାସ ବା କମ୍ ରଖିଲେ, ତେଣୁ ଲାଭ ସ୍ୱଳ୍ପମିଆଦି ଏବଂ ସ୍ଲାବ ହାରରେ ଟିକସ।'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'ଆପଣ ନୂଆ ଘର $1 ମାସରୁ ବେଶି ରଖିଲେ, ତେଣୁ ଲାଭ ଦୀର୍ଘମିଆଦି, $2 ହାରରେ ଟିକସ।'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'ଧାରା 86(7) ଛାଡ଼ ରାଶିରେ ନୂଆ ଘର ବିକିଥିବା ବର୍ଷର ଦୀର୍ଘମିଆଦି ପୁଞ୍ଜି ଲାଭ ଭାବେ $1 ହାରରେ ଟିକସ ଲଗାଏ।'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'ଟିକସ $1 ର ହାରରେ ହିସାବ; ଟିକସ ବର୍ଷ $2 ର ହାର ଏହି ସାଇଟରେ ନାହିଁ।'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ପୂର୍ବର ଟିକସ ବର୍ଷ ପାଇଁ ଏହି ନିୟମ ଆୟକର ଅଧିନିୟମ, $2 ରେ ଥିଲା।'),
    (r"^Safe date: " + D + r"$",
     'ସୁରକ୍ଷିତ ତାରିଖ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'ସୁରକ୍ଷିତ, ଏହା ପରେ: $1 ବର୍ଷର ପ୍ରିମିୟମ'),
]
