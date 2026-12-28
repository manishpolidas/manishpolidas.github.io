"""Someone in the family has died: what to do, in what order (round 90 E6, English only). Layout and script: tools/life_path.py,
static/t/life-path.js; hook static/t/death-path.js. Tests: tests/death_path.json. Read by bereaved people: keep it gentle.

No rule or rate is stated here: each step links to the page that holds it with its source. The return dates are rows of
tools/tax_calendar.py. Not confirmed, so hedged: how many days the family has to report a death to the registrar (the
civil registration site could not be opened; search summaries of it say 21 days). See the round-90 row in VERIFY.md."""
from tools.life_path import path, step
from tools.tax_after_death import ACT, MANUAL
from tools.bank_claim_after_death import NOW as BANK
import tools.tax_calendar as cal

VERIFIED = "2026-12-27"
SLUG = "death-in-family-path"

STEPS = [
    step("rest", "Take these first days for yourselves", "Nothing about money has to be done now. Only what is truly urgent cannot wait: the doctor’s or hospital’s paper about the death, and the "
         "police papers if it was an accident.", days=0, say="There is no rush"),
    step("report", "Make sure the death is reported to the local registrar", "If it was in a hospital, ask the hospital if it has done this. The time allowed is short, often given as 21 days, which we "
         "could not confirm: ask the registrar.", days=7, gone="As soon as you can, if it is not done"),
    step("cert", "Ask for several copies of the death certificate", "Almost every office will want one. Keep their PAN card and ID safe too.", days=14),
    step("biz", "Decide who looks after the business for now", "See who files which return, and the limit on what the family can be asked to pay.",
         ("family-business-after-a-death", "The business: who does what"), q={"dod": "$dod"}, when={"biz": True}, days=14),
    step("list", "Write down what they had and what they owed", "Look through bank messages, emails and papers. Old deposits and PF are easy to miss.",
         ("unclaimed-money-checklist", "Where to look, and what to gather"), days=21),
    step("lender", "Tell each lender, and ask if the loan was insured", "Ask before you pay anything from your own money. Once a loan is cleared, the papers must come back.",
         ("loan-closure-document-delay", "How soon a lender must return the papers"), when={"loan": True}, days=21),
    step("pension", "Tell the pension office, and ask about a family pension", "This stops money being paid by mistake, and starts what the family is due.",
         ("family-pension-tax-calculator", "How a family pension is taxed"), when={"pen": True}, days=21),
    step("life", "Tell the life insurance company", "Ask for its claim form and its time limit. Ask the bank too, as some accounts and cards come with cover.",
         ("life-insurance-maturity-tax-calculator", "Is the payout taxed?"), q={"pay_kind": "dth"}, when={"ins": True}, days=25),
    step("bank", "Claim the bank accounts and locker", "See which papers the bank can ask for, how soon it must act, and a letter to take with you.",
         ("bank-claim-after-death", "Claim a bank account"), q={"bc_will": "$bw"}, when={"bank": True}, days=30),
    step("work", "Ask the employer what is due", "There may be last pay, leave pay, gratuity and a group insurance. See which parts are taxed.",
         ("death-benefits-to-family-tax-sorter", "Money from the employer, sorted"), q={"who": "$gets"}, when={"job": True}, days=30),
    step("pf", "Claim the PF and the insurance that comes with it", "Many families do not know that a PF account can carry life insurance.",
         ("edli-death-insurance-calculator", "How much PF insurance to expect"), q={"job": "in"}, when={"job": True}, days=35),
    step("heirs", "See who the legal heirs are", "Without a will, the law decides who gets what. A nominee is not always the owner.",
         ("legal-heir-share-calculator", "Who gets how much"), q={"who": "$died", "wil": "$wq"}, when={"will": ["no", "ns"]}, days=45),
    step("will", "Keep the will safe, and show it to a lawyer", "Ask what the bank, the housing society and others will need to act on it.", when={"will": "yes"}, days=45),
    step("bills", "Move or close bills in their name", "Phone, electricity, gas, club fees and anything that renews by itself.", days=45),
    step("reg", "Register as their legal heir on the income tax e-filing portal", "You need this before you can file a return for them. It has to be approved, so start early.", days=60),
    step("shares", "Move their shares and mutual funds to the family", "The papers depend on the value and on whether a nominee is named.",
         ("share-transmission-after-death", "Which papers and form"), q={"st_will": "$bw"}, when={"inv": True}, days=50),  # round-93
    step("inv", "Ask how to move PPF and NPS, and note what everything cost", "Each place has its own form. For shares and funds too, note what they paid and when: you will need it if you sell.",
         ("inherited-gifted-asset-cost-finder", "The cost to use when you sell"), when={"inv": True}, days=60),
    step("home", "Move the home or land into the heirs’ names", "Ask the local land office and the housing society for their list of papers.",
         ("inherited-property", "Inherited property and tax"), when={"prop": True}, days=75),
    step("own", "Check the nominees on your own accounts", "They may have been your nominee. Change it when you feel up to it.",
         ("nomination-planner", "Check your nominees"), days=90),
    step("prev", "If their {pty} return was not filed, file it by this date", "First see if they needed to file one.",
         ("must-i-file-itr-checker", "Was a return needed?"), when={"prev": "yes"}, val="prevIso", law=True),
    step("ret", "File their last return, if one is needed", "It covers {ty} up to {day}. A legal heir files it.{retNote}",
         ("tax-after-a-death", "The last return, step by step"), q={"dod": "$inRange"}, when={"ret": "yes"}, val="retIso", law=True),
    step("retx", "Ask a chartered accountant about their last return", "The dates for {ty} are not on this page. An older year may be closed, or follow the older Act.",
         ("tax-after-a-death", "What a last return covers"), when={"ret": "no"}, days=60),
]
# the same three steps as listed for everyone, with no year in them
PLAIN = {"prev": "If the return for the year before was not filed, file it while it is open", "ret": "File their last return, if one is needed",
         "retx": "If the dates have passed, ask a chartered accountant about the last return"}
for _s in STEPS:
    if _s["id"] in PLAIN:
        _s["plain"] = PLAIN[_s["id"]]


def tools(ui):
    fs, sel, seg, date, chk = ui.fs, ui.sel, ui.seg, ui.date, ui.chk
    form = (fs("Only what you know. The rest can wait",
               date("dod", "Date they passed away", "This is enough to start")
               + sel("rel", "You are their", [("", "Choose, or leave it"), ("wife", "Wife"), ("hus", "Husband"), ("child", "Son or daughter"), ("par", "Father or mother"), ("oth", "Someone else")])
               + seg("will", "Did they leave a will?", [("ns", "Not sure"), ("no", "No"), ("yes", "Yes")]))
            + fs("What they had",
                 chk("bank", "A bank account or locker") + chk("job", "A job, when they died") + chk("pen", "A pension") + chk("ins", "Life insurance")
                 + chk("biz", "A business or practice") + chk("inv", "Shares, mutual funds, PPF or NPS") + chk("prop", "A home or land") + chk("loan", "A loan or credit card dues"),
                 note="Tick what applies. You can come back and add more."))
    return [path(
        ui, slug=SLUG, steps=STEPS, base="dod", hook="t/death-path.js", group="family", order=70, who=["salaried", "biz", "senior"],
        ask="Enter the date they passed away. The rest can wait.",
        bands=[(7, "The first days"), (30, "In the first month"), (90, "In the next two months"), (None, "Later")],
        now="When you are ready",
        sub="Nothing on this list needs doing in the first days, except what is truly urgent. Take one step at a time, and let others help.",
        share="A gentle, step-by-step list for a family after a death.",
        name="After a death in the family: what to do",
        title="Someone died: what to do, step by step",
        blurb="Someone in the family has died. A short, gentle list of what to do and when: bank, PF, insurance, heirs, business and the last tax return.",
        desc="Someone in the family has died and you don’t know where to start? A gentle list of what to do and when: bank, PF, insurance, heirs and last tax return.",
        keywords=["father died what to do", "someone died what do i do now", "after death checklist india", "documents after death", "death in family money", "husband died what to claim",
                  "papa ki death ke baad kya kare", "things to do when someone dies", "death claim checklist", "legal heir steps"],
        h1="After a death in the family: what to do, and when",
        lede="We are sorry for your loss. Nothing here has to be done in the first days, except what is truly urgent. When you are ready, answer what you can and get one short list, in order.",
        form=form,
        example={"dod": "2026-12-05", "rel": "child", "will": "no", "bank": "true", "job": "true", "ins": "true"},
        out_title="Your list, in order",
        assume="The steps depend only on your answers. Dates are our suggestion unless marked fixed. Return dates are for a person with no tax audit, from the site’s tax calendar.",
        small="Information, not advice. If the family disagrees, or there are large debts, see a lawyer before you share anything out.",
        next=[("family-emergency-tax-file", "One page with where everything is, for your own family", "en"),
              ("pmjjby-pmsby-cover-checker", "₹436 or ₹20 in the passbook? Check for insurance", "en")],  # round-110
        sections=[
            ("A worked example", "<p>Ravi’s father died on 5 December 2026. He had a job, a bank account and a life insurance policy, and left no will. Ravi’s list starts with the first days, when only the "
             "urgent papers matter. The death certificate comes around 19 December, and the insurance and bank claims around 30 December and 4 January. The PF insurance and the heirs come after that. "
             "His father’s last tax return is the final step, with its own fixed date.</p>"),
            ("Good to know", ui.bullets([
                "Give copies, not originals, and note who you gave each one to. Ask for a written receipt.",
                "Be careful of calls or messages offering to release money for a fee. Ring the bank or insurer on the number printed on its own papers.",
                "One person can keep the list, but share the work. Many of these steps can be done by anyone in the family you trust.",
            ])),
            ("Questions", ui.faq([
                ("What is truly urgent?", "The paper from the doctor or hospital, the police papers after an accident, and reporting the death. Money can wait a few weeks. Insurers can have their own time "
                 "limits, so a short call to them early is a good idea."),
                ("Do I have to pay their debts or tax myself?", "It depends on what they left. " + ui.tool("family-business-after-a-death", "This page shows the limit for tax") + ". For loans, ask a lawyer before you pay or sign anything."),
                ("Is anything I enter sent or saved?", "Nothing is sent. No names are asked for. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[ACT, MANUAL, BANK, cal.FAQ], verified=VERIFIED)]

