"""
Sums and logic asked for in Spanish, as the problems `reckon` computes.

⚠️ NARROW, for the reason given there: a wrong route gives a sure and senseless
answer, and a miss only leaves the question to the model.
"""

from __future__ import annotations

import re

from . import plain, tidy

ABOUT = re.compile(
    r"\bque\s+(?:es|son)\s+(?:un|una|los|las|el|la)?\s*(?:numeros?\s+)?(?:primos?|factor(?:es)?|logica|conjuntos?"
    r"|tablas?\s+de\s+verdad)\b|\b(?:hablame|cuentame|explica(?:me)?|por\s+que|recuerdas|te\s+acuerdas|platicamos"
    r"|hablamos)\b|\bcomo\s+(?:funciona|se\s+(?:hace|calcula|saca))")
_OPS = ((r"(?:multiplicado\s+)?por|x", "*"), (r"mas", "+"), (r"menos", "-"),
        (r"(?:dividido\s+)?(?:entre|sobre)|dividido\s+por", "/"))
_NUM = r"\d+(?:\.\d+)?"
_SAID = re.compile(
    rf"\b(?:cuanto\s+(?:es|son|da|dan|seria)|calcula(?:me)?|resuelve|el\s+resultado\s+de)\s+"
    rf"(?P<e>{_NUM}(?:\s+(?:{'|'.join(p for p, _ in _OPS)})\s+{_NUM})+)\s*(?:$|[?.!,])")
_PERCENT = re.compile(rf"\b(?:cuanto\s+(?:es|seria)|calcula(?:me)?|(?:que|cual)\s+es|saca(?:me)?)\s+(?:el\s+)?({_NUM})\s*(?:%|por\s*ciento)\s+de\s+({_NUM})\b(?!\s*[-+*/%^])")
_LOGIC = ((r"\by\b", "and"), (r"\bo\b", "or"), (r"\bno\b", "not"), (r"\bimplica\b", "implies"))


def _formula(f):
    """The formula in the engine's words. ⚠️ None unless it is one: "un kilo
    equivale a…" has no letters standing for propositions."""
    f = f.strip(" ?.!¿¡,")
    for es, en in _LOGIC:
        f = re.sub(es, en, f)
    left = re.sub(r"\b(?:and|or|not|implies|[a-z])\b|->|<->|[\s()&|~¬∧∨→↔,]", "", f)
    return f if f and not left else None


def _sum(m):
    e = m["e"]
    for p, sign in _OPS:
        e = re.sub(rf"\s+(?:{p})\s+", f" {sign} ", e)
    return f"evaluate {e}"


_PATTERNS = (
    (r"\b(?:factoriza|descompon\s+en\s+factores|(?:los\s+)?factores\s+(?:primos\s+)?de)\s+(?:el\s+)?(\d{2,})\b",
     "factor"),
    (r"\bes\s+(?:el\s+)?(\d+)\s+(?:un\s+)?(?:numero\s+)?primo\b", "is prime"),
    (r"\bes\s+primo\s+(?:el\s+)?(\d+)\b", "is prime"),
    # The other way round it is a statement, unless it is put as a question.
    (r"¿\W*(?:el\s+)?(\d+)\s+es\s+(?:un\s+)?(?:numero\s+)?primo\b", "is prime"),
    (r"\b(\d+)\s+es\s+(?:un\s+)?(?:numero\s+)?primo\s*[?]", "is prime"),
    (r"\b(?:maximo\s+comun\s+divisor|mcd)\s+(?:de|entre)\s+(\d+)\D+(\d+)", "gcd"),
    (r"\b(?:minimo\s+comun\s+multiplo|mcm)\s+(?:de|entre)\s+(\d+)\D+(\d+)", "lcm"),
    (r"\bfactorial\s+de\s+(\d+)\b", "factorial"),
)
_PATTERNS = [(re.compile(p), name) for p, name in _PATTERNS]


def route(text):
    """A problem for `reckon`, or None. Oversize factors are `reckon`'s to
    refuse."""
    f = re.sub(r"(?<=\d),(?=\d{3}\b)", "", plain(tidy(text)))      # 1,500
    for p, name in _PATTERNS:
        m = p.search(f)
        if m:
            return " ".join([name, *m.groups()])
    m = re.search(r"\btabla\s+de\s+verdad\s+(?:de|para)\s+(.+)", f)
    if m and _formula(m[1]):
        return f"truth table {_formula(m[1])}"
    m = re.search(r"(?:^|[¿\s])(?:es|son)\s+(.+?)\s+equivalentes?\s+a\s+(.+)", f) \
        or re.search(r"^\W*(.+?)\s+(?:es|son)\s+equivalentes?\s+a\s+(.+)", f)
    if m and _formula(m[1]) and _formula(m[2]):
        return f"equiv {_formula(m[1])} ; {_formula(m[2])}"
    m = re.search(r"^\W*(?:es\s+(?:valido|correcto)\s+(?:que\s+)?)?(.+?)\s*,?\s*(?:por\s+lo\s+tanto|por\s+tanto"
                  r"|entonces)\s+(.+)", f)
    if m and _formula(m[1]) and _formula(m[2]):
        return f"inference {_formula(m[1])} therefore {_formula(m[2])}"
    m = _PERCENT.search(f)
    if m:
        return f"evaluate {m[2]} * {m[1]} / 100"
    m = _SAID.search(f)
    return _sum(m) if m else None
