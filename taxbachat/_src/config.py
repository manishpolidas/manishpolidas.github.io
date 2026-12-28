"""Shared constants for the TaxBachat site generator and its data files.

Every data module in data/ defines a list named B of break dicts.
The schema for one break:

    dict(
        slug="hra-exemption",          # url slug, lowercase, hyphens, unique
        name="HRA exemption",          # heading on its page and in the list
        short="HRA",                   # short label for the savings chart (<= 40 chars)
        line="...",                    # one or two plain sentences, <= 260 chars, shown in the list
        lede="",                       # optional longer intro for its own page (defaults to line)
        topic="salary",                # a key of TOPICS
        kind="Exemption",              # a key of KINDS
        by="E",                        # a key of BY: who does the work
        regime="old",                  # "both" | "old" | "new": where it works
        upto=0,                        # most it can save in a year in rupees; 0 means "Depends"
        basis="",                      # what upto is worked on, e.g. "on ₹1,50,000, the 80C cap"
        rate=0.312,                    # rate upto assumes (0.312 slab, 0.13 LTCG, 0.208 STCG, None for a rebate)
        dl="",                         # a key of DEADLINES, or "" for any time
        who=["salaried", "tenant"],    # keys of WHO it is for
        old="10(13A)",                 # section of the Income-tax Act, 1961
        new="Sch. III",                # section of the Income-tax Act, 2025, "" if not verified
        src="efile",                   # a key of SOURCES
        newflag=False,                 # True if it changed for tax year 2026-27
        changed="",                    # if newflag: what changed, e.g. "₹200 a meal, up from ₹50"
        status="open",                 # "open" | "ended"
        steps=[("Step title", "One or two sentences."), ...],   # 3 to 5 steps
        need=["..."],                  # 1 to 3 things you need
        watch=["..."],                 # 1 to 3 things to watch out for
        refs=[("Name of the page", "https://...")],   # optional: the official pages that back it up
        checked="2026-12-08",          # with refs: the day they were last read against the break
    )
"""

SITE_NAME = "TaxBachat"
# Absolute site address, used in prompts, Markdown and JSON for agents.
SITE = "https://manishpolidas.github.io/taxbachat"
# Path the site is served from (GitHub Pages project folder).
BASE = "/taxbachat/"

TAX_YEAR = "2026-27"
UPDATED = "2026-12-07"
UPDATED_WORDS = "7 December 2026"
# Set True once the 2027-28 slabs are in the calculators: the "tax year 2026-27 has ended" strip (April to December
# 2027, build.py season_strip()) is then not built. Budget day does NOT set this: the BUDGET block of static/tax.js puts
# 2027-28 on three pages only (MAINTAINING.md, "Budget day"). Set it when every calculator has moved.
NEXT_YEAR_RATES = False


# ---- BEGIN seo-titles OP-1: year labels for titles, all read from TAX_YEAR
def fy(year=TAX_YEAR):
    """"FY 2026-27": the financial year, the same period as tax year 2026-27 under the 2025 Act."""
    return f"FY {year}"


def ay_old(year=TAX_YEAR):
    """"AY 2027-28": the old Act's label for that same year (only ever shown as what the old Act called it)."""
    a = int(year[:4]) + 1
    return f"AY {a}-{(a + 1) % 100:02d}"


def fy_ay(year=TAX_YEAR):
    """"FY 2026-27 (AY 2027-28)", for titles."""
    return f"{fy(year)} ({ay_old(year)})"


def prev_year(year=TAX_YEAR):
    """"2025-26": the year before, the last one under the Income-tax Act, 1961."""
    a = int(year[:4]) - 1
    return f"{a}-{(a + 1) % 100:02d}"


FY_LABEL, AY_OLD, FY_AY = fy(), ay_old(), fy_ay()
# One line under the H1 of every English calculator and break page (build.py year_line()).
YEAR_LINE = (f"Tax year {TAX_YEAR} (1 April {TAX_YEAR[:4]} to 31 March {int(TAX_YEAR[:4]) + 1}): the same period as "
             f"{FY_LABEL}, which the old Act called {AY_OLD}.")
# ---- END seo-titles OP-1

TOP_RATE = 0.312  # 30% slab plus 4% cess, before surcharge

