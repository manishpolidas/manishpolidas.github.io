"""Udyam MSME category checker (round 87 D29, English only). Script: static/t/udyam-class.js. Tests: tests/udyam_class.json.

Read on 27 December 2026:
  Limits. Reserve Bank, Master Direction on lending to MSMEs, updated 9 February 2026 (BS_ViewMasDirections.aspx?id=11060), para 2.1, restating
    Gazette Notification S.O. 1364(E) dated March 21, 2025: micro "investment in plant and machinery or equipment does not exceed ₹2.5 crore
    and turnover does not exceed ₹10 crore"; small ₹25 crore and ₹100 crore; medium ₹125 crore and ₹500 crore. PIB PRID 2209712 (year end
    review 2025) has the same table: "The new definition became effective from 01.04.2025". S.O. 1364(E) itself was not readable.
  Later law. The MSMED (Amendment) Act, 2026 (16 of 2026, assent 13 August 2026; India Code handle 620689): section 4 puts both tests, investment
    and turnover, into section 7(1) of the 2006 Act, with limits still set by notification. Section 1(2): in force on dates to be notified. No
    commencement notification and no newer limits were found on India Code or PIB.
  Rules. S.O. 2119(E), 26 June 2020 (India Code handle 504834): para 3(2) crossing either limit moves a business up, moving down needs both;
    3(3) units on one PAN are one enterprise; 4(3) all tangible assets other than land, building, furniture and fittings; 5(1) "Exports of
    goods or services or both, shall be excluded"; 6(2) no fee; 8(1) yearly update; 8(6) the lower class from 1 April of the next year.
    S.O. 4926(E), 18 October 2022 (handle 504846): after an upward change, "all non-tax benefits of the category ... it was in before the
    re-classification, for a period of three years from the date of such upward change". PIB PRID 2205802 (18 December 2025) still lists it.
  Benefits. MSMED Act, 2006 (handle 567794) sections 2(b), 2(n), 15 and 16. RBI para 4.1: no collateral "in the case of loans up to ₹20 lakh
    extended to units in the MSE sector" (sanctioned or renewed from 1 April 2026), para 2.3 trade only for priority sector lending, 2.4 Udyam
    Assist. S.O. 5670(E), 9 November 2018 (handle 504841): "25 per cent" of procurement, 3 per cent of it from women-owned units."""

SLUG = "udyam-msme-category-checker"
VERIFIED = "2026-12-27"

CR = 10 ** 7
LIMITS = [[2.5 * CR, 10 * CR], [25 * CR, 100 * CR], [125 * CR, 500 * CR]]   # micro, small, medium: investment, turnover (S.O. 1364(E))
FREE_LOAN = 20 * 10 ** 5                                                    # RBI Master Direction, para 4.1
KEEP_YEARS = 3                                                              # S.O. 4926(E)

RBI = ("Reserve Bank of India: lending to MSMEs, updated 9 February 2026. The limits (S.O. 1364(E), 21 March 2025) and loans without security",
       "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=11060")
