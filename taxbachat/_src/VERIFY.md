# TaxBachat: facts still to be verified

Date: 10 December 2026. For a chartered accountant, or the owner, to check in one sitting.

This is every fact on the site that was marked as unconfirmed in the source, or that came from a secondary source or our own rule of thumb. It was built from a sweep of `tools/`, `data/` and `static/t/` for "unverified", "not confirmed", "to be checked", "check the treaty", "rule of thumb", "per mapping tables", "secondary source" and similar, plus a list of known open items. Plain "assumes" lines that only state a modelling choice (a growth rate, an inflation figure) are not listed.

Items are grouped by topic, with the ones that change a tax figure for most users first. Status is **open** or **resolved**. A resolved item was settled on 10 December 2026 by reading the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025, CG-DL-E-22082025-265620) or the Income-tax Rules, 2026 (Notification No. 22/2026, G.S.R. 198(E), 20 March 2026). Both were read from TaxGuru's copies of the Gazette text, because incometaxindia.gov.in refuses automated fetches; confirm against the Gazette page when quoting. Finance Act 2026 was read from TaxGuru's copy for slabs only. The public list of open items is the page `verification-status`, built from `tools/verify_page.py`; keep the two in step.

Section numbers below are the 2025 Act's unless marked "old".

## 1. Income tax figures (most users)

| # | Claim as shown on the site | Where (page slug, file:line) | What to check it against | Status |
|---|---|---|---|---|
| 1 | Slabs for 2025-26 and 2026-27 are identical in `TB.tax` (0 to 4L nil, 5% steps to 30% above 24L; std deduction 75,000; rebate to 12L) | all tax calculators; `static/tax.js:22-23` | Section 202(1) table of the Act; Finance Act 2026 text for any change | Resolved: section 202(1) of the Act has the same table (Nil to 4L, 5%, 10%, 15%, 20%, 25%, 30% above 24L). Finance Act 2026 (TaxGuru copy) amends no slab. 87A rebate and the 75,000 deduction were not re-read. |
| 2 | House property loss: set off up to 2 lakh against other income in the old regime only; none in the new regime | `home-loan-tax-calculator` `tools/allowances.py:357`; `multiple-incomes` guide `tools/guides.py:675`; `static/tax.js` | Sections 109(1)(b), 110 and 202(2)(b)(ii) of the Act | Resolved: 109(1)(b) allows 2 lakh set-off; 110 carries the rest forward 8 years; 202(2)(b)(ii) bars the set-off in the new regime. Source: Act text as above. |
| 3 | Option to leave the new regime: "file Form 10-IEA by the due date" (business income); "the 2025 Act form number is not confirmed" | `presumptive-tax-calculator` `tools/business_tax.py:151`; `freelancer-tax-calculator` `tools/business_tax.py:401`; `static/t/fguide-lib.js:108,236`; `tax-notice-risk-checker` `static/t/nr-check.js:69` | Rule 136 of the Rules, 2026; section 202(4) | Resolved, and a correction is needed elsewhere: rule 136 says the option under section 202(4) is exercised in the return of income under section 263(1). No separate form is mentioned. `notice_risk.py:71` now says so; `business_tax.py`, `fguide-lib.js` and the `nr-check.js` rule "option form not filed" still describe a form. Fixed 10 December in `notice_risk.py` and `nr-check.js`; `business_tax.py` and `fguide-lib.js` still to be fixed. |
| 4 | Cash receipt of 2 lakh or more is barred (old 269ST, now section 186; the "to be checked" hedge was removed 10 December) | `health-insurance-cover-calculator`/`marriage-expense-planner` `tools/plan_extra.py:14,209` | Section 186 of the Act | Resolved: section 186(1), "Mode of undertaking transactions": no person shall receive 200000 or more in a day, per transaction or per event except by account payee cheque, draft, ECS or prescribed electronic mode. |
| 5 | Cash donation above 2,000 gets no 80G deduction (section 133) | `tax-notice-risk-checker` `tools/notice_risk.py:67` | Section 133 of the Act | Resolved: section 133(5): deduction for a donation over 2000 only if paid by a mode other than cash. |
| 6 | Landlord's PAN needed when rent is over 1 lakh a year (Form 124, once 12BB) | `hra-calculator` `tools/allowances.py:120`; `tax-notice-risk-checker` `tools/notice_risk.py:66`; `documents-checklist` `tools/documents.py:469` | Rule 205 of the Rules, 2026 (evidence of claims to employer, Form 124) | Resolved: rule 205(1) requires Form 124; the table asks for the landlord's name, address and PAN where aggregate rent in the tax year exceeds 100000. |
| 7 | Section 115BBH (30% on crypto, no deduction except cost) has a new number | `crypto-tax-calculator` `tools/global_equity.py:73,94` | Table in section 194(1) of the Act | Resolved: section 194(1), Table Sl. No. 4: any income from transfer of a virtual digital asset, 30%, no deduction except cost of acquisition. |
| 8 | TDS on crypto: 1% of sale value; thresholds 10,000 / 50,000 (section 194S, now 393(1)) | `tds-rate-finder` `tools/tds_tcs.py:122`; `crypto-tax-calculator` `tools/global_equity.py:94` | Section 393(1) Table Sl. No. 8(vi) and its threshold table | Resolved: Sl. No. 8(vi) applies; threshold is 50,000 where the payer is an individual or HUF with no business income (or turnover up to 1 crore business / 50 lakh profession in the year before) and 10,000 for others. The 1% rate itself was not re-read; check the rate column. |
| 9 | Report levels: 10 lakh for most transactions, 30 lakh for property | `tax-notice-risk-checker` `tools/notice_risk.py:70`, `static/t/nr-check.js:63`, `tests/notice_risk.json:28` | Rule 237 of the Rules, 2026 (statement of financial transactions) | Resolved, and the figure was wrong: property purchase, sale, gift or joint development is reported at 45 lakh (or stamp duty value 45 lakh), not 30 lakh. 10 lakh stands for cash deposits and withdrawals, bond receipts and card bills paid by other than cash (1 lakh in cash). Fixed in those three files; test updated. |

