"""Bengali page bn/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="পুরনো বনাম নতুন ব্যবস্থা",
    title=f"পুরনো বনাম নতুন কর ব্যবস্থা ক্যালকুলেটর, {Y} | {C.SITE_NAME}",
    desc=f"বেতন লিখুন আর দেখুন {Y} সালে পুরনো না নতুন কর ব্যবস্থা কোনটা কত সস্তা, আর কত ছাড় থাকলে পুরনোটা জেতে।",
    blurb="পুরনো না নতুন কর ব্যবস্থা: কোনটায় আপনার কর কম।")

E, W, P = {}, {}, []
