"""Odia page or/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ଅଗ୍ରିମ ଟିକସ କାଲକୁଲେଟର",
    title=f"ଅଗ୍ରିମ ଟିକସ କାଲକୁଲେଟର ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="ବର୍ଷର ଟିକସ ଲେଖନ୍ତୁ ଓ ଦେଖନ୍ତୁ ଅଗ୍ରିମ ଟିକସ (advance tax)ର ପ୍ରତ୍ୟେକ କିସ୍ତି କେବେ ଓ କେତେ ଦେବାକୁ ହେବ, ଏବଂ ଡେରି ହେଲେ 234C ସୁଧ କେତେ ହେବ।",
    blurb="ଅଗ୍ରିମ ଟିକସର ପ୍ରତ୍ୟେକ କିସ୍ତି, ତାହାର ତାରିଖ ଓ ଡେରି ହେଲେ ସୁଧ।",
    h1="ଅଗ୍ରିମ ଟିକସ କାଲକୁଲେଟର",
    lede="ବର୍ଷର ଆପଣଙ୍କ ଟିକସ ଲେଖନ୍ତୁ, ବା ଆୟରୁ ହିସାବ କରନ୍ତୁ, ଏବଂ ଦେଖନ୍ତୁ ଅଗ୍ରିମ ଟିକସର ପ୍ରତ୍ୟେକ କିସ୍ତି କେବେ ଓ କେତେ ଦେବାକୁ ହେବ, ଏପର୍ଯ୍ୟନ୍ତ କେତେ ଦିଆଯାଇଛି, ଏବଂ ଡେରି ହେଲେ ସୁଧ କେତେ ହେବ।",
    small="ଧରାଯାଇଛି ଯେ ବର୍ଷର ଟିକସ ବିଷୟରେ ଆପଣଙ୍କ ଅନୁମାନ ଠିକ୍; ଆୟ ବଦଳିଲେ ପୁଣି ହିସାବ କରନ୍ତୁ ଏବଂ ପରବର୍ତ୍ତୀ କିସ୍ତି ବଦଳାନ୍ତୁ। " + SHORT,
    secs=[("କିସ୍ତି ଓ ତାରିଖ", [
        "ଯାହାଙ୍କର TDS ଓ TCS ପରେ ବର୍ଷର ଟିକସ ₹10,000 ବା ଅଧିକ ହୁଏ, ସେମାନଙ୍କୁ ଅଗ୍ରିମ ଟିକସ ଦେବାକୁ ପଡ଼େ।",
        "କିସ୍ତିଗୁଡ଼ିକ 15 ଜୁନ (15%), 15 ସେପ୍ଟେମ୍ବର (45%), 15 ଡିସେମ୍ବର (75%) ଓ 15 ମାର୍ଚ୍ଚ (100%) ସୁଦ୍ଧା।",
        "60 ବର୍ଷ ବା ଅଧିକ ବାସିନ୍ଦା ଯାହାଙ୍କର ବ୍ୟବସାୟ ଆୟ ନାହିଁ, ସେମାନଙ୍କୁ ଅଗ୍ରିମ ଟିକସ ଦେବାକୁ ପଡ଼େ ନାହିଁ।",
        "ଅନୁମାନିତ (presumptive) ଆୟ ଥିବା ଲୋକେ ପୂରା ଅଗ୍ରିମ ଟିକସ 15 ମାର୍ଚ୍ଚ ସୁଦ୍ଧା ଥରକେ ଦେଇପାରନ୍ତି।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "ଆୟକର ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ ଇ-ପେ ଟ୍ୟାକ୍ସ (e-Pay Tax) ଖୋଲନ୍ତୁ।",
    "Pay, then keep the challan: you enter it in your return.":
        "ଦିଅନ୍ତୁ, ପରେ ଚାଲାଣ ରଖନ୍ତୁ: ତାହା ଆପଣଙ୍କୁ ରିଟର୍ନରେ ଦେବାକୁ ହେବ।",
    "300, self-assessment tax":
        "300, ସ୍ୱ-ମୂଲ୍ୟାଙ୍କନ ଟିକସ (self-assessment tax)",
    "100, advance tax":
        "100, ଅଗ୍ରିମ ଟିକସ (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 କିପରି ଦେବେ"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "ଚାଲାଣ ITNS 280N, ଟିକସ ବର୍ଷ $1 ଓ ମାଇନର ହେଡ୍ (minor head) $2 ବାଛନ୍ତୁ।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "ଚାଲାଣ ITNS 280N, ଟିକସ ବର୍ଷ $1 ଓ ମାଇନର ହେଡ୍ (minor head) $2 ବାଛନ୍ତୁ। ସୁଧ $3 ଯୋଡ଼ନ୍ତୁ: ମୋଟ $4।"),
]
