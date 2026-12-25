"""Kannada page hi/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="ಹಳೆಯ ಮತ್ತು ಹೊಸ ಪದ್ಧತಿ ಹೋಲಿಕೆ",
    title=f"ಹಳೆಯ ಮತ್ತು ಹೊಸ ತೆರಿಗೆ ಪದ್ಧತಿ ಹೋಲಿಕೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್, {Y} | {C.SITE_NAME}",
    desc=f"ಸಂಬಳ ನಮೂದಿಸಿ, {Y}ರಲ್ಲಿ ಹಳೆಯ ಅಥವಾ ಹೊಸ ತೆರಿಗೆ ಪದ್ಧತಿಗಳಲ್ಲಿ ಯಾವುದು ಎಷ್ಟು ಅಗ್ಗ, ಮತ್ತು ಎಷ್ಟು ಕಡಿತವಾದಾಗ ಹಳೆಯದು ಗೆಲ್ಲುತ್ತದೆ ಎಂದು ನೋಡಿ.",
    blurb="ಹಳೆಯ ಅಥವಾ ಹೊಸ ತೆರಿಗೆ ಪದ್ಧತಿ: ನಿಮಗೆ ಯಾವುದರಲ್ಲಿ ಕಡಿಮೆ ತೆರಿಗೆ.")

E, W, P = {}, {}, []
