"""
Questions about the clock, asked in Spanish: what day it is, and when the two
of them talked.

`clock.route` asks here first when the language is Spanish. This reads the
question; the facts and the answer stay in `clock.py`. What it returns is what
`clock.route` returns, plus what `clock.say` would otherwise look for in English
words: `asked`, `still`, `either`, `how_long` and `age`.

⚠️ AS NARROW AS THE ENGLISH ONE. "¿Qué hora es en Tokio?", "¿qué día es la
junta?" and "¿cuándo hablamos de física?" are not questions about this clock, or
not ones it can answer, and go to the model.
"""

from __future__ import annotations

import re

from . import POLITE, is_question, plain, when

_WD = "|".join(when.DAYS)
_ENGLISH = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday",
            "sunday")

_ANTI = re.compile(r"\b(?:zonas?\s+horarias?|temporizador(?:es)?|cronometro"
                   r"|recordatorios?|1[0-9]{3}|20[0-9]{2})\b")

# ⚠️ WHEN THEY TALKED, NOT WHEN THEY TALKED ABOUT SOMETHING, as in `clock._ANY`.
_ANY = r"\b(?![^.?!]*\b(?:de|del|sobre|acerca)\b)"
_US = r"(?:(?:tu\s+y\s+yo|nosotros)\s+)?(?:nos\s+)?"
_TALKED = r"(?:hablamos|platicamos|charlamos|conversamos|hablado|platicado)"
_TALKING = r"(?:hablando|platicando|charlando|conversando)"
_CHAT = r"(?:conversacion|platica|charla)"

_AGE = [re.compile(p) for p in (
    r"\b(?:cuantos\s+(?:anos|dias|meses)|que\s+edad)\s+tienes\b(?!\s+de\s+)",
    r"\bcual\s+es\s+tu\s+edad\b",
    r"\bcuando\s+(?:naciste|te\s+(?:iniciaron|crearon|hicieron|encendieron"
    r"|prendieron)|fue\s+tu\s+(?:inicio|nacimiento)|es\s+tu\s+cumpleanos)\b",
    r"\bcuanto\s+(?:tiempo\s+)?llevas\s+(?:aqui|existiendo|funcionando|viv[oa]"
    r"|encendid[oa]|prendid[oa])\b",
)]
_FIRST = [re.compile(p) for p in (
    rf"\bcuando\s+(?:fue\s+)?(?:la\s+primera\s+vez\s+que\s+)?{_US}(?:{_TALKED}\s+"
    rf"(?:por\s+primera\s+vez|la\s+primera\s+vez)|conocimos){_ANY}",
    rf"\bcuando\s+fue\s+(?:la\s+primera\s+vez\s+que\s+{_US}{_TALKED}"
    rf"|nuestra\s+primera\s+{_CHAT}){_ANY}",
    rf"\bcuant[oa]s?\s+(?:(?:tiempo|dias|meses)\s+)?(?:llevamos|tenemos)\s+"
    rf"(?:{_TALKING}{_ANY}|(?:de\s+)?conocer?(?:nos|iendonos)\b)",
    rf"\bdesde\s+cuando\s+{_US}(?:conocemos|{_TALKED}){_ANY}",
    rf"\b(?:hace\s+cuanto|cuanto\s+hace)(?:\s+tiempo)?(?:\s+que)?\s+nos\s+"
    rf"(?:conocemos|conocimos)\b",
)]
_I_YOU = (rf"(?:{_US}{_TALKED}|(?:tu\s+)?hablaste\s+conmigo|(?:yo\s+)?(?:te\s+hable"
          r"|hable\s+contigo)|platicaste\s+conmigo|platique\s+contigo)")
_LAST = [re.compile(p) for p in (
    rf"\bcuando\s+fue\s+la\s+ultima\s+vez\s+que\s+{_I_YOU}{_ANY}",
    rf"\bcuando\s+(?:fue\s+)?{_I_YOU}\s+(?:por\s+ultima\s+vez|la\s+ultima\s+vez){_ANY}",
    rf"\bcuando\s+fue\s+(?:nuestra|la)\s+(?:ultima\s+{_CHAT}|{_CHAT}\s+anterior){_ANY}",
    rf"\b(?P<long>(?:hace\s+cuanto|cuanto\s+(?:tiempo\s+)?hace)(?:\s+tiempo)?"
    rf"(?:\s+que)?(?:\s+no)?\s+{_I_YOU}{_ANY}"
    rf"|cuanto\s+(?:tiempo\s+)?(?:ha\s+pasado|paso|tiene)\s+(?:desde\s+)?(?:que|la\s+"
    rf"ultima\s+vez\s+que)\s+{_I_YOU}{_ANY}"
    r"|cuanto\s+(?:tiempo\s+)?(?:estuviste|llevabas)\s+(?:dormid[oa]|descansando"
    r"|apagad[oa]|fuera))\b",
)]

