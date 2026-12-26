# Odia (or): native-speaker review checklist

STATUS in `__init__.py` is `"draft"`: the Odia was written with machine help (from the Hindi package, string by
string, with the English keys and regexes unchanged) and has not been read by an Odia-speaking reviewer. Set it to
`"reviewed"` (with the date and reviewer below) only once every box is ticked.

The package is imported as `importlib.import_module("tools.i18n.or")` (`or` is a Python keyword), so its modules use
relative imports (`from . import ui`, `from ..ui import SHORT`).

## What to read

- [ ] `ui.py` (E): labels, buttons, hints and the result sentences of the first six calculators, the site menu and
      footer, and (at the end) the skip link and copied / WhatsApp texts.
- [ ] `runtime.py` (P): the templates (the Odia side) of each pattern. `$1`, `$2`.. are numbers, dates or words the
      calculator fills in; check each sentence reads well with them in place (try the example inputs). Odia attaches
      case endings to nouns; after a placeholder they are written as a separate word (`$1 ରୁ`, `$1 ର`, `$2 ରେ`) so the
      figure stays clean. Check this reads naturally, or say where it should be joined. The block at the end covers
      "Copy result", "Share on WhatsApp" and the print sheet.
- [ ] `words.py` (W): "new"/"old", months, states and other fragments that are put inside sentences.
- [ ] `calc/<slug>.py`, one per page (20): PAGE (title, desc, h1, lede, small, secs) and the page's own E, W, P.
- [ ] Each built page at `or/<slug>/`, read in a browser with the example inputs and a few of your own;
      `node taxbachat/_src/tests/lang_or.js` lists English or Hindi left in the result, copy and WhatsApp text.
- [ ] Rendering: Odia conjuncts (କ୍ଷ, ଷ୍ଟ, ନ୍ତ, ର୍ଚ୍ଚ) and the ଼ nukta (ଡ଼, ଢ଼) on phones without an Odia font
      (static/i18n.css `--fOrya`: Oriya Sangam MN, Nirmala UI, Noto Sans Oriya/Odia, Lohit Odia, Kalinga).

## Terms chosen (check that these are what Odia readers use)

| English | Odia used | Note |
|---|---|---|
| tax | ଟିକସ | everyday word; ଆୟକର for income tax; କର kept in fixed names (ବୃତ୍ତି କର, ପୌର କର, ସମ୍ପତ୍ତି କର) |
| regime (new / old) | ବ୍ୟବସ୍ଥା (ନୂଆ / ପୁରୁଣା) | ନୂଆ rather than ନୂତନ (plainer) |
| deduction | କଟାଣ | standard deduction = ମାନକ କଟାଣ; check against ରିହାତି / ଛାଡ଼ in common use |
| exemption / tax break | ଛାଡ଼ | |
| rebate | ରିହାତି (rebate) | English kept in brackets |
| surcharge, cess | ସରଚାର୍ଜ (surcharge), ସେସ୍ (cess) | loanwords; Hindi used अधिभार / उपकर |
| marginal relief | ମାର୍ଜିନାଲ ରିଲିଫ୍ (marginal relief) | |
| advance tax | ଅଗ୍ରିମ ଟିକସ | |
| self-assessment tax | ସ୍ୱ-ମୂଲ୍ୟାଙ୍କନ ଟିକସ | |
| assessment year / financial year / tax year | ନିର୍ଦ୍ଧାରଣ ବର୍ଷ / ଆର୍ଥିକ ବର୍ଷ / ଟିକସ ବର୍ଷ | |
| refund | ରିଫଣ୍ଡ | ଫେରସ୍ତ in some sentences ("claim it back") |
| salary / basic pay / wages | ଦରମା / ମୂଳ ଦରମା / ମଜୁରି | ମଜୁରି only for "wages" (gratuity, labour codes) |
| payslip | ଦରମା ସ୍ଲିପ୍ (payslip) | |
| employer | ନିଯୁକ୍ତିଦାତା | "କମ୍ପାନୀ" is commoner in speech; check |
| professional tax | ବୃତ୍ତି କର | Odisha's own name for it |
| taxable / tax-free | ଟିକସଯୋଗ୍ୟ / ଟିକସମୁକ୍ତ | |
| capital gains; short / long term | ପୁଞ୍ଜିଗତ ଲାଭ; ସ୍ୱଳ୍ପକାଳୀନ / ଦୀର୍ଘକାଳୀନ | |
| loss | କ୍ଷତି | set off = ସମାୟୋଜନ; carried forward = ଆଗକୁ ନିଆଯାଏ |
| interest | ସୁଧ | |
| home loan; principal | ଗୃହ ଋଣ; ମୂଳ ଋଣ | |
| rent; tenant; landlord | ଭଡ଼ା; ଭଡ଼ାଟିଆ; ଘର ମାଲିକ | |
| turnover; receipts | ଟର୍ନଓଭର; ପ୍ରାପ୍ତି | |
| sole proprietor; firm; partner; director | ଏକକ ମାଲିକ; ଫର୍ମ; ଅଂଶୀଦାର; ନିର୍ଦ୍ଦେଶକ | |
| presumptive | ଅନୁମାନିତ (presumptive) | |
| withdrawal (SWP) | ଉଠାଣ | |
| stamp duty; stamp duty value | ଷ୍ଟାମ୍ପ ଶୁଳ୍କ; ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ | |
| buyer; seller | କିଣାଳି; ବିକ୍ରେତା | |
| pay (money) / enter (a figure) | ଦେବା, ପୈଠ / ଲେଖନ୍ତୁ | kept apart so "ଭରନ୍ତୁ" is not ambiguous |
| file (a return) | ରିଟର୍ନ ଦାଖଲ କରିବା | |
| resident / non-resident | ବାସିନ୍ଦା / ଅଣବାସିନ୍ଦା | |
| due date / last date | ଧାର୍ଯ୍ୟ ତାରିଖ / ଶେଷ ତାରିଖ | |
| shortfall | ନିଅଣ୍ଟ | |
| information, not advice | ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ | on every page |