PIB = ("Press Information Bureau: MSME year end review 2025, old and new limits from 1 April 2025", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2209712")
S2119 = ("S.O. 2119(E), 26 June 2020 (India Code): how investment and turnover are counted, exports left out", "https://indiacode.gov.in/handle/123456789/504834")
S4926 = ("S.O. 4926(E), 18 October 2022 (India Code): benefits kept for three years after moving up", "https://indiacode.gov.in/handle/123456789/504846")
MSMED = ("Micro, Small and Medium Enterprises Development Act, 2006 (India Code): sections 15 and 16, payment and interest", "https://indiacode.gov.in/handle/123456789/567794")
AMEND = ("The 2026 amendment to that Act (16 of 2026, India Code)", "https://indiacode.gov.in/handle/123456789/620689")
PROC = ("S.O. 5670(E), 9 November 2018 (India Code): share of government buying", "https://indiacode.gov.in/handle/123456789/504841")

CSS = ".tt.ud-t th,.tt.ud-t td{text-align:start;white-space:normal}"


def tools(ui):
    fs, fld, sel, date = ui.fs, ui.fld, ui.sel, ui.date
    cr = lambda n: f"₹{n / CR:g} crore"  # noqa: E731
    form = (fs("Your business",
               fld("inv", "Investment in machinery and equipment", "The value in your latest income tax return. Leave out land, buildings, furniture and fittings", "40,00,000")
               + fld("to", "Turnover for the year", "All sales, with exports", "3,00,00,000")
               + fld("exp", "Exports in that turnover", "Goods and services sold abroad. They are left out of the test", "0")
               + sel("kind", "What you do", [("make", "Make goods"), ("serve", "Give services"), ("trade", "Shop or trade")]))
            + fs("Your certificate",
                 sel("now", "What your Udyam certificate says", [("", "Not registered yet"), ("micro", "Micro"), ("small", "Small"), ("medium", "Medium"),
                                                                 ("uap", "Udyam Assist certificate")])
                 + date("chg", "Date your class changed", "Only if you have moved up or down. Blank if not sure")))
    return [dict(
        slug=SLUG, group="business", order=33, who=["biz"],
        name="Micro, small or medium? MSME class checker",
        title="MSME category checker: micro, small or medium",
        blurb="Is your business micro, small or medium? Check it by investment and turnover, and see which benefits go with it.",
        desc="Am I micro, small or medium? Enter your investment, turnover and exports to see your MSME class under the limits from April 2025, and the benefits.",
        keywords=["udyam", "udyam registration", "msme category", "micro small medium", "msme limit", "msme definition", "msme turnover limit", "am i msme",
                  "msme benefits", "msme classification 2025", "udyam certificate category", "laghu udyog"],
        h1="Is your business micro, small or medium?",
        lede="Two numbers decide it: what you have put into machinery and equipment, and what you sell in a year. Enter both to see your class and what it can get you.",
        form=form, script="t/udyam-class.js", scripts=["t/eq-common.js"], css=CSS,
        data=dict(lim=LIMITS, free=FREE_LOAN, keep=KEEP_YEARS),
        example={"inv": "4000000", "to": "120000000", "exp": "30000000", "kind": "make", "now": "micro"},
        empty="Enter your investment and yearly turnover.",
        out_title="Your class",
        next=[("msme-payment-tracker", "Buying from small suppliers? Track each bill"),
              ("business-limits-meter", "Your tax audit, books and GST limits"),
              ("freelancer-invoice-maker", "Make an invoice", "en"),
              ("shop-start-path", "Opening a shop? What to register for, and when", "en")],   # round-91
        assume="Uses the limits in force since 1 April 2025. Exports are left out of turnover. Your Udyam certificate decides, not this page.",
        small="Information, not advice. Benefits have their own conditions. Check before you count on one.",
        sections=[
            ("The limits", ui.table(["Class", "Investment up to", "Turnover up to"],
                                    [[n, cr(i), cr(t)] for n, (i, t) in zip(("Micro", "Small", "Medium"), LIMITS)])
             + "<p>You must be within both limits. If one of them is higher, the higher class applies.</p>"),
            ("A worked example", "<p>Farida makes bags. Her machines are worth ₹40 lakh and she sells ₹12 crore in a year, of which ₹3 crore is exports. Only ₹9 crore counts. "
             "That is under ₹10 crore, and ₹40 lakh is under ₹2.5 crore, so she is <b>micro</b>. If exports counted, she would be small.</p>"),
            ("What each class can get", ui.bullets([
                "<b>Faster payment (micro and small).</b> A buyer must pay by the date agreed in writing, at most 45 days after accepting the goods or work, or within about 15 days if "
                "nothing was agreed. After that you can claim interest (sections 15 and 16 of the MSMED Act, 2006). Register first: the Act protects suppliers who have.",
                "<b>Loans without security (micro and small).</b> Banks are told not to ask for security on loans up to ₹20 lakh sanctioned or renewed from 1 April 2026. The bank still "
                "decides whether to lend.",
                "<b>Priority sector lending (all three).</b> Your loan counts towards the bank’s target. It does not promise a loan or a lower rate.",
                "<b>Government buying (micro and small).</b> Under a 2018 notification, central ministries and public companies have a yearly target of 25% from micro and small units, with 3% within it from units owned by women.",
                "<b>Bills paid through TReDS (all three).</b> A 2026 law makes central public companies settle MSME bills on this platform. We could not find the date it starts."])),
            ("Moving up or down", ui.bullets([
                "<b>Up:</b> crossing either limit moves you up. You keep the non-tax benefits of your old class for three years from the change.",
                "<b>Down:</b> you must be under both limits. The lower class counts from the next 1 April.",
                "Update your Udyam record every year. Under the 2020 Udyam rules, your status can be suspended if you do not. Check the portal for anything newer."])),
            ("Questions", ui.faq([
                ("Which machines count?", "All your tangible business assets except land, buildings, furniture and fittings, as in your income tax return. The cost of pollution control, research "
                 "and safety equipment is left out. A new business with no return yet uses the bill price without GST."),
                ("I have two businesses on one PAN.", "They count as one. Add the investment and turnover of both."),
                ("I run a shop. Am I an MSME?", "Shops and wholesale traders can register, but only to count for priority sector lending. The payment rule and other benefits may not cover you."),
                ("Does Udyam registration cost money?", "No. The 2020 Udyam rules set no fee on the government’s Udyam portal, and we found no later change. Be careful of websites that ask for a fee."),
                ("Could these limits change?", "Yes. The law was amended in August 2026, but the limits are still set by a separate government notice. We found no newer one by 27 December 2026. "
                 "We read the limits on the Reserve Bank and Press Information Bureau sites, not in the 2025 Gazette notice itself."),
            ])),
        ],
        sources=[RBI, PIB, S2119, S4926, MSMED, AMEND, PROC], verified=VERIFIED,
    )]
