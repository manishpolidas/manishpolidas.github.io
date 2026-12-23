# Going live: the batch of rounds 58 to 62

The checklist for putting this batch on the live site, switching the deploy to GitHub Actions, checking the live
pages, and rolling back. Then the owner's dated items from 1 January 2027. How the workflow itself works is in
DEPLOY.md; the routine calendar and checklists are in MAINTAINING.md.
Every file path, command and script option in backticks or in a code block below is checked by
`tests/maintaining_doc.py` (run by `tests/all.py`): paths are read from `taxbachat/_src`, or from the repository
root when they start there (`.github/workflows/pages.yml`, `robots.txt`); live URLs must be pages the build writes.

## 1. Before the merge: the release gate

```
cd taxbachat/_src
python3 build.py                          # no STALE or Warning line you did not expect
python3 tools/stale_report.py             # ENDED and ENDS SOON: deal with them first
python3 tests/release_gate.py             # about an hour and a half; one PASS/FAIL line per part at the end
```

- `tests/release_gate.py` builds once (the built pages must not change: nothing left unbuilt), runs the full suite
  at today's date, then the fast suite pinned to 2027-01-01, 2027-03-16 and 2027-04-01. Go on only on PASS.
- A test marked "(retried alone: passed)" passed on its own after failing under load. Note it; it is not a failure.
- The summary also lists the build's "STALE" and "Stale soon" lines. None may be STALE on the day you go live.
- `python3 tools/stale_report.py --today 2027-01-01` shows what ends on the first day after the merge if the batch
  goes live in the last days of December (section 4).
- VERIFY.md: the "Count" section matches the rows, and `tools/verify_page.py` `ITEMS` has every open row that is
  meant to be public (the page shows 26 open points; `tests/verify_page.json` checks that number).

## 2. The merge and the switch to GitHub Actions

The batch carries `.github/workflows/pages.yml`, which builds `taxbachat/` in CI and deploys the whole site.

1. Merge the batch branch into `main` and push.
2. At the same moment (right before or right after the push), in the repository on GitHub:
   **Settings → Pages → Build and deployment → Source: GitHub Actions**, then set the repository variable PAGES_VIA_ACTIONS to true (Settings → Secrets and variables → Actions → Variables) and run the workflow once (see DEPLOY.md "The two manual steps"). While the source is still "Deploy from a
   branch" the branch deploy keeps running and the two can overwrite each other; if the source is switched but the
   workflow is not on `main`, nothing deploys. DEPLOY.md "The one manual step" has the detail.
3. On the Actions tab, open the "Pages" run for the push. The build job must pass "Build taxbachat" and the quick
   checks (`validate.py` and `tests/links.py`); the deploy job prints the site URL. A run takes a few minutes.
4. Only after section 3 below passes on the live site: stop committing the built `taxbachat/` output, as its own
   commit, with the commands in DEPLOY.md "After the switch: stop committing the built output". Check with
   `git ls-files taxbachat | grep -v '^taxbachat/_src/'`, which should then print nothing.

## 3. Check the live site

Open each in a private window (no cached service worker), on a phone width and on a desktop. Hard-reload once if a
page looks old: the service worker serves cached pages until the new `sw.js` is fetched.

- The home page, `https://manishpolidas.github.io/taxbachat/`: the "Coming up in the next 30 days" strip, the footer's
  "updated" date, the header menu and the language picker.
- Calculators: `https://manishpolidas.github.io/taxbachat/income-tax-slab-calculator/`,
  `https://manishpolidas.github.io/taxbachat/old-vs-new/`, `https://manishpolidas.github.io/taxbachat/hra-calculator/`
  (type a salary: the result shows, amounts get words under them, "Runs in your browser" is under the result).
- New in this batch: `https://manishpolidas.github.io/taxbachat/whats-new/`,
  `https://manishpolidas.github.io/taxbachat/glossary/`, `https://manishpolidas.github.io/taxbachat/i-just/`,
  `https://manishpolidas.github.io/taxbachat/tds-late-interest-fee-calculator/`,
  `https://manishpolidas.github.io/taxbachat/home-sale-net-proceeds-calculator/`.
- A break page, `https://manishpolidas.github.io/taxbachat/rebate-87a-new-regime/`: sources at the end, both section
  numbers.
- `https://manishpolidas.github.io/taxbachat/ask/`: ask "is 12 lakh tax free": the answer links the rebate break and the slab calculator.
- `https://manishpolidas.github.io/taxbachat/calendar/` and
  `https://manishpolidas.github.io/taxbachat/verification-status/` (26 open points).
- Hindi: `https://manishpolidas.github.io/taxbachat/hi/` and
  `https://manishpolidas.github.io/taxbachat/hi/hra-calculator/`: the page is in Hindi, the same inputs give the
  same figures as the English page, and the picker switches back to English.
