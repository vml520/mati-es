"""
What the model is told, one file per language.

    from .text.told import told
    told("turn.now", part=..., day=...)

The same arrangement as `text/__init__.py`, kept apart from it because these
lines are never shown to anyone: `en.py` and `es.py` are what a person reads,
`told_en.py` and `told_es.py` are what the model reads before it answers.

⚠️ WHAT IS STORED STAYS IN ENGLISH. "I was asked:", "I said:" and "The person I
talk to is called" are read back by the code that wrote them, in a dozen
places, so the store keeps one form whatever the language is. `recalled` and
`about_the_person` turn them into the person's language on the way to the
model, and change nothing in the store.
"""

from __future__ import annotations

import datetime
import re

from .. import config as C
from . import told_en, told_es

LANGUAGES = {"en": told_en, "es": told_es}


def _file():
    return LANGUAGES.get(C.language(), told_en)


def told(key, **values):
    """The line called `key`, in the person's language, with `values` put in."""
    line = _file().TOLD.get(key) or told_en.TOLD[key]
    return line.format(**values)


def part(name):
    """A part of the day, from the name `schedule.part_of_day` gives it."""
    return told("part." + name.replace(" ", "_"))


def weekday(d):
    """"Monday". Not `%A`, which follows the computer and not the setting."""
    return _file().WEEKDAYS[d.weekday()]


def when_day(d, today=None):
    """The day a reminder is for. Its name alone where that is enough, and in
    Spanish the date with it once it is a week or more away: "el viernes" for
    a Friday next month would be believed to be this one."""
    today = today or datetime.date.today()
    if C.language() == "en" or (d.date() - today).days < 7:
        return weekday(d)
    return f"{weekday(d)} {date(d, d.year if d.year != today.year else None)}"


def month(d):
    return _file().MONTHS[d.month - 1]


def date(d, year=None):
    """A day and its month: "5 January", "5 de enero"."""
    line = told("date.day_month", day=d.day, month=month(d))
    return told("date.with_year", date=line, year=year) if year else line


def label(how):
    """How a memory was come by, from what `bridge.provenance_of` returns."""
    kind, _, title = how.partition(", in ")
    line = _file().LABELS.get(kind, kind)
    return told("label.in_title", kind=line, title=title) if title else line


def recalled(text, person=None):
    """A stored memory, with the words the code put round it in this language.

    `person` is the name of the person Mati is talking to, so that their words
    can be told from somebody else's.
    """
    for pattern, line in _file().FRAMES:
        pattern = pattern.format(person=re.escape(person or "They"))
        text = re.sub(pattern, line, text, flags=re.M)
    return about_the_person(text)


def about_the_person(fact):
    """A profile fact, as `setup._fact` stored it, in this language. Anything
    else comes back as it was."""
    for pattern, line in _file().FACTS:
        fact, n = re.subn(pattern, line, fact, count=1)
        if n:
            break
    return fact


def four_principles():
    """The four principles in this language, or "" where the charter's own
    sentence is already in it."""
    return _file().FOUR_PRINCIPLES


def closing():
    """The last line of every turn: the language to answer in. "" in English.

    ⚠️ LAST, BECAUSE MOST OF WHAT COMES BEFORE IT MAY BE IN ENGLISH: the
    charter, the documentation, a book, a block a feature has not translated
    yet. A small model drifts to the language nearest the question.
    """
    return _file().CLOSING