# Small-savings rates (PPF, Sukanya, SCSS, NSC, KVP and the NSC-linked RBI bond) are set every quarter. Every page
# and script reads the quarter from here: "label" in sentences, "span" with days, "end" its last day. After "end" the
# pages show a note that these were last quarter's rates (site.js, from data-rateq on the root tag).
RATE_QTR = {"label": "October to December 2026", "span": "1 October to 31 December 2026", "end": "2026-12-31"}
RATE_CHECK = [("India Post", "https://www.indiapost.gov.in/banking-services/savings"),
              ("the National Savings Institute", "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=178")]

# Your own NPS: the rule static/tax.js TB.tax.npsOwn applies on every page with an own-NPS field, and the page that
# states it (read 18 December 2026): 80C, 80CCC and 80CCD(1) share one ₹1,50,000 limit; 80CCD(1B) gives up to ₹50,000
# more, "excluding deduction claimed under 80CCD (1)". Cited in the sources of the pages that use the rule.
NPS_80CCE = ("e-filing portal, ITR-1 help: 80C, 80CCC and 80CCD(1) share one ₹1,50,000 limit; 80CCD(1B) adds up to "
             "₹50,000 for NPS, excluding what is claimed under 80CCD(1)",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

# Deadlines in the order the rail shows them. iso is the last day.
DEADLINES = {
    "dec15": dict(label="15 Dec", long="15 December 2026", iso="2026-12-15",
                  rail="third advance tax instalment",
                  title="Tax breaks to act on by 15 December",
                  slug="15-december"),
    "dec31": dict(label="31 Dec", long="31 December 2026", iso="2026-12-31",
                  rail="last day for a 2025-26 belated return",
                  title="Tax breaks to act on by 31 December",
                  slug="31-december"),
    "mar15": dict(label="15 Mar", long="15 March 2027", iso="2027-03-15",
                  rail="last advance tax instalment",
                  title="Tax breaks to act on by 15 March",
                  slug="15-march"),
    "mar31": dict(label="31 Mar", long="31 March 2027", iso="2027-03-31",
                  rail="end of tax year 2026-27",
                  title="Tax breaks to do by 31 March",
                  slug="31-march"),
    "itr": dict(label="31 Jul", long="31 July 2027", iso="2027-07-31",
                rail="your return is due (31 Aug with business income)",
                title="Tax breaks that need your return filed on time",
                slug="filing-due-date"),
    "itrbiz": dict(label="31 Aug", long="31 August 2027", iso="2027-08-31",
                   rail="your return is due, business or profession with no audit",
                   title="Tax breaks that need a business return filed on time",
                   slug="business-return-due-date"),
    "event": dict(label="Sale or exit", long="at a sale, a job change or retirement", iso="",
                  rail="when you sell, retire or change jobs",
                  title="Tax breaks for a sale, a job change or retirement",
                  slug="sale-or-exit"),
}

TOPICS = {
    "salary": ("Your salary", "salary"),
    "save": ("80C and savings", "80c-and-savings"),
    "retire": ("Retirement and NPS", "retirement-and-nps"),
    "health": ("Health", "health"),
    "family": ("Kids and family", "kids-and-family"),
    "home": ("Your home", "your-home"),
    "rental": ("Rentals", "rentals"),
    "invest": ("Investing", "investing"),
    "sell": ("Selling property", "selling-property"),
    "give": ("Giving", "giving"),
    "biz": ("Working for yourself", "self-employed"),
    "gst": ("GST", "gst"),
    "startup": ("Startups and ESOPs", "startups-and-esops"),
    "nri": ("NRIs and abroad", "nri-and-abroad"),
    "senior": ("Seniors", "seniors"),
    "basics": ("Every year", "every-year"),
    "special": ("Special cases", "special-cases"),
}

# key: (chip label, url slug, plural phrase for "People ...")
WHO = {
    "salaried": ("Salaried", "salaried", "salaried people"),
    "govt": ("Government job", "government-employees", "government employees"),
    "biz": ("Self-employed", "self-employed", "the self-employed and business owners"),
    "startup": ("Startup founder", "founders", "startup founders"),
    "esop": ("ESOPs or RSUs", "esops", "people with ESOPs or RSUs"),
    "inv": ("Investor", "investors", "investors"),
    "trader": ("Trader", "traders", "traders"),
    "highearner": ("High earner", "high-earners", "high earners"),
    "home": ("Home loan", "homeowners", "homeowners and home-loan borrowers"),
    "tenant": ("Paying rent", "tenants", "people paying rent"),
    "landlord": ("Landlord", "landlords", "landlords"),
    "parent": ("Parent", "parents", "parents"),
    "parents": ("Supporting parents", "supporting-parents", "people supporting their parents"),
    "give": ("I donate", "donors", "people who donate"),
    "senior": ("Senior citizen", "senior-citizens", "senior citizens"),
    "nri": ("NRI", "nris", "NRIs and returning Indians"),
    "farmer": ("Farmer", "farmers", "farmers"),
    "disability": ("Disability", "disability", "people with a disability or caring for someone with one"),
    "student": ("First job", "students", "students and first-jobbers"),
    "armed": ("Armed forces", "armed-forces", "the armed forces and Agniveers"),
}

# key: filter label
KINDS = {
    "Deduction": "Deductions",
    "Exemption": "Tax-free income",
    "Rebate": "Rebates and relief",
    "Tax later": "Tax later",
    "Tax-free later": "Tax-free later",
    "Lower rate": "Lower rate",
    "Timing": "Timing",
    "No penalty": "Interest and penalties",
    "Structure": "Structures",
}
# How a kind reads as a tag on a row
KIND_TAG = {
    "Deduction": "Deduction",
    "Exemption": "Tax-free income",
    "Rebate": "Rebate or relief",
    "Tax later": "Tax later",
    "Tax-free later": "Tax-free later",
    "Lower rate": "Lower rate",
    "Timing": "Timing",
    "No penalty": "Saves interest or a penalty",
    "Structure": "Structure",
}

BY = {
    "Y": ("You", "Done by you", "You do, on your own return or with your own accounts."),
    "E": ("Your employer", "Done by your employer", "Your employer, through payroll; you ask HR or declare it."),
    "C": ("A CA", "Done with a CA", "Usually a chartered accountant, though you can do it yourself."),
    "L": ("A lawyer", "Done with a lawyer", "A lawyer, usually with a CA."),
}

REGIMES = {
    "both": ("Both regimes", "Works in both regimes"),
    "old": ("Old regime only", "Old regime only"),
    "new": ("New regime only", "New regime only"),
}

# Official places to check. Only these keys are valid for src.
SOURCES = {
    "itd": ("Income Tax Department", "https://incometaxindia.gov.in/"),
    "efile": ("Income-tax e-filing portal", "https://www.incometax.gov.in/iec/foportal/"),
    "nsi": ("National Savings Institute", "https://www.nsiindia.gov.in/"),
    "pfrda": ("PFRDA (NPS)", "https://www.pfrda.org.in/"),
    "epfo": ("EPFO", "https://www.epfindia.gov.in/"),
    "rbi": ("Reserve Bank of India", "https://www.rbi.org.in/"),
    "sebi": ("SEBI", "https://www.sebi.gov.in/"),
    "gst": ("GST portal", "https://www.gst.gov.in/"),
    "cbic": ("CBIC (GST law)", "https://www.cbic.gov.in/"),
    "startup": ("Startup India", "https://www.startupindia.gov.in/"),
    "irdai": ("IRDAI", "https://irdai.gov.in/"),
    "indiacode": ("India Code", "https://www.indiacode.nic.in/"),
}

# Indian states and union territories for the state picker.
STATES = {
    "AN": "Andaman and Nicobar Islands", "AP": "Andhra Pradesh", "AR": "Arunachal Pradesh",
    "AS": "Assam", "BR": "Bihar", "CH": "Chandigarh", "CT": "Chhattisgarh",
    "DH": "Dadra and Nagar Haveli and Daman and Diu", "DL": "Delhi", "GA": "Goa",
    "GJ": "Gujarat", "HR": "Haryana", "HP": "Himachal Pradesh", "JK": "Jammu and Kashmir",
    "JH": "Jharkhand", "KA": "Karnataka", "KL": "Kerala", "LA": "Ladakh", "LD": "Lakshadweep",
    "MP": "Madhya Pradesh", "MH": "Maharashtra", "MN": "Manipur", "ML": "Meghalaya",
    "MZ": "Mizoram", "NL": "Nagaland", "OR": "Odisha", "PY": "Puducherry", "PB": "Punjab",
    "RJ": "Rajasthan", "SK": "Sikkim", "TN": "Tamil Nadu", "TG": "Telangana", "TR": "Tripura",
    "UP": "Uttar Pradesh", "UT": "Uttarakhand", "WB": "West Bengal",
}
UNION_TERRITORIES = {"AN", "CH", "DH", "DL", "JK", "LA", "LD", "PY"}
