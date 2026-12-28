"""Odia page or/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 ମାର୍ଚ୍ଚ ପୂର୍ବରୁ ଟିକସ ସଞ୍ଚୟ",
    title=f"31 ମାର୍ଚ୍ଚ ପୂର୍ବରୁ 80C ଓ ଟିକସ ସଞ୍ଚୟ, ଓଡ଼ିଆରେ | {C.SITE_NAME}",
    desc="ଦେଖନ୍ତୁ 80C, 80D ଓ NPS ରେ ଏବେ କେତେ ସୁଯୋଗ ବାକି, ନ ଭରିଲେ କେତେ ଟିକସ ଯାଏ, ଏବଂ ଭରିବା ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଲାଭଦାୟକ କି ନାହିଁ।",
    blurb="80C, 80D ଓ NPS ରେ ବାକି ସୁଯୋଗ, ଏବଂ ନ ଭରିଲେ ଟିକସ କ୍ଷତି।",
    h1="31 ମାର୍ଚ୍ଚ ପୂର୍ବର ଟିକସ ସଞ୍ଚୟ (80C ସହ)",
    lede=f"ଟିକସ ବର୍ଷ {Y} ପାଇଁ ଯାହା ଆଗରୁ ନିବେଶ କରିସାରିଛନ୍ତି ତାହା ଲେଖନ୍ତୁ। ଏହି ପୃଷ୍ଠା ପ୍ରତ୍ୟେକ ସୀମାରେ ବାକି ସୁଯୋଗ, ପ୍ରତ୍ୟେକ ଖାଲି ସ୍ଥାନରୁ ଟିକସ କ୍ଷତି, ଏବଂ ଏଗୁଡ଼ିକ ଭରିଲେ ପୁରୁଣା ବ୍ୟବସ୍ଥା ସତରେ ଲାଭଦାୟକ ହୁଏ କି ନାହିଁ ଦେଖାଏ।",
    small=f"ଦରମା ଆୟ ଥିବା ବାସିନ୍ଦା ବ୍ୟକ୍ତିଙ୍କ ପାଇଁ, ଟିକସ ବର୍ଷ {Y}। ଗଣନା ଆପଣଙ୍କ ଡିଭାଇସର ତାରିଖରୁ ହୁଏ। " + SHORT,
    secs=[("ମନେରଖନ୍ତୁ", [
        "80C ର ସୀମା ₹1.5 ଲକ୍ଷ ଏବଂ ସେଥିରେ EPF, PPF, ELSS, ଜୀବନ ବୀମା, ପିଲାଙ୍କ ଟ୍ୟୁସନ ଫି ଓ ଗୃହ ଋଣର ମୂଳ ରାଶି ଗଣାଯାଏ। 80D ଓ NPS ର ସୁଯୋଗ ଅଲଗା।",
        "ଏହି ସମସ୍ତ କଟାଣ କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ମିଳେ। ନୂଆ ବ୍ୟବସ୍ଥା ଶସ୍ତା ହେଲେ କେବଳ ଟିକସ ବଞ୍ଚାଇବା ପାଇଁ ନିବେଶ କରିବାର କୌଣସି ଲାଭ ନାହିଁ।",
        "କେବଳ ଟିକସ ପାଇଁ ଏପରି ନିବେଶ କରନ୍ତୁ ନାହିଁ ଯାହାର ଲକ୍-ଇନ୍ ଆପଣ ସହିପାରିବେ ନାହିଁ।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, ଗୃହ ଋଣ, ସ୍ୱାସ୍ଥ୍ୟ ପ୍ରିମିୟମ୍, NPS, ବୟସ। ଏଥିରୁ ଯେକୌଣସିଟି ଉତ୍ତର ବଦଳାଇପାରେ",
})