## 2. Salary perquisites and allowances

| # | Claim as shown on the site | Where | What to check it against | Status |
|---|---|---|---|---|
| 10 | Company car: 5,000 / 7,000 a month (not 8,000 / 10,000); 2,000 / 3,000 if you pay private running; driver plus 3,000 | `company-car-perquisite-calculator` `tools/allowances.py:512,546`; `salary-structure-optimiser` `tools/structure.py:121`; break `car-from-your-employer` `data/salary.py:374` | Rule 15(3), Table II of the Rules, 2026 | Resolved: Table II, item 1(c): 5000 (engine up to 1.6 litres or electric) and 7000 (above), plus 3000 if chauffeur; item (ii): 2000 and 3000. The 8,000 / 10,000 figures do not appear in the Rules. |
| 11 | Hotel on arrival tax-free for 15 days or less on a transfer; otherwise lower of bill and 24% of salary | `relocation-allowance-calculator` `tools/salary_extra.py:81,96` | Rule 15, hotel accommodation | Resolved: hotel accommodation is valued at the lower of actual charges and 24% of salary, except where provided for no more than 15 days in aggregate on a transfer. Read in the Rules text; the whole stay is valued once 15 days are exceeded. |
| 12 | Transfer travel, packing and moving of goods are allowance-exempt | `relocation-allowance-calculator` `tools/salary_extra.py:5,81` | Rule 280(1)(a), (b), (c) | Resolved: rule 280(1) lists travel on tour or transfer, transfer, packing and transportation of personal effects, and daily charges on tour or journey. |
| 13 | A lump-sum relocation or settling-in allowance is taxable except what is spent and shown with bills; a move for a new job is treated like a transfer | `relocation-allowance-calculator` `tools/salary_extra.py:82,105` | Rule 280(1), Schedule III Sl. 12 and CBDT practice for new-job moves | Resolved 2026-12-10: Rules 2026 rule 280(1) lists travel on transfer, carriage of effects and daily charges; Act Schedule III item 12 exempts only to the extent actually spent (egazette.gov.in, Act and Rules gazettes). A settling-in lump sum is not listed, as the page says. Treating a move to a new employer as a transfer is practice, not Act text. |
| 14 | State professional tax slabs: Maharashtra, Karnataka 200 (300 in February) at 25,000; Gujarat 200 at 12,000; Telangana and Andhra 200 over 20,000; Goa unclear | `payslip-checker` `tools/structure.py:345-349`; state pages `data/states.py:110-118` | Each state's Professional Tax Act schedule and the Commercial Taxes Department notices | Open: from published guides; the state pages now say "slabs as last published; check the current slabs". The ₹2,500 a year deduction cap is not in dispute. |

