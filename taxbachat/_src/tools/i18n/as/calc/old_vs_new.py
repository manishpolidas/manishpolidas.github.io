"""Assamese page as/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="পুৰণি বনাম নতুন ব্যৱস্থা",
    title=f"পুৰণি বনাম নতুন কৰ ব্যৱস্থা কেলকুলেটৰ, {Y} | {C.SITE_NAME}",
    desc=f"দৰমহা দিয়ক আৰু চাওক {Y} ত পুৰণি বা নতুন কৰ ব্যৱস্থাৰ কোনটো কিমান সস্তা, আৰু কিমান কৰ্তনত পুৰণিটোৱে আগবাঢ়ে।",
    blurb="পুৰণি নে নতুন কৰ ব্যৱস্থা: আপোনাৰ বাবে কোনটোত কৰ কম।")

E, W, P = {}, {}, []
