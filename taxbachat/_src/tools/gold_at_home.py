"""How much gold can I keep at home? (round 91 E5, English only.) Splits two things people mix up: owning gold (no limit, if its
source is explained) and the quantities officers do not seize in a search. Then shows how many grams still need a written record.
Script: static/t/gold-at-home.js. Tests: tests/gold_at_home.json. Inputs are data-nosave: nothing is kept in the browser.

RELEASE, read on 27 December 2026 at www.pib.gov.in (relid 154754, Ministry of Finance, 1 December 2016, 18:24 IST):
  (a) "There is no limit on holding of gold jewellery or ornaments by anybody provided it is acquired from explained sources of
      income including inheritance"
  (b) "Vide circular dated 11.5.1994, instructions have been issued in the matter of search and seizure of gold jewellery."
  (c) "Jewellery and ornaments to the extent of 500 gms for married lady, 250 gms. for unmarried lady and 100 gm for male member
      will not be seized, even if prima facie, it does not seem to be matching with the income record of the assesse."
  (e) "Officer conducting search has discretion not to seize even higher quantity of gold jewellery based on factors including
      family customs and traditions."
Income-tax Act, 2025: section 104 (Gazette p. 147), asset with no satisfactory explanation; section 247 (pp. 276-277), search and
seizure; section 536(2)(j) (p. 492), a "circular, direction, instruction" under the old Act continues "so far as it is not
inconsistent with the corresponding provisions of this Act".
NOT read, and said on the page: the 1994 instruction itself; whether anything has changed the quantities since 2016; how officers
count a family's gold together; people the release does not name."""
import re

VERIFIED = "2026-12-27"
SLUG = "gold-at-home-checker"
PIB = ("PIB, Ministry of Finance, 1 December 2016: points clarified on gold jewellery and ornaments", "https://www.pib.gov.in/newsite/PrintRelease.aspx?relid=154754")
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 104, assets with no accepted explanation (p. 147); section 247, search "
       "and seizure (pp. 276-277); section 536(2)(j), old instructions that continue (p. 492)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RELEASE = dict(mw=500, uw=250, men=100)   # grams of jewellery and ornaments per person, PIB release point (c)


def tools(ui):
    fs, t = ui.fs, ui.tool
    R = RELEASE

    def num(*a, **k):   # grams and people, so no rupee readout; nothing here is stored
        return ui.fld(*a, **k).replace('<input type="text"', '<input type="text" data-nowords data-nosave', 1)

    form = (
        fs("Your family’s gold, in grams",
           num("tot", "All the gold", "At home and in a locker: jewellery, coins and bars. A jeweller can weigh it", "700", dec=True)
           + num("bar", "Of that, coins and bars", "The 2016 release speaks only of jewellery and ornaments", "0", dec=True))
        + fs("How much of it has a paper?",
             num("bill", "Bought, and you have the bill", "Grams", "0", dec=True)
             + num("inh", "Inherited, and you have a paper", "A will, a family settlement or an old valuation", "0", dec=True)
             + num("gift", "Received as a gift, and you have a note", "A gift letter, or a list made at the time", "0", dec=True))
        + fs("Whose gold is it?",
             num("mw", "Married women", "How many people. These three groups are the release’s own", "0")
             + num("uw", "Unmarried women", "", "0") + num("men", "Men", "", "0")))
    form = re.sub(r"(<input(?![^>]*data-nosave))", r"\1 data-nosave", form)
    qty = ui.table(["In the 2016 release", "Jewellery not seized in a search"], [
        ["Married woman", f"{R['mw']} grams"], ["Unmarried woman", f"{R['uw']} grams"], ["Man", f"{R['men']} grams"]])
    return [dict(
        slug=SLUG, group="money", also=["family"], order=50, who=["home", "salaried", "senior"],
        name="Gold at home checker",
        title="How much gold can I keep at home? Papers to keep",
        blurb="There is no limit on gold you can explain. See what the 500, 250 and 100 gram figures really mean, and how much of your gold still needs a record.",
        desc="There is no legal limit on gold you can explain. See what the 500, 250 and 100 gram figures really mean, and how much of your gold needs a record.",
        keywords=["how much gold can i keep at home", "gold limit at home", "gold limit for married woman", "500 gram gold rule", "gold limit without bill", "gold without bill",
                  "gold in locker limit", "inherited gold proof", "ghar me kitna sona rakh sakte hai", "gold seizure limit income tax"],
        h1="How much gold can I keep at home?",
        lede=f"As much as you can explain: there is no legal limit on owning it. The well-known {R['mw']}, {R['uw']} and {R['men']} gram figures are only what tax officers do not seize in a search. "
             "They are not a limit, and not proof of where gold came from. They come from a government release of December 2016. Enter your gold to see how much still needs a record.",
        form=form, script="t/gold-at-home.js", data=R,
        example={"tot": "700", "bar": "50", "bill": "200", "inh": "250", "gift": "100", "mw": "1", "uw": "1", "men": "1"},
        empty="Enter the weight of all your gold, in grams.",
        out_title="Your gold and its papers",
        assume="Weights are the ones you type. We add up the release’s figure for each person you enter. The release does not say how officers count a family’s gold together.",
        small="Information, not advice. If you have had a notice or a search, speak to a chartered accountant or tax lawyer before you answer.",
        next=[("gold-tax-calculator", "Selling some gold? The tax on it"),
              ("inherited-gifted-asset-cost-finder", "Inherited or given? Its cost when you sell", "en"),
              ("gold-from-abroad-duty-checker", "Bringing gold from abroad? What is free of duty", "en")],  # round-93
        sections=[
            ("What the grams mean", qty + ui.bullets([
                "<b>Not a limit.</b> The same release says there is no limit on jewellery bought from income you can explain, or inherited.",
                "<b>Not proof.</b> Gold that is left with you can still be asked about. If its source is not explained, its value can be taxed as your income (section 104).",
                "<b>Only jewellery and ornaments.</b> The release gives no figure for coins or bars.",
                "<b>More may be left.</b> The officer can choose to leave more, looking at things like family customs. That is the officer’s choice, not your right.",
            ])),
            ("A worked example", "<p>Meera, her daughter and her husband have 700 grams in all, 50 of it in coins. They have bills for 200 grams, a will for 250 grams and a gift list for 100 grams.</p>" + ui.bullets([
                "Gold with papers: 200 + 250 + 100 = 550 grams.",
                "Still to write down: 700 − 550 = <b>150 grams</b>.",
                f"Jewellery: 700 − 50 = 650 grams. The release’s figures for the three of them add up to {R['mw']} + {R['uw']} + {R['men']} = {R['mw'] + R['uw'] + R['men']} grams.",
                "The 150 grams still need a record, even though 650 is less than 850."])),
            ("How to keep an honest record", ui.steps([
                ("List each piece", "Write what it is, its weight and purity, and whose it is. Add a photo."),
                ("Say how it came to you", "Bought, inherited or a gift; from whom; and about when. If you are not sure of a date, write that you are not sure."),
                ("Keep the paper with the list", "Bills and bank entries for what you bought. A will or family settlement for what you inherited. A gift letter or list for gifts."),
                ("No paper? Ask for a true one", "The shop may have a copy of the bill. An older relative can write and sign what they remember. A valuer can weigh and value it, which shows what you have but not where it came from."),
                ("Never make up a bill or a date", "A false paper is far worse than a missing one. If gold was bought with income you did not report, ask a tax professional how to put it right."),
            ])),
            ("Questions", ui.faq([
                ("Is this still the rule today?", "We read the 2016 release, which rests on an instruction of 11 May 1994. The new Act keeps old instructions going where they fit with it (section 536(2)(j)). We could not read the 1994 instruction itself, and could not confirm that nothing has changed since 2016. Ask a tax professional if it matters to you."),
                ("I am widowed or divorced. Which figure is mine?", "The release does not say. It names only a married woman, an unmarried woman and a man. It says nothing about children or transgender people either. Good papers help everyone, whatever the figure."),
                ("Does a bank locker change anything?", "The release speaks of jewellery, not where it is kept, and a search can include a locker (section 247). Put locker gold on the same list."),
                ("My gold is inherited and has no bill. Is that a problem?", "The release counts inheritance as an explained source. Keep whatever shows it: a will, a family settlement, old photos, a relative’s signed note, or an old valuation."),
                ("Was my wedding gold taxed?", f"Gifts to you on your own marriage are tax-free. {t('gift-tax-calculator', 'Check other gifts here')}. A list of who gave what is still worth keeping."),
                ("What if I cannot explain some of it?", f"Its value can be taxed at a high special rate. {t('unexplained-cash-tax-calculator', 'See how that tax works')}, and get advice early."),
                ("Is anything I enter sent or saved?", "No. The sum is done on your device, and this page does not store your gold details."),
            ])),
        ],
        sources=[PIB, ACT], verified=VERIFIED)]