- Sitemaps: `https://manishpolidas.github.io/taxbachat/sitemap.xml` is an index naming
  `https://manishpolidas.github.io/taxbachat/sitemap-en.xml` and
  `https://manishpolidas.github.io/taxbachat/sitemap-hi.xml`; both open. `robots.txt` at the site root still names
  the index. Also `https://manishpolidas.github.io/taxbachat/llms.txt`.
- Offline: `https://manishpolidas.github.io/taxbachat/offline/` loads, and the footer says "Available offline" after
  a second visit.
- The rest of the site, which the workflow now deploys too: `https://manishpolidas.github.io/` and the other apps
  (`tiny-hyd/`, `weight/`, `trackmytrip/`) open as before.
- Dates: the next day, check that the daily scheduled run (00:11 India time) ran on the Actions tab.

In Google Search Console (if used), resubmit the sitemap index once; it replaces the old single sitemap.

## 4. Rolling back

- A bad page, deploy still fine: fix it in `taxbachat/_src`, push; the workflow rebuilds. Or revert the commit on
  `main` and push.
- The workflow itself fails or the live site is broken: Settings → Pages → Source: **Deploy from a branch**, branch
  `main`, folder `/ (root)`, then disable the "Pages" workflow on the Actions tab. While the built `taxbachat/` is
  still committed (before step 4 of section 2) this serves the last committed build at once. After it was removed
  from git, rebuild and commit it first; DEPLOY.md "Rolling back" has the steps.
- The previous live state: revert the merge commit on `main` (`git revert -m 1 <merge commit>`), push, and let
  whichever deploy is active publish it.

## 5. The owner's dated items from 1 January 2027

From `python3 tools/stale_report.py --today 2027-01-01` and the Round 61 notes in FEATURE_IDEAS.md. The site already
says, from 1 January, that each of these has passed or must be checked (the wording was staged in round 61), so
nothing is wrong on the day; each item is an update to make once the official figure is out. Confirm every new figure
from the official source the page already cites, add it with the date read, and rebuild.

| From | Item | Where | What to do |
|---|---|---|---|
| 1 Jan 2027 | Small-savings rates for January to March 2027 | `config.py` `RATE_QTR`; MAINTAINING.md "Every quarter" | Read the quarter's rates (India Post, National Savings Institute, Department of Economic Affairs), set `RATE_QTR`, update every file that holds a rate, move the three `STALE_TEXT` rows. `tests/rate_quarter.py` lists what still names the old quarter. |
| 1 Jan 2027 | PPF "next" line | `tools/schemes_retire.py` | The January to March 2027 rate replaces "due by 31 December 2026". |
| 1 Jan 2027 | RBI floating rate bond coupon for 1 January to 30 June 2027 | `tools/schemes_more.py` (`RFRB`) | The coupon is the NSC rate plus 0.35; set it with the new quarter's NSC rate once RBI resets it. |
| 1 Jan 2027 | FAST-DS 2026 (foreign assets disclosure) closed on 31 December 2026 | `data/business.py` break `foreign-tax-credit-on-rsus` (`ends`), `tools/nri_tax.py` | If the e-filing portal shows an extension, move the `ends` date and the `ui.until` date; if not, the ended note stays and the sentence can later be cut. |
| 1 Jan 2027 | The belated-return window for 2025-26 closed on 31 December 2026 | `data/basics.py` break `belated-return-2025-26`; `config.py` `DEADLINES` `dec31` | The break shows its ended note and links to `return-routes-2025-26/`. Decide whether to retire it or roll it on to 2026-27 (that window opens after the 31 July 2027 due date). |
| 1 Jan 2027 | EV road-tax waivers, Odisha and Telangana | `data/states.py` (rows "No road tax on electric vehicles, for now") | Check each state transport department: if extended, move `ends` and reword `line`; if not, retire the row. |
| 15 Mar 2027 | Last advance tax instalment | `config.py` `DEADLINES` `mar15`; `STALE_TEXT` rows for `static/t/biz-freelancer.js`, `static/t/biz-presumptive.js`, guides | Wording switches by itself; check it with `python3 tests/all.py --fast --date 2027-03-16`. |
| 31 Mar 2027 | End of tax year 2026-27 | `STALE_TEXT` rows for home, guides, `home_prompt()`, `static/t/adv-core.js`, `before-31-march-checklist`; `data/basics.py` (`revised-return-2025-26`, `updated-return`); `data/states.py` (Gujarat EV row) | MAINTAINING.md "Every year: the new tax year". |
| 1 Feb 2027 | Union Budget for 2027-28 | `static/tax.js` (`YEARS`, `L`, `SPECIAL`) | Only from the Finance Bill / Act text; then the cross-checks. MAINTAINING.md has the list. |
| 8 Mar 2027 | Source checks grow old | every break's `checked`, every calculator's `verified` | `tools/stale_report.py` lists checks over 90 days old (most were read on 8 December 2026); `tests/break_sources.py` fails a page whose sources were last read more than a year ago. Re-read and update the dates. |

Later dates (July to December 2027) are in the `STALE_TEXT` table in MAINTAINING.md; `build.py` `STALE_TEXT` is the
list that counts.
