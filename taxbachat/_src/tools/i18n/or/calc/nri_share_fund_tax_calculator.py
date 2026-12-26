"""or page or/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' ଲକ୍ଷ')

PAGE = dict(
    name='ସେୟାର ଓ ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡରେ NRIଙ୍କ ଟିକସ',
    title='ଭାରତୀୟ ସେୟାର ଓ ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡରେ NRIଙ୍କ ଟିକସ: ଟିକସ, TDS ଓ ରିଫଣ୍ଡ' + " | " + C.SITE_NAME,
    desc='NRI ଭାବେ ଭାରତୀୟ ସେୟାର ବା ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ ବିକିଛନ୍ତି? ଅଣ-ବାସିନ୍ଦା ଭାବେ ଟିକସ, ମୌଳିକ ଛାଡ଼ ବା ରିବେଟ୍ କାହିଁକି ନାହିଁ, ଓ TDSର ରିଫଣ୍ଡ ବା ବାକି ଟିକସ ଦେଖନ୍ତୁ।',
    blurb='ଭାରତୀୟ ସେୟାର ଓ ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ ଲାଭରେ ଅଣ-ବାସିନ୍ଦାଙ୍କ ଟିକସ, ଲାଭରେ ମୌଳିକ ଛାଡ଼ ସୀମା ଓ ରିବେଟ୍ ବିନା, TDS ସହ ମିଳାଇ: ଆପଣଙ୍କ ରିଫଣ୍ଡ ବା ବାକି ଟିକସ।',
    h1='ଭାରତୀୟ ସେୟାର ଓ ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡରେ NRIଙ୍କ ଟିକସ: ଟିକସ, TDS ଓ ରିଫଣ୍ଡ',
    lede='ବର୍ଷସାରା ଆପଣ ଅଣ-ବାସିନ୍ଦା (non-resident) ରହି ଭାରତୀୟ ସେୟାର ବା ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ ୟୁନିଟ୍ ବିକିଥିଲେ, ପ୍ରକାର ଅନୁସାରେ ଆପଣଙ୍କ ଲାଭ, ଅନ୍ୟ ଭାରତୀୟ ଆୟ ଓ TDS ଦିଅନ୍ତୁ। ଆପଣ ଅଣ-ବାସିନ୍ଦା ଭାବେ ଟିକସ, ସମାନ ଆୟର ବାସିନ୍ଦାଙ୍କ ଟିକସ, ଓ ରିଫଣ୍ଡ ମିଳିବ ନା ଟିକସ ବାକି ଅଛି ତାହା ଦେଖିବେ।',
    small=('ଟିକସ ବର୍ଷ {ty}, ବର୍ଷସାରା ଅଣ-ବାସିନ୍ଦା ଜଣେ ବ୍ୟକ୍ତି, ଲାଭ ପୂର୍ବରୁ ଟଙ୍କାରେ ହିସାବ କରାଯାଇଛି, ଓ କୌଣସି ଟିକସ ଚୁକ୍ତି (treaty) ରିହାତି ନାହିଁ। ସରଚାର୍ଜ (surcharge) ଓ 4% ସେସ୍ (cess) ସାମିଲ। ବାସିନ୍ଦାଙ୍କ ଅଙ୍କଟି 60 ବର୍ଷରୁ କମ୍ ବୟସର ବାସିନ୍ଦାଙ୍କର।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('ଅଣ-ବାସିନ୍ଦାଙ୍କ ଟିକସ କିପରି ହିସାବ ହୁଏ', [
            ('ହାର ବାସିନ୍ଦାଙ୍କ ଭଳି: ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡର ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ {st} (ଧାରା 196); ଦୀର୍ଘକାଳୀନ ଲାଭରେ ବର୍ଷକୁ {ex}ରୁ ଅଧିକ ଅଂଶରେ {lt} (ଧାରା 198); ଅନ୍ୟ ଦୀର୍ଘକାଳୀନ ଲାଭ {lt} (ଧାରା 197); ବାକି ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ ସ୍ଲାବ୍ ହାରରେ।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ଲାଭରେ ମୌଳିକ ଛାଡ଼ ନାହିଁ: ଧାରା 196(2), 197(2) ଓ 198(3) ଅବ୍ୟବହୃତ ମୌଳିକ ଛାଡ଼ ସୀମାରେ ଏହି ଲାଭ କମାଇବା ସୁବିଧା କେବଳ “ବାସିନ୍ଦା ବ୍ୟକ୍ତି ବା ହିନ୍ଦୁ ଅବିଭକ୍ତ ପରିବାର”କୁ ଦିଏ।',
            'ରିବେଟ୍ ନାହିଁ: ଧାରା 156 “ଭାରତରେ ବାସିନ୍ଦା ବ୍ୟକ୍ତି” ପାଇଁ, ତେଣୁ ଅଣ-ବାସିନ୍ଦା କୌଣସି ବ୍ୟବସ୍ଥାରେ ଏହା ପାଆନ୍ତି ନାହିଁ।',
            'ବଡ଼ ଆୟରେ ସରଚାର୍ଜ (surcharge), ଏହି ଲାଭରେ କେବେ 15%ରୁ ଅଧିକ ନୁହେଁ, ତା’ପରେ 4% ସ୍ୱାସ୍ଥ୍ୟ ଓ ଶିକ୍ଷା ସେସ୍ (cess)।',
            'TDS ଟିକସରୁ କଟେ। ଆପଣଙ୍କ ଟିକସଠାରୁ ଅଧିକ TDS କଟିଥିଲେ, ବଳକା ଟଙ୍କା କେବଳ ରିଟର୍ନ (ITR-2) ଦାଖଲ କଲେ ଫେରେ।',
        ]),
        ('ଅଣ-ବାସିନ୍ଦାଙ୍କ ଉପରେ TDS', [
            ('ଅର୍ଥ ଅଧିନିୟମ, 2026, ପ୍ରଥମ ଅନୁସୂଚୀ, ଭାଗ II: ଧାରା 196ର ସ୍ୱଳ୍ପକାଳୀନ ଲାଭରେ {st}, ଦୀର୍ଘକାଳୀନ ଲାଭରେ {lt} (ଧାରା 198 ଲାଭରେ କେବଳ {ex}ରୁ ଅଧିକରେ), NRO ସୁଧ ଭଳି ଅନ୍ୟ ଆୟରେ {top}, ସହ ସରଚାର୍ଜ ଓ ସେସ୍।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ପ୍ରତ୍ୟେକ ଦେୟକାରୀ କେବଳ ନିଜ ଦେୟରେ TDS ହିସାବ କରନ୍ତି, ତେଣୁ Form 168 (ପୁରୁଣା Form 26AS)ର ମୋଟ ଆପଣଙ୍କ ବର୍ଷର ଟିକସଠାରୁ ଭିନ୍ନ ହୋଇପାରେ।',
        ]),
        ('ଏହି ପୃଷ୍ଠା କ’ଣ କରେ ନାହିଁ', [
            'ଏହା ପ୍ରତ୍ୟେକ ଲାଭ ଅଲଗା ହିସାବ କରେ ନାହିଁ: ସେୟାର ବା ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ କାଲକୁଲେଟର, ବା ଆପଣଙ୍କ ବ୍ରୋକରଙ୍କ ଷ୍ଟେଟମେଣ୍ଟ ବ୍ୟବହାର କରନ୍ତୁ, ଓ ଏଠାରେ ମୋଟ ରାଶି ଦିଅନ୍ତୁ।',
            'ଏହା ଲାଭକୁ ବିଦେଶୀ ମୁଦ୍ରାରେ ବଦଳାଏ ନାହିଁ। ଅଣ-ବାସିନ୍ଦାଙ୍କ ପାଇଁ ଭାରତୀୟ କମ୍ପାନୀ ସେୟାରର ଲାଭ, ତାଲିକାଭୁକ୍ତ ଇକ୍ୱିଟି ସେୟାର ଛଡ଼ା, କିଣିବାକୁ ବ୍ୟବହୃତ ବିଦେଶୀ ମୁଦ୍ରାରେ ହିସାବ ହୁଏ (ଧାରା 72(6))। ସେଥିପାଇଁ ଏକ କାଲକୁଲେଟର ଆସୁଛି।',
            'ଏହା କୌଣସି ଟିକସ ଚୁକ୍ତି (treaty) ଲାଗୁ କରେ ନାହିଁ; ଆପଣଙ୍କ ଦେଶ ସହ ଚୁକ୍ତି କିଛି ଲାଭରେ ଟିକସ କମାଇପାରେ।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'ଏହି ବର୍ଷ ପାଇଁ ଆପଣଙ୍କ ଟିକସ ବ୍ୟବସ୍ଥା',
    'Non-residents can choose either. The new regime is the default':
        'ଅଣ-ବାସିନ୍ଦା ଯେକୌଣସିଟି ବାଛିପାରିବେ। ନୂଆ ବ୍ୟବସ୍ଥା ନିଜେ ଲାଗୁ ହୁଏ',
    'Your gains in the year, after costs':
        'ବର୍ଷରେ ଆପଣଙ୍କ ଲାଭ, ଖର୍ଚ୍ଚ ବାଦ୍ ଦେଇ',
    'Short-term gains: listed shares and equity funds':
        'ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ: ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡ',
    'Long-term gains: listed shares and equity funds':
        'ଦୀର୍ଘକାଳୀନ ଲାଭ: ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡ',
    'Short-term gains taxed at slab rates':
        'ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଲାଗୁଥିବା ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'କ୍ଷତି ମାଇନସ୍ ଚିହ୍ନ ସହ ଦିଅନ୍ତୁ। ଲାଭ ଆପଣଙ୍କ ବ୍ରୋକର ବା ଫଣ୍ଡ ହାଉସର ପୁଞ୍ଜିଗତ ଲାଭ ଷ୍ଟେଟମେଣ୍ଟରୁ ନିଅନ୍ତୁ।',
    'Your other Indian income and TDS':
        'ଆପଣଙ୍କ ଅନ୍ୟ ଭାରତୀୟ ଆୟ ଓ TDS',
    'Other Indian income':
        'ଅନ୍ୟ ଭାରତୀୟ ଆୟ',
    'TDS deducted in the year':
        'ବର୍ଷରେ କଟିଥିବା TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'ସମସ୍ତ, Form 168 (ପୁରୁଣା Form 26AS) ବା ଆପଣଙ୍କ AISରୁ',
    'Advance or self-assessment tax paid':
        'ଦେଇଥିବା ଅଗ୍ରିମ ଟିକସ ବା ସ୍ୱ-ମୂଲ୍ୟାଙ୍କନ ଟିକସ',
    'Losses from earlier years':
        'ପୂର୍ବ ବର୍ଷଗୁଡ଼ିକର କ୍ଷତି',
    'Short-term loss brought forward':
        'ଆଗକୁ ଆଣାଯାଇଥିବା ସ୍ୱଳ୍ପକାଳୀନ କ୍ଷତି',
    'Long-term loss brought forward':
        'ଆଗକୁ ଆଣାଯାଇଥିବା ଦୀର୍ଘକାଳୀନ କ୍ଷତି',
    'Enter your gains to see the tax and the refund.':
        'ଟିକସ ଓ ରିଫଣ୍ଡ ଦେଖିବାକୁ ଆପଣଙ୍କ ଲାଭ ଦିଅନ୍ତୁ।',
    'Your tax and TDS':
        'ଆପଣଙ୍କ ଟିକସ ଓ TDS',
    'Work out the gain on each share sale':
        'ପ୍ରତ୍ୟେକ ସେୟାର ବିକ୍ରିର ଲାଭ ହିସାବ କରନ୍ତୁ',
    'Work out the gain on each fund redemption':
        'ପ୍ରତ୍ୟେକ ଫଣ୍ଡ ରିଡେମ୍ପସନର ଲାଭ ହିସାବ କରନ୍ତୁ',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ରିଫଣ୍ଡ ବା ବାକି ଟିକସ ଦେଖିବାକୁ Form 168 (ପୁରୁଣା Form 26AS) ବା AISରୁ TDS ଦିଅନ୍ତୁ।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>ଆପଣଙ୍କ TDS ଠିକ୍ ଆପଣଙ୍କ ଟିକସ ସହ ସମାନ</em>',
    'Your TDS covers your tax exactly':
        'ଆପଣଙ୍କ TDS ଠିକ୍ ଆପଣଙ୍କ ଟିକସ ସହ ସମାନ',
    'Short-term gains, listed shares and equity funds':
        'ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ, ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡ',
    'Short-term gains at slab rates':
        'ସ୍ଲାବ୍ ହାରର ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ',
    'Long-term gains, listed shares and equity funds':
        'ଦୀର୍ଘକାଳୀନ ଲାଭ, ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡ',
    'Of which tax-free':
        'ଏଥିରୁ ଟିକସମୁକ୍ତ',
    'Tax as a non-resident':
        'ଅଣ-ବାସିନ୍ଦା ଭାବେ ଟିକସ',
    'TDS and tax paid':
        'TDS ଓ ଦେଇଥିବା ଟିକସ',
    'Balance to pay':
        'ଦେବାକୁ ବାକି',
    'A resident with the same income would pay':
        'ସମାନ ଆୟର ବାସିନ୍ଦା ଦେଉଥିବା ଟିକସ',
    'TDS on these gains at the Part II rates (estimate)':
        'ଭାଗ II ହାରରେ ଏହି ଲାଭରେ TDS (ଆନୁମାନିକ)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ରିଫଣ୍ଡ କେବଳ ରିଟର୍ନ ମାଧ୍ୟମରେ ମିଳେ: ବର୍ଷର ITR-2 ଦାଖଲ କରନ୍ତୁ ଓ ଯାଞ୍ଚ କରନ୍ତୁ ସମସ୍ତ TDS Form 168 (ପୁରୁଣା Form 26AS)ରେ ଦେଖାଯାଉଛି କି ନାହିଁ।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'ବାକି ଟିକସ ରିଟର୍ନ ଦାଖଲ ପୂର୍ବରୁ ସ୍ୱ-ମୂଲ୍ୟାଙ୍କନ ଟିକସ ଭାବେ, ବା ବର୍ଷ ମଧ୍ୟରେ ଅଗ୍ରିମ ଟିକସ ଭାବେ ଦିଅନ୍ତୁ: ବିଳମ୍ବରେ ଦେଇଥିବା ଟିକସରେ ସୁଧ ଲାଗିପାରେ।',
    'Losses set off':
        'କ୍ଷତି ସମନ୍ୱୟ',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'ସ୍ୱଳ୍ପକାଳୀନ କ୍ଷତି ଯେକୌଣସି ଲାଭରୁ କଟେ, ଦୀର୍ଘକାଳୀନ କ୍ଷତି କେବଳ ଦୀର୍ଘକାଳୀନ ଲାଭରୁ',
    'Other Indian income and short-term gains at slab rates':
        'ଅନ୍ୟ ଭାରତୀୟ ଆୟ ଓ ସ୍ଲାବ୍ ହାରର ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ',
    'No rebate for a non-resident':
        'ଅଣ-ବାସିନ୍ଦାଙ୍କ ପାଇଁ ରିବେଟ୍ ନାହିଁ',
    'Tax-free long-term gains':
        'ଟିକସମୁକ୍ତ ଦୀର୍ଘକାଳୀନ ଲାଭ',
    'Tax at special rates':
        'ବିଶେଷ ହାରରେ ଟିକସ',
    'On a larger income, capped on these gains':
        'ବଡ଼ ଆୟରେ, ଏହି ଲାଭରେ ସୀମା ସହ',
    'Health and education cess':
        'ସ୍ୱାସ୍ଥ୍ୟ ଓ ଶିକ୍ଷା ସେସ୍ (cess)',
    'On the tax and surcharge':
        'ଟିକସ ଓ ସରଚାର୍ଜ ଉପରେ',
    'Less TDS and tax paid':
        'ବିୟୋଗ: TDS ଓ ଦେଇଥିବା ଟିକସ',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'ଲାଭ ଆପଣ ଯେପରି ଦିଅନ୍ତି ସେହିପରି ଟଙ୍କାରେ ନିଆଯାଏ। ଭାରତୀୟ କମ୍ପାନୀ ସେୟାରରେ ଅଣ-ବାସିନ୍ଦାଙ୍କ ଲାଭ, ତାଲିକାଭୁକ୍ତ ଇକ୍ୱିଟି ସେୟାର ଛଡ଼ା, ପ୍ରଥମେ କିଣିବାକୁ ବ୍ୟବହୃତ ବିଦେଶୀ ମୁଦ୍ରାରେ ହିସାବ ହୁଏ (ଧାରା 72(6)); ସେଥିପାଇଁ ଏକ କାଲକୁଲେଟର ଆସୁଛି।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 ମାସ ବା କମ୍ ରଖାଯାଇଥିବା, ବିକ୍ରିରେ STT ଦିଆଯାଇଥିବା। ଟିକସ $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 ମାସରୁ ଅଧିକ ରଖାଯାଇଥିବା, STT ଦିଆଯାଇଥିବା। $3ରୁ ଅଧିକ ଅଂଶରେ $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'ଅତାଲିକାଭୁକ୍ତ ସେୟାର, ଓ ଇକ୍ୱିଟି ଫଣ୍ଡ ଛଡ଼ା ଅନ୍ୟ ଫଣ୍ଡ, $1 ମାସରୁ ଅଧିକ ରଖାଯାଇଥିବା। ଟିକସ $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ମାସ ବା କମ୍ ରଖାଯାଇଥିବା ଅତାଲିକାଭୁକ୍ତ ସେୟାର, ଓ $2ରୁ କିଣାଯାଇଥିବା ଡେଟ୍ ଫଣ୍ଡ'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO ସୁଧ, $1 କଟାଣ ପରେ ଭଡ଼ା, ଲାଭାଂଶ'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ଅଣ-ବାସିନ୍ଦା ଭାବେ ଆପଣଙ୍କ ଟିକସ: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ମିଳିବାକୁ ଥିବା TDS ରିଫଣ୍ଡ: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ଏବେ ବି ଦେବାକୁ ବାକି ଟିକସ: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'ଅଣ-ବାସିନ୍ଦା ଭାବେ ଟିକସ: $1। TDS ଓ ଦେଇଥିବା ଟିକସ: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'ଲାଭରେ ମୌଳିକ ଛାଡ଼ ନାହିଁ: ସମାନ ଆୟର ବାସିନ୍ଦାଙ୍କ ଏହି ଲାଭରୁ $1 ଅବ୍ୟବହୃତ ମୌଳିକ ଛାଡ଼ କଟିଥାନ୍ତା (ଧାରା 196(2), 197(2) ଓ 198(3) କେବଳ “ବାସିନ୍ଦା ବ୍ୟକ୍ତି ବା ହିନ୍ଦୁ ଅବିଭକ୍ତ ପରିବାର” ପାଇଁ)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'ରିବେଟ୍ ନାହିଁ: ବାସିନ୍ଦା ଧାରା 156 ଅନୁସାରେ $1 ଛାଡ଼ ପାଇଥାନ୍ତେ, ଯାହା କେବଳ “ଭାରତରେ ବାସିନ୍ଦା ବ୍ୟକ୍ତି” ପାଇଁ।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'ଭାଗ II ହାରରେ ବ୍ରୋକର ବା ଫଣ୍ଡ ହାଉସ ଏହି ଲାଭରେ ସାଧାରଣତଃ ପ୍ରାୟ $1 TDS କାଟିବେ। ପ୍ରକୃତରେ କେତେ କଟିଲା ତାହା Form 168 (ପୁରୁଣା Form 26AS)ରେ ଦେଖାଯାଏ।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'ବାକି କ୍ଷତି: $1, ନିର୍ଦ୍ଧାରିତ ତାରିଖ ମଧ୍ୟରେ ରିଟର୍ନ ଦାଖଲ କଲେ ଆଗକୁ ନିଆଯାଇପାରେ।'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡର ଦୀର୍ଘକାଳୀନ ଲାଭର ପ୍ରଥମ $1 (ଧାରା 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ $1, ଦୀର୍ଘକାଳୀନ $2, ସେଥିରେ ମୌଳିକ ଛାଡ଼ ନ କାଟି'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 ପାଇଁ ଭାରତୀୟ ସେୟାର ଓ ଫଣ୍ଡରେ ଅଣ-ବାସିନ୍ଦା ଭାବେ ମୋ ଟିକସ: $2। TDS ଓ ଦେଇଥିବା ଟିକସ: $3।'),
]