_THEN = (rf"(?:(?P<day>ayer|hoy)|(?P<week>(?:en\s+)?(?:la\s+semana\s+pasada"
         rf"|esta\s+semana))|el\s+(?P<wd>{_WD})(?:\s+pasado)?)\b")
_WHAT = (rf"(?:(?:de|sobre|acerca\s+de)\s+que\s+(?:tanto\s+)?{_US}{_TALKED}"
         rf"|que\s+{_US}(?:{_TALKED}|discutimos|comentamos|dijimos))")
_WHEN_TALKED = [re.compile(p) for p in (
    rf"\b{_WHAT}\s+{_THEN}",
    rf"(?:^|[?.!;,]\s*)(?:y\s+)?{_THEN}\s+{_WHAT}",
    # "¿Hablamos ayer?": only a question, as "hablamos ayer con el banco" is
    # something the person is telling.
    rf"(?:^|[?.!;,]\s*)(?:(?:y|si|acaso|oye|tu\s+y\s+yo)\s+)*{_US}{_TALKED}\s+"
    rf"{_THEN}\s*\?",
    rf"(?:^|[?.!;,]\s*)(?:y\s+)?{_THEN}\s+{_US}{_TALKED}\s*\?",
)]

# ── now ─────────────────────────────────────────────────────────────────────
_PART = (r"(?:horas?|dia\s+de\s+la\s+semana|dia\s+del\s+mes|parte\s+del\s+dia"
         r"|dia|fecha|mes|ano)")
_PARTS = {"hora": "time", "horas": "time", "dia de la semana": "weekday",
          "dia del mes": "monthday", "parte del dia": "part", "dia": "day",
          "fecha": "date", "mes": "month", "ano": "year"}
_LIST = (rf"{_PART}(?:\s*(?:,\s*(?:y\s+)?|\by\s+|\bo\s+)(?:(?:de|en)\s+)?"
         rf"(?:la\s+|el\s+|que\s+)?{_PART}\b){{0,5}}")
_NOW = [re.compile(p) for p in (
    rf"\b(?:en\s+|a\s+)?que\s+(?P<l>{_LIST})\s+(?:(?:es|son)(?!\s+(?:el|la|los|las|tu|mi)"
    r"\b)|estamos|vivimos|tenemos|tienes)\b",
    rf"\bcual\s+es\s+(?:la|el)\s+(?P<l>{_LIST})(?:\s+(?:actual|de\s+hoy|de\s+ahora))?\b",
    rf"\b(?:dime|dame|me\s+(?:dices|das|puedes\s+decir)|puedes\s+decirme|recuerdame"
    rf"|sabes|quiero\s+saber)\s+(?:la|el)\s+(?P<l>{_LIST})(?:\s+(?:actual|de\s+hoy))?\b",
    r"\ba\s+(?P<date>cuantos?)\s+estamos\b",
    r"\b(?P<date>que\s+es\s+hoy)\b",
    r"\btienes\s+(?:la\s+)?(?P<l>hora)\b",
)]
_TIMES = {"de madrugada": "night", "de noche": "night", "de dia": "day",
          "de manana": "morning", "de tarde": "afternoon"}
_STILL = re.compile(
    r"(?:^|[?.!;,]\s*)(?:(?:oye|y|entonces|pero)\s+)*(?:(?:hoy|ya|todavia|aun)\s+)*es\s+"
    rf"(?:(?:hoy|ya|todavia|aun)\s+)*(?P<w>{_WD}|{'|'.join(_TIMES)})"
    rf"(?:\s+o\s+(?P<or>(?:ya\s+)?(?:{_WD}|{'|'.join(_TIMES)}|no)))?"
    r"(?:\s+(?:hoy|ya|todavia|verdad|no))*\s*,?\s*(?:verdad|no)?\s*\?")

