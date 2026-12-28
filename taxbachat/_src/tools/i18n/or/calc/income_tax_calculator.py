"""Odia page or/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ଆୟକର କାଲକୁଲେଟର",
    title=f"ଆୟକର କାଲକୁଲେଟର ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="ଦରମା ଓ ଅନ୍ୟ ଆୟ ଲେଖନ୍ତୁ: ପୁରୁଣା ଓ ନୂଆ, ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଆପଣଙ୍କ ଟିକସ, କେଉଁଟି ଶସ୍ତା ଓ TDS ପରେ କେତେ ଦେବା ବାକି।",
    blurb="ସବୁ ପ୍ରକାର ଆୟରୁ ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଆପଣଙ୍କ ଟିକସ, ଏବଂ ଏବେ କେତେ ଦେବା ବାକି।",
    h1="ଆୟକର କାଲକୁଲେଟର",
    lede="ଆପଣଙ୍କ ଦରମା ଓ ବାକି ଆୟ ଲେଖନ୍ତୁ, ଏବଂ ବର୍ଷର ଟିକସ ନୂଆ ଓ ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ପାଖାପାଖି ଦେଖନ୍ତୁ: କେଉଁଟି ଶସ୍ତା, କାହିଁକି, ଏବଂ TDS ପରେ ଏବେ କେତେ ଦେବା ବାକି। 2023-24 ରୁ 2026-27 ପର୍ଯ୍ୟନ୍ତ ପାଇଁ।",
    small="ଜଣେ ବ୍ୟକ୍ତିଙ୍କ ପାଇଁ, ପୂରା ବର୍ଷର ଅଙ୍କ ସହ। ପୁଞ୍ଜିଗତ ଲାଭ ଏ ବର୍ଷର କ୍ଷତି ପରର। ଡେରିରେ ଦେବାର ସୁଧ, ଆଗକୁ ନିଆଯାଇଥିବା କ୍ଷତି ଓ କୃଷି ଆୟ ସାମିଲ ନାହିଁ। " + SHORT,
    secs=[("ଏହା କିପରି କାମ କରେ", [
        "ଆପଣ ଲେଖିଥିବା ଅଙ୍କରୁ ଟିକସ ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଅଲଗା ଅଲଗା ହିସାବ ହୁଏ, ଏବଂ ଯେଉଁଥିରେ କମ୍ ସେହିଟି ସବୁଠାରୁ ଉପରେ ଦେଖାଯାଏ।",
        "ନୂଆ ବ୍ୟବସ୍ଥାରେ ₹75,000 ମାନକ କଟାଣ ଓ ₹12 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ଟିକସଯୋଗ୍ୟ ଆୟରେ ରିହାତି (rebate) ମିଳେ; HRA ଓ 80C ଭଳି ଅଧିକାଂଶ କଟାଣ ମିଳେ ନାହିଁ।",
        "ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ HRA, 80C, 80D ଓ ଗୃହ ଋଣ ସୁଧ ଭଳି କଟାଣ ମିଳେ।",
        "ତଳ ହିସାବରେ ପ୍ରତ୍ୟେକ ପାଦ ଦେଖାଯାଏ, ଯାହାଫଳରେ ଆପଣ ନିଜ Form 16 ସହ ମିଳାଇପାରିବେ।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "ନିଯୁକ୍ତିଦାତା 12 ମାସରେ ବାଣ୍ଟିଲେ, ମାସକୁ ପ୍ରାୟ ଏତିକି TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "ନିଯୁକ୍ତିଦାତା 12 ମାସରେ ବାଣ୍ଟିଲେ, ମାସକୁ ପ୍ରାୟ ଏତିକି TDS (ଏବଂ ଆପଣ ତାଙ୍କୁ ପୁରୁଣା ବ୍ୟବସ୍ଥା ଚାହାନ୍ତି ବୋଲି ଜଣାଇଛନ୍ତି)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "ଆପଣଙ୍କ ବୟସ 60 ବା ଅଧିକ ହେଲେ, ଆପଣ ଅଣବାସିନ୍ଦା ହେଲେ, ବା ଅନ୍ୟ ବର୍ଷ ଦରକାର ହେଲେ ଖୋଲନ୍ତୁ",
})
