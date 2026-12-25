"""or page or/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='ବ୍ୟବସାୟ ସମ୍ପତ୍ତି ବିକ୍ରି ଓ ଅବକ୍ଷୟ',
    title='ବ୍ୟବସାୟ ସମ୍ପତ୍ତି ବିକ୍ରି: ଅବକ୍ଷୟ, ଶେଷ ମୂଲ୍ୟ ଓ ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ' + " | " + C.SITE_NAME,
    desc='ବ୍ୟବସାୟ ସମ୍ପତ୍ତି ବ୍ଲକରେ 2026-27ର ଅବକ୍ଷୟ, ବର୍ଷ ଶେଷର ଲିଖିତ ମୂଲ୍ୟ ଓ ବିକ୍ରିରେ ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜି ଲାଭ, ଧାରା 74 ଅନୁସାରେ।',
    blurb='ବ୍ୟବସାୟରେ ବ୍ୟବହୃତ ଯନ୍ତ୍ର, କାର ବା କମ୍ପ୍ୟୁଟର ବିକ୍ରି କଲେ ବର୍ଷର ଅବକ୍ଷୟ, ବ୍ଲକର ଶେଷ ମୂଲ୍ୟ ଓ ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ।',
    h1='ବ୍ୟବସାୟ ସମ୍ପତ୍ତି ବିକ୍ରି ଓ ଅବକ୍ଷୟ',
    lede='ବର୍ଷ ଆରମ୍ଭରେ ବ୍ଲକର ମୂଲ୍ୟ, ଆପଣ କ’ଣ କିଣିଲେ ଓ କେବେଠାରୁ ବ୍ୟବହାର କରୁଛନ୍ତି, ଓ କ’ଣ ବିକ୍ରି କଲେ ଲେଖନ୍ତୁ। ବର୍ଷର ଅବକ୍ଷୟ, ଆସନ୍ତା ବର୍ଷକୁ ଯାଉଥିବା ମୂଲ୍ୟ ଓ ବିକ୍ରିରେ କୌଣସି ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜି ଲାଭ ବା କ୍ଷତି ଦେଖିବେ।',
    small='ଗୋଟିଏ ବ୍ଲକ, ଟିକସ ବର୍ଷ 2026-27, କେବଳ ସାଧାରଣ ଅବକ୍ଷୟ (ଅତିରିକ୍ତ ଅବକ୍ଷୟ ନୁହେଁ), ସମ୍ପତ୍ତି କେବଳ ବ୍ୟବସାୟରେ ବ୍ୟବହୃତ, ଓ ବ୍ୟବସାୟ ହିସାବ ଖାତାରେ ଚାଲେ, ଅନୁମାନିତ ଟିକସ (presumptive tax)ରେ ନୁହେଁ। ଅବକ୍ଷୟ ବର୍ଷର ଲାଭ ପର୍ଯ୍ୟନ୍ତ ହିଁ (ଧାରା 33(11))।' + ' ' + SHORT,
    secs=[
        ('ଏହା କିପରି କାମ କରେ', [
            'ଏକା ପ୍ରକାରର ସମ୍ପତ୍ତି ମିଶି ଗୋଟିଏ ବ୍ଲକ, ଯାହାର ଲିଖିତ ମୂଲ୍ୟ ଉପରେ ତାର ହାରରେ ଅବକ୍ଷୟ ମିଳେ (ଧାରା 33(3), ନିୟମ 25 ଓ Appendix I)। ବର୍ଷରେ କିଣି {d} ଦିନରୁ କମ ବ୍ୟବହୃତ ସମ୍ପତ୍ତି ସେବର୍ଷ ଅଧା ହାର ପାଏ (ଧାରା 33(4))।'.format(d=_R['halfDays']),
            'ବିକ୍ରି ମୂଲ୍ୟ, ସ୍କ୍ରାପ ମୂଲ୍ୟ ସହ, ବ୍ଲକର ମୂଲ୍ୟରୁ ବାଦ ଯାଏ, କିନ୍ତୁ ଶୂନରୁ ତଳକୁ ନୁହେଁ (ଧାରା 41(1)(c))। ଆମେ ଏହାକୁ ପ୍ରଥମେ ପୂରା ହାରର ମୂଲ୍ୟରୁ, ତାପରେ ଅଧା ହାରର ସମ୍ପତ୍ତିରୁ ବାଦ ଦେଉ, ଯେପରି ରିଟର୍ଣ୍ଣର ଅବକ୍ଷୟ ଅନୁସୂଚୀରେ ହୋଇଆସିଛି; ଆପଣଙ୍କ ଟିକସ ପରାମର୍ଶଦାତାଙ୍କ ସହ ଯାଞ୍ଚ କରନ୍ତୁ।',
            'ବିକ୍ରି ମୂଲ୍ୟ ଆରମ୍ଭ ମୂଲ୍ୟ, ବର୍ଷରେ କିଣା ସମ୍ପତ୍ତି ଓ ବିକ୍ରି ଖର୍ଚ୍ଚ ମିଶି ତାଠାରୁ ଅଧିକ ହେଲେ, ଯେତେ ଅଧିକ ତାହା ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜି ଲାଭ, ସମ୍ପତ୍ତି ଯେତେ ଦିନ ରଖିଥିଲେ ବି (ଧାରା 74(2))।',
            'ବ୍ଲକର ସବୁ ସମ୍ପତ୍ତି ବିକ୍ରି ହେଲେ ସେବର୍ଷ ଅବକ୍ଷୟ ନାହିଁ: ବିକ୍ରି ମୂଲ୍ୟରୁ ବିକ୍ରି ଖର୍ଚ୍ଚ, ଆରମ୍ଭ ମୂଲ୍ୟ ଓ ବର୍ଷର କିଣା ବାଦ ଦେଲେ ଯାହା ରହେ ତାହା ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜି ଲାଭ ବା କ୍ଷତି (ଧାରା 74(3))।',
        ]),
        ('ପ୍ରଶ୍ନ', [
            'ଦଶ ବର୍ଷ ପୁରୁଣା ଯନ୍ତ୍ର ସ୍ୱଳ୍ପକାଳୀନ ସମ୍ପତ୍ତି କାହିଁକି? ଧାରା 74 ଅବକ୍ଷୟ ପାଇଥିବା ସମ୍ପତ୍ତି ବ୍ଲକରେ ସବୁ ଲାଭକୁ ସ୍ୱଳ୍ପକାଳୀନ ଧରେ, ତେଣୁ ଦୀର୍ଘକାଳୀନ ହାର ନାହିଁ।',
            'ବିକ୍ରି ଖର୍ଚ୍ଚ ବ୍ଲକର ମୂଲ୍ୟ କମାଏ କି? ନା। ବ୍ଲକରୁ କେବଳ ବିକ୍ରି ମୂଲ୍ୟ ବାଦ ଯାଏ (ଧାରା 41(1)(c)); ଖର୍ଚ୍ଚ କେବଳ ଲାଭ ହିସାବ ବେଳେ ଗଣାଯାଏ (ଧାରା 74(2)(a))।',
            'ଉତ୍ପାଦକଙ୍କୁ ନୂଆ ଯନ୍ତ୍ରପାତିରେ ମିଳୁଥିବା ଅତିରିକ୍ତ ଅବକ୍ଷୟ (ଧାରା 33(8)) ଏଠାରେ ଧରାଯାଇନାହିଁ।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'ସମ୍ପତ୍ତିର ବ୍ଲକ (block of assets)',
    'Kind of asset (its depreciation rate)':
        'ସମ୍ପତ୍ତିର ପ୍ରକାର (ଏହାର ଅବକ୍ଷୟ ହାର)',
    'Machinery and plant, general (15%)':
        'ଯନ୍ତ୍ରପାତି ଓ ପ୍ଲାଣ୍ଟ, ସାଧାରଣ (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ରବର ଓ ପ୍ଲାଷ୍ଟିକ ଜିନିଷ ତିଆରି କାରଖାନାର ଛାଞ୍ଚ (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'ପ୍ରଦୂଷଣ ନିୟନ୍ତ୍ରଣ, ଶକ୍ତି ସଞ୍ଚୟ ବା ଅକ୍ଷୟ ଶକ୍ତି ପ୍ଲାଣ୍ଟ (40%)',
    'Computers and computer software (40%)':
        'କମ୍ପ୍ୟୁଟର ଓ କମ୍ପ୍ୟୁଟର ସଫ୍ଟୱେର (40%)',
    'Motor cars not run on hire (15%)':
        'ଭଡ଼ାରେ ନ ଚାଲୁଥିବା ମୋଟର କାର (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'ଭଡ଼ାରେ ଚାଲୁଥିବା ବସ, ଲରି ଓ ଟ୍ୟାକ୍ସି (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'ମୁଖ୍ୟତଃ ବାସଗୃହ ନୁହେଁ ଏମିତି ଅଟ୍ଟାଳିକା, ଯେପରି କାରଖାନା, ହୋଟେଲ ବା ଗୋଦାମ (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'ମୁଖ୍ୟତଃ ବାସଗୃହ ଅଟ୍ଟାଳିକା, ହୋଟେଲ ବା ବୋର୍ଡିଂ ହାଉସ ନୁହେଁ (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'ସମ୍ପୂର୍ଣ୍ଣ ଅସ୍ଥାୟୀ ଢାଞ୍ଚା, ଯେପରି କାଠର (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'ଆସବାବପତ୍ର ଓ ଫିଟିଂ, ବିଦ୍ୟୁତ ଫିଟିଂ ସହ (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'ନୋ-ହାଉ, ପେଟେଣ୍ଟ, କପିରାଇଟ, ଟ୍ରେଡମାର୍କ, ଲାଇସେନ୍ସ, ଫ୍ରାଞ୍ଚାଇଜ (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'ହାର ଆୟକର ନିୟମ, 2026ର ପରିଶିଷ୍ଟ I (Appendix I)ରୁ',
    'Written-down value on 1 April 2026':
        '1 ଏପ୍ରିଲ 2026ରେ ଲିଖିତ ମୂଲ୍ୟ (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'ବର୍ଷ ଆରମ୍ଭରେ ବ୍ଲକର ମୂଲ୍ୟ: ଗତ ବର୍ଷର ଶେଷ ମୂଲ୍ୟ, ତାର ଅବକ୍ଷୟ ପରେ',
    'Bought during the year':
        'ବର୍ଷରେ କିଣାଯାଇଛି',
    'First asset bought: cost':
        'ପ୍ରଥମ କିଣା ସମ୍ପତ୍ତି: ଖର୍ଚ୍ଚ',
    'What it cost, with freight and installation':
        'ଏହାର ଖର୍ଚ୍ଚ, ପରିବହନ ଓ ଲଗାଇବା ଖର୍ଚ୍ଚ ସହ',
    'Date it was first put to use':
        'ପ୍ରଥମ ଥର ବ୍ୟବହାର ଆରମ୍ଭ ହେବା ତାରିଖ',
    'Between 1 April 2026 and 31 March 2027':
        '1 ଏପ୍ରିଲ 2026 ଓ 31 ମାର୍ଚ୍ଚ 2027 ମଧ୍ୟରେ',
    'Second asset bought: cost':
        'ଦ୍ୱିତୀୟ କିଣା ସମ୍ପତ୍ତି: ଖର୍ଚ୍ଚ',
    'Leave blank if none':
        'ନ ଥିଲେ ଖାଲି ରଖନ୍ତୁ',
    'Date the second asset was first put to use':
        'ଦ୍ୱିତୀୟ ସମ୍ପତ୍ତିର ପ୍ରଥମ ଥର ବ୍ୟବହାର ଆରମ୍ଭ ହେବା ତାରିଖ',
    'Sold during the year':
        'ବର୍ଷରେ ବିକ୍ରି ହୋଇଛି',
    'Sale price':
        'ବିକ୍ରି ମୂଲ୍ୟ',
    'What you got for the assets of this block you sold, with any scrap value':
        'ଏହି ବ୍ଲକରୁ ବିକ୍ରି କରିଥିବା ସମ୍ପତ୍ତି ପାଇଁ ପାଇଥିବା ଟଙ୍କା, ସ୍କ୍ରାପ ମୂଲ୍ୟ ସହ',
    'Selling expenses':
        'ବିକ୍ରି ଖର୍ଚ୍ଚ',
    'Brokerage, transport and other costs of the sale only':
        'ଦଲାଲି, ପରିବହନ ଓ କେବଳ ବିକ୍ରିର ଅନ୍ୟ ଖର୍ଚ୍ଚ',
    'Is anything left in the block after the sale?':
        'ବିକ୍ରି ପରେ ବ୍ଲକରେ କିଛି ବାକି ଅଛି କି?',
    'Yes, some assets remain':
        'ହଁ, କିଛି ସମ୍ପତ୍ତି ବାକି ଅଛି',
    'No, all were sold':
        'ନା, ସବୁ ବିକ୍ରି ହୋଇଗଲା',
    'Your block of assets':
        'ଆପଣଙ୍କ ସମ୍ପତ୍ତି ବ୍ଲକ',
    'Enter the block’s value, an asset you bought or a sale.':
        'ବ୍ଲକର ମୂଲ୍ୟ, କିଣା ସମ୍ପତ୍ତି ବା ବିକ୍ରି ଲେଖନ୍ତୁ।',
    'Tax saved on new machinery':
        'ନୂଆ ଯନ୍ତ୍ରପାତିରେ ଟିକସ ସଞ୍ଚୟ',
    'Business expense calculator':
        'ବ୍ୟବସାୟ ଖର୍ଚ୍ଚ କାଲକୁଲେଟର',
    'Work out your advance tax':
        'ଆପଣଙ୍କ ଅଗ୍ରିମ ଟିକସ ହିସାବ କରନ୍ତୁ',
    'Enter the date each asset you bought was first put to use.':
        'ପ୍ରତ୍ୟେକ କିଣା ସମ୍ପତ୍ତିର ପ୍ରଥମ ବ୍ୟବହାର ତାରିଖ ଲେଖନ୍ତୁ।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'ଏହା ଟିକସ ବର୍ଷ 2026-27ର ହିସାବ: 1 ଏପ୍ରିଲ 2026ରୁ 31 ମାର୍ଚ୍ଚ 2027 ମଧ୍ୟର ତାରିଖ ଲେଖନ୍ତୁ।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ବ୍ଲକର ସବୁ ସମ୍ପତ୍ତି ବିକ୍ରି ହୋଇଗଲା: ବିକ୍ରି ମୂଲ୍ୟରୁ ଖର୍ଚ୍ଚ ଓ ବ୍ଲକର ମୂଲ୍ୟ ବାଦ ଦେଲେ ଯାହା ରହେ ତାହା ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ, ଏବର୍ଷ ଅବକ୍ଷୟ ନାହିଁ (ଧାରା 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'ବିକ୍ରି ମୂଲ୍ୟ ବ୍ଲକର ମୂଲ୍ୟ ଓ ବିକ୍ରି ଖର୍ଚ୍ଚ ମିଶି ତାଠାରୁ ଅଧିକ: ଯେତେ ଅଧିକ, ତାହା ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ, ସମ୍ପତ୍ତି ଯେତେ ଦିନ ରଖିଥିଲେ ବି (ଧାରା 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ବ୍ଲକର ସବୁ ସମ୍ପତ୍ତି ତାର ମୂଲ୍ୟ ଓ ଖର୍ଚ୍ଚଠାରୁ କମରେ ବିକ୍ରି ହେଲା: ପାର୍ଥକ୍ୟ ସ୍ୱଳ୍ପକାଳୀନ କ୍ଷତି, ଏବର୍ଷ ଅବକ୍ଷୟ ନାହିଁ (ଧାରା 74(3))।',
    'No gain or loss: the block ends':
        'ଲାଭ ନାହିଁ, କ୍ଷତି ନାହିଁ: ବ୍ଲକ ଶେଷ',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ବ୍ଲକର ସବୁ ସମ୍ପତ୍ତି ଠିକ ତାର ମୂଲ୍ୟ ଓ ଖର୍ଚ୍ଚ ସମାନରେ ବିକ୍ରି ହେଲା, ତେଣୁ ଏବର୍ଷ ଅବକ୍ଷୟ ନାହିଁ (ଧାରା 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27ରେ ଅବକ୍ଷୟ ନାହିଁ, ଲାଭ ନାହିଁ',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'ବିକ୍ରି ମୂଲ୍ୟ ବ୍ଲକର ମୂଲ୍ୟ ପୂରା ସାରିଦେଲା, କିନ୍ତୁ ବ୍ଲକର ମୂଲ୍ୟ ଓ ବିକ୍ରି ଖର୍ଚ୍ଚ ମିଶି ତାଠାରୁ ଅଧିକ ହେଲା ନାହିଁ।',
    'Rate for this block':
        'ଏହି ବ୍ଲକର ହାର',
    'Depreciation for 2026-27':
        '2026-27ର ଅବକ୍ଷୟ',
    'Written-down value on 31 March 2027':
        '31 ମାର୍ଚ୍ଚ 2027ରେ ଲିଖିତ ମୂଲ୍ୟ (WDV)',
    'Short-term capital gain':
        'ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜି ଲାଭ',
    'Short-term capital loss':
        'ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜି କ୍ଷତି',
    'As you entered':
        'ଆପଣ ଲେଖିଥିବା ପରି',
    'First asset bought':
        'ପ୍ରଥମ କିଣା ସମ୍ପତ୍ତି',
    'Second asset bought':
        'ଦ୍ୱିତୀୟ କିଣା ସମ୍ପତ୍ତି',
    'Less: sale price':
        'ବାଦ: ବିକ୍ରି ମୂଲ୍ୟ',
    'Section 41(1)(c)':
        'ଧାରା 41(1)(c)',
    'Depreciation at the full rate':
        'ପୂରା ହାରରେ ଅବକ୍ଷୟ',
    'Depreciation at half the rate':
        'ଅଧା ହାରରେ ଅବକ୍ଷୟ',
    'Less: selling expenses':
        'ବାଦ: ବିକ୍ରି ଖର୍ଚ୍ଚ',
    'Section 74(2)(a)':
        'ଧାରା 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'ବାଦ: କିଣା ସମ୍ପତ୍ତି ସହ ବ୍ଲକର ମୂଲ୍ୟ',
    'Section 74(3)(a)':
        'ଧାରା 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'ଧାରା 74(2)(b) ଓ (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'ଅବକ୍ଷୟ କେବଳ ବର୍ଷର ବ୍ୟବସାୟ ଲାଭ ପର୍ଯ୍ୟନ୍ତ ନିଆଯାଏ; ବାକି ପରବର୍ତ୍ତୀ ବର୍ଷକୁ ଯାଏ (ଧାରା 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ବ୍ଲକ ଶୂନ ମୂଲ୍ୟରେ ରହେ: ଏହି ପ୍ରକାରର ସମ୍ପତ୍ତି ପୁଣି କିଣିଲେ ହିଁ ଏଥିରେ ପୁଣି ଅବକ୍ଷୟ ମିଳିବ।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'ଅବକ୍ଷୟ ପାଇଥିବା ସମ୍ପତ୍ତି ବ୍ଲକରେ ଲାଭ ସବୁବେଳେ ସ୍ୱଳ୍ପକାଳୀନ, ସମ୍ପତ୍ତି ଯେତେ ଦିନ ରଖିଥିଲେ ବି, ତେଣୁ ଦୀର୍ଘକାଳୀନ ହାର ଲାଗେ ନାହିଁ (ଧାରା 74(2) ଓ (3))।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'ବିକ୍ରି ଖର୍ଚ୍ଚ ବ୍ଲକର ମୂଲ୍ୟ କମାଏ ନାହିଁ; ଲାଭ ହେଲେ ହିଁ ଏହା ଗଣାଯାଏ (ଧାରା 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27ର ଅବକ୍ଷୟ: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 ମାର୍ଚ୍ଚ 2027ରେ ବ୍ଲକର ମୂଲ୍ୟ $1, ଆସନ୍ତା ବର୍ଷ ଏଠାରୁ ଆରମ୍ଭ।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜି ଲାଭ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜି କ୍ଷତି: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 ଦିନ ବ୍ୟବହାର: ଅଧା ହାର'),
    ('^(\\d+) days in use: full rate$',
     '$1 ଦିନ ବ୍ୟବହାର: ପୂରା ହାର'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'ବିକ୍ରି ମୂଲ୍ୟ ପ୍ରଥମେ ପୂରା ହାରର ମୂଲ୍ୟରୁ, ତାପରେ $1 ଦିନରୁ କମ ବ୍ୟବହୃତ ସମ୍ପତ୍ତିରୁ ବାଦ ଦିଆଯାଇଛି, ଯେପରି ରିଟର୍ଣ୍ଣର ଅବକ୍ଷୟ ଅନୁସୂଚୀରେ ହୋଇଆସିଛି।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