# What may come after a question about now, as in `clock._AFTER`.
_AFTER = re.compile(
    r"^(?:\s*,?\s*(?:hoy|ahora(?:\s+mismo)?|ahorita|en\s+este\s+momento|exactamente"
    rf"|aqui|ya|otra\s+vez|de\s+nuevo|por\s+cierto|{POLITE}|mati)\b)*\s*(?:$|[.?!;,]"
    r"|(?:y|e|o|pero|tambien)\b)")


def _text(text):
    """The message without accents, line by line, "¿" and "¡" as a stop."""
    f = plain(text or "")
    f = "\n".join(" ".join(x.split()) for x in f.splitlines() if x.strip())
    return re.sub(r"[¿¡]\s*", ", ", f)


def _now(f):
    """What is asked about now, or None."""
    asked, hits = set(), 0
    for p in _NOW:
        for m in p.finditer(f):
            if not _AFTER.match(f[m.end():]):
                continue
            hits += 1
            g = m.groupdict()
            if g.get("date"):
                asked.add("date")
                continue
            for w in re.findall(rf"\b{_PART}\b", g["l"]):
                asked.add(_PARTS[" ".join(w.split())])
    still = [m for m in _STILL.finditer(f)]
    if not hits and not still:
        return None
    r = {"kind": "now", "asked": asked}
    if still:
        w = still[0]["w"]
        r["still"] = (_ENGLISH[when.DAYS[w]] if w in when.DAYS else _TIMES[w])
        r["either"] = bool(still[0]["or"]) and still[0]["or"] != "no"
    return r


def route(text):
    f = _text(text)
    if not f or _ANTI.search(f) or when.reminder(text):
        return None
    # ⚠️ THESE NEED A QUESTION. "Cuando nos conocimos hacía frío" is a story.
    if is_question(text):
        if any(p.search(f) for p in _AGE):
            return {"kind": "first", "age": True}
        for p in _LAST:
            m = p.search(f)
            if m:
                return {"kind": "last",
                        "how_long": bool(m.groupdict().get("long"))}
        if any(p.search(f) for p in _FIRST):
            return {"kind": "first", "age": False}
        for p in _WHEN_TALKED:
            m = p.search(f)
            if m:
                if m["week"]:
                    return {"kind": "week",
                            "week": "this" if "esta" in m["week"] else "last"}
                return {"kind": "day", "day": (
                    {"ayer": "yesterday", "hoy": "today"}[m["day"]] if m["day"]
                    else _ENGLISH[when.DAYS[m["wd"]]])}
    return _now(f)


# Said round a question without making it two.
_FILLER = re.compile(
    r"^(?:[\s,.!:-]*(?:hola|oye|oiga|ey|bueno|perdon|disculpa|mira|ok|buenas"
    r"|buen\s+dia|buenos\s+dias|buenas\s+(?:tardes|noches)|una\s+pregunta"
    rf"|recuerdame|dime|a\s+ver|{POLITE})\b)*[\s,.!:-]*")
_MORE = re.compile(r"\b(?:y|e|tambien|pero|luego|ademas)\b|;")


def only(text, name=""):
    """Is the question the whole message? As `clock.only`."""
    if not route(text):
        return False
    f = _text(text).strip(" ,")
    name = plain(name).strip()
    if name:
        f = re.sub(rf"^((?:hola|oye|buenos\s+dias)?[\s,]*){re.escape(name)}\b",
                   r"\1", f)
        f = re.sub(rf"[\s,]+{re.escape(name)}(?=\s*[?.!]*$)", "", f)
    # "Dime la hora" asks with the word the filler would take.
    f = re.sub(r"^\s*(?:dime|recuerdame)\s+(?=(?:la|el)\s)", "cual es ",
               _FILLER.sub("", f) if not re.match(
                   r"\W*(?:dime|recuerdame)\s+(?:la|el)\s", f) else f)
    f = re.sub(r"\btu\s+y\s+yo\b", "nosotros", f)
    f = re.sub(_LIST, lambda m: re.match(_PART, m[0])[0], f)
    pieces = [x.strip(" ,.;?!") for x in
              re.split(r"(?<=[.!?;])[\s,]+|\n|\by\s+(?=(?:en\s+|a\s+)?que\b|cual\b)", f)]
    pieces = [x for x in pieces if x and not re.fullmatch(POLITE, x)]
    if len(pieces) > 1:
        return all(len(x.split()) <= 8 and _now(x + "?") for x in pieces)
    return len(pieces) == 1 and not _MORE.search(pieces[0])
