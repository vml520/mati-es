"""
The words Mati shows, one file per language.

    from .text import t
    print(t("setup.name.chosen", name="Sam"))

`en.py` and `es.py` hold the same names. The language is looked up on every
call rather than once at import, so a change to `config.language()` shows in
the next line and not only after a restart.

⚠️ A NAME MISSING FROM ONE LANGUAGE IS SHOWN IN ENGLISH. A person halfway
through locking their memories is better served by a line in the wrong language
than by a traceback. `tests/test_text.py` is what keeps that from happening.
"""

from __future__ import annotations

import html
import json
import re

from .. import config as C
from . import en, es

# The keys are the values `config.language()` returns.
LANGUAGES = {"en": en, "es": es}


def _lookup(table, key):
    chosen = LANGUAGES.get(C.language(), en)
    return getattr(chosen, table).get(key) or getattr(en, table)[key]


def t(key, **values):
    """The line called `key`, in the person's language, with `values` put in."""
    return _lookup("TEXT", key).format(**values)


def answers(key):
    """What the person may type to mean `key`, in their language."""
    return _lookup("ANSWERS", key)


def page(source):
    """`app/index.html` with its words filled in, in the person's language.

    `{{app.some.line}}` in the page becomes that line, and `{{json}}` becomes
    every `app.` line, for the page's own script. It is done here rather than
    by the script so the page never appears in one language and then changes.

    ⚠️ EVERYTHING IS ESCAPED. A line is text wherever the page puts it, never
    markup. The one exception is `{name}`, which becomes the span that holds
    what the assistant is called.
    """
    lines = {k: _lookup("TEXT", k) for k in en.TEXT if k.startswith("app.")}
    # "<" would end the script block early if a line ever held "</script>".
    table = json.dumps(lines, ensure_ascii=False).replace("<", "\\u003c")

    def fill(m):
        if m.group(1) == "json":
            return table
        return html.escape(lines[m.group(1)]).replace(
            "{name}", '<span class="aname">Mati</span>')

    return re.sub(r"\{\{([\w.]+)\}\}", fill, source)
