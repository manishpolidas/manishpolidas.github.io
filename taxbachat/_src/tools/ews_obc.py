"""EWS and OBC creamy layer: a likely answer on the central government tests (round 87 D31, English only).
Script: static/t/ews-obc.js. Tests: tests/ews_obc.json.

Read on www.pib.gov.in on 27 December 2026. The office memoranda themselves (DoPT site) were not reachable; these are official summaries.
EWS
  PRID 2295093 (5 August 2026): "family has a gross annual income below 8.00 lakh", "provided they are not covered under the existing reservation
    schemes"; "irrespective of family income, persons whose family owns or possesses five acres or more of agricultural land, a residential flat
    measuring 1,000 square feet or more, a residential plot of 100 square yards or more in notified municipalities, or a residential plot of 200
    square yards or more in areas other than notified municipalities are excluded". No proposal to change it.
  PRID 1783928: family is "the person who seeks benefit of reservation, his/her parents and siblings below the age of 18 years as also his/her
    spouse and children below the age of 18 years"; income "from all sources i.e. salary, agriculture, business, profession etc. ... for the
    financial year prior to the year of application".
  PRID 1703825 (OM 36039/1/2019-Estt.(Res), 31 January 2019): property "in different locations or different places/cities would be clubbed"; the
    officer who issues the certificate verifies the papers.
OBC
  relid 18917 (19 July 2006): the posts; "gross annual income of Rs. 2.5 lakh or above ... for a period of three consecutive years"; land tests of
    85% (irrigated only) and 80% (mixed) of the statutory ceiling.
  relid 170348 (2017): six categories; Group A and Group B; "Colonel and above in armed forces and equivalent in paramilitary forces"; limit 8 lakh;
    managerial posts in public sector companies and Junior Management Grade Scale 1 and above in public banks and insurers as Group A; clerks and
    peons: income test. PRID 1558125: executives of central public companies under 8 lakh a year are not in the creamy layer.
  PRID 1796870 (9 February 2022): "annual parental income limit ... Rs. 8 lakh", unchanged since 2017. PRID 1739898: same six categories.
  PRID 1559061 (Lok Sabha reply): "Income from salaries or agricultural land shall not be clubbed", read by the Government as applying only to
    category VI(b), so salary was counted for parents in public companies until their posts were matched with Government posts.
  www.rbi.org.in, Bs_viewcontent.aspx?Id=4799: a recruitment notice asking for certificates for named years.
Not read, so the page says "ask": the 1993 and 2004 DoPT texts, the conditions for Group B and promoted Group A parents, any court ruling, and any
state list or test."""

SLUG = "ews-obc-creamy-layer-checker"
VERIFIED = "2026-12-27"

# Central tests only; sources in the docstring, VERIFY.md has the row.
TEST = dict(ews=800000, acres=5, flat=1000, plotIn=100, plotOut=200, obc=800000)

P = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
R = "https://www.pib.gov.in/newsite/PrintRelease.aspx?relid="
S1 = ("Press Information Bureau, August 2026: who counts as EWS", P + "2295093")
S2 = ("Press Information Bureau: whose income counts for EWS, and which year", P + "1783928")
S3 = ("Press Information Bureau: EWS order of 31 January 2019, property in different places", P + "1703825")
S4 = ("Press Information Bureau: creamy layer criteria (income limit since raised)", R + "18917")
S5 = ("Press Information Bureau, 2017: creamy layer limit of ₹8 lakh, and posts in public companies and banks", R + "170348")
S6 = ("Press Information Bureau, 2022: the OBC limit is on parents’ income", P + "1796870")
S7 = ("Press Information Bureau: how salary and farm income are treated", P + "1559061")
S8 = ("Press Information Bureau: executives in central public companies", P + "1558125")
S9 = ("Reserve Bank of India: a job notice showing the certificate years asked for", "https://www.rbi.org.in/scripts/Bs_viewcontent.aspx?Id=4799")

POSTS = [
    ("no", "No job"),
    ("gc", "Government, Group C or D"),
    ("gb", "Government, Group B"),
    ("ga", "Government, Group A, joined directly"),
    ("gp", "Government, Group A by promotion"),
    ("arm", "Armed or paramilitary forces, below Colonel or equal rank"),
    ("col", "Armed or paramilitary forces, Colonel or equal rank and above"),
    ("exe", "Public sector company, manager or executive"),
    ("psu", "Public sector company or university, other staff"),
    ("bo", "Public sector bank or insurer, officer"),
    ("bc", "Public sector bank or insurer, clerk or peon"),
    ("pvt", "Private job"),
    ("biz", "Business, trade or profession"),
    ("farm", "Farming"),
    ("con", "Judge of a High Court or the Supreme Court, UPSC member or similar high office"),
]

