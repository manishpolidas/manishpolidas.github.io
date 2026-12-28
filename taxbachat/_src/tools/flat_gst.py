"""What GST should a builder charge on this flat? (round 95 F32, English only). Script: static/t/flat-gst.js. Tests: tests/flat_gst.json. CSS prefix: fg-.

Read on 27 and 28 December 2026:
  CBIC table of GST rates on services (cbic-gst.gov.in, last updated 5 August 2025), Heading 9954: (i), (ic) "affordable residential apartments" 0.75 + 0.75 = 1.5; (ia), (id) other residential
    apartments 3.75 + 3.75 = 7.5; each for a project "which commences on or after 1st April, 2019" or an ongoing one whose promoter did not choose the old rates; all "except where the entire
    consideration has been received after issuance of completion certificate, where required, by the competent authority or after its first occupation, whichever is earlier"; (ie) 12 and (if) 18 for
    ongoing projects that chose the old rates by 20 May 2019.
  Notification 11/2017-Central Tax (Rate), updated copy as amended to 1 April 2019 (www.gstcouncil.gov.in): paragraph 2, land "shall be deemed to be one third of the total amount charged", so
    1.5 and 7.5 on two thirds are 1 and 5 on the total, 12 and 18 are 8 and 12; paragraph 4(xvi), affordable: "carpet area not exceeding 60 square meter in metropolitan cities or 90 square meter in
    cities or towns other than metropolitan cities and for which the gross amount charged is not more than forty five lakhs rupees"; "Metropolitan cities are Bengaluru, Chennai, Delhi NCR (limited to
    Delhi, Noida, Greater Noida, Ghaziabad, Gurgaon, Faridabad), Hyderabad, Kolkata and Mumbai (whole of MMR)"; gross amount includes "preferential location charges, development charges, parking
    charges, common facility charges etc."
  Finance Ministry FAQ on real estate, 7 May 2019 (part 1) and 14 May 2019 (part 2), same site: Q1 "effective rate ... 1% without ITC on total consideration", "5% without ITC on total consideration",
    old rates "8%" and "12%"; Q2 other towns include "all areas other than metropolitan city as defined, such as villages"; Q20 "The buyer cannot exercise option"; part 2 Q4 the 45 lakh "shall not
    include stamp duty payable to the statutory authority, maintenance charges / deposits". They "do not have force of law".
  CGST Act (CBIC copy to September 2020): Schedule II para 5(b), PDF page 199; Schedule III para 5, page 201, "Sale of land and, subject to clause (b) of paragraph 5 of Schedule II, sale of building"
    is neither goods nor services.
  GST Council press notes: 54th, 55th, 56th (three works-contract entries under 9954 only) and 57th: nothing on flats sold by a builder.
NOT read: any notification after August 2025 itself; court and advance rulings on parking or location charges billed apart; GST on taking over someone's booking; the orders that fix a metro's limits."""
from tools.society_gst import C54, C55, C56, C57, RATES

SLUG = "flat-gst-checker"
VERIFIED = "2026-12-28"

# Percent of the whole price, land included; affordable limits (rupees, square metres); square metres in a square foot; first day of the present scheme; rounding allowance in rupees
RULE = dict(low=1, std=5, oldLow=8, oldStd=12, cap=4500000, metro=60, other=90, sqft=0.09290304, start="1 April 2019", tol=1)

N11 = ("GST Council: Notification 11/2017-Central Tax (Rate), copy updated to 1 April 2019: paragraphs 2 and 4(xvi), land share and affordable flats",
       "https://www.gstcouncil.gov.in/sites/default/files/2024-02/11-rate_notification-cgst-01.04.2019.pdf")
FAQ1 = ("Finance Ministry: questions on GST for real estate, May 2019 (part 1)", "https://www.gstcouncil.gov.in/sites/default/files/2024-02/faq-real-estate-sector.pdf")
FAQ2 = ("Finance Ministry: questions on GST for real estate, 14 May 2019 (part 2)", "https://www.gstcouncil.gov.in/sites/default/files/2024-02/faq_ii_real-estate-sector.pdf")
CGST = ("CGST Act, 2017, Schedule II paragraph 5(b) and Schedule III paragraph 5 (CBIC copy updated to September 2020)", "https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf")

