"""One module per Sanskrit calculator page, named after the English slug with "-" as "_". Each has PAGE (the page's
headings and short explanations) and E, W, P: the words and patterns only that calculator writes (empty for the first
six calculators, whose words are in the shared ui.py and runtime.py)."""
import importlib


def load(slug):
    return importlib.import_module(f"{__name__}.{slug.replace('-', '_')}")
