"""One module per Santali calculator page, named after the English slug with "-" as "_"."""
import importlib


def load(slug):
    return importlib.import_module(f"{__name__}.{slug.replace('-', '_')}")
