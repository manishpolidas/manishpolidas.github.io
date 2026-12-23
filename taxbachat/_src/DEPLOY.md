# Deploying the site with GitHub Actions

The whole of manishpolidas.github.io (the root portfolio, taxbachat/, tiny-hyd/, weight/, trackmytrip/ and the
rest) is deployed by `.github/workflows/pages.yml`, not by "Deploy from a branch". This lets the taxbachat build
run in CI, so its output (soon hundreds of MB across languages) no longer has to be committed.

## What the workflow does

It runs on every push to `main`, on demand (Actions tab, "Pages", "Run workflow"), and once a day at 18:41 UTC
(00:11 in India).

1. **build** job
   - Checks out `main`, sets up Python 3 and Node 22. The build uses only the Python standard library (no pip
     install); node runs `static/tax.js` and `static/t/cii.js` (see `taxjs.py`).
   - `cd taxbachat/_src && python3 build.py` writes taxbachat/ fresh. It fetches nothing from the network.
   - Quick gates: `validate.py` and `tests/links.py` (internal links). The browser test suite is not run here.
   - Copies the repository into `_staging/` with rsync, leaving out `.git`, `.github`, `.claude` and
     `taxbachat/_src`.
   - Runs `actions/jekyll-build-pages` on `_staging/`. This is the same Jekyll build that "Deploy from a
     branch" runs today, so the site is published exactly as it is now: folders starting with `_` (such as
     `_trackmytrip/`) and dotfiles stay unpublished, each `*.md` is served as-is and also rendered to a
     `.html` copy, `tiny-hyd/README.md` still becomes `tiny-hyd/index.html`, and every committed file is
     published unchanged. The only change is that taxbachat/ is freshly built. The build needs network only
     for GitHub's own API (repository metadata), as the branch deploy does.
   - Uploads `_site/` as the Pages artifact.
2. **deploy** job: `actions/deploy-pages` publishes the artifact to the `github-pages` environment.

Runs never overlap (concurrency group `pages`), and a run in progress is not cancelled by a newer one.

### Dates

The build reads today's date in India (`seo.india_today()`, `stale_lint()`, `tools/learn.py`) for dated text
(`[data-until]` / `[data-from]`, "ends soon" notes). That is intended: the same commit built on a later day
can give different pages. The daily scheduled run rebuilds just after midnight in India so dated text flips
on time even when nothing is pushed. GitHub turns off scheduled runs in a public repository after 60 days with
no commits; if that happens, re-enable the workflow on the Actions tab.

## The two manual steps

The workflow is on `main` but switched off: its build job runs only when the repository variable
PAGES_VIA_ACTIONS is `true`. Until then the site keeps deploying from the branch exactly as before, and the
workflow's runs are skipped (they do not fail). To move over, do both, one right after the other:

1. In the repository on GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
2. **Settings → Secrets and variables → Actions → Variables → New repository variable**: name
   PAGES_VIA_ACTIONS, value `true`. Then run the workflow once from the Actions tab ("Run workflow").

If step 1 is done without step 2, nothing deploys until step 2. To go back, delete the variable (or set it to
anything else) and switch the source back to "Deploy from a branch".
After switching, check the first run on the Actions tab and open the site.

## After the switch: stop committing the built output

Once a workflow deploy has been checked live, the built taxbachat/ files can leave git. Run from the repository
root (not done yet; do this as its own commit):

```sh
git rm -r --cached -q taxbachat ':(exclude)taxbachat/_src'
printf '\n# taxbachat/ is built in CI by .github/workflows/pages.yml; only its source is tracked\n/taxbachat/*\n!/taxbachat/_src/\n' >> .gitignore
git add .gitignore
git commit -m "Stop tracking built taxbachat output; Pages builds it in CI"
```

`git rm --cached` keeps the files on disk, so local builds and the browser tests still work. Check with
`git ls-files taxbachat | grep -v '^taxbachat/_src/'`, which should print nothing.

## Rolling back

Settings → Pages → Build and deployment → Source: **Deploy from a branch**, branch `main`, folder `/ (root)`.
The branch deploy serves whatever is committed, so:

- Before the built output was removed from git: switching back is enough (the committed taxbachat/ is served).
- After it was removed: build and commit it again first (`cd taxbachat/_src && python3 build.py`, then remove
  the two taxbachat lines from `.gitignore` and `git add taxbachat`), then switch.

Then disable the workflow on the Actions tab (or delete `.github/workflows/pages.yml`) so it and the branch
deploy do not both publish.