## 3. Retirement savings and small savings

| # | Claim as shown on the site | Where | What to check it against | Status |
|---|---|---|---|---|
| 15 | NPS: only 60% of the corpus is tax-free; the rest taxed at slab rate (as we read it) | `nps-calculator` `tools/schemes_retire.py:453-457`; `retirement-corpus-calculator` `tools/goals.py:114,162`; breaks `data/savings.py:356`, `data/salary.py:132`; `static/t/goal-retirement.js:90` | Act's exempt-receipts schedule, item "Any payment from the National Pension System Trust"; PFRDA circular on 80% cash; any Finance Act 2026 change | Resolved 2026-12-10: Act Schedule III item 6 exempts up to 60% of the NPS payment on closure; Finance Act 2026 makes no change. Tax on the rest is our reading (the Act gives no exemption for it). |
| 16 | NPS lump sum up to 60% is tax-free | same places | the same schedule item | Resolved: the Act's schedule, item 6 (Gazette page 501), exempts payment from the NPS Trust on closure or opt-out if not more than 60% of the amount payable. (Finance Act 2026 text contained no NPS change.) |
| 17 | EPS pension = pensionable salary x years of service / 70, with a 25,000 wage ceiling and a 1,000 minimum | `epf-calculator` `static/t/sret-epf.js:52-58`; `tools/schemes_retire.py:15-22,244,274,287` | EPS 1995 scheme text (para 12) and EPFO circulars on the ceiling | Partly resolved 2026-12-10: the ₹25,000 wage ceiling from 17 Sep 2026 is confirmed by PIB PRID 2310811 (Cabinet approves raising the EPFO wage ceiling from ₹15,000 to ₹25,000) and PRID 2313790 (Ministry of Labour, 23 Sep 2026). Still open: the EPS formula (salary x service / 70) and the ₹1,000 minimum pension (EPFO sites return 403); the page now says "as last notified; check with EPFO". |
| 18 | Small savings rates for Oct to Dec 2026 (PPF 7.1%, Sukanya 8.2%, SCSS 8.2%, NSC and others) read from a TaxGuru copy of the DEA memorandum of 30 September 2026; Jan to Mar 2027 not yet out | `tools/schemes_save.py:3-8,31`; `tools/goals.py:78,134,246,262`; all five scheme pages | DEA memorandum and nsiindia.gov.in; the new quarter is due by 31 December 2026 | Resolved 2026-12-10 for the current quarter: NSI rate table (www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=132) shows rates unchanged from 1 April 2025: PPF 7.1, SSA 8.2, SCSS 8.2, NSC 7.7, MIS 7.4, KVP 7.5. January to March 2027 not yet announced. |
| 19 | RBI Floating Rate Savings Bonds 2020: 8.05% coupon (NSC 7.7% plus 0.35%) for 1 July to 31 December 2026; resets each 1 January and 1 July | `rbi-floating-rate-bonds-calculator` `tools/schemes_more.py:12-14` | RBI notification of 26 June 2020 and the guidelines of 2 April 2026; RBI press release for the 1 January 2027 coupon | Resolved 2026-12-10: RBI (Id=13365) sets the coupon at the NSC rate + 0.35%, reset each 1 Jan and 1 Jul; NSI gives NSC at 7.7%, so 8.05% for Jul-Dec 2026. |

## 4. Capital gains and investing

| # | Claim as shown on the site | Where | What to check it against | Status |
|---|---|---|---|---|
| 20 | ESOP tax deferral at an eligible start-up: "up to 48 months" (source title from TaxGuru) against the Act's wording | `esop-tax-calculator` `tools/global_equity.py:29,132`; `tools/assistant.py:502`; break `esop-tax-deferral-at-startups` | Section 289(3) of the Act | Resolved: tax is payable within 14 days of the earliest of 60 months from the end of the relevant tax year, sale of the shares, or leaving the employer. Under the old Act the 48 months ran from the end of the assessment year, which is the same date: 48 months after the end of the assessment year is 60 months after the end of the tax year. The site should say 60 months from the end of the tax year (section 289(3)). |
| 21 | Section 54B (farmland) new number "not confirmed"; Capital Gains Account | `capital-gains-exemption-calculator` `tools/property.py:188,230,232` | Sections 82, 83 of the Act | Resolved: section 83 is the farmland exemption (old 54B); section 82(2) and (4) cover deposit of unspent gains in the notified scheme (Capital Gains Accounts Scheme) and charge the unutilised amount under section 67 after the period. Sections 82, 85, 86 as stated on the page match. |

## 5. GST

| # | Claim as shown on the site | Where | What to check it against | Status |
|---|---|---|---|---|
| 22 | GST late fees: 50 a day (25 CGST + 25 SGST), 20 for nil returns, capped at 2,000 up to 1.5 crore turnover, 5,000 to 5 crore, 10,000 above; GSTR-4 50 / 20 / 2,000; nil returns 500 | `gst-due-dates` `tools/gst_business.py:123-124` | Section 47 CGST Act; CBIC notifications on the late fee caps (19/2021-Central Tax and later) | Resolved 2026-12-10 (except the cap above ₹5 crore): CBIC notifications 19, 20, 21/2021-CT give caps of ₹500 / ₹2,000 / ₹5,000 combined; 73/2017, 4/2018, 76/2018-CT give ₹50 a day (₹20 nil) combined; GSTR-4 ₹2,000 (₹500 nil) combined. |
| 23 | Registration limit 40 lakh for goods, 20 lakh for services; 10 lakh in Manipur, Mizoram, Nagaland, Tripura and "most special-category states" | `gst-registration-checker` `tools/gst_basics.py:145,152-153`; `small-business` guide `tools/guides.py:1295` | Notification 10/2019-Central Tax and the state-wise list in Notification 10/2017-Integrated and 2019 amendments | Resolved and corrected 2026-12-10: GST Council guide 'Registration under GST law' and Notification 10/2019-CT: goods ₹40 lakh (₹20 lakh in the special-category states); services ₹20 lakh, ₹10 lakh only in Manipur, Mizoram, Nagaland and Tripura. The page and tests were corrected. |
| 24 | Chit fund foreman's commission: GST at 18% | `chit-fund-tax-guide` `tools/chit_guide.py:131`; `chit-fund-return-calculator` `tools/chit.py` | Notification 11/2017-Central Tax (Rate) entry 15 as amended; 56th GST Council recommendations (September 2025) | Open: Notification 11/2017-CT(Rate) entry 15 gives 12% (6%+6%); no amendment up to January 2025 changes it. The 22 September 2025 amending notification could not be read, so both chit pages say 12% or 18%, not confirmed, and tell the reader to check the foreman's invoice. |

## 6. Chit funds

| # | Claim as shown on the site | Where | What to check it against | Status |
|---|---|---|---|---|
| 25 | Chit Funds (Amendment) Act, 2019: commencement date | `chit-fund-tax-guide` `tools/chit_guide.py:196` | The Central Government's commencement notification in the Gazette | Open: "a date the Central Government notifies; we could not confirm". |
| 26 | Foreman's commission cap raised from 5% to 7% (section 21(1)(b)); section 13 limits 3 lakh and 18 lakh | `tools/chit_guide.py:167,196`; `tools/chit.py:12`; `static/t/chitg-tax.js:28` | Act 41 of 2019 text on egazette.gov.in | Open: read from PRS and TaxGuru, not the Gazette. The pages now say "as last notified; check with the Registrar". |
| 27 | Sri Sivani Educational Society v. ITO, ITAT Visakhapatnam (year not confirmed) | `chit-fund-tax-guide` `tools/chit_guide.py:117` | ITAT order | Open. |

## 7. NRIs and treaties

| # | Claim as shown on the site | Where | What to check it against | Status |
|---|---|---|---|---|
| 28 | Treaty withholding rates by country (dividends, interest, royalties, fees) from a TaxGuru table; blank cells say "check the treaty" | `dtaa-benefit-checker` `tools/biz_dtaa.py:14-24,226`; `static/t/bd-dtaa.js:26-47` | The text of each treaty (incometaxindia.gov.in treaty pages) and the protocol in force | Open. |
| 29 | Article 11 interest ceilings: US, UK, Singapore, Canada, Australia 15%; UAE 12.5% | `nre-nro-calculator` `tools/nri_status.py:248-250`; `static/t/nri-acct.js:5` | Article 11 of each treaty | Open. |
| 30 | Form 67 for 2025-26 income due by 31 March 2027 (end of the assessment year) | `foreign-tax-credit-calculator` `tools/nri_tax.py:131-134` | Rule 128 of the 1962 Rules as it stood for 2025-26 and the Rules, 2026 | Open: the page says to check. |

## 8. Filing, dates, notices and languages

| # | Claim as shown on the site | Where | What to check it against | Status |
|---|---|---|---|---|
| 31 | TDS section and item numbers follow "secondary sources" | `tds-rate-finder` `tools/tds_tcs.py:214-216` | Section 393 tables of the Act | Open (crypto item 8(vi) checked, see #8). |
| 32 | Calendar dates marked "usual" (unchanged for years or reported only in secondary sources) | `calendar` `tools/tax_calendar.py:311` | The notification or portal for each date | Open: list the "usual" dates and check each. |
| 33 | Notice-risk cut-offs: AIS gap 1,000 and 1%; TDS above 26AS; refund 50,000 and half of TDS (High 1 lakh and 80%) | `tax-notice-risk-checker` `tools/notice_risk.py:64-69` | There is no source: this is the site's own heuristic | Open: owner to decide whether to keep, soften or remove. |
| 34 | Guides in Hindi, Tamil, Telugu, Bengali, Marathi, Gujarati, Kannada, Malayalam | `languages` and `hi/ ta/ te/ bn/ mr/ gu/ kn/ ml/`, `tools/_lang_*.py` | Native-speaker review for wording, numerals and legal terms | Open. |

## Count

**13 open rows (one partly resolved), 21 resolved rows** (34 rows). Updated 10 December 2026 after a fourth round of checks.

- Open rows (13): 14, 17 (partly), 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34.
- Resolved rows (21): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 18, 19, 20, 21, 22, 23.
- The public page `verification-status` shows 12 open points, not 13: rows 25 and 26 (the Chit Funds Amendment Act) are one point there. Row 15 (NPS above 60%) is resolved here and no longer on the page.
- Follow-up corrections for #3, #20 and #21 were made on 10 December 2026: the regime pages now say the old-regime choice is made in the return (rule 136), the ESOP deferral pages say 60 months from the end of the tax year (section 289(3)), and the property page gives section 83 for 54B.
