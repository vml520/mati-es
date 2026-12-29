"""
What a person says to Mati in Spanish, read by code. One file per feature.

    when.py    reminders, and the times in them
    clock.py   what day it is, and when the two of them talked

Written for Mexican Spanish, not translated from the English patterns, which
stay where they are. ⚠️ WITH THE LANGUAGE SET TO SPANISH, THESE ARE TRIED FIRST
AND THE ENGLISH ONES AFTER, so an English command still works. With it set to
English, nothing here runs.

⚠️ EVERY PATTERN HERE IS WRITTEN WITHOUT ACCENTS and read against `plain`,
because many people type without them. Where the accent decides the meaning
("qué" asks, "que" does not), the text as typed is looked at as well.
"""

from __future__ import annotations

import re
import unicodedata

from .. import config as C


def on():
    return C.language() == "es"


def tidy(text):
    """One line, single spaces, each accented letter as one character."""
    return " ".join(unicodedata.normalize("NFC", text or "").split())


def plain(text):
    """Lowercase without accents. ⚠️ AS LONG AS WHAT IT WAS GIVEN, so a place
    found in this is the same place in the text as typed."""
    out = []
    for c in text:
        base = unicodedata.normalize("NFD", c)[0].lower()
        out.append(base if len(base) == 1 else c)
    return "".join(out)


# A word that asks, by its accent.
ASKING = re.compile(r"\b(?:qué|quién(?:es)?|cuál(?:es)?|cómo|cuándo|dónde|adónde"
                    r"|cuánt[oa]s?)\b", re.I)


def is_question(text):
    """Is this put as a question? By its marks, or by the accent."""
    return "?" in text or "¿" in text or bool(ASKING.search(text))


# Said before or after a request without being part of it.
POLITE = r"(?:por\s+favor|porfavor|porfis?|porfa|gracias|please)"
