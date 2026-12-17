"""
Lingo.dev Python SDK

A powerful localization engine that supports various content types including
plain text, objects, chat sequences, and HTML documents.
"""

import warnings

__version__ = "1.5.0"

from .engine import LingoDotDevEngine

warnings.warn(
    "lingodotdev is deprecated and stops working on 29 January 2027. "
    "Use lingo-sdk instead: pip install lingo-sdk. "
    "See https://lingo.dev/en/docs/sdk/python",
    FutureWarning,
    stacklevel=2,
)

__all__ = ["LingoDotDevEngine"]