CSS = (".fg-m{width:100%;font:inherit;min-height:15em}.fg-l{margin:6px 0 0;padding-inline-start:20px}.fg-l li{margin:4px 0}"
       ".tt.fg-t th,.tt.fg-t td{text-align:start;white-space:normal}")


def tools(ui):
    fld, sel = ui.fld, ui.sel
    R, cap = RULE, ui.inr(RULE["cap"])
    form = (ui.fs("The flat",
                  fld("price", "Price of the flat", "Before GST and stamp duty", "60,00,000")
                  + fld("extra", "Other charges by the builder", "Parking, floor rise, view, club. Not stamp duty or maintenance", "2,00,000")
                  + fld("area", "Carpet area", "Inside floor area, from the agreement. Not “super built-up”", "800", dec=True).replace("<input ", "<input data-nowords ", 1)
                  + sel("unit", "Area is in", [("ft", "Square feet"), ("m", "Square metres")])
                  + sel("city", "Where is it?", [
                      ("other", "Any other city, town or village"),
                      ("metro", "Delhi, Noida, Greater Noida, Ghaziabad, Gurgaon, Faridabad, Mumbai region, Bengaluru, Chennai, Hyderabad or Kolkata"),
                      ("un", "Near one of the big cities, not sure")]))
            + ui.fs("Is it ready?",
                    sel("who", "Who is selling?", [("bld", "The builder"), ("own", "A person who owns it")])
                    + ui.date("cc", "Completion certificate date", "Or the day someone first lived there, if earlier. Leave blank if not ready")
                    + ui.date("pay", "Your first payment to the builder", "Booking money counts. Leave blank if you have paid nothing"))
            + ui.opt("More details",
                     sel("start", "When did the project begin?", [("new", f"On or after {R['start']}"), ("old", f"Before {R['start']}, and the builder kept the old GST rates"), ("un", "Not sure")])
                     + fld("ask", "GST the builder is asking for", "In rupees, on the whole price", "3,10,000", dec=True)
                     + fld("inst", "One payment you are making now", "To see the GST on that bill alone, before GST", "6,00,000", dec=True)))
    return [dict(
        slug=SLUG, group="money", order=16, who=["home"],
        name="Flat GST checker",
        title="GST on a flat: what should the builder charge?",
        blurb="See if GST is due on a flat, whether it is 1% or 5%, the amount, and what to ask the builder.",
        keywords=["gst on flat", "gst on under construction flat", "builder charging gst", "gst on ready to move flat", "affordable housing gst", "gst on flat purchase",
                  "completion certificate gst", "1 percent gst flat", "5 percent gst flat", "gst on resale flat"],
        h1="Is the builder charging the right GST on this flat?",
        desc="Builder charging GST on a flat? Enter the price, carpet area, city and completion date to see if it is 1%, 5% or nothing, and what to ask the builder.",
        lede=f"A flat still being built usually has {R['std']}% GST, or {R['low']}% if it is small and costs {cap} or less. A finished flat has none, if you pay everything after it is complete.",
        form=form, script="t/flat-gst.js", scripts=("t/eq-common.js", "t/gstb-lib.js"), css=CSS, data=RULE,
        example={"price": "6000000", "extra": "200000", "area": "800", "unit": "ft", "city": "metro", "who": "bld", "pay": "2026-11-10"},
        empty="Enter the price of the flat.",
        out_title="GST on this flat",
        next=[("home-purchase-path", "The full cash you need, and the steps in order", "en"),
              ("property-buyer-checklist", "Tax checks before you buy", "en"),
              ("property-purchase-tds-calculator", "Income tax to cut from each payment (TDS)", "en"),
              ("society-maintenance-gst-checker", "GST on society maintenance", "en"),
              ("pmay-interest-subsidy-checker", "First home? See if the PM Awas subsidy may fit", "en")],  # round-109
        assume="A home in a building project, bought in rupees. The same rate is used for the flat and the builder’s other charges. Not for shops, plots of land, building on your own land, or flats given to old residents in redevelopment.",
        small="Information, not advice. Not connected with the GST department or any builder.",
        sections=[
            ("A worked example", "<p>Farah books a flat in Hyderabad that is still being built. The price is ₹60,00,000 and parking is ₹2,00,000. The carpet area is 800 square feet.</p>" + ui.bullets([
                f"In all it costs ₹62,00,000. That is more than {cap}, so the {R['low']}% rate is out.",
                f"GST is {R['std']}% of ₹62,00,000 = <b>₹3,10,000</b>. She pays it bit by bit, with each instalment.",
                "If she waits, and pays her first rupee only after the completion certificate, there is no GST."])),
            ("Which rate?", ui.table(["The flat", "GST on the whole price"], [
                ["Finished, and every payment is made after that", "None"],
                [f"Being built, {cap} or less, and small enough", f"{R['low']}%"],
                ["Being built, any other home", f"{R['std']}%"],
                ["Bought from a private owner after it is complete", "None"]], "fg-t")
             + f"<p>“Small enough” means a carpet area of up to {R['metro']} square metres (about 645 square feet) in the big cities listed above, or up to {R['other']} square metres (about 968 square feet) anywhere else.</p>"
             f"<p>The official rate list shows 1.5% and 7.5%. One third of the price is treated as land and not taxed. That is why it works out to {R['low']}% and {R['std']}% of the full price.</p>"),
            (f"What counts towards the {cap}?", ui.bullets([
                "<b>Counted:</b> the flat, its land share, parking, a better view or floor, development and club charges.",
                "<b>Not counted:</b> stamp duty paid to the state, and maintenance charges or deposits.",
                f"All three must fit: price, area and city. A tiny flat for {ui.inr(RULE['cap'] + 100000)} still has {R['std']}% GST."])),
            ("When is there no GST?", "<p>The law leaves out a sale only when the <b>entire</b> price is received after the completion certificate, or after someone first lives in it, whichever is earlier. "
             "If you paid even the booking amount before that, GST can apply to the full price, with later payments too.</p>"
             "<p>Ask for a copy of the certificate and check its date. An advert that says “ready to move” is not enough.</p>"),
            ("Questions", ui.faq([
                ("Is GST the same as stamp duty or TDS?", "No. Stamp duty goes to the state when you register. TDS is part of the price that you send to the income tax office for the seller. GST is extra, on top of the price."),
                ("The builder says GST is included in the price. Is that fine?", "It can be. Ask for the bill to show the price, the rate and the GST separately, so that you can check it here."),
                ("Can I claim the GST back?", "Not as a buyer of a home to live in. The builder also cannot take credit for GST on materials under the 1% and 5% rates."),
                ("The builder wants 18% on parking or a better view.", "Ask for the reason in writing. The 2019 rule counts these in the price of the flat for the ₹45,00,000 limit. If they are billed as separate services the builder may say another rate applies. "
                 "We did not find one clear official answer, so ask a GST professional if the amount is large."),
                ("The builder charges 8% or 12%.", f"That was possible for projects already running before {R['start']} if the builder chose the old rates by May 2019. A buyer cannot choose. Newer projects cannot use them."),
                ("I am taking over someone’s booking.", "This page can’t settle that. The builder’s later bills usually still have GST, and the amount you pay the first buyer may be treated differently. Ask a GST professional."),
                ("Did the 2025 or 2026 GST changes touch flats?", "The notes of the GST Council’s 54th to 57th meetings do not list a change for flats sold by builders. The rate list we read was last updated on 5 August 2025, so ask the builder to name the rule used."),
                ("Is anything I type sent anywhere?", "No. The check and the message are made in your browser."),
            ])),
        ],
        sources=[RATES, N11, FAQ1, FAQ2, CGST, C54, C55, C56, C57], verified=VERIFIED,
    )]
