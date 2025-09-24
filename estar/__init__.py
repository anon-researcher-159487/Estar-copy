"""Estar package public API.
"""
from . import binarisation_methods, spatial_methods, utils, validation_tools

# Optional: package version (fallback to local)
try:
    from importlib.metadata import version as _get_version
    __version__ = _get_version("estar")
except Exception:
    __version__ = "0+local"

# Explicitly export the top-level submodules/symbols
__all__ = [
    "binarisation_methods",
    "spatial_methods",
    "utils",
    "validation_tools",
    "__version__",
]