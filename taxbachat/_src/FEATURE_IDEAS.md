# Feature ideas ledger

Used by the feature-scout agent so it never proposes the same thing twice.
Every round adds: the date, what was proposed, what was built, and what was rejected (with the reason).

## Already built (as of 2026-12-15, 157 calculators)

- **business**: business-expense-calculator, e-invoice-e-way-bill-checker, freelancer-tax-calculator, gst-calculator, gst-composition-calculator, gst-due-dates, gst-export-checker, gst-itc-calculator, gst-registration-checker, msme-payment-tracker, presumptive-tax-calculator, tax-audit-checker
- **family**: child-income-clubbing-calculator, couple-tax-planner, education-loan-80e-calculator, family-pension-tax-calculator, gift-tax-calculator, health-insurance-80d-calculator, huf-tax-calculator, parents-tax-planner, senior-citizen-tax-calculator
- **filing**: ais-matcher, ca-handoff-pack, documents-checklist, form-16-reader, income-heads-finder, intimation-143-1-checker, itr-filing-guide, late-filing-fee-calculator, notice-explainer, pre-filing-checklist, refund-estimator, revised-return-checker, sections, tax-notice-risk-checker, tds-reconciliation, updated-return-calculator, which-itr-form
- **invest**: capital-gains-exemption-calculator, capital-gains-statement-analyser, crypto-tax-calculator, dividend-tax-calculator, esop-tax-calculator, fo-tax-calculator, foreign-shares-tax-calculator, gold-tax-calculator, intraday-tax-calculator, mutual-fund-tax-calculator, property-capital-gains-calculator, rsu-tax-calculator, share-capital-gains-calculator, sip-capital-gains-calculator, tax-loss-harvesting-calculator
- **money**: car-loan-tax-calculator, chit-bid-decision, chit-fund-return-calculator, education-cost-planner, emergency-fund-calculator, emi-calculator, ev-tax-benefit-calculator, fd-vs-debt-fund-calculator, form-15g-15h-checker, goal-savings-calculator, health-insurance-cover-calculator, home-loan-prepayment-calculator, home-loan-tax-calculator, inflation-calculator, life-insurance-cover-calculator, marriage-expense-planner, multiple-properties-tax-calculator, pan-aadhaar-link-guide, rent-vs-buy-calculator, rental-income-tax-calculator, retirement-corpus-calculator, tcs-calculator, tds-rate-finder
- **nri**: dtaa-benefit-checker, foreign-tax-credit-calculator, india-days-tracker, nre-nro-calculator, nri-property-tds-calculator, repatriation-calculator, residential-status-calculator, rnor-calculator, schedule-fa-helper
- **salary**: bonus-tax-calculator, bulk-tax-calculator, company-car-perquisite-calculator, compare-job-offers, employee-tax-briefing-pack, employer-nps-calculator, first-job-tax-calculator, full-and-final-settlement-calculator, gratuity-calculator, hra-calculator, in-hand-salary-calculator, it-employee-tax-planner, leave-encashment-calculator, march-tax-saver, payroll-investment-declaration, payslip-checker, pro-family-multi-year-plan, pro-investment-plan, pro-life-events-plan, pro-monthly-tax-plan, pro-other-income-plan, pro-plan-tracker, pro-retirement-plan, pro-salary-restructuring, pro-scenario-compare, professional-tax-planning, regime-breakeven-finder, relocation-allowance-calculator, rent-receipt-generator, rent-to-parents-calculator, salary-arrears-relief-calculator, salary-hike-calculator, salary-simulator, salary-slip-decoder, salary-structure-optimiser, two-employers-tax-calculator
- **schemes**: atal-pension-yojana-calculator, elss-calculator, epf-calculator, kvp-calculator, nps-calculator, nps-vatsalya-calculator, nsc-calculator, ppf-calculator, rbi-floating-rate-bonds-calculator, scss-calculator, sukanya-samriddhi-calculator, tax-saver-fd-calculator
- **tax**: advance-tax-calculator, deduction-checker, income-tax-calculator, income-tax-slab-calculator, interest-234-calculator, marginal-relief-calculator, missing-tax-benefits, old-vs-new, tax-by-year-comparison, tax-gap-score, tax-health-card, tax-saving-plan, what-changed-for-me, which-regime-quiz
- **vehicle**: car-buy-lease-or-cash-calculator, ev-vs-petrol-cost-calculator, flat-vs-reducing-rate-calculator, vehicle-down-payment-planner, vehicle-loan-balance-transfer-calculator, vehicle-loan-eligibility-calculator, vehicle-loan-emi-calculator, vehicle-loan-offer-comparison, vehicle-loan-prepayment-calculator, vehicle-total-cost-of-ownership

Also built: the 8-step salary tax planner (pro-*), Fill from your documents, Send to HR pack, Year tracker, Scenario compare, per-state pages, Hindi pages, offline support, salary-slip decoder with OCR, EV tax-saving tips.

## Rounds

### Round 1 (2026-12-15)
- Built: rent-tds-calculator, property-purchase-tds-calculator (money); old-to-new-form-finder (filing). Linked from tds-rate-finder and the section finder.
- Proposed, not built: belated-vs-updated-return-decider (overlaps belated-return-2025-26, late-filing-fee-calculator, updated-return-calculator, revised-return-checker); year-end-tax-checklist (overlaps march-tax-saver, advance-tax-calculator).
- Rejected: live NAV or market-data tools (no network calls); any page that looks like Form 141; a separate Form 121 explainer (form-15g-15h-checker exists).
- Still to confirm officially: rent TDS test per month vs ₹6 lakh a year; deduction month for rent TDS; co-owner share test; higher of price and stamp duty value; Form 140's old number; Form 141 covering rent; Form 168 vs 26AS/AIS wording.

