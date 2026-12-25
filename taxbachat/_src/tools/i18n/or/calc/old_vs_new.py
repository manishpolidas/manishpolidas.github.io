"""Odia page or/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="ପୁରୁଣା ବନାମ ନୂଆ ବ୍ୟବସ୍ଥା",
    title=f"ପୁରୁଣା ବନାମ ନୂଆ ଟିକସ ବ୍ୟବସ୍ଥା କାଲକୁଲେଟର, {Y} | {C.SITE_NAME}",
    desc=f"ଦରମା ଲେଖନ୍ତୁ ଓ ଦେଖନ୍ତୁ {Y} ରେ ପୁରୁଣା ବା ନୂଆ ଟିକସ ବ୍ୟବସ୍ଥା ମଧ୍ୟରୁ କେଉଁଟି କେତେ ଶସ୍ତା, ଏବଂ କେତେ କଟାଣରେ ପୁରୁଣା ଜିତେ।",
    blurb="ପୁରୁଣା ବା ନୂଆ ଟିକସ ବ୍ୟବସ୍ଥା: ଆପଣଙ୍କ ପାଇଁ କେଉଁଟିରେ କମ୍ ଟିକସ।")

E, W, P = {}, {}, []
