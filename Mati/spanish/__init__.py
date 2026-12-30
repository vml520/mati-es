"""
What a person says to Mati in Spanish, read by code. One file per feature.

    when.py    reminders, and the times in them
    clock.py   what day it is, and when the two of them talked
    projects.py  keeping a project: its aim, steps, choices and parts
    media.py     music, radio, podcasts and films
    money.py     purchases, budgets, and a budget told in pieces
    outside.py   the morning report, weather, news, directions, what is on
    shelf.py     books read, the encyclopedia, pasted texts, pieces of writing
    itself.py    its memory, what it is, "repite eso", corrections, names, hello
    sums.py      sums and logic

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

# ── patterns that keep the person's own spelling ────────────────────────────

_EITHER = {"a": "aá", "e": "eé", "i": "ií", "o": "oó", "u": "uúü", "n": "nñ"}


def rx(pattern):
    """Compile a pattern written without accents to match with or without.

    For patterns that pick out something to keep, such as a title: what they
    find is in the text as typed. Used on the same text as the English ones.
    """
    out, i, inside = [], 0, False
    while i < len(pattern):
        c = pattern[i]
        if c == "\\":
            out.append(pattern[i:i + 2])
            i += 2
            continue
        if pattern.startswith("(?P<", i) or pattern.startswith("(?P=", i):
            end = pattern.index(">" if pattern[i + 3] == "<" else ")", i) + 1
            out.append(pattern[i:end])
            i = end
            continue
        if c == "[":
            inside = True
        elif c == "]":
            inside = False
        both = _EITHER.get(c)
        # "a-z" in a class takes the accented letters too.
        if inside and pattern.startswith("a-z", i):
            out.append("a-záéíóúüñ")
            i += 3
            continue
        out.append(c if not both else both if inside else f"[{both}]")
        i += 1
    return re.compile("".join(out), re.I)


def heard(phrases, text):
    """Is one of these English phrases in it, as whole words?

    ⚠️ WHOLE WORDS, because inside Spanish the letters of an English one turn
    up by chance: "gigante" has "gig" in it.
    """
    low = tidy(text).lower()
    return any(re.search(rf"(?<!\w){re.escape(p)}(?!\w)", low) for p in phrases if p in low)


def search(spanish_rx, english_rx, text):
    """The Spanish pattern first, when the language is Spanish."""
    text = text or ""
    return (spanish_rx.search(text) if on() else None) or english_rx.search(text)
