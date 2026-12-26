"""Odia page or/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='ବୋନସ ଓ ଡିଭିଡେଣ୍ଡ ଷ୍ଟ୍ରିପିଂ ଯାଞ୍ଚ',
    title='ବୋନସ ଓ ଡିଭିଡେଣ୍ଡ ଷ୍ଟ୍ରିପିଂ: ଆପଣଙ୍କ କ୍ଷତି ଗଣାଯିବ ନାହିଁ କି? (ଧାରା 175), ଓଡ଼ିଆରେ' + " | " + C.SITE_NAME,
    desc='ରେକର୍ଡ ତାରିଖର ଠିକ୍ ଆଗରୁ ସେୟାର ବା ୟୁନିଟ୍ କିଣି କ୍ଷତିରେ ବିକିଲେ? ଧାରା 175 କ୍ଷତିକୁ ଛାଡ଼ିଦିଏ କି ନାହିଁ ଓ ବୋନସ ୟୁନିଟ୍\u200cର ଖର୍ଚ୍ଚ କେତେ ହୁଏ ଦେଖନ୍ତୁ।',
    blurb='ରେକର୍ଡ ତାରିଖ ଆଗରୁ କିଣି କ୍ଷତିରେ ବିକିଲେ? କ୍ଷତି ଗଣାଯିବ କି ନାହିଁ ଓ ବୋନସ ୟୁନିଟ୍\u200cର ଖର୍ଚ୍ଚ ଦେଖନ୍ତୁ।',
    h1='ବୋନସ ଓ ଡିଭିଡେଣ୍ଡ ଷ୍ଟ୍ରିପିଂ ଯାଞ୍ଚ',
    lede='ବର୍ଷ ଶେଷ ହେବା ଆଗରୁ କ୍ଷତି ବୁକ୍ କରୁଛନ୍ତି କି? ରେକର୍ଡ ତାରିଖର ଠିକ୍ ଆଗରୁ କିଣି ତା’ ପରେ ଶୀଘ୍ର ବିକିଥିବା ସେୟାର ବା ୟୁନିଟ୍\u200cର କ୍ଷତି ଗଣା ନ ଯାଇପାରେ। ତାରିଖ ଓ ରାଶି ଦିଅନ୍ତୁ ଏବଂ ଦେଖନ୍ତୁ ଧାରା 175 ଲାଗୁ ହୁଏ କି ନାହିଁ, କ୍ଷତିର କେତେ ଭାଗ ଛଡ଼ାଯାଏ, କେତେ ଗଣାଯାଏ, ଓ ବୋନସ ସେୟାର ବା ୟୁନିଟ୍ କେତେ ଖର୍ଚ୍ଚ ପାଏ।',
    small='ଆୟକର ଆଇନ, 2025ର ଧାରା 175(8)ରୁ (10) ଅନୁସାରେ, ଟିକସ ବର୍ଷ 2026-27 ବା ତା’ ପରର ବିକ୍ରି ପାଇଁ। ଡିଭିଡେଣ୍ଡ ବା ଆୟ ଆପଣଙ୍କ ପାଇଁ ଟିକସମୁକ୍ତ ଥିଲା କି ନାହିଁ, ତାହା ଆପଣଙ୍କ ଉତ୍ତର; ଏହି ପୃଷ୍ଠା ତାହା ଯାଞ୍ଚ କରେ ନାହିଁ।' + " " + SHORT,
    secs=[
        ('ହିସାବ କିପରି ହୁଏ', [
            'କିଣିବା ଅବଧି: ରେକର୍ଡ ତାରିଖର {P} ମାସ ଆଗରୁ ରେକର୍ଡ ତାରିଖ ପର୍ଯ୍ୟନ୍ତ। ବିକିବା ଅବଧି: ରେକର୍ଡ ତାରିଖଠାରୁ, ଡିଭିଡେଣ୍ଡ ବା ଆୟରେ ସେୟାର ଓ ଅନ୍ୟ ସିକ୍ୟୁରିଟି ପାଇଁ {S} ମାସ, ୟୁନିଟ୍ ପାଇଁ {U} ମାସ, ଓ ବୋନସରେ {B} ମାସ ପର୍ଯ୍ୟନ୍ତ। କୌଣସି ଅବଧି ବାହାରେ ନିୟମ ଲାଗୁ ହୁଏ ନାହିଁ ଓ ଆପଣଙ୍କ କ୍ଷତି ଗଣାଯାଏ।'.format(**_F),
            'ଡିଭିଡେଣ୍ଡ ବା ଆୟ: ଆୟକର ଆଇନ, 2025ର ଧାରା 175(8) କ୍ଷତିକୁ କେବଳ ସେତେବେଳେ ଛାଡ଼େ ଯେତେବେଳେ ସେହି ଡିଭିଡେଣ୍ଡ ବା ଆୟ ଆପଣଙ୍କ ପାଇଁ ଟିକସମୁକ୍ତ ଥିଲା, ଏବଂ କେବଳ ସେହି ରାଶି ପର୍ଯ୍ୟନ୍ତ। ବାକି କ୍ଷତି ଗଣାଯାଏ।',
            'ବୋନସ: ବିକ୍ରି ଦିନ ଆପଣଙ୍କ ପାଖରେ କିଛି ବୋନସ ସେୟାର ବା ୟୁନିଟ୍ ଥିଲେ ଧାରା 175(9) ପୂରା କ୍ଷତି ଛାଡ଼ିଦିଏ। ଧାରା 175(10) ଏହି କ୍ଷତିକୁ ସେହି ବୋନସ ସେୟାର ବା ୟୁନିଟ୍\u200cର ଖର୍ଚ୍ଚ କରିଦିଏ, ତେଣୁ ସେଗୁଡ଼ିକ ବିକିଲେ ଏହା ଫେରି ଆସେ।',
        ]),
        ('ଏହା ଦେଖି ନିଅନ୍ତୁ', [
            'ରେକର୍ଡ ତାରିଖରେ ବା କୌଣସି ଅବଧିର ଶେଷ ଦିନରେ କିଣା ବା ବିକ୍ରି ଏଠାରେ ଅବଧି ଭିତରେ ଗଣାଯାଇଛି; ଦିନ କିପରି ଗଣାଯିବ ଆଇନ କହେ ନାହିଁ, ତେଣୁ ଗୋଟିଏ ଦିନର ବ୍ୟବଧାନ ସନ୍ଦେହ ଦୂର କରେ। ଖର୍ଚ୍ଚ ସବୁ ବୋନସ ସେୟାର ବା ୟୁନିଟ୍\u200cରେ ସମାନ ଭାଗ କରାଯାଇଛି।',
            'ଡିଭିଡେଣ୍ଡ ଓ ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ ଆୟ ଉପରେ ସାଧାରଣତଃ ଆପଣଙ୍କ ହାତରେ ଟିକସ ଲାଗେ; ସେତେବେଳେ ଧାରା 175(8) ଲାଗୁ ହୁଏ ନାହିଁ। 1 ଅପ୍ରେଲ 2026 ଆଗର ବିକ୍ରି ପାଇଁ ଆୟକର ଆଇନ, 1961ର ଧାରା 94(7) ଓ (8)ରେ ଏହିପରି ନିୟମ ଥିଲା।',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'ଆପଣ କ’ଣ କିଣିଲେ ଓ ବିକିଲେ',
    'What came on the record date?':
        'ରେକର୍ଡ ତାରିଖରେ କ’ଣ ମିଳିଲା?',
    'A dividend or income':
        'ଡିଭିଡେଣ୍ଡ ବା ଆୟ',
    'Bonus shares or units':
        'ବୋନସ ସେୟାର ବା ୟୁନିଟ୍',
    'What did you buy?':
        'ଆପଣ କ’ଣ କିଣିଥିଲେ?',
    'Shares or other securities':
        'ସେୟାର ବା ଅନ୍ୟ ସିକ୍ୟୁରିଟି',
    'Units':
        'ୟୁନିଟ୍',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'ୟୁନିଟ୍: ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ, REIT ବା InvIT, କିମ୍ବା AIFର',
    'Date you bought':
        'କିଣିବା ତାରିଖ',
    'Record date':
        'ରେକର୍ଡ ତାରିଖ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'କମ୍ପାନୀ ବା ଫଣ୍ଡ ଡିଭିଡେଣ୍ଡ, ଆୟ ବା ବୋନସ ପାଇଁ ସ୍ଥିର କରିଥିବା ତାରିଖ',
    'Date you sold':
        'ବିକିବା ତାରିଖ',
    'Leave it blank to see what happens if you sell today.':
        'ଖାଲି ଛାଡ଼ିଲେ ଆଜି ବିକିଲେ କ’ଣ ହେବ ଦେଖାଯିବ।',
    'The amounts':
        'ରାଶି',
    'Loss on the sale':
        'ବିକ୍ରିରେ କ୍ଷତି',
    'What you paid for the shares or units you sold, minus what you got for them':
        'ବିକିଥିବା ସେୟାର ବା ୟୁନିଟ୍ ପାଇଁ ଆପଣ ଦେଇଥିବା ରାଶିରୁ ବିକ୍ରିରେ ମିଳିଥିବା ରାଶି ବାଦ୍ ଦେଇ',
    'Dividend or income received on them':
        'ସେଗୁଡ଼ିକ ଉପରେ ମିଳିଥିବା ଡିଭିଡେଣ୍ଡ ବା ଆୟ',
    'Dividend: what was paid on the shares or units you sold':
        'ଡିଭିଡେଣ୍ଡ: ବିକିଥିବା ସେୟାର ବା ୟୁନିଟ୍ ଉପରେ ଯାହା ଦିଆଯାଇଥିଲା',
    'Was that dividend or income exempt from tax for you?':
        'ସେହି ଡିଭିଡେଣ୍ଡ ବା ଆୟ ଆପଣଙ୍କ ପାଇଁ ଟିକସମୁକ୍ତ ଥିଲା କି?',
    'No, it is taxed':
        'ନା, ସେଥିରେ ଟିକସ ଲାଗେ',
    'Yes, it is exempt':
        'ହଁ, ଟିକସମୁକ୍ତ',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ଡିଭିଡେଣ୍ଡ ଓ ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ ଆୟ ସାଧାରଣତଃ ଆପଣଙ୍କ ଆୟରେ ଯୋଡ଼ାଯାଏ ଓ ସେଥିରେ ଟିକସ ଲାଗେ',
    'Bonus shares or units you still hold on the sale day':
        'ବିକ୍ରି ଦିନ ଆପଣଙ୍କ ପାଖରେ ବାକି ଥିବା ବୋନସ ସେୟାର ବା ୟୁନିଟ୍',
    'Bonus: how many of the free ones you kept':
        'ବୋନସ: ମାଗଣାରେ ମିଳିଥିବାରୁ କେତୋଟି ରଖିଛନ୍ତି',
    'Enter the date you bought, the record date and the date you sold.':
        'କିଣିବା ତାରିଖ, ରେକର୍ଡ ତାରିଖ ଓ ବିକିବା ତାରିଖ ଦିଅନ୍ତୁ।',
    'Is the loss ignored?':
        'କ୍ଷତି ଗଣାଯାଏ ନାହିଁ କି?',
    'Plan your tax-loss harvesting':
        'ଟ୍ୟାକ୍ସ-ଲସ୍ ହାର୍ଭେଷ୍ଟିଂର ଯୋଜନା କରନ୍ତୁ',
    'Tax on your dividends':
        'ଆପଣଙ୍କ ଡିଭିଡେଣ୍ଡ ଉପରେ ଟିକସ',
    'The rules did not load. Reload the page.':
        'ନିୟମ ଲୋଡ୍ ହେଲା ନାହିଁ। ପୃଷ୍ଠାଟି ପୁଣି ଖୋଲନ୍ତୁ।',
    'The sale date is before the date you bought.':
        'ବିକିବା ତାରିଖ କିଣିବା ତାରିଖର ଆଗର।',
    'The amount can’t be below zero.':
        'ରାଶି ଶୂନରୁ କମ୍ ହୋଇପାରିବ ନାହିଁ।',
    'Enter your loss on the sale.':
        'ବିକ୍ରିରେ ଆପଣଙ୍କ କ୍ଷତି ଦିଅନ୍ତୁ।',
    'No sale date entered, so today’s date is used.':
        'ବିକିବା ତାରିଖ ଦିଆଯାଇ ନାହିଁ, ତେଣୁ ଆଜିର ତାରିଖ ନିଆଯାଇଛି।',
    'You bought after the record date, so this record date does not touch the sale.':
        'ଆପଣ ରେକର୍ଡ ତାରିଖ ପରେ କିଣିଛନ୍ତି, ତେଣୁ ଏହି ରେକର୍ଡ ତାରିଖ ଏହି ବିକ୍ରିକୁ ଛୁଏଁ ନାହିଁ।',
    'You sold before the record date.':
        'ଆପଣ ରେକର୍ଡ ତାରିଖ ଆଗରୁ ବିକିଛନ୍ତି।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ଡିଭିଡେଣ୍ଡ ବା ଆୟ ଉପରେ ଆପଣଙ୍କ ହାତରେ ଟିକସ ଲାଗେ, ତେଣୁ ଧାରା 175(8) ଲାଗୁ ହୁଏ ନାହିଁ।',
    'No dividend or income was received on these, so nothing is ignored.':
        'ଏଗୁଡ଼ିକ ଉପରେ କୌଣସି ଡିଭିଡେଣ୍ଡ ବା ଆୟ ମିଳିନାହିଁ, ତେଣୁ କିଛି ଛଡ଼ାଯାଏ ନାହିଁ।',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'ଆପଣଙ୍କ ପାଖରେ ଆଉ କୌଣସି ବୋନସ ସେୟାର ବା ୟୁନିଟ୍ ନାହିଁ, ତେଣୁ ଧାରା 175(9) ଲାଗୁ ହୁଏ ନାହିଁ।',
    'Exempt dividend or income':
        'ଟିକସମୁକ୍ତ ଡିଭିଡେଣ୍ଡ ବା ଆୟ',
    'Dividend or income (taxed)':
        'ଡିଭିଡେଣ୍ଡ ବା ଆୟ (ଟିକସଯୋଗ୍ୟ)',
    'Loss ignored':
        'ଛଡ଼ାଯାଇଥିବା କ୍ଷତି',
    'Loss you can still set off':
        'ଆପଣ ଏବେ ବି ସମାୟୋଜନ (set off) କରିପାରୁଥିବା କ୍ଷତି',
    'Cost of the bonus shares or units you hold':
        'ଆପଣଙ୍କ ପାଖରେ ଥିବା ବୋନସ ସେୟାର ବା ୟୁନିଟ୍\u200cର ଖର୍ଚ୍ଚ',
    'Cost per bonus share or unit':
        'ପ୍ରତି ବୋନସ ସେୟାର ବା ୟୁନିଟ୍\u200cର ଖର୍ଚ୍ଚ',
    'Buying window':
        'କିଣିବା ଅବଧି',
    'Selling window':
        'ବିକିବା ଅବଧି',
    'Safe to sell from':
        'ଏହି ତାରିଖରୁ ବିକିବା ନିରାପଦ',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'ଧାରା 175(9) ଲାଗୁ ହୁଏ: ପୂରା କ୍ଷତି ଛଡ଼ାଯାଏ ଓ ତାହା ଆପଣଙ୍କ ବୋନସ ସେୟାର ବା ୟୁନିଟ୍\u200cର ଖର୍ଚ୍ଚ ହୋଇଯାଏ।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'ଧାରା 175(8) ଲାଗୁ ହୁଏ: ଟିକସମୁକ୍ତ ଡିଭିଡେଣ୍ଡ ବା ଆୟର ରାଶି ପର୍ଯ୍ୟନ୍ତ କ୍ଷତି ଛଡ଼ାଯାଏ।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'କ୍ଷତିର କେବଳ ଟିକସମୁକ୍ତ ଡିଭିଡେଣ୍ଡ ବା ଆୟ ପର୍ଯ୍ୟନ୍ତ ଭାଗ ଛଡ଼ାଯାଏ; ବାକି ପୁଞ୍ଜି କ୍ଷତି ଭାବେ ଗଣାଯାଏ।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'ବୋନସ ସେୟାର ବା ୟୁନିଟ୍ ବିକିଲେ ଏହି ଖର୍ଚ୍ଚ ବିକ୍ରି ମୂଲ୍ୟରୁ ବାଦ୍ ଯିବ, ତେଣୁ ଛଡ଼ାଯାଇଥିବା କ୍ଷତି ସେତେବେଳେ ଫେରି ଆସେ।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'ଖର୍ଚ୍ଚ ବୋନସ ସେୟାର ବା ୟୁନିଟ୍\u200cରେ କିପରି ଭାଗ ହେବ ଆଇନ କହେ ନାହିଁ; ଏଠାରେ ସମାନ ଭାଗ କରାଯାଇଛି।',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'ରେକର୍ଡ ତାରିଖରେ, ବା କୌଣସି ଅବଧିର ଶେଷ ଦିନରେ କିଣା ବା ବିକ୍ରି ଏଠାରେ ଅବଧି ଭିତରେ ଗଣାଯାଇଛି; ଦିନ କିପରି ଗଣାଯିବ ଆଇନ କହେ ନାହିଁ।',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1ରେ କିଣିଥିଲେ, କିଣିବା ଅବଧି ଆଗରୁ, ଯାହା $2ରେ ଆରମ୍ଭ ହୁଏ।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1ରେ ବିକିଥିଲେ, ବିକିବା ଅବଧି ପରେ, ଯାହା $2ରେ ଶେଷ ହୁଏ।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'ଆପଣଙ୍କ କ୍ଷତି ଗଣାଯାଏ: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'ଛଡ଼ାଯାଇଥିବା କ୍ଷତି: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'ଟିକସ ବର୍ଷ $1ରେ ଏହି କ୍ଷତି ବୁକ୍ କଲେ କାମ ହେବ ନାହିଁ: ଏହା ଛଡ଼ାଯାଏ। $2ରୁ ବିକ୍ରି ନିୟମ ବାହାରେ, ଟିକସ ବର୍ଷ $3ରେ।'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1ରୁ ବିକ୍ରି ନିୟମ ବାହାରେ ଓ ତଥାପି ଟିକସ ବର୍ଷ $2ରେ ପଡ଼େ।'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 ଆଗର ବିକ୍ରି ପାଇଁ ଆୟକର ଆଇନ, $2ର ଧାରା 94(7) ଓ (8)ରେ ଏହିପରି ନିୟମ ଥିଲା।'),
    (r"^" + D + r" to " + D + r"$",
     '$1ରୁ $2 ପର୍ଯ୍ୟନ୍ତ'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'କିଣିବା ଅବଧି: $1ରୁ $2 ପର୍ଯ୍ୟନ୍ତ'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'ବିକିବା ଅବଧି: $1ରୁ $2 ପର୍ଯ୍ୟନ୍ତ'),
    (r"^Safe to sell from: " + D + r"$",
     'ଏହି ତାରିଖରୁ ବିକିବା ନିରାପଦ: $1'),
]