Loanwords kept as English sounds (in Odia script): କାଲକୁଲେଟର, ରିଟର୍ନ, ଫର୍ମ, ସ୍ଲାବ୍, ପୋର୍ଟାଲ, ବ୍ରାଉଜର, ଲିଙ୍କ, ସେୟାର,
ମ୍ୟୁଚୁଆଲ ଫଣ୍ଡ, ୟୁନିଟ୍, ବ୍ରୋକରେଜ୍, ବୁକ୍ ପ୍ରଫିଟ, ପେରୋଲ, ଷ୍ଟେଟମେଣ୍ଟ, ଅଡିଟ୍, ବୋନସ, ଇନସେଣ୍ଟିଭ, ଲକ୍-ଇନ୍, ଗ୍ରାଚୁଇଟି,
ପେନସନ, ଡିଭିଡେଣ୍ଡ, ଇଣ୍ଡେକ୍ସେସନ୍, ଷ୍ଟେକିଂ, ମାଇନିଂ, ଏୟାରଡ୍ରପ୍, ଡିମାଟ, ଚାଲାନ, ଟୋକେନ, ଆଡଭାନ୍ସ, ଫି, ରିଫଣ୍ଡ.
Kept in English (Latin letters), as the rules require: section numbers (80C, 80CCD(1B), 234C, 393(1)), form names
(ITR-2, Form 16, Form 141, Form 26AS), abbreviations (TDS, TCS, HRA, PF, NPS, CTC, DA, PAN, AIS, UPI, SIP, SWP, NAV,
STT, LLP, HUF, TAN, TRACES), Act names in English where the Hindi kept them (Finance Act, 2026; Schedule VDA), and the
statutory quotations on the TDS late-fee page ("every month or part of a month", "is deducted").

## Specific things to check

- [ ] Figures: Latin digits with Indian grouping (₹12,00,000) everywhere; never Odia digits (୧୨୩). The amount readout
      under rupee fields says ହଜାର / ଲକ୍ଷ / କୋଟି and "about" is ପାଖାପାଖି.
- [ ] The full stop is the danda । (U+0964, shared with Devanagari). Check it is preferred over "." in result lines.
- [ ] Tone: plain everyday Odia, not literary. In particular: ସ୍ୱ-ମୂଲ୍ୟାଙ୍କନ, ନିର୍ଦ୍ଧାରଣ, ପରିପକ୍ୱତା, ଅବମୂଲ୍ୟନ,
      ସମାୟୋଜନ, ପୁଞ୍ଜିଗତ: are there commoner words?
- [ ] "regime" phrases built from W (`$1 ବ୍ୟବସ୍ଥା` with $1 = ନୂଆ / ପୁରୁଣା) and the comparisons "X ବ୍ୟବସ୍ଥାରେ Y
      ବ୍ୟବସ୍ଥା ତୁଳନାରେ ... କମ୍" (word order was changed from the Hindi so the sentence reads in Odia order).
- [ ] Months (ଜାନୁଆରୀ ... ଡିସେମ୍ବର) and state names in `words.py`.
- [ ] Gender/plural agreement is not marked in Odia verbs; check honorific forms (ଆପଣ + -ନ୍ତି / -ନ୍ତୁ) are used
      consistently for "you".
- [ ] The language picker and the page say "ଓଡ଼ିଆରେ" in titles ("... କାଲକୁଲେଟର ଓଡ଼ିଆରେ").

## Review record

- Reviewer: ______  Date: ______  Pages read: ______

## round-64

- [ ] `calc/reinvestment_deadline_tracker.py` (page or/reinvestment-deadline-tracker/): the reinvestment last dates for a long-term gain (sections 82, 85, 86): the form labels, the status words, the clawback warnings and the two "Before you rely on it" sections. Machine-assisted draft: check the terms for "Capital Gains Account Scheme" (kept close to English), "lock-in" and "deposit", and that section numbers (82, 85, 86, 54, 54EC, 54F) are as in English.
- [ ] `calc/business_limits_meter.py` (business-limits-meter): the business limits meter: PAGE, the form, the status of each limit, the notes and the four patterns (verdict, receipts line, share of receipts, share text).
- [ ] `calc/penalty_and_waiver_calculator.py` (or/penalty-and-waiver-calculator/): ଜରିମାନା (penalty), ଛାଡ଼ (waiver), କମ୍ ଆୟ ଦେଖାଇବା (under-reporting), ଭୁଲ ତଥ୍ୟ (misreporting), ନିର୍ଧାରଣ ଅଧିକାରୀ; ଧାରା ନମ୍ବର ଇଂରାଜୀ ପରି।
<!-- round-64 tax-demand-interest-calculator -->
- [ ] `calc/tax_demand_interest_calculator.py` (tax demand interest calculator, section 411, old 220): PAGE, E and P. Terms chosen here: notice of demand = “ଦାବି ନୋଟିସ”; instalments, waiver and appeal = “କିସ୍ତି, ଛାଡ଼ ଓ ଅପିଲ”. The month-counting words are copied from this package's TDS late interest page. Machine-drafted: check that the 30-day last date, the 1% a month interest, the instalment (411(5)), waiver (411(7)) and appeal (411(12)) sentences read naturally.
- [ ] `calc/appeal_deadline_and_fee_calculator.py` (appeal-deadline-and-fee-calculator: last date, fee and form for an
      income tax appeal, sections 358 and 362). Terms chosen: Commissioner (Appeals) = କମିଶନର (ଅପିଲ); Appellate Tribunal =
      ଅପିଲେଟ ଟ୍ରିବ୍ୟୁନାଲ; rectification = ସଂଶୋଧନ (rectification) ଆଦେଶ; waiver application (section 440) = ଛାଡ଼ ଆବେଦନ (ଧାରା 440). Check that the legal names
      read naturally and that "notice of demand" and "grounds of appeal" in brackets are clear.
<!-- round-64 rent-arrears-calculator -->
- [ ] `calc/rent_arrears_calculator.py` (or/rent-arrears-calculator/: rent arrears and unpaid rent recovered later, section 23, old 25A): PAGE, E and P. Terms chosen: arrears of rent = “ବକେୟା ଭଡ଼ା”; unrealised rent = “ଅନାଦାୟୀ ଭଡ଼ା”; income from house property = “ଗୃହ ସମ୍ପତ୍ତିରୁ ଆୟ” (as on the rental income page). Machine-drafted: check that the 30% and 70% sentences read naturally.
<!-- round-64 business-asset-sale-calculator -->
- [ ] `calc/business_asset_sale_calculator.py` (or/business-asset-sale-calculator/: depreciation and sale of a business asset, sections 33, 41(1)(c) and 74(2), (3)): PAGE, the form, the result, notes and patterns. Terms chosen: block of assets = ସମ୍ପତ୍ତିର ବ୍ଲକ; depreciation = ଅବକ୍ଷୟ; written-down value = ଲିଖିତ ମୂଲ୍ୟ (WDV); short-term capital gain = ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜି ଲାଭ. Machine-drafted: check that the block, written-down value and short-term gain sentences read naturally and that section numbers are as in English.
<!-- round-64 tax-time-limits-checker -->
- [ ] `calc/tax_time_limits_checker.py` (or/tax-time-limits-checker/: is a notice in time, sections 270(4), 270(9), 282 and 287(8)): PAGE, E and P. Terms chosen: Scrutiny notice (section 270(8)) = ଯାଞ୍ଚ (scrutiny) ନୋଟିସ (ଧାରା 270(8)); Notice to show cause (section 281) = କାରଣ ଦର୍ଶାଅ ନୋଟିସ (ଧାରା 281); Notice about escaped income (section 280) = ଛାଡ଼ିଯାଇଥିବା ଆୟର ନୋଟିସ (ଧାରା 280); Rectification = ସଂଶୋଧନ (rectification). Machine-drafted: check that the time-limit sentences (nine months, three months, four years and three months, six years at ₹50 lakh) read naturally and that section numbers are as in English. Also adds the "What next" label "Is the notice in time?" to calc/appeal_deadline_and_fee_calculator.py.

