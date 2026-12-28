"""Odia page or/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA କାଲକୁଲେଟର",
    title=f"HRA କାଲକୁଲେଟର ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="ଘର ଭଡ଼ା ଭତ୍ତା (HRA)ର ଟିକସମୁକ୍ତ ଅଂଶ ବାହାର କରନ୍ତୁ: ତିନୋଟି ସୀମା ମଧ୍ୟରେ ଯାହା ସବୁଠାରୁ କମ୍, ଏବଂ ପୁରୁଣା ଓ ନୂଆ ବ୍ୟବସ୍ଥାରେ ତାହାର ପ୍ରଭାବ।",
    blurb="ଘର ଭଡ଼ା ଭତ୍ତା (HRA)ର ଟିକସମୁକ୍ତ ଅଂଶ, ଏବଂ ସେଥିରୁ କେତେ ଟିକସ ବଞ୍ଚେ।",
    h1="HRA କାଲକୁଲେଟର",
    lede="ମୂଳ ଦରମା, HRA ଓ ଭଡ଼ା ଲେଖନ୍ତୁ, ଏବଂ ଦେଖନ୍ତୁ ଆପଣଙ୍କ ଘର ଭଡ଼ା ଭତ୍ତାର କେତେ ଅଂଶ ଟିକସମୁକ୍ତ, ଏବଂ ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଏଥିରୁ କେତେ ଟିକସ ବଞ୍ଚେ।",
    small="ଧରାଯାଇଛି ଯେ ଦରମା, HRA ଓ ଭଡ଼ା ଆପଣ ଦେଇଥିବା ମାସଗୁଡ଼ିକରେ ସମାନ ଭାବେ ବଣ୍ଟା ହୋଇଛି, ଏବଂ ଆପଣ ବାସିନ୍ଦା। " + SHORT,
    secs=[("ତିନୋଟି ସୀମା", [
        "ଟିକସମୁକ୍ତ HRA ଏହି ତିନୋଟି ମଧ୍ୟରେ ସବୁଠାରୁ କମ୍ ହୁଏ: ଆପଣ ପାଇଥିବା HRA; ଭଡ଼ା ବିୟୋଗ ମୂଳ ଦରମା ଓ DA ର 10%; ଏବଂ ମୂଳ ଦରମା ଓ DA ର 50% (ମୁମ୍ବାଇ, ଦିଲ୍ଲୀ, କୋଲକାତା, ଚେନ୍ନାଇ, ବେଙ୍ଗାଲୁରୁ, ହାଇଦ୍ରାବାଦ, ପୁଣେ, ଅହମଦାବାଦରେ) ବା 40% (ଅନ୍ୟ ସ୍ଥାନରେ)।",
        "HRA ର ଏହି ଛାଡ଼ କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ମିଳେ।",
        "ବର୍ଷକୁ ₹1 ଲକ୍ଷରୁ ଅଧିକ ଭଡ଼ା ଥିଲେ ନିଯୁକ୍ତିଦାତାଙ୍କୁ ଘର ମାଲିକଙ୍କ PAN ଦେବାକୁ ହୁଏ।",
        "ଭଡ଼ା ଚୁକ୍ତିନାମା (rent agreement) ଓ ଭଡ଼ା ରସିଦ ବା ବ୍ୟାଙ୍କ ରେକର୍ଡ ସାଇତି ରଖନ୍ତୁ।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "ପୁରୁଣା ଓ ନୂଆ ବ୍ୟବସ୍ଥା ତୁଳନା କରନ୍ତୁ",
    "Needs your gross salary":
        "ଆପଣଙ୍କ ମୋଟ ଦରମା ଦରକାର",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, ବଦଳିଥିବା ବା ବର୍ଷର କିଛି ଅଂଶର ଭଡ଼ା, ଓ ଘର ମାଲିକ କିଏ, ପ୍ରମାଣ ତାଲିକା ପାଇଁ",
})