### Round 2 (2026-12-15)
- Built: disability-deduction-calculator (family; old 80U/80DD/80DDB, sections 154/127/128); buyback-tax-calculator (invest; ordinary shareholders only). Linked from share-capital-gains-calculator.
- Deferred (need Act text that could not be opened; egazette.gov.in fails certificate checks from here and incometaxindia.gov.in blocks automated fetches): donation-80g-calculator (section 133 adjusted total income), loss-setoff-planner (speculative loss years, ₹2 lakh house-property limit under the 2025 Act), agricultural-income-tax-calculator (partial integration in the new regime).
- Rejected: cash-transaction-limits checker and TDS-deductor interest/late-fee calculator (no checked facts in the site's data); commuted pension (guide exists); NPS withdrawal tax (nps-calculator covers it).
- Still to confirm: promoter buyback rates (Finance Act 2026 clause 34); 80DD plus 80DDB for the same person; HUF eligibility; who counts as a dependant for 80DDB.

### Round 3 (2026-12-15)
- Built: deposit-interest-tax-calculator (money; per-bank TDS 10%/20%, 80TTA/80TTB, tax after TDS); employer-perks-tax-checker (salary; gifts ₹15,000, loans ₹2 lakh, meals ₹200, education ₹3,000 and hostel ₹9,000 a month per child).
- Next round candidate: returning-nri-planner (nri; connect residential-status-calculator, rnor-calculator, nre-nro-calculator, schedule-fa-helper; reuse their JS cores).
- Rejected: GST small-seller path tool (gst-registration-checker, gst-composition-calculator, gst-itc-calculator, gst-due-dates cover it); gift/family transfer planner (gift-tax-calculator, child-income-clubbing-calculator, couple-tax-planner); data backup (built in My TaxBachat); FAST-DS calculator (window closes 31 Dec 2026); small savings rate table (needs current rates); senior all-in-one planner (overlaps senior-citizen-tax-calculator).
- Still to confirm: meal above ₹200 taxed on the excess or in full; month-by-month loan perk valuation; co-operative society and small finance bank interest for TDS; interest accrued vs credited.

### Round 4 (2026-12-15)
- Built: returning-nri-planner (nri; year-by-year RNOR/ROR after moving back, which income becomes taxable, account and filing steps); business-cash-flow-planner (business; 12-month receipts, GST, TDS, tax set-aside, advance tax dates, GST limit warning, lower-TDS Form 128 panel with a client worksheet).
- Folded in: the lower-TDS certificate check is a panel inside business-cash-flow-planner, not a separate tool (lower-tds-certificate guide exists).
- Rejected: "this month" deadlines page (Calendar exists); co-owned or vacant property tool (rental-income-tax-calculator, multiple-properties-tax-calculator); retirement exit combiner (full-and-final-settlement-calculator); education fee tools.
- Still to confirm: Schedule FA "ROR only" vs "every year" wording (hedged on the page); FCNR deposit duration, NRE redesignation timing and foreign retirement accounts (not covered); the ₹10,000 lower-TDS cut-off is a site rule of thumb, not a legal limit; cash-flow tax is spread in proportion to receipts.

### Round 5 (2026-12-15)
- Built: life-insurance-maturity-tax-calculator (money; death payout exempt, 10%/15% of sum assured, ₹5 lakh traditional cap from April 2023, ₹2.5 lakh ULIP cap from February 2021, 2% TDS on the income part); winnings-tax-calculator (invest; lottery, game show, horse race and online game winnings at 30% plus cess, TDS per win above ₹10,000, balance or refund).
- Deferred: refund-interest-calculator (rate, 10% rule and 2025-Act section all unverified).
- Rejected: donation-80g, loss-setoff, agricultural-income (still deferred from round 2); EPF excess-interest tool (epf-calculator covers it); 80GG tool (guide and myth exist; not in the new regime); small-savings rate table (needs current rates).
- Still to confirm: pre-2012 policy premium limit; which policies are taxed once several cross ₹5 lakh; ULIP gain treatment and surrender before maturity; 194BA net-winnings formula; online gaming ban wording; surcharge on large wins.

### Round 6 (2026-12-15)
- Built: deposit-return-calculator (money; bank FD cumulative and payout, RD, Post Office MIS and Time Deposit; user-entered rates; maturity, yearly interest, TDS at one bank, tax with vs without, post-tax and real yield). Fixed on merge: year column showed as money.
- Deferred (figures only from secondary sources): business-structure-comparator (firm/LLP 30% rate, partner remuneration cap and its 2025-Act section, company 22%/25% surcharge); ups-vs-nps-calculator (UPS pension rules, tax parity with NPS).
- Rejected: cash-transaction checker (no checked facts); small-savings rate table (live rates); LLP-only or company-only calculators; salary TDS mid-year top-up (pro-monthly-tax-plan covers it); 2025 Act section mapper (sections page and form finder exist).
- Still to confirm: tax on cumulative-deposit interest year by year vs at maturity (hedged); Post Office scheme limits and tenures (not stated).

### Round 7 (2026-12-15)
- Built: lock-in-tracker (schemes; ELSS per purchase, PPF end of 15th full tax year, NSC/tax-saver FD/SCSS 5 years, SSY 21 years, NPS at 60; .ics, JSON, kept in this browser); capital-gain-type-finder (invest; holding period and short/long-term per the site's calculators' own rule, routes to the right calculator, no tax maths). Fixed on merge: visitor-facing "repo" wording; hedged inherited debt fund units.
- Next round candidate: family-return-tracker (filing; per-person status, due dates from tax_calendar, 30-day e-verify; confirm 2026-27 due dates and the e-verify window first).
- Rejected: standalone e-verify helper (filing guide covers it); TDS-credit year check (tds-reconciliation, ais-matcher); surcharge explainer (marginal-relief-calculator); personal deadline calendar (Calendar .ics exists); cost inflation index lookup (property-capital-gains-calculator).
- Still to confirm: leap-day lock-in convention (shows 1 March); PPF/SCSS extensions and SSY partial withdrawal (not modelled); bonds, REIT and InvIT holding periods; whether inherited debt fund units use the previous owner's date for the April 2023 rule.

### Round 8 (2026-12-15)
- Built: family-return-tracker (filing, family; per-person status, 2026-27 due dates copied from tax_calendar with their "set"/"usual" labels and a build check that they still match, e-verify within 30 days of filing, .ics/JSON, PAN-like names cleared); advance-tax-payment-log (tax, business; 15/45/75/100% targets, presumptive single 15 March date, ₹10,000-or-more threshold, shortfall per date, next amount due; no interest maths).
- Deferred: notice-response-tracker (the 30-day reply rule for a proposed adjustment has no official source in the repo).
- Rejected: document retention guide (periods not in the repo); 80G donation register (80G deferred); e-verify countdown (folded into family-return-tracker).
- Still to confirm: official source for the "usual" 2027 due dates (non-audit business, audit, transfer pricing); the portal's exact 30-day count and the result of missing it; advance tax dates applied unchanged to other tax years; the 90% test wording for payments by 31 March.

### Round 9 (2026-12-15)
- Built: tds-deductor-ledger (business, filing; payer's year ledger built from the tds-rate-finder rows: per-payee running limits with catch-up on "all" rows, 194C single/yearly limits, no-PAN rate, monthly deposit dates incl. 30 April for March, Form 140 and Form 131 dates, .ics/JSON/CSV). Rows left out: 194IA, 194IB, 194M (challan-cum-statement), 194N (bank deducts), 194O (seller PAN/Aadhaar test), salary and non-resident rows.
- Rejected: extra-income-keep-calculator (salary-hike, bonus and marginal-relief calculators cover it); section-80c-chooser (deduction-checker, tax-saving-plan, lock-in-tracker; current rates would be user-entered); Schedule AL helper (₹1 crore limit not in the repo); VRS/retrenchment (full-and-final-settlement-calculator).
- Still to confirm: Form 131 dates taken as statement due date + 15 days; rupee rounding of TDS; ledger works for 2026-27 only.

### Round 10 (2026-12-15)
- Improved (no new page): share-capital-gains-calculator and mutual-fund-tax-calculator gained "How did you get them?" (bought / inherited, gift or will): previous owner's cost and holding period count (Income-tax Act 2025 s.73(1) Table Sl. 1, 2(101)(c), 90(9)-(10), as cited in the inherited-property entry); 2018 floor by the previous owner's date; debt fund units keep the round-7 hedge with an optional "date you got the units". Default unchanged; share links carry the choice.
- Deferred (rules not in the repo; the Act PDF on incometaxindia.gov.in returns Access Denied here): loss-carry-forward-register (speculative 4-year limit, set-off order); corporate-action-cost-calculator (allotment-date rules, demerger cost split).
- Rejected: HRA / in-hand / advance-tax changes (already handled); 87A on special-rate income (tax.js handles it); joint-loan split (covered).
- Note: proposals are now mostly improvements to existing tools; new-page gaps are thin.

### Round 11 (2026-12-17)
- Built: loss-carry-forward-register (invest, filing; losses by year and type, set-off against this year's income, oldest first, carry-forward and expiry, late-return warning, old vs new regime for house property loss); epf-withdrawal-tax-calculator (salary; tax-free after 5 years or a forced exit, TDS from the tds_tcs row with the no-PAN rate, Form 121 note, hedged split of the taxable parts before 5 years, rough extra tax).
- Also: layout fixes across all four looks and tests/layout.js (every page x 4 looks x 6 widths).
- Deferred: advance-tax "reduce from this quarter" panel (weak, no new source).
- Still to confirm (official pages returned 403 here): speculation loss carry-forward period (shown as 4 years, unconfirmed); house property loss in a late return under the 2025 Act; EPF pre-5-year split (employer share as salary, own share only to the extent of 80C claimed); whether EPF TDS applies at exactly ₹50,000 (repo row says above ₹50,000; the older rule cut TDS from ₹50,000; page flags it).

### Round 12 (2026-12-17)
- Built: must-i-file-itr-checker (filing; basic exemption from tax.js for regime and age, plus the non-income triggers: deposits, electricity, foreign travel, TDS+TCS, turnover, professional receipts, foreign assets; "must file" / "probably don't have to" / "worth filing" for refunds, losses, director, unlisted shares); 31 December deadline card on the home page, calculators hub and filing category (belated 2025-26 return closes 31 Dec 2026; revised open to 31 Mar 2027 with a fee after 31 Dec; dates from config.DEADLINES with a build check; hides itself after the date; hidden without JS).
- Ledger correction: round 5's deferred refund-interest-calculator already exists inside refund-estimator (tools/returns.py); do not build it again.
- Deferred: listed-bond-and-debenture-tax-calculator (holding period and rate for listed bonds not in the repo).
- Still to confirm: every non-income filing trigger threshold (VERIFY.md row 35; old 139(1) seventh proviso and Rule 12AB, now reported as section 263); whether director / unlisted shares are a duty to file (shown as "worth checking").

### Round 13 (2026-12-17)
- Verified: Form 39 (section 157) replaces Form 10E for arrears/advance salary relief from tax year 2026-27 (incometax.gov.in income-tax-forms FAQ 15 and 19, read 17 Dec 2026); every page now says Form 39 for 2026-27 onward and Form 10E for 2025-26 and earlier. VERIFY.md row 31 Form 39 half resolved.
- Hedged everywhere: Form 44 (and Form 45) "reported to replace Form 67 from tax year 2026-27 (unconfirmed)"; Form 67 for 2025-26 and earlier.
- Improved: the calculators' existing "Print or save as PDF" button now prints a summary (date, your inputs, result, "Information, not advice. Not an official computation or form" footer), forces a plain white palette in every look, shows only with JS; English and Hindi. About 29 calculator-style pages outside tools.js (salary pages, old-vs-new, salary-simulator) do not have it yet.
- Rejected: Form 44/45 calculator (a form, not a sum; unconfirmed); more Hindi calculators (needs native review, VERIFY row 34).
- Still open: Form 44/45 and Rule 76 (official page not reachable here); VERIFY row 30 Form 67 due date.

### Round 14 (2026-12-17)
- Verified: Form 67 is due by the return due date (incometax.gov.in form67-faq and return-applicable-1, quoted 17 Dec 2026); pages now say "file Form 67 with your return"; the later end-of-assessment-year date is mentioned only as reported. VERIFY row 30 open but mitigated.
- Verified: ITR-1 bars (director, unlisted shares, foreign asset or signing authority, foreign income, losses, income above ₹50 lakh, 194N) from return-applicable-1; must-i-file-itr-checker now says "You cannot use ITR-1" for those. VERIFY row 35 partly resolved (filing thresholds still open).
- Improved: print summary now shared (TB.printSummary in site.js) and added to old-vs-new (English and Hindi) and the 25 salary pages; 8 other quick calculators already had it.
- Still open: Form 44/45 under rule 76 (official pages 403 here); non-income filing thresholds.

### Round 15 (2026-12-17)
- Checked the site's key filing claims against incometax.gov.in help pages: no contradictions. Confirmed and cited: belated return by 31 Dec 2026 with ₹1,000 / ₹5,000 fee; revised return to 31 Mar of the AY from AY 2026-27; e-verify within 30 days or the return is treated as not filed (condonation possible); ITR-1 up to two house properties and its exclusions; ITR-4 exclusions; updated return 48 months, one per year, no refund increase. Recorded in VERIFY.md "Confirmed on the e-filing portal".
- Added: which-itr-form question for more than ten goods vehicles (44AE, rules out ITR-4); 9 chooser test cases.
- Still hedged: revised-return fee after 31 Dec; updated-return additional-tax percentages; Form 44/45; non-income filing thresholds.

### Round 16 (2026-12-17)
- Checked tax payment, Form 121 and Form 128 claims against incometax.gov.in help pages: no contradictions.
- Added: "How to pay tax online" list on advance-tax-calculator, the self-assessment tax guide and the pre-filing checklist (ITNS 280N; minor heads 100/300/400/500; AY 2026-27 for 2025-26 income; CRN valid 15 days; wrong-head payments claimed in the return or via the Assessing Officer; head 500 not refundable). Old s.197 certificate for 2026-27 stays valid (lower-TDS pages). Form 121 eligibility unchanged under s.393(6).
- Hedged: Form 121 depository declaration from 1 Apr 2027 (not on the help page; VERIFY row 36).
- Not reached / still open: PAN-Aadhaar fee amount, Form 26QB/26QC successors, Form 121 thresholds, refund/AIS/26AS help pages.

### Round 17 (2026-12-17)
- Fixed (portal did not support the site): PAN-Aadhaar guide said reactivation takes "up to 30 days" (removed; the Link Aadhaar FAQ gives no period); payment step now "pay the ₹1,000 fee as the portal directs" (minor head 500 per the ITNS 280N FAQ; keep the challan copy). Refund estimator said "ask for a reissue from the same place"; now the manual's route (Services > Refund Reissue > create request, validated bank account, e-verify, Transaction ID, View Refund Reissue Request) and a "Refund failed? Steps" list.
- Added to rectification guide (rectification FAQ): after 4 years file rectification with the AO; a submitted request cannot be withdrawn; one request of a type at a time; keep the 15-digit reference number.
- Confirmed and cited: ₹1,000 PAN-Aadhaar fee, exempt groups, inoperative-PAN effects (no refund, no interest for the period, higher TDS/TCS).
- Next: AIS FAQ (https://www.incometax.gov.in/iec/foportal/ais-faq), Challan Correction FAQ, ITR-2/3, Form 26, TDS on property.

### Round 18 (2026-12-17)
- Added: Challan Correction (e-filing portal FAQ): once per challan; assessment year within 7 days, major/minor head within 30 days; AY 2020-21 onward, minor heads 100/300/400; then the Assessing Officer. On advance-tax-calculator, pay-self-assessment-tax-before-filing and pre-filing-checklist.
- Softened: AIS feedback options no longer named ("choose the option that fits, as listed on the portal"), since the AIS FAQ does not list them.
- Added: AIS facts on ais-matcher (PDF/JSON/CSV; modified value shown beside reported; TIS pre-fills the return; 26AS only TDS/TCS from AY 2023-24; feedback can be changed any number of times; acknowledgement).
- Next: ITR-3 page, Form 26 / tax audit help, TDS on property (26QB successor), outstanding demand help, 26AS help.

### Round 19 (2026-12-17)
- Fixed (incomplete): presumptive pages said "ITR-4 (ITR-3 above ₹50 lakh)"; now one shared phrase (ITR4_OR_3) lists the portal's ITR-4 bars (director, unlisted shares, foreign assets/income, STCG or 112A above ₹1.25 lakh, loss to carry forward, deferred ESOP tax, special-rate income); ITR-4 for residents other than NOR. Source: incometax.gov.in individual-business-profession help.
- TDS on property/rent: certificate downloaded from TRACES (Form 141 FAQ 22); deposit within 30 days of month end (FAQ 11) and Schedule E from 1 Oct 2026 (FAQ 1) cited.
- Tax audit: Form 26 merges 3CA/3CB/3CD for tax year 2026-27, report due 30 Sep 2027; old forms for AY 2026-27 due 30 Sep 2026; thresholds unchanged (income-tax-forms FAQ 28-30). Calendar audit date now "set".
- Next: response-to-outstanding-demand help (FAQ URL 404'd), 26AS mismatch FAQ (undated), ITR-3 page.

### Round 20 (2026-12-18)
- Added (respond-to-outstanding-demand FAQ): three responses incl. disagree in full or part with listed reasons; pay the undisputed part; no response means the demand is confirmed and may be adjusted against a refund or shown payable against the PAN. "Agreeing is final" not added (not in the FAQ text).
- Added (e-Proceedings guide): Pending Actions > e-Proceedings > View Notice; adjournment only for officer notices; 139(9) agree with corrected return or disagree with reason; partial/full response, remarks up to 4,000 characters, attachments up to 5 MB, keep the Transaction ID.
- Reworded: defective return (139(9)) response time now "the time given in the notice; the e-Proceedings FAQ says 15 days from receiving it, or the time the notice specifies; you can ask for an extension".
- Checked: no page says seniors get a higher basic exemption in the new regime (myth cards correctly say it is false). The portal's senior-citizen page states one; it looks stale and is not cited.
- Note: a dashboard test that prints "Saved yesterday" can flake when run across midnight.
- Next: 26AS help, NRI and HUF help pages, condonation-of-delay help; or a non-verification improvement (round 20 suggested a "last checked against the portal" note per page).

### Round 21 (2026-12-18)
- Added: "Filing after the delay is condoned" on itr-filing-guide (e-filing service requests manual: get condonation approved first; filing type 139(9A) after condonation u/s 119(2)(b); offline utility only; enter the order's DIN and date; no time limit stated), with a pointer from belated-return-2025-26.
- Checked NRI residency against the portal's non-resident FAQ (182 days; 120 days for visiting citizens or persons of Indian origin with income over ₹15 lakh; deemed resident 6(7); NOR 9 of 10 years or 729 days in 7; status per tax year; 115G now 216): calculators matched; the assistant now names persons of Indian origin too. Cited on residential-status-calculator and returning-nri-planner.
- Not found on the portal help pages: Form 10F/TRC, HUF help, Form 26AS help, Form 12BB. Treaty rows 28-29 stay open.
- Decided against a per-page "checked against the portal" badge: every page already shows its last-checked date and sources; one date per page would overclaim.
- The e-filing help pages are now largely covered; future rounds should look for new user needs or improvements.

### Round 22 (2026-12-18)
- Ask: 8 new curated answers linking 21 guides that no answer reached (VRS/retrenchment; tax-free receipts: scholarships, Agniveer, MACT interest, disaster compensation, gallantry/disability pensions; Sikkim and Scheduled Tribe; Mahila Samman, PMVVY, tax-free bonds; uniform/phone/internet/disability transport allowances and the ended ₹15,000 medical reimbursement; reverse mortgage; book/patent royalty; uninsured senior's medical bills, new-employee deduction). Text copied from each guide's own line, hedges kept.
- Fixed: donations now say "Form 114 (once Form 10BE)" everywhere (Ask, deduction checker, documents, advisor, filing guide), matching the donations-80g guide.
- Added: build warning "Ask coverage: N guides without an answer"; N = 21 now (e.g. commuted-pension, hostel-allowance, nsc, political-donations-80ggc, shares-bought-before-february-2018). Next round: cover these.

### Round 23 (2026-12-18)
- Ask coverage now 0: every guide is linked from an Ask answer. 7 new answers (commuted and family pension; employer housing, loans and group cover; travel/daily and hostel allowances; NSC; presumptive tax for goods vehicles; paying family for real work; foreign retirement accounts 89A) and 6 answers extended (donations: 80GGC, 80GGA; shares: pre-Feb 2018; property: pre-2001, within 10% of circle rate; saving property gains: 54B, farmland acquisition; home loan: family loan, house property loss; rental: arrears/unrealised rent). Text from each guide's own line.
- Wording: goods-vehicle answer says "per tonne of each heavy vehicle's registered GVW" (accurate, and keeps "how to lose weight" from matching a tax answer).

### Round 24 (2026-12-18)
- Built: proof tracker on payroll-investment-declaration (tick each declared item's proof; extra tax and extra monthly TDS if unproven, from the page's own engine; new-regime items show "no effect"; unproven first, "x of n"; employer proof date with days left or "date passed: claim it in your return"; landlord PAN flag above ₹1 lakh rent; saved in this browser, cleared by Reset).
- Built: return-routes-2025-26 (filed or not, need a change, any date: belated open to 31 Dec 2026 with the late fee; after that, updated return and filing after condonation; revised to 31 Mar 2027 with the repo's hedged fee note; then updated return). Dates from config.DEADLINES with build checks; linked from the belated and revised pages and the deadline card.
- Rejected: shared "try an example" button (thin evidence, many files).

### Round 25 (2026-12-18)
- No bug found in tax.js. Added 19 boundary tests, each checked by an independent slab calculation: new-regime rebate marginal relief (₹12,75,001 → ₹1; ₹13,00,000 → ₹26,000; ₹13,50,000 → ₹74,100); old-regime ₹5 lakh cliff (₹5,50,001 → ₹13,000); senior and super-senior old slabs at ages 59/60/79/80 and non-resident at 70; surcharge marginal relief at ₹50 lakh (old and new); new-regime 25% surcharge cap at ₹5 crore; old 37% band; 2024-25 ₹7 lakh rebate relief. Copied key cases into old-vs-new and salary-page tests.
- Income tax page now explains the new-regime relief above ₹12 lakh and the old-regime ₹5 lakh cliff.
- Year label "Tax year X" added to results that used the header year without naming it (8 tools seen); tax.js counts fallbacks (TB.tyc), no figure changed.
- Deferred: small-savings minimum-deposit card (PPF/SSY/NPS minimums and penalties not sourced in the repo).

### Round 26 (2026-12-18)
- Quality pass on calculators outside tax.js: no JS-versus-guide disagreement, no bug. Added 35 boundary tests, each worked independently first:
  - Gratuity: exactly 5 years vs a day short; 6-month rounding; ₹20 lakh cap used; uncapped non-covered amount above ₹20 lakh. Leave encashment: one-day shortfall; cap used; amount-only at the 10-month limit and ₹1 over.
  - Shares: bought 31 Jan vs 1 Feb 2018 (grandfathering); LTCG exactly ₹1.25 lakh vs ₹1,25,100. Property: bought 22 vs 23 July 2024 (indexation option); indexed cost above the price.
  - HRA: rent exactly 10% of salary and ₹1 over; 80GG never negative and at the ₹5,000 a month cap. Advance tax: ₹1 under the 12% and 36% safe limits; 15 vs 16 December; age exactly 60. Home loan: ₹2 lakh interest cap and ₹1 over; 80EE/80EEA leftovers; let-out loss ₹2 lakh and ₹1 over.
- Gap noted (not a bug): gratuity calculator has no "paid while still in the job" option, though data/salary.py says it is taxed.

### Round 27 (2026-12-18)
- Gratuity calculator: new "Still working (paid during the job)" option; whole amount taxable as salary, per data/salary.py ("Gratuity paid while you are still in the job is taxed"); 5-year test, formula and ₹20 lakh limit not applied.
- Rent TDS without PAN: result now shows a range (e.g. ₹60,000 to ₹1,44,000) with the old 194-IB last-month cap marked "not confirmed for the 2025 Act"; VERIFY row 37 opened.
- 80D: note when premium and bills are both entered: bills count only for a senior with no health insurance (arithmetic unchanged; one field can cover an insured and an uninsured senior).
- Tests added (all worked independently, no disagreements): 80D combinations and caps; employer NPS at the ₹7.5 lakh combined cap and ₹1 over, accretion; crypto gifts and 1% TDS at ₹50,000/₹50,001 and a custom threshold; rent TDS small cases.
- Not reviewed yet: monthly salary TDS.

### Round 28 (2026-12-18)
- Quality pass finished: no bug in monthly TDS or in-hand. Added 10 monthly-TDS tests (₹12,75,000/₹12,75,001 and ₹13 lakh relief; October joiner; previous employer pay and TDS, incl. TDS above the year's tax; ₹10,000 advance-tax line; age 59 vs 60; bonus in the joining month; LTA not prorated for part-year, since the exemption is the travel cost) and 4 EMI tests (0% rate, 1 month, amount 0, largest amount at 8.5% for 30 years).
- Hindi: 19 more parity input sets (53 total) found English sentences in Hindi result panels on the HRA and advance-tax pages; translated them and the other branches of the same functions (no arithmetic changed; machine-assisted, VERIFY row 34). The test now fails if a Hindi calculator page has no parity case.
- Noted: EMI at ₹1,000 crore, 50%, 30 years shows 361 instalments (rounding leaves a few rupees); extreme, not fixed yet.

### Round 29 (2026-12-18)
- EMI: the last scheduled instalment clears the rounding balance (₹1,000 crore at 50% for 30 years now 360 EMIs, not 361); no existing figure changed.
- Hindi: menu, footer and link labels translated (about 90 entries, e.g. Tax breaks = कर छूटें, Tax calendar = कर कैलेंडर, Home loan = गृह ऋण); official source titles stay English. The shared dictionary moved from each page into the cached assets/hi.js: Hindi pages 149-162 KB → 30-42 KB; English pages don't load it. Tests: each Hindi page under 100 KB, no English chrome labels, dictionary precached by the service worker.
- Accessibility check: no visible unlabelled form controls and no unnamed buttons across the built site.

### Round 30 (2026-12-18)
- Calculators hub: removed the duplicate tool list (tb-hub) and keywords already in each card's text; search reads the visible cards. 204 KB → 112 KB raw (45.9 → 27.7 KB gzip). Same results for 12 test searches; one false match removed ("itr-4" no longer finds rent TDS through run-together keywords).
- Ask page: tools come from the precached tools.json (same origin; works offline); answers redo once tools arrive; empty break fields left out. 259 KB → 197 KB raw (73 → 54 KB gzip). Ask still answers from breaks and Q&A if tools.json fails.
- Home page left as is (removing per-row aliases would save only about 5 KB gzip).
- New test: tests/slim_pages.js (size budgets, search parity, favourites/recents, late and offline Ask tool links).

### Round 31 (2026-12-18)
- UX from search landings. Salary pages: "Compare old and new regime at ₹N lakh" button under the lede; links to old-vs-new, salary-simulator and hra-calculator carry ?salary=N and follow edits in the mini calculator (in-hand and slab calculators skipped: their fields are CTC / income after deductions, not salary).
- Guides: 47 guides get a "Work out your <topic>" button after the lede, from an explicit GUIDE_CALC map in build.py (build fails if a mapped slug is missing); HRA calculator gets "Try sample numbers" (labelled as sample, not saved). Build warns about 30 more guides that could get a button (next: add the clear ones).
- Fixed a test gap: the salary-page link check skipped links with a query string; it now checks them (5,209 checks).
- Not done: example result on an empty old-vs-new form (risk of mistaking it for the user's own figure).
- New tests: tests/salary_ctas.js, tests/guide_ctas.js.

### Round 32 (2026-12-18)
- 24 more guides got a "Work out your <topic>" button (71 total), each checked against the calculator's purpose: e.g. belated-return-2025-26 → late-filing-fee-calculator, revised-return-2025-26 → revised-return-checker, choose-the-cheaper-regime and standard-deduction → income-tax-calculator, inherited-property and property-bought-before-2001 → property-capital-gains-calculator, meal vouchers / employer gifts / interest-free loans → employer-perks-tax-checker, 80DDB → disability-deduction-calculator.
- 6 guides deliberately without a button (no calculator works out their main figure): business-expenses, chit-fund-gain-reporting, life-insurance-premium, lower-tds-certificate, no-return-at-75-with-pension-and-interest, reply-to-a-mismatch-notice. Build warning now clean.

### Round 33 (2026-12-18)
- Home: "Plan my tax saving" and "How much room is left before 31 March" buttons after the lede (no planner link before); planners link back to "Browse all 163 breaks" (count from the data).
- Which ITR form: "Quick start" presets (salaried only → ITR-1; salary + shares/funds → ITR-2; freelancer/professional and small business, presumptive → ITR-4), visible pressed state, nothing preselected; next-step links to itr-filing-guide and, for presumptive, presumptive-tax-calculator.
- Refund estimator: "Already filed and waiting for your refund?" block before the form (not e-verified, bank account not pre-validated, mismatch, adjusted against a demand, failed refund → reissue), all from the page's existing text and citations; claim-a-tds-refund links to it.
- Merge note: build.py conflicted on the calculator-page header line (planner back link vs refund "pre" block); both kept, built output checked.
- New tests: home_ctas.js, itr_presets.js, refund_waiting.js.

### Round 34 (2026-12-18)
- Advance tax: the guide's h1 was "Pay advance tax by 15 December" (stale from 16 Dec); now "Pay advance tax on time: the four dates". Both the guide and advance-tax-calculator show a "Next advance tax date" strip computed in the browser from the existing INSTALMENTS table (e.g. 15 March 2027, 100%; "all dates have passed" after 15 March); hidden without JS; removed after 31 March 2027.
- Residential status: hints for days, the 4- and 7-year day totals, years as non-resident and Indian income; "Next steps" links to returning-nri-planner, NRI property TDS pages and the portal's non-resident help.
- Share and mutual fund calculators: clearer first question ("Did you buy the shares you sold, or inherit them?") with a one-line hint; after a non-zero result, links to advance-tax-calculator, which-itr-form ("short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2") and capital-gains-statement-analyser.
- New tests: advance_tax_next.js, residential_hints.js, cg_next_steps.js.

### Round 35 (2026-12-18)
- Stale-date audit. Fixed what goes stale on 1 Jan 2027: small-savings quarter now one constant (config.RATE_QTR) read by 10 rate pages and the goal tools; a "Rates are reset every quarter; check the current rate on India Post or the National Savings Institute" line always shows, plus "These were the rates for October to December 2026" from 1 Jan (data-from). Belated-return guide retitled "Belated return for 2025-26"; from 1 Jan shows "This window has closed; see your options" → return-routes-2025-26. FAST-DS (foreign-tax-credit-on-rsus) and the Odisha/Telangana EV road-tax waivers show "This was due to end on 31 December 2026; check whether it was extended" from 1 Jan.
- New generic site.js [data-from]; break fields ends / ended_text / ended_link; state rows ends.
- Build lint (warnings): STALE_TEXT + stale_lint() prints "Stale soon" within 14 days and "STALE" after. Today: 7 items for 31 Dec 2026 (rates quarter, RFRB coupon, PPF next-quarter note, FAST-DS, belated, 2 EV waivers).
- MAINTAINER: when the January-March 2027 small-savings rates are notified (late Dec), update config.RATE_QTR and the rates; also RFRB coupon and the PPF "next quarter" note.
- Next round: the 31 March 2027 batch (home/hub "before 31 March" wording, ~40 guides with "by 31 March", biz-common.js hard-coded 2026 instalment dates, revised return 2025-26 closing, 2021-22 updated-return window).

### Round 36 (2026-12-18)
- 31 March 2027 batch, all date-aware (unchanged until 31 March; switches on 1 April 2027): home lede line, "How much room is left before 31 March" button → "Plan next year's tax saving", menu "Before 31 March" → "Tax saving", salary-simulator step, 31-March hub note. Day counts already blank when past (checked).
- 34 guides with a 31 March deadline get "Tax year 2026-27 ended on 31 March 2027. The same steps apply for 2027-28, by 31 March 2028." from 1 April.
- Closing windows: revised-return-2025-26 (→ return routes) and the 2021-22 updated-return window ("the oldest year you can still update is 2022-23", consistent with the 48-month rule confirmed in round 15).
- JS: biz-common.js instalment dates now roll with the tax year (15 June 2027 … 15 March 2028 after 31 March); biz-cashflow passes the year; adv-core.js notes the year has ended. No tax arithmetic changed.
- The copy-paste prompt (textarea) reworded to be right before and after the date.
- Lint covers these; tests/stale_dates.js checks 20 Mar and 2 Apr 2027 on 12 pages.

### Round 37 (2026-12-18)
- Filing season (from 1 April 2027): a site-wide strip "Tax year 2026-27 has ended. These calculators use the 2026-27 rules — use them to file your 2026-27 return (due 31 July 2027; 31 August 2027 with business income without audit). Rates for 2027-28 have not been added yet." (also in Hindi); year picker's first option reads "2026-27 (file now)"; value unchanged. Config NEXT_YEAR_RATES=False removes the strip once 2027-28 slabs are added. Due dates now constants in tools/filing_guide.py.
- Fixed site.js dated(): an element with both start and end dates could show before its start.
- Dated JS text switches after its date (India time): filing guide's filing step (late return to 31 Dec 2027 with the existing fee text), forms note after 31 Mar, simulator and deduction checker after 31 July, business tools (15 March advance tax, 31 Aug / 30 Sep / 31 Oct dates), pay-first, qw-march, itax-advance. No arithmetic changed; wording reused from the site.
- Lint: 21 more STALE_TEXT rows through 31 Dec 2027 (incl. lint-only rows for family_returns.py, guides.py, tax_calendar.py 2027 rows, struct-two.js).
- Kept: the NSC example's "2027-28 ₹7,700" line (interest a deposit earns that year, not a 2027-28 rate), allowlisted in the test.
- New tests: filing_season.js, filing_dates.js.
- Rejected: placeholder or estimated 2027-28 slabs; auto-switching the default year to 2027-28.

### Round 38 (2026-12-18)
- One test command: `python3 tests/all.py [--fast] [--date YYYY-MM-DD] [--strict]` (build first, then validate/links/seo, then all node tests 4 at a time; auto-discovers tests/*.js; table with timings; build's Stale/Warning lines in the summary; exit 1 on any failure). Fast ≈ 90 s; full ≈ 14-16 min (layout on every page is the longest).
- Pinned date: tests/clock.js (via serve.js) pins every browser to noon IST on TB_TODAY; run.js JSON files/cases can carry "today".
- Full suite run as of today, 2027-01-05 and 2027-04-10: 27/27 each after fixes. Found and fixed a real bug: after 31 March 2027 the Hindi march-tax-saver page showed its "window has closed" message in English (now translated). quick_wins_march.json and home_ctas.js now pin their dates.

### Round 39 (2026-12-18)
- FIXED an error from round 11: the loss-carry-forward-register carried new-regime house-property loss forward. The portal (return-applicable-3 and -1, section 24(b) table, new regime) says the loss "cannot be set off against any other heads in schedule CYLA and cannot be carry forward to further years". Register now marks it "Lost: new regime" (same-year HP income only); old-regime brought-forward losses kept with a "check before relying on it" warning. late-filing-fee-calculator's "what a late return gives up" row also corrected. VERIFY.md confirmed line added.
- New MAINTAINING.md (quick start, quarterly small-savings update with all 13 files, yearly switch, STALE_TEXT lint and a what-expires-when table, VERIFY.md, adding tools/guides, release checklist); tests/maintaining_doc.py checks every named code identifier and path still exists.
- Rejected: separate house-property loss planner (the register covers it); per-page "checked" badge (rejected in round 21).

### Round 40 (2026-12-18)
- Rule audit of early tools against portal pages: no disagreement in 8 rules (87A amounts and resident-only; ITR-1 bars; 80TTA/80TTB/80D/80CCD(1B)/80C/80CCD(2) limits; 80GG limits). Citations added to VERIFY.md.
- 80GG: portal says Form 10BA is mandatory with its acknowledgement number in Schedule 80GG; deduction checker, HRA calculator and HRA guide now say "File Form 10BA (now Form No. 31) ... Schedule 80GG". Form No. 31 replacing 10BA recorded as NOT confirmed on the portal.
- Noted: the portal's return-applicable-1 still says "One House Property" for ITR-1; the ITR-1 FAQ says up to two (site follows the FAQ). return-applicable-3's new-regime 87A row is out of date (₹20,000 / ₹7 lakh); not cited for that.
- Not confirmed on the portal: new-regime 87A on special-rate income; old-regime 87A against 112A; gift relatives list; 80GG own-house condition.
- Next audit targets: family pension deduction, HRA with own house, TDS thresholds, 44AD/44ADA conditions (look for ITR-2/3/4 FAQs).

### Round 41 (2026-12-18)
- Rule audit: family pension, HRA/80GG, 194A/194J thresholds and presumptive limits show no contradiction with portal pages (caps not stated there stay unconfirmed).
- Likely disagreement: rent TDS. The site tests ₹6 lakh on the yearly total; the Department's brief and the section 393 table (seen only in search snippets) say "₹50,000 for a month or part of a month". No official source opened here (incometaxindia.gov.in and indiabudget 403; India Code fails TLS on its side; portal pages silent). So the arithmetic is unchanged but every rent row and the rent calculator now say: the official threshold is worded per month; a month above ₹50,000 may need TDS even if the year is below ₹6 lakh; check before relying on it. VERIFY open row 38. The individual/HUF rent calculator already tests month by month.
- Checked: the presumptive pages already carry the ITR-4 bars (ITR4_OR_3, round 19); no change.
- MAINTAINER: confirm the rent threshold wording in the enacted text; if monthly, switch the rent rows to a per-month test.

### Round 42 (2026-12-18)
- old-vs-new and salary-simulator: "Copy link" with the user's inputs (validated on load, query stripped), and they now appear in Recent (TB.recent in site.js); /my/ no longer lists them twice.
- Home: "Pick up where you left off" strip for returning visitors (up to 3 recent calculators with "Last time: …"; escaped; unknown slugs and bad data ignored).
- Empty states: all 15 most-used calculators already showed a hint; gratuity and NPS now update the hint after the first field. tests/empty_states.js guards it.
- New tests: share_recent.js, home_continue.js, empty_states.js.
- USER RULE from now on: at least 5 features per round, built in parallel.

### Round 43 (2026-12-18) — 5 features in parallel
1. "What next" links under results (generic `next=` tool field, build-checked slugs): gratuity, leave encashment, EPF, PPF, NPS, HRA (+ Hindi), home-loan tax.
2. Accessibility: role="status" on all calculator result panels; "Skip to calculator" link; visible focus outlines ≥5:1 in all 4 looks (inputs no longer lose their outline); reduced motion turns off transitions, animations and smooth scrolling.
3. Guides without a calculator: "Related tools" line on the 6 skip-list guides; build fails if a guide links to itself or to nothing.
4. Advance tax: "No advance tax needed" under ₹10,000; shortfall note links to interest-234-calculator with the user's figures.
5. Size budgets (raw and gzip, +10%) on the 12 largest pages and big assets (tests/page_budgets.js; --update to regenerate).
- Possible unused scripts (heuristic, unverified): itax-lib.js on income-tax-calculator; care-common.js on education-loan-80e; nri-status.js on 4 NRI tools. Next round: confirm and remove if unused.
- Skipped from the scout list: share links for gratuity/PPF etc. (already present via tools.js) and a regime explainer (old-vs-new already explains why a regime wins).

### Round 44 (2026-12-18) — 5 features in parallel
- What-next links on 10 investment calculators (tests/next_links_invest.js).
- Print summary on the salary simulator (`#sprint`, TB.printWire).
- What-next links on 12 salary and business tools, with Hindi labels.
- Hindi parity: 28 rare-input cases (hindi.js now 81 input sets) and translated result messages.
- Unused scripts dropped (itax-lib on income-tax-calculator, care-common on education-loan-80e, nri-status on 3 NRI pages; kept on returning-nri-planner); what-next links on 20 NRI, GST, loan and family tools. Merge fix: duplicate `next=` on senior-citizen-tax-calculator removed.

### Round 45 (2026-12-18) — 6 features in parallel
- New page `tax-year-converter` ("Which year is it?"): FY / AY / tax year and which Act applies, sourced from the e-filing portal's new-Act FAQ (Q8, Q21); linked from return-routes-2025-26 and itr-filing-guide.
- New page `ppf-ssy-keep-alive-checker`: yearly minimums and revival cost from the 2019 scheme texts (India Post copies). The PPF ₹50 fee (once or per year) is unclear in the text, so it is hedged there and now everywhere else too (VERIFY row 39).
- Ask: 5 seasonal answers (missed belated deadline, missed advance tax date, investment proofs, 80C/80D/NPS room before 31 March, PPF/SSY minimum); Ask page data compacted to stay under 200 KB.
- Tests: 113 boundary cases in 7 *_edges.json files (TCS, TDS rate finder, deposit interest, PPF, SSY, buyback, winnings). Found and fixed: Sukanya year-1 interest rounded down by float noise (250 × 8.2% gave ₹20, now ₹21).
- tests/rate_quarter.py: every page, source line and STALE_TEXT row must agree with config.RATE_QTR.
- tests/date_edges.js: 256 checks at 23:59/00:00 IST on 31 Dec, 15 Mar, 31 Mar, 31 Jul (also in Los Angeles time). 5 bugs found, skipped as FIXME for round 46.
- Open points from the edge tests (unsourced on the site's own sources; not changed): luxury-goods TCS "₹10 lakh or more" vs "exceeding"; dividend TDS source says "no limit"; savings interest counted toward bank TDS limit.

### Round 46 (2026-12-18) — 6 features in parallel
- Hindi: translated the 4 date-switched lines the edge tests found (Tax saving menu item, four-date advance tax list, last-day countdown, late senior-citizen sentence).
- TDS/TCS open points checked: luxury-goods TCS at exactly ₹10 lakh, dividend TDS ₹10,000 limit, savings interest in the bank TDS limit. None confirmable from an official text reachable here, so each is hedged on its page and listed (VERIFY rows 40–42; public verification page now 18 points).
- tests/regime_crosscheck.js: 7 pages give the same new-regime tax at 10 salaries and a 2,501-step sweep; the take-home dip just above ₹12.75 lakh (cess on marginal relief, rising own PF) reviewed as expected.
- New page `tds-rest-of-year-calculator`: spreads the tax still to deduct over the remaining payslips (source: e-filing portal TDS FAQ Q19–Q20, section 392(1)).
- tests/input_fuzz.js: blank/0/negative/huge/text/decimal on all 180 calculators (~17,000 trials); found 20 bugs (fixed in round 47).
- (Pending: salary-simulator countdown CSS fix.)

### Round 47 (2026-12-18) — 5 bug-fix groups in parallel (all from input_fuzz)
- Rent TDS months capped (crash/freeze); rental loss wording ("saves ₹X" old regime, no set-off new regime).
- Employer NPS, HUF, company car: "adds / costs ₹X more" instead of negative savings.
- Vehicle: depreciation and fee 0–100%, no e+ notation, no negative loan; shared T.val/T.lakh no longer print "−₹0".
- Cash-flow planner: safe-to-spend floored at ₹0 with the shortfall shown; rent-vs-buy, prepayment, GST composition "−₹0" fixed.
- Payslip checker / slip decoder warn when deductions exceed pay; professional tax capped at ₹2,500 (Article 276) in the structure optimiser and pro restructuring.
- input_fuzz_known.json is now empty.
- Round 46 addendum: salary-simulator countdown CSS fixed (`.steps li>div>span`), checked on 306 pages × 4 themes × 2 widths.

### Round 48 (2026-12-18) — 5 test features in parallel
- tests/config_literals.py: finds hard-coded copies of Budget figures (slabs, rebate, standard deduction, 80C/80D/NPS/80TTB caps, CG rates/exemption, top rate); dry run showed the core engine follows tax.js. 109 copies found (fixed in round 50).
- tests/cg_crosscheck.js: 13 pages agree on listed-equity CG tax (5 cases × 4 incomes, 3 sweeps). Found: Ask ignored the ₹12 lakh rebate (fixed in round 49).
- tests/deduction_crosscheck.js: HRA/80C/80D/NPS across 15 pages. Found: basic typed as 0 treated as blank on 4 pages; own NPS over ₹50,000 dropped on 5 pages (fixed in round 49).
- tests/share_all.js: Copy link round trip on 187 pages. Found: Hindi links opened English pages; one Hindi note reverted to English after edits (fixed in round 49).
- tests/hindi_fuzz.js: odd inputs on the 6 Hindi calculators. Found 7 untranslated message groups (fixed in round 49).

### Round 49 (2026-12-18) — fixes for round 48 findings
- Hindi: 7 message groups translated; hi.js now translates a rewritten element as a whole before its children.
- Copy link keeps the page language (tools.js link()).
- Shared TB.tax.npsOwn: own NPS above ₹50,000 counts under 80CCD(1) within the ₹1.5 lakh 80CCE limit (e-filing portal ITR-1 help, cited). Basic typed as 0 now means 0.
- Ask computes CG tax with TB.tax.compute (rebate and surcharge included).
- tests/run.js skips any *_known.json / *_ok.json allowlist.

### Round 50 (2026-12-18) — Budget readiness, 5 groups in parallel
- Salary core, deduction caps, payroll/pro planners, capital gains and build-time Python data now read figures from static/tax.js (new exports: L.rebateOldMax, stdFor, reliefEnd; Python via taxjs.py). Hard-coded copies down from 109 to 2.
- Salary pages' hand-written sentences guarded by WRITTEN_FOR (build warns after a Budget change).
- Own NPS spill-over rule extended to Form 16, ITR guide and the pro planners. Earlier-year notes fixed (₹7 lakh rebate for 2023-24/2024-25).
- MAINTAINING.md: after-Budget steps.

### Round 51 (2026-12-18) — 6 features in parallel
- New page `before-31-march-checklist`: year-end to-dos by situation (salaried / business / investor / senior), dates from config.DEADLINES, wording read from linked pages, items hide after their date (IST).
- Phone result bar (static/rbar.js, `rbar=True` per tool) on 15 long calculators and their Hindi pages.
- "How we worked it out" panel ends on the headline figure on 6 calculators; new panel on old-vs-new (tests/working_panel.js).
- Budget readiness finished: tax.js single source for the old rebate; total() and compute() now apply rebateMax the same way (a latent Budget bug); cross-check test points derived from tax.js; pro-invest on npsOwn; 0 hard-coded Budget figures left.
- tests/interest_crosscheck.js (10 pages): found two-employers 234C not rounding shortfalls to ₹100 (fixed: uses TB.itax); "₹10,000 or more" wording aligned site-wide.
- tests/retire_crosscheck.js: found 6 gratuity / leave / commuted-pension disagreements (fixed in round 52).

### Round 52 (2026-12-18) — 5 jobs in parallel
- F&F page: service from dates, gratuity part-year rule and 30-days-a-year leave limit shared with the calculators (TB.leave.leaveLimits, TB.leave.yearsCounted).
- Pro retirement / life events: same gratuity rules; blank commuted share = 100% (smallest exemption), stated on both pages.
- tests/homeloan_crosscheck.js (18 pages, 964 checks). Open: multiple-properties treats a late-finished self-occupied home as deemed let-out at nil (₹37,440 less tax); Ask misreads "salary ₹15,00,000 … interest ₹2,00,000".
- tests/property_cg_crosscheck.js (11 pages, 363 checks). Open: advance-tax and other-income plan have no 20%-with-indexation field (understate tax); CII table held in 3 places (test guards drift); inherited-property indexation date rule worth checking.
- tests/tds_salary_crosscheck.js (13 pages, 1,085 checks): no disagreements.

### Round 53 (2026-12-22) — the tax-break count grows with real breaks
- Home: calculator count shown next to the break count (both counted at build time).
- 27 new tax breaks confirmed from the Income-tax Rules 2026 PDF (e-filing portal) and the Gazette text of the 2025 Act: 80GG, 6 special allowances, employer laptop, free education for employees' children, hospital treatment, additional depreciation, bad debts, 43B timing, scientific research (in-house and donations), preliminary expenses, biodegradable waste, partner salary/interest and profit share, factory shifting / factory land acquisition, tea/coffee/rubber (growers, development account, replanting subsidy), government awards, money from your HUF, MP/MLA allowances. Count 163 → 190; "by 31 March" 30 → 32.
- Advance tax and other-income plan: field for a property gain taxed at 20% with indexation; property page pre-fills it.
- Multiple properties: lived-in home always self-occupied (₹30,000 late-completion cap); Ask matches amounts to the nearest keyword; all home-loan caps read TB.tax.L.
- States: Gujarat and Tamil Nadu EV rows get `ends`; Odisha/Telangana extensions unconfirmed (state sites blocked here).

### Round 54 (2026-12-22)
- Ask answers for all new breaks; Ask page slimmed from ~201 KB to 117 KB (break index moved to cached assets/t/ask-index.js). VERIFY: Form No. 31 confirmed (rule 65); UPS draft-regulation row added.
- New breaks linked to calculators (GUIDE_CALC / GUIDE_RELATED, tools link back).
- New calculator `partner-remuneration-calculator` (section 35(e) limits on partners' pay and interest).
- 5 more breaks: 35AD capital spending (section 46), employer-paid tax on perks, allowances for government service abroad, superannuation fund payouts, UPS lump sums (gratuity on death note added). Count → 195.
- Home list: "Has a calculator" and "Saved only" filters; My list print and clear.

### Round 55 (2026-12-22) — cross-checks and polish
- CII in one file (static/t/cii.js; Python reads it via taxjs.cii()).
- Cross-check tests: NRI (10,830 checks), trading/crypto, gold/debt/bonds, senior citizens, family/gifts/HUF, GST.
- Accessibility pass (tests/a11y_new.js, 651 checks): 4 contrast/focus fixes.
- Hindi pages for tds-rest-of-year-calculator and tax-year-converter (8 Hindi calculators); share-link banner translated.
- SEO check (tests/seo_new.py): llms.txt hubs, deadline descriptions, "?, 2026-27" titles.

### Round 56 (2026-12-22) — fixes from the round-55 cross-checks
- Tax audit: one shared rule (audit-rule.js) from sections 58(3), 58(7)-(8) and 63; "probably needed, check with your CA" where the text needs interpretation.
- Statement analyser classifies by ISIN first (NCDs/bonds no longer read as equity or debt funds).
- Senior pages: 80TTB on SCSS interest; "80 or over" choice on deposit and Form 121 pages; advance-tax note for 60+; 1 April birthday note on every "age on 31 March" field.
- RNOR calculator accepts 366 days; presumptive GST note from ₹10 lakh in the four north-eastern states.
- Open for later: gift-threshold wording in the Ask "gifts" answer and gifts break ("₹50,000 a year in total" should be per kind of gift); ~140 break descriptions cut at 160 characters.

### Round 57 (2026-12-22) — last of the 53-57 batch
- 126 break pages and 27 other pages get complete search descriptions (optional `meta` on breaks); seo_new.py fails on any cut "…".
- Gift wording site-wide: money, each house or plot, and other gifts each have their own ₹50,000 test (section 92(2)(m)); family_crosscheck scans for the old wording.
- New calculator `business-capex-tax-calculator` (additional depreciation 33(8)-(9), section 46, Rules 2026 depreciation rates, 180-day rule).
- tests/tds_crosscheck.js (318 checks): 8 disagreements fixed — shared rent TDS helper, Form 121 hedges, finder contractor double-count bug, NRI property wording.
- Hindi pages for gratuity-calculator and ppf-ssy-keep-alive-checker (10 Hindi calculators); keep-alive field names and checklist live status.
- Pre-release sweep: full suite 62/62 today; fast at 2027-01-01, 03-16, 04-01, 08-01, 2028-01-05 all pass after fixing one date-bound test.
- Maintainer items due 1 Jan 2027: RATE_QTR (Jan-Mar rates), RFRB coupon, PPF next-quarter line, FAST-DS and belated-2025-26 `ends`, Odisha/Telangana EV rows.

### Round 58 (2026-12-22) — 20 features at once (batch 58-62)
- New calculators: donation-deduction (s.133), special-allowances (rule 280), cash-rules-checker (ss.185/186/188), post-office-mis, family-loan-note-generator.
- New breaks: co-operative-society-deduction (s.149), cash-payment-limits; refund-interest tip (s.437) on claim-a-tds-refund.
- Cross-checks: business, schemes, rental, global, perks, ask; break_figures.py, states_audit.py (refs/checked on state rows), deadline_text.py.
- Fixes: freelancer audit flag, rental set-off absorb, ELSS/POTD/PPF scheme fixes, ESOP perquisite as salary, shared FTC average-rate helper, Ask foreign shares/Schedule FA/caps.
- Hindi pages for presumptive, senior-citizen and home-loan calculators. Landlord GST checker dropped (sources on blocked hosts).

### Round 59 (2026-12-22) — 15 features plus fix agents
- New pages: whats-new (with feed), glossary (47 terms, 16 Act quotes), agricultural-income-tax-calculator, salary-allowances-tax-free-calculator; home "Coming up in the next 30 days" strip.
- 11 new breaks: NPS to nominee, GPF, NPS tier 2, insurer pension plans, gold monetisation; books of account, audit limit with digital payments, unabsorbed depreciation, slump sale, patent and carbon-credit 10% rates (208 breaks).
- Ask links every calculator (188); 18 new answers.
- Cross-checks: pension, vehicle, itr_form (all FIXMEs fixed); offline_new.js (fonts and what-if panel now saved for offline); a11y/print for 4 more calculators.
- Fixes: APY under 80CCD(1B), NPS Vatsalya ₹8 lakh or less, annuity as other income, EPF TDS at ₹50,000 or more (s.392(7)), LTA class of travel (rule 278), ITR-4 bars, car perk ₹4 lakh line, depreciation beyond 5 years, FAQ JSON-LD by build date, editorial focus ring site-wide.
- Hindi pages for share-CG, crypto and rental (16 Hindi calculators). VERIFY rows 45-47.
- tests/release_gate.py: fresh build + full suite + fast suite at three dates, with retry-alone.

### Round 60 (2026-12-23) — 15 features plus fix agents
- New breaks: nri-special-20-percent-regime (ss.212-215, 12.5% on LTCG per the Act), nri-no-return-if-only-investment-income (s.216), seafarer-residency-rule (s.6(6), rule 8), joint-development-agreement (s.67(14)-(16)), transfers-that-are-not-taxed (s.70(1), FA 2026 s.43). 54EE not carried into the 2025 Act — dropped. 213 breaks.
- New calculators: tds-late-interest-fee-calculator (ss.398, 427, 461), business-structure-tax-comparison (TB.tax.ENTITY from FA 2026), swp-tax-calculator, property-deal-value-gap-checker (ss.53, 78, 92).
- New page i-just/ (15 life events); amount-in-words readout under every rupee field (site.js TB.amtWords, Hindi too).
- Cross-checks: filing (960 checks), goals (223), pro (815), break_sources.py (official hosts, 2025 numbers, Gazette pages) — all FIXMEs fixed: no late fee when not required to file (s.428(a)), one month counter, updated-return ₹100 rounding, shared EPF/NPS growth helper (grow-lib.js), pro planners share one LTA/meal/phone rule.
- Finance Act citations repointed from the Bill (egazette 269757) to the enacted Act (271439); fa26/fa.txt is the Bill, fact.html the Act.
- Multi-language: A1 engine + Hindi moved to tools/i18n (byte-identical), A2 build integration (/<code>/<rel>/, coverage gate 0.97, hreflang from LANGS, sitemap index, llms.txt Languages, data-langs for the picker); GitHub Actions Pages workflow (.github/workflows/pages.yml, DEPLOY.md) — owner must switch Pages source at go-live.
- VERIFY rows 48-52 (TDS late months/never deducted, month counter, updated-return window after a filed 2025-26 return, 234A on the extended audit date).

### Round 61 (2026-12-23) — 15 features plus fix agents
- New breaks: agricultural-extension-project (s.47(1)(a), replaces 80PA which the 2025 Act dropped), reinvest-after-compulsory-acquisition (s.89; 54GB not in the 2025 Act), interest-on-enhanced-compensation (ss.278, 92(2)(i), 93(1)(f)), home-used-for-your-own-business (s.20(2)), expenses-against-interest-and-dividend-income (s.93, FA 2026 s.44: no deduction against dividends). 218 breaks.
- New calculators: sip-calculator, home-loan-eligibility-calculator (RBI LTV ceilings), freelancer-rate-calculator (shared TB.biz.freelance engine), home-sale-net-proceeds-calculator (calls the property, exemption and TDS engines).
- Quality: ask_break_audit.js (448 questions, 21 misses fixed), money_crosscheck.js (386, clean), deduction2_crosscheck.js (514, 4 bugs fixed: 80G limit with party/relief gifts, residents-only 80U/80DD/80DDB, Ask education-loan interest), working_steps.js (last step = headline; NPS, property, old-vs-new fixed).
- Property purchase TDS now on the higher of price and stamp duty value (s.393(1) item 3(i), FA 2026 s.84). 80DD "up to ₹75,000" hedged (VERIFY 54); co-op 149(2)(b) cotton seed and cattle feed.
- 1 Jan 2027 rollover staged: rate notes say next quarter's rates aren't on the site yet; PPF/RFRB/FAST-DS/EV wording past the date; tools/stale_report.py. Owner items on/after 1 Jan: RATE_QTR Jan-Mar, RFRB coupon, FAST-DS extension, belated 2025-26 roll-on, Odisha/Telangana EV.
- Hindi: SWP tax, TDS late, business structure (19 Hindi calculators); WhatsApp share text in Hindi.

### Round 62 (2026-12-23) — last of the 58-62 batch: quality and polish
- Release checks: golive_sweep.js (every page at 320/375/768px: overflow, 24px targets, errors, outside requests), a11y_all.js (every page, all 4 looks), page budgets by page class, SEO (JSON-LD context, one sitemap per page, thin pages), next_links_audit.py (labels, orphans, anchors, script links), section_numbers.py (old Act numbers always paired with 2025 numbers, ~190 pages fixed), page_figures.py (1,503 figures on non-break pages against tax.js), result_consistency.js (201 calculators).
- Cross-checks: salary (659; 3 bugs fixed incl. old-regime deductions applied in the new regime, ₹2 lakh loan perquisite limit), insurance (279; 80D check-up and bills-with-premium, spouse 60+, pre-2012 policies, 2012-13 disability limit).
- Ask: 2025 section numbers in every answer (ask_citations.js), "Checked" date per answer; fd-tds now Form 121.
- New: fd-rd-calculator, cagr-xirr-calculator; breaks short-stay-foreign-employees, family-pension-for-armed-forces-killed-on-duty (arrears-and-unrealised-rent improved); calculators hub "New" chips, counts, "/" search, Recently added.
- NRE/FCNR mapped to Schedule IV serials 1 and 14; property purchase TDS on the higher of price and stamp duty value.
- Docs: GOLIVE.md checklist; MAINTAINING/TOOLS how-tos; Pages workflow gated on PAGES_VIA_ACTIONS (two manual steps in DEPLOY.md).
- VERIFY rows 53-57. Owner items: skin CSS fixes (button.lnk 24px at 768px; editorial dark result panels; calm dark-band focus ring) pending with the multi-language A3 agent.

### Round 63 (2026-12-25) — 13 new calculators, plus the 22-language release
- Languages (before the round): Hindi plus 21 more Indian languages switched on (bn, mr, te, ta, gu, kn, ml, or, pa, as, ur, mai, kok, ne, doi, brx, sa, sd, ks, mni, sat), each with 20 calculator pages, its own offline page and per-page translation chunks; Hindi at 148 pages. Right-to-left (ur, sd, ks) with left-to-right marks on figures; chart labels translated; offline saving retries once.
- New: salary-tds-other-credits-form-122, rent-free-accommodation-perquisite-calculator, business-regime-switch-checker, tds-on-large-payments-by-individuals, presumptive-exit-five-year-check, farmland-sale-checker, tax-after-a-death, whose-income-is-it-clubbing-checker, books-of-account-checker, lta-block-tracker, forfeited-property-advance-tax, unexplained-cash-tax-calculator; advance-tax-calculator gains a "gain or dividend after 15 December" panel (section 425(4)).
- Fixes: unexplained money is 30% from 2026-27 (Finance Act 2026) in two older pages; "What next" links to English-only pages carry lang="en-IN"; seo checks skip noindex pages for repeated titles/descriptions.
- VERIFY row 58 (business regime: 1961-Act withdrawals, late returns, pre-2023-24 choices).

### Round 64 (2026-12-26) — 24 new calculators, 5 agents at a time
- Filing, business and disputes: reinvestment-deadline-tracker, business-limits-meter, penalty-and-waiver-calculator, tax-demand-interest-calculator, appeal-deadline-and-fee-calculator, return-routes-2026-27, business-asset-sale-calculator, tax-time-limits-checker, property-buyer-checklist, rent-arrears-calculator, defective-return-checker, compliance-penalty-finder, amt-calculator.
- Investors, NRIs, families: lock-in-break-tax-checker, nri-share-fund-tax-calculator, corporate-action-cost-calculator, bond-debenture-tax-calculator, reit-invit-distribution-calculator, bonus-dividend-stripping-checker; English only from 26 Dec (owner): nri-special-regime-compare, foreign-income-rupee-converter (+ Form 44 confirmed under rule 76 on the foreign tax credit pages), senior-75-no-return-check, tax-free-gain-room, nri-share-gain-currency-calculator.
- The first 19 ship in all 22 languages; from 26 Dec new calculators are English first (TOOLS.md).
- Tests: per-language tests count tests/i18n_cases_<slug>.json and skip lang="en" text; lang_ur/ks check only their own pages; run.js skips i18n_cases files; "What next" links to English-only pages carry "en".
- Shared engines: books and GST limits moved into books-rule.js and gstb-lib (TB.booksRule, TB.gstb.regLimit); TB.tax.AMT in tax.js.
- VERIFY rows 59-60 plus round-64 notes.

### Round 65 (2026-12-26) — 25 new calculators, English only, 5 agents at a time
- Business, firms and compliance: pan-quoting-checker (rule 159-161, Form 97), high-value-transaction-report-checker (s.508, rule 237), unpaid-dues-deduction-checker (s.37, old 43B), letting-income-head-checker (s.26(4), 92(2)(f)-(g)), company-loan-to-shareholder-checker (s.2(40)(e)), unsold-property-rent-value-calculator (s.21(5)), new-employee-deduction-calculator (s.146, old 80JJAA), company-mat-calculator (s.206, 14%), partner-exit-capital-gain-calculator (s.67(10)), preliminary-expenses-writeoff-calculator (s.44, 52), startup-tax-holiday-planner (s.140), trust-income-application-calculator (s.336-343), company-loss-shareholding-checker (s.119).
- People, families, NRIs: retirement-lumpsum-relief-calculator (s.157, rule 73), lower-tds-certificate-calculator (s.395, Form 128), personal-asset-sale-checker (s.2(22)), co-owned-property-sale-splitter, leaving-india-tax-clearance-checker (s.420), overseas-property-sale-calculator (Form 44, rule 76), inherited-gifted-asset-cost-finder (s.73(1), 90(9)), reverse-mortgage-calculator (s.70(1)(zh), Sch. III 35), damaged-property-insurance-gain-calculator (s.67(2)), company-liquidation-shareholder-calculator (s.68(2)), tenancy-surrender-compensation-calculator (s.90(3)), huf-partition-checker (s.315).
- Fixes: employees' PF/ESI share counts if credited by the return due date (Finance Act 2026 s.39) and startup turnover limit ₹300 crore (FA s.46), both in English and Hindi; Form 44 stated as confirmed (rule 76) on all pages; one MAT rate (TB.tax.MAT, read by the startup planner); Ask overseas-property answer narrowed; result_consistency allows the defective return checker's yes/no empty text.
- Guide buttons: lower-tds-certificate, pay-taxes-bonus-and-loan-interest-before-filing, startup-tax-holiday, new-employee-deduction, preliminary-expenses-over-five-years, reverse-mortgage, transfers-that-are-not-taxed.
- Round-65 notes in VERIFY.md for each calculator (hedged points: court-ruling readings, Finance Act headings missing in the local copy, scheme notifications not read).