- [ ] `calc/return_routes_2026_27.py` (return-routes-2026-27: 2026-27 due date, belated, revised and updated return windows, the
      section 428 fees and section 423 interest). Terms chosen: belated = ବିଳମ୍ବିତ; revised = ସଂଶୋଧିତ; updated return = ଅଦ୍ୟତନ ରିଟର୍ନ (ITR-U); condonation = ବିଳମ୍ବ କ୍ଷମା; late fee = ବିଳମ୍ବ ଫି. Check that the route names and the fee
      sentences read naturally.
- [ ] `calc/property_buyer_checklist.py` (or/property-buyer-checklist/: the property buyer tax checklist: TDS and its dates, the stamp duty value gap, the cash limit, the NRI seller). Terms: stamp duty value = ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ (as in this package's property TDS page); seller = ବିକ୍ରେତା; non-resident = ଅଣ-ବାସିନ୍ଦା (NRI); income from other sources = ଅନ୍ୟ ଉତ୍ସରୁ ଆୟ. Check that the cash-limit and gap sentences read naturally.
<!-- round-64 defective-return-checker -->
- [ ] `calc/defective_return_checker.py` (or/defective-return-checker/: which of the four rule 166(1) conditions makes a return defective, how to fix it, the 15 days of section 263(7)(a)): PAGE, E and P. Terms chosen: defective return = ତ୍ରୁଟିପୂର୍ଣ୍ଣ ରିଟର୍ଣ୍ଣ; updated return = ଅପଡେଟେଡ ରିଟର୍ଣ୍ଣ; invalid = ଅବୈଧ; Assessing Officer = ଆସେସିଂ ଅଫିସର (as on the appeal page). Portal button names stay in English.
<!-- round-64 lock-in-break-tax-checker -->
- [ ] `calc/lock_in_break_tax_checker.py` (or/lock-in-break-tax-checker/: a house sold, a policy stopped or a deposit broken too early, Schedule XV paragraphs 4 and 5, sections 82 and 86): PAGE, the form, the result, notes and patterns. Terms chosen: lock-in = “ଲକ୍-ଇନ୍”; added back = “ପୁଣି ଯୋଡ଼ାଯାଏ”; safe date = “ସୁରକ୍ଷିତ ତାରିଖ”; deduction = କଟିହେବା (ଡିଡକ୍ସନ); exemption = ଛାଡ଼; capital gains = ପୁଞ୍ଜି ଲାଭ. Machine-drafted: check that the item names and the safe-date lines read naturally.
<!-- round-64 amt-calculator -->
- [ ] `calc/amt_calculator.py` (or/amt-calculator/: alternate minimum tax, section 206(2), old 115JC): PAGE, the form, the result, notes and patterns. Terms chosen: alternate minimum tax = ବିକଳ୍ପ ସର୍ବନିମ୍ନ କର (AMT); adjusted total income = ସମନ୍ୱିତ ମୋଟ ଆୟ; regular tax = ସାଧାରଣ କର; credit carried forward = ଆଗକୁ ନିଆଯାଉଥିବା କ୍ରେଡିଟ. Machine-drafted: check that the adjusted total income, regular tax and credit sentences read naturally and that section and form numbers are as in English.

<!-- round-64 compliance-penalty-finder -->
- [ ] `calc/compliance_penalty_finder.py` (or/compliance-penalty-finder/: fees and penalties for missed filings, sections 427 to 430, 439 to 471 as the Finance Act, 2026 changed them): PAGE, form, result, notes and patterns. Terms chosen: fee = “ଫି”; penalty = “ଜରିମାନା”; most it can be = “ସର୍ବାଧିକ”. Machine-drafted: check that the fee/penalty distinction reads naturally, and that section numbers (427, 428(c), 454, 465(1)(d)) and old numbers (234E, 271B, 271FA) are as in English.

<!-- round-64 nri-share-fund-tax-calculator -->
- [ ] `calc/nri_share_fund_tax_calculator.py` (nri-share-fund-tax-calculator: NRI tax on Indian shares and mutual funds, sections 196, 197, 198 and 156, TDS refund or balance): PAGE, E and P. Terms chosen: non-resident = ଅଣ-ବାସିନ୍ଦା; resident = ବାସିନ୍ଦା; basic exemption = ମୌଳିକ ଛାଡ଼ ସୀମା; rebate = ରିବେଟ୍; short-term / long-term gains = ସ୍ୱଳ୍ପକାଳୀନ / ଦୀର୍ଘକାଳୀନ ଲାଭ; listed = ତାଲିକାଭୁକ୍ତ; surcharge = ସରଚାର୍ଜ; cess = ସେସ୍; refund = ରିଫଣ୍ଡ. Machine-drafted: check that the rule that the unused basic exemption and the rebate are for residents only reads clearly, and that the quoted words of the Act read naturally.
<!-- round-64 corporate-action-cost-calculator -->
- [ ] `calc/corporate_action_cost_calculator.py` (or/corporate-action-cost-calculator/: the cost and holding date of each lot after a bonus issue, a rights issue or a demerger; sections 90(6), 73 and 2(101)): PAGE, E and P. Terms chosen: bonus issue = ବୋନସ ଇସ୍ୟୁ, rights issue = ରାଇଟ୍ସ ଇସ୍ୟୁ, demerger = ଡିମର୍ଜର, lot = ଲଟ, allotment = ଆବଣ୍ଟନ (allotment), rights entitlement = ରାଇଟ୍ସ ଅଧିକାର, net book value = ନିଟ ବୁକ ଭାଲ୍ୟୁ, net worth = ନେଟୱର୍ଥ, long-term = ଦୀର୍ଘମିଆଦି. Machine-assisted draft: a native reader should check that the verdict and copy lines read naturally.
<!-- round-64 reit-invit-distribution-calculator -->
- [ ] `calc/reit_invit_distribution_calculator.py` (or/reit-invit-distribution-calculator/: a REIT or InvIT payout split into taxable and exempt parts, the specified sum of section 92(2)(k) and the new cost per unit, sections 223 and 72(4), Schedule V Sl. 3 to 5): PAGE, the form, the result, notes and patterns. Terms chosen: payout = ପେଆଉଟ୍; repayment of debt or capital = ଋଣ ବା ପୁଞ୍ଜି ଫେରସ୍ତ; specified sum = ନିର୍ଦ୍ଦିଷ୍ଟ ରାଶି (specified sum); issue price = ଇସ୍ୟୁ ଦର; exempt = ଛାଡ଼ପ୍ରାପ୍ତ; dividend = ଡିଭିଡେଣ୍ଡ (dividend). Machine-drafted: check that the repayment and specified-sum lines read naturally and that section numbers are as in English.
<!-- round-64 bonus-dividend-stripping-checker -->
- [ ] `calc/bonus_dividend_stripping_checker.py` (or/bonus-dividend-stripping-checker/: is a loss on shares or units bought just before a record date ignored, section 175(8) to (10); the cost moved to bonus units): PAGE, the form, the result, notes and patterns. Terms chosen: record date = ରେକର୍ଡ ତାରିଖ; loss ignored = ଛଡ଼ାଯାଇଥିବା କ୍ଷତି; buying window = କିଣିବା ଅବଧି; selling window = ବିକିବା ଅବଧି; exempt dividend or income = ଟିକସମୁକ୍ତ ଡିଭିଡେଣ୍ଡ ବା ଆୟ. Machine-drafted: check that the window and verdict lines read naturally with dates filled in.
<!-- round-64 bond-debenture-tax-calculator -->
- [ ] `calc/bond_debenture_tax_calculator.py` (or/bond-debenture-tax-calculator/: a listed or unlisted bond or debenture, a market-linked debenture or a zero-coupon bond sold or redeemed; sections 2(101), 76 and 197, TDS under 393(1)): PAGE, the form, the result, notes and patterns. Terms chosen: listed = ତାଲିକାଭୁକ୍ତ; unlisted = ତାଲିକାଭୁକ୍ତ ନଥିବା; market-linked debenture = ମାର୍କେଟ-ଲିଙ୍କଡ୍ ଡିବେଞ୍ଚର; zero-coupon bond = ଜିରୋ-କୁପନ୍ ବଣ୍ଡ; short-term / long-term = ସ୍ୱଳ୍ପକାଳୀନ / ଦୀର୍ଘକାଳୀନ; capital gain = ପୁଞ୍ଜିଗତ ଲାଭ; indexation = ଇଣ୍ଡେକ୍ସେସନ୍. Machine-drafted: check that the type names and the loss and TDS notes read naturally.
