"""Gujarati page gu/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="જૂની સામે નવી વ્યવસ્થા",
    title=f"જૂની સામે નવી ટેક્સ વ્યવસ્થા કેલ્ક્યુલેટર, {Y} | {C.SITE_NAME}",
    desc=f"પગાર નાખો અને જુઓ કે {Y}માં જૂની કે નવી ટેક્સ વ્યવસ્થામાંથી કઈ કેટલી સસ્તી છે, અને કેટલી કપાત પર જૂની જીતે છે.",
    blurb="જૂની કે નવી ટેક્સ વ્યવસ્થા: તમારા માટે કઈમાં ઓછો ટેક્સ છે.")

E, W, P = {}, {}, []