CSS = ".eo-t th,.eo-t td{text-align:start;white-space:normal}"


def tools(ui):
    fs, fld, sel, seg = ui.fs, ui.fld, ui.sel, ui.seg
    y0 = int(ui.TAX_YEAR[:4])
    last = f"{y0 - 1}-{y0 % 100:02d}"
    ews = (
        fs("About you", sel("ecat", "Are you SC, ST, or OBC on the Central list?", [("no", "No"), ("yes", "Yes"), ("ns", "Not sure")]))
        + fs("Family income for the year",
             fld("esal", "Salary and pension", "", "") + fld("efarm", "Farming", "", "")
             + fld("ebiz", "Business or profession", "", "") + fld("eoth", "Rent, interest and anything else", "", ""),
             note=f"The full year before the one you apply in: for 2026-27, that is {last}. Add up you, your parents, your husband or wife, and any brothers, sisters and children under 18. "
                  "Before tax and before any deductions.")
        + fs("What the family owns",
             fld("acres", "Farm land, in acres", "", "", dec=True) + fld("flat", "Flats, in square feet", "", "", dec=True)
             + fld("plin", "House plots in a notified town, in square yards", "A town or city with a notified municipality", "", dec=True)
             + fld("plout", "House plots anywhere else, in square yards", "1 square yard is 9 square feet", "", dec=True),
             note="Add up everything the same family owns, in all places. Leave blank if none."))
    obc = (
        fs("Your caste and your parents’ work",
           sel("olist", "Is your caste on the Central OBC list?", [("yes", "Yes"), ("no", "No"), ("ns", "Not sure")], "A state’s list can be different")
           + sel("dad", "Father’s post", POSTS, "Retired or no longer alive? Pick the last post, and ask the officer")
           + sel("mum", "Mother’s post", POSTS)
           + sel("land", "Do your parents own a lot of land or buildings?", [("no", "No"), ("farm", "Yes, a lot of farm land"), ("bld", "Yes, vacant land or buildings"), ("ns", "Not sure")]))
        + fs(f"Parents’ income, latest full year",
             fld("os1", "Salaries", "", "") + fld("of1", "Farming", "", "") + fld("oo1", "Everything else", "Business, profession, rent, interest", ""),
             note="Father and mother together, before tax. Not your own income.")
        + ui.opt("The two years before that",
                 fld("os2", "Salaries, one year earlier", "", "") + fld("of2", "Farming, one year earlier", "", "") + fld("oo2", "Everything else, one year earlier", "", "")
                 + fld("os3", "Salaries, two years earlier", "", "") + fld("of3", "Farming, two years earlier", "", "") + fld("oo3", "Everything else, two years earlier", "", ""),
                 "Leave blank if about the same"))
    form = (fs("What do you want to check?", seg("mode", "Certificate", [("ews", "EWS"), ("obc", "OBC non-creamy layer")]))
            + f'<div id="eo-ews">{ews}</div><div id="eo-obc" hidden>{obc}</div>')
    return [dict(
        slug=SLUG, group="family", order=74, who=["student", "parent"],
        name="EWS and OBC creamy layer checker",
        title="EWS and OBC creamy layer checker",
        blurb="Applying for a central job or college seat? See if you are likely to pass the EWS or OBC non-creamy layer test, and which part fails.",
        desc="EWS and OBC creamy layer checker for central jobs and colleges: income, land, flat, plots and parents’ posts, test by test, with a likely answer.",
        keywords=["ews eligibility", "ews certificate", "ews income limit", "obc creamy layer", "non creamy layer", "ncl certificate", "obc ncl eligibility", "8 lakh income limit",
                  "ews land limit", "creamy layer kya hai", "economically weaker section", "income and asset certificate"],
        h1="EWS or OBC non-creamy layer: are you likely to qualify?",
        lede="For central government jobs and college seats. Pick EWS or OBC, answer a few questions and see each test on its own. This is a likely answer, not a decision: "
             "the officer who issues the certificate decides.",
        form=form, script="t/ews-obc.js", data=TEST, css=CSS,
        example={"mode": "ews", "ecat": "no", "esal": "450000", "efarm": "100000", "eoth": "50000", "acres": "2", "flat": "850"},
        empty="Enter the family’s income for the year.",
        out_title="Your likely result",
        next=[("income-proof-pack", "Collect income papers for the family", "en"),
              ("scholarship-and-stipend-tax-checker", "Got a scholarship or stipend? Is it taxed", "en"),
              ("first-job-tax-calculator", "Starting a job? Your first-year tax")],
        assume="Central government tests only, as described in official press releases read on 27 December 2026. States can have their own lists, limits and forms.",
        small="Information, not advice. Not a certificate and not connected with any government office. A wrong claim can cost you the job or seat, so check with the issuing office first.",
        sections=[
            ("The EWS test", "<p>Your family’s income must be below ₹8 lakh. You must also not be covered by the SC, ST or OBC quota. Even with a low income, owning any one of these rules you out:</p>"
             + ui.table(["What the family owns", "Too much from"], [
                 ["Farm land", "5 acres"], ["Residential flat", "1,000 square feet"],
                 ["Residential plot in a notified municipality", "100 square yards"], ["Residential plot anywhere else", "200 square yards"]], "eo-t")
             + "<p>Property in different places is added together.</p>"),
            ("The OBC creamy layer test", "<p>The creamy layer cannot use the OBC quota. It looks at your parents in three ways:</p>" + ui.bullets([
                "<b>Their posts.</b> For example, a Group A officer who joined directly, a Colonel, or a public sector bank officer. High pay is not what counts here; the post is.",
                "<b>Their income.</b> ₹8 lakh or more a year, for three years in a row.",
                "<b>Their land and wealth.</b> A large farm holding, measured against the state’s land ceiling, or other big property.",
            ]) + "<p>If one of these applies, you are likely in the creamy layer.</p>"),
            ("Are salary and farm income counted for OBC?", "<p>The 1993 rules say income from salaries or farm land “shall not be clubbed”. The government told Parliament that this line covers only part "
             "of the test. It said salary was counted for parents in public companies whose posts had not been matched with government posts. We could not read later "
             "court rulings or orders on an official site. So when this point decides your result, the page says “ask”.</p>"),
            ("Two worked examples", "<p><b>EWS.</b> Kiran’s family earned ₹6 lakh. They own 2 acres and an 850 square foot flat. Every test is passed, so EWS is likely. "
             "With a 1,000 square foot flat, the answer would be no, whatever the income.</p>"
             "<p><b>OBC.</b> Sunita’s father is a Group C government employee on ₹9 lakh. Rent brings in ₹1 lakh. "
             "His post is matched with government groups, so his salary is left out. ₹1 lakh is far below ₹8 lakh, so non-creamy layer is likely.</p>"),
            ("Papers to keep ready", "<p>Ask your local issuing office for its own list. These are often useful:</p>" + ui.bullets([
                "Proof of identity and address, and your caste certificate for OBC.",
                "Income papers: Form 16 (Form 130 from tax year 2026-27), tax returns, pension slips, bank statements.",
                "Land and house papers that show the area.",
                "For OBC: a letter or order showing each parent’s post and group, and when they joined it.",
            ]) + "<p>Certificates are for set years. One Reserve Bank notice that closed in January 2026 asked for an EWS certificate for 2024-25, and an OBC certificate based on 2022-23, 2023-24 and 2024-25. "
             "Read the notice for your own exam or college.</p>"),
            ("Questions", ui.faq([
                ("Who decides?", "The officer who issues the certificate checks your papers. The employer or college can check again later."),
                ("I passed here but the officer said no.", "Ask which test failed and why, in writing. The officer may have seen something this page does not ask about."),
                ("My state’s limit is different.", "It can be. State jobs and colleges may use their own list and limits. This page covers central ones only."),
                ("I am married. Whose income counts?", "For EWS, your husband or wife is part of the family. For OBC, the releases speak of parents. We could not confirm how marriage changes that, so ask."),
                ("I am in the OBC creamy layer. Can I apply as EWS?", "EWS is for people not covered by the OBC quota. We could not confirm how this works for the creamy layer. Ask before you apply."),
                ("Is my own salary counted for OBC?", "The official release we read sets the limit on parents’ income. Confirm it with the issuing office."),
            ])),
        ],
        sources=[S1, S2, S3, S4, S5, S6, S7, S8, S9], verified=VERIFIED,
    )]
