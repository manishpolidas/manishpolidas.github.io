"""Odia page or/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ହାତକୁ ଆସୁଥିବା ଦରମା",
    title=f"ଇନ୍-ହ୍ୟାଣ୍ଡ ଦରମା କାଲକୁଲେଟର ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="ବାର୍ଷିକ CTC ଲେଖନ୍ତୁ ଓ ଦେଖନ୍ତୁ PF, ବୃତ୍ତି କର ଓ ଆୟକର କଟିବା ପରେ ପ୍ରତି ମାସ ବ୍ୟାଙ୍କ ଖାତାକୁ କେତେ ଆସିବ, ଦୁଇ ଟିକସ ବ୍ୟବସ୍ଥାରେ।",
    blurb="ବାର୍ଷିକ CTC ରୁ ପ୍ରତି ମାସ ହାତକୁ ଆସୁଥିବା ଦରମା, ଦୁଇ ଟିକସ ବ୍ୟବସ୍ଥାରେ।",
    h1="ଇନ୍-ହ୍ୟାଣ୍ଡ ଦରମା କାଲକୁଲେଟର",
    lede="ଆପଣଙ୍କ ବାର୍ଷିକ CTC ଲେଖନ୍ତୁ, ଏବଂ ଦେଖନ୍ତୁ PF, ବୃତ୍ତି କର ଓ ଆୟକର କଟିବା ପରେ ପ୍ରତି ମାସ ଆପଣଙ୍କ ବ୍ୟାଙ୍କ ଖାତାକୁ କେତେ ଆସିବ, ନୂଆ ଓ ପୁରୁଣା, ଦୁଇ ବ୍ୟବସ୍ଥାରେ।",
    small="ଆପଣଙ୍କ ଟିକସ ବାର୍ଷିକ ଟିକସକୁ 12 ମାସରେ ସମାନ ଭାବେ ବାଣ୍ଟି ବାହାର କରାଯାଇଛି, କେବଳ ସ୍ଥିର ଦରମା ଉପରେ। ଧରାଯାଇଛି ଯେ ଆପଣ ବାସିନ୍ଦା, 60 ବର୍ଷରୁ କମ୍, ଏବଂ ଏହି ଚାକିରି ବ୍ୟତୀତ ଅନ୍ୟ ଆୟ ନାହିଁ। " + SHORT,
    secs=[("ଏହା କିପରି କାମ କରେ", [
        "CTC ହେଉଛି ସେହି ମୋଟ ରାଶି ଯାହା କମ୍ପାନୀ ବର୍ଷସାରା ଆପଣଙ୍କ ପାଇଁ ଖର୍ଚ୍ଚ କରେ। ଏଥିରେ ନିଯୁକ୍ତିଦାତାଙ୍କ PF ଓ ଗ୍ରାଚୁଇଟି ବି ଥାଇପାରେ, ଯାହା ଆପଣଙ୍କ ହାତକୁ ଆସେ ନାହିଁ।",
        "ସ୍ଥିର ଦରମାରୁ ଆପଣଙ୍କ ନିଜ PF, ବୃତ୍ତି କର ଓ ଆୟକର (TDS) କମେ, ଏବଂ ଯାହା ବାକି ରହେ ତାହା ମାସିକ ଇନ୍-ହ୍ୟାଣ୍ଡ ଦରମା।",
        "ପରିବର୍ତ୍ତନଶୀଳ ଦରମା (ବୋନସ, ଇନସେଣ୍ଟିଭ) ମାସିକ ଅଙ୍କରେ ଗଣାଯାଏ ନାହିଁ; ତାହା ମିଳିଲେ ଉପରୁ ଆସେ।",
        "ଶେଷ କଥା ଆପଣଙ୍କ ଦରମା ସ୍ଲିପ୍ (payslip)ର: ନିଯୁକ୍ତିଦାତା କିଛି ମାସରେ ଅଧିକ TDS କାଟିପାରନ୍ତି।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "ପରିବର୍ତ୍ତନଶୀଳ ଦରମା, ମୂଳ ଦରମା, PF, ଭଡ଼ା ବା ପୁରୁଣା ବ୍ୟବସ୍ଥା। ଏଥିରୁ କିଛି ଲାଗୁ ହେଲେ ଖୋଲନ୍ତୁ",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "ମୋ ଦରମା ସ୍ଲିପ୍ (payslip) ସହ ମିଳାନ୍ତୁ",
})
