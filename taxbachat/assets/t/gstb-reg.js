/* GST registration checker: must you register, and why. Turnover limit by kind of supply and state, plus the cases
   where registration is compulsory whatever the turnover (CGST Act section 24). */
(function () {
  var T = TB.T, G = TB.gstb;
  var LIM = { // lakh rupees: goods only, services only (or both goods and services)
    normal: [40, 20], g20s10: [20, 20], ne4: [20, 10], p20: [20, 20]
  };
  var OTH = {
    agent: "You supply goods or services on behalf of another registered person, as an agent",
    isd: "You are an input service distributor (you pass on credit to branches)",
    tds: "You must deduct tax at source under GST (a government body or notified person)",
    oidar: "You supply online information and database access services from outside India to unregistered people in India",
    eco: "You run an e-commerce platform (an e-commerce operator)"
  };
  TB.tool({
    calc: function (v) {
      var biz = v.biz === "goods" || v.biz === "services" ? v.biz : "both";
      var grp = G.group(v.state), lim = LIM[grp] || LIM.normal;
      var limit = (biz === "goods" ? lim[0] : lim[1]) * 1e5;
      var turn = +v.turn || 0;
      var must = [], check = [];
      if (v.casual) must.push("You are a casual taxable person (you supply at a temporary stall or fair): registration is compulsory from the first day, with no turnover limit (section 24).");
      if (v.nonres) must.push("You are a non-resident taxable person: registration is compulsory with no turnover limit (section 24).");
      if (v.oth && OTH[v.oth]) must.push(OTH[v.oth] + ": this is a compulsory case with no turnover limit (section 24).");
      if (v.inter && biz !== "services") must.push("You sell goods to other states. Sending goods between states needs registration from the first rupee, whatever your turnover (section 24). Narrow exemptions exist, for example for handicraft goods and job work: ask a CA if one fits.");
      if (turn > limit) must.push("Your turnover of " + G.near(turn, limit) + " is above the " + T.lakh(limit) + " limit for " + (biz === "goods" ? "goods" : biz === "services" ? "services" : "a business that supplies services, or goods and services") + (grp === "normal" ? "" : " in your state") + " (section 22).");
      if (v.ecom && !must.length) check.push("You sell through an e-commerce operator. The Act makes registration compulsory for such sellers, with a relaxation for small sellers of goods within one state, and many marketplaces ask for a GSTIN anyway. Confirm with the marketplace and a CA.");
      if (v.ecom && must.length) must.push("You also sell through an e-commerce operator, which is itself a compulsory case.");
      if (v.rcm && !must.length) check.push("You pay GST under reverse charge (you buy something on which you, not the seller, owe the tax). That can force registration, but small businesses are exempt from registering for some of these purchases. Confirm for the supply you buy.");
      if (!turn && !must.length && !check.length) return { empty: true, emptySub: "Enter your turnover for the year, or tick a case that applies to you." };
      if (!v.state && !must.length) return { empty: true, emptySub: "Choose your state: the turnover limit is lower in some states, so the answer depends on it." };
      var state = (TB.T.data() || {}).states || {};
      var sname = state[v.state] || "your state";
      var headroom = limit - turn, ok = !must.length && !check.length;
      var close = ok && turn > 0 && turn >= limit * 0.9;
      var verdict, sub;
      if (must.length) { verdict = "<em>You must register</em> for GST"; sub = must.length === 1 ? "One reason applies." : must.length + " reasons apply."; }
      else if (check.length) { verdict = "You <em>may need to register</em>: check"; sub = "Your turnover is under the limit, but another rule could still apply."; }
      else {
        verdict = "You <em>need not register</em> yet";
        sub = "Your turnover of " + T.lakh(turn) + " is " + T.lakh(headroom) + " under the " + T.lakh(limit) + " limit." + (close ? " You are close: watch the running total." : "");
      }
      var reasons = must.concat(check);
      var rowsOut = [["Your turnover for the year", turn], ["Limit that applies" + (grp === "normal" ? "" : " in " + sname), limit]];
      if (turn) rowsOut.push([headroom >= 0 ? (must.length ? "Turnover is under the limit by (another rule applies to you)" : "Room left under the limit") : "Over the limit by", Math.abs(headroom)]);
      var html = "";
      if (reasons.length) html += "<h3 class=\"gstb-h\">Why</h3>" + G.ul(reasons);
      if (must.length) {
        html += "<h3 class=\"gstb-h\">What to do</h3>" + G.ul([
          "Apply on the GST portal (gst.gov.in) within 30 days of the day you became liable. Late registration can bring a penalty and tax payable from the due date.",
          "The simplified route (Rule 14A, from 1 November 2025) gives approval within 3 working days to small applicants who expect to owe no more than about ₹2.5 lakh of output tax a month on supplies to other businesses, with Aadhaar authentication. Check the conditions on the portal before using it."]);
      } else {
        html += "<h3 class=\"gstb-h\">Voluntary registration</h3>" + G.ul([
          "<b>For:</b> you can claim input tax credit on purchases, issue tax invoices, sell on marketplaces and to businesses that want credit, and look more established.",
          "<b>Against:</b> you must charge GST and file returns every period even in a quiet month, keep records, and you cannot easily drop out. Customers who are not registered bear the extra tax."]);
      }
      html += "<h3 class=\"gstb-h\">What changes once you register</h3>" + G.ul([
        "You charge GST on invoices and pay it to the government, less credit for GST on your business purchases.",
        "Returns: GSTR-1 (sales) and GSTR-3B (summary and payment), monthly or quarterly depending on your scheme, plus an annual return.",
        "Every invoice shows your GSTIN, and you keep records of sales and purchases."]);
      html += "<h3 class=\"gstb-h\">Documents usually needed</h3>" + G.ul([
        "PAN, Aadhaar, a photograph and a mobile number and email",
        "Proof of your business address: electricity bill or rent agreement with the owner’s consent",
        "A bank account statement or cancelled cheque",
        "For a company or LLP: incorporation papers and details of the people who run it"]);
      return {
        verdict: verdict, sub: sub, rows: rowsOut, html: html,
        hint: grp === "normal" ? "" : "<b>Check your state’s limit.</b> Special-category states and some others set lower limits, and the lists I could read disagreed on a few. The lower figure is used here; confirm it with your state’s GST office.",
        work: [["Kind of supply", "", biz === "goods" ? "Goods only" : biz === "services" ? "Services only" : "Services, or goods and services"],
          ["Limit", "From your state and kind of supply", limit], ["Your turnover", "All supplies under your PAN across India: taxable, exempt and exports", turn]],
        notes: ["Turnover for this test is the total of all your supplies under one PAN in the financial year, across India, including exempt supplies and exports, and leaving out GST itself.",
          "This is general information. Cases such as reverse charge, e-commerce and special categories turn on details: see a chartered accountant if one applies to you."],
        n: { limit: limit, turn: turn, headroom: headroom, must: must.length, check: check.length, close: close ? 1 : 0 },
        share: "GST registration check: " + (must.length ? "registration needed." : check.length ? "may need registration." : "not needed yet.")
      };
    }
  });
})();
