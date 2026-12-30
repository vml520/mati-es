"""
Reminders in Spanish, and the times in them.

    "recuérdame pagar la luz mañana a las 5"
    "avísame en 20 minutos que saque el pan"

`schedule` asks here first when the language is Spanish. Its rule holds: a time
that cannot be read with confidence is REFUSED, and Mati asks when.

⚠️ REFUSED ON PURPOSE, each because two people would mean two things by it:

    ahorita, al rato, luego     never a time
    en ocho días, en quince     a week or eight days; two weeks or fifteen
    antes de las 5              a limit, not a moment
    cada lunes, diario          a reminder is kept once, so taking this on and
                                saying nothing would drop every one but the first
    hoy a las 3, said at 5      gone

⚠️ "MAÑANA" IS TWO WORDS. "En la mañana" is the morning; otherwise it is
tomorrow. "Mañana en la mañana" is both.

⚠️ THE FIRST TIME AFTER "RECUÉRDAME" IS THE REMINDER'S. In "recuérdame mañana
que el viernes a las 5 tengo cita", Friday at 5 belongs to the appointment and
stays in what is remembered.
"""

from __future__ import annotations

import calendar
import re
import time
from datetime import datetime, timedelta

from . import ASKING, POLITE, plain, tidy

# ── numbers ─────────────────────────────────────────────────────────────────

_ONES = ("uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece "
         "catorce quince dieciseis diecisiete dieciocho diecinueve veinte "
         "veintiuno veintidos veintitres veinticuatro veinticinco veintiseis "
         "veintisiete veintiocho veintinueve treinta").split()
NUMBERS = {w: i for i, w in enumerate(_ONES, 1)}
NUMBERS |= {"un": 1, "una": 1, "un par de": 2, "treinta y uno": 31,
            "treinta y cinco": 35, "cuarenta": 40, "cuarenta y cinco": 45,
            "cincuenta": 50, "cincuenta y cinco": 55, "sesenta": 60,
            "noventa": 90}
_WORDS = "|".join(sorted(NUMBERS, key=len, reverse=True))
_N = rf"(?:\d{{1,4}}(?:[.,]\d+)?|{_WORDS})"


def number(word):
    word = " ".join(word.split())
    return NUMBERS[word] if word in NUMBERS else float(word.replace(",", "."))


# ── the kinds of time phrase ────────────────────────────────────────────────

DAYS = {"lunes": 0, "martes": 1, "miercoles": 2, "jueves": 3, "viernes": 4,
        "sabado": 5, "domingo": 6}
MONTHS = {m: i for i, m in enumerate(
    "enero febrero marzo abril mayo junio julio agosto septiembre octubre "
    "noviembre diciembre".split(), 1)} | {"setiembre": 9}
_WD = "|".join(DAYS)
_MONTH = "|".join(MONTHS)
_NEXT = r"(?:que\s+(?:viene|entra)|proxim[oa]|siguiente)"

_UNIT = (r"(?:segundos?|segs?|minutos?|mins?|horas?|hrs?|h|dias?|semanas?"
         r"|mes(?:es)?|anos?)")

# "en 2 horas", "dentro de hora y media", "en tres cuartos de hora"
_AFTER = re.compile(
    r"\b(?:(?:para\s+)?(?:dentro\s+de|en|de\s+aqui\s+a)\s+)"
    r"(?:(?:unos|unas|como|mas\s+o\s+menos|aproximadamente)\s+)*"
    r"(?:(?P<half>media\s+hora(?!\s+antes))|(?P<quarter>(?:un\s+)?cuarto\s+de\s+hora)"
    r"|(?P<three>tres\s+cuartos\s+de\s+hora)"
    rf"|(?:(?P<n>{_N})\s*)?(?P<unit>(?<=\d)h|{_UNIT})"
    rf"(?:\s+y\s+(?:(?P<plus>medi[oa]|cuarto)|(?P<min>{_N})\s+min(?:uto)?s?))?)\b")
_ONLY_AFTER = re.compile(rf"\s*{_N}\s*{_UNIT}\s*")

# "una hora antes": before something Mati may not know the time of.
_BEFORE_IT = re.compile(
    rf"\b(?:(?:{_N}|media)\s+)?{_UNIT}\s+antes\b(?!\s+de\s+las?\s+\d)")

_LIMIT = (r"(?:(?:antes|despues|pasad[ao]s?|a\s+partir)\s+(?:de(?=\s)|(?=del?\s))"
          r"|hasta|desde|entre)")
_HOUR = ("una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce")
_SUFFIX = (r"(?:\s*(?P<ampm>[ap]\.?\s?m\b\.?)"
           r"|\s+(?:de|por|en)\s+la\s+(?P<part>manana|tarde|noche|madrugada)\b"
           r"|\s+del?\s+(?P<noon>(?:medio\s?)?dia)\b"
           r"|\s*(?P<h24>horas|hrs?|h)\b)?")
_CLOCK = re.compile(
    rf"\b(?:(?P<limit>{_LIMIT})\s+(?:a\s+)?las?"
    r"|(?P<para>para)\s+las?"
    rf"|(?:(?:a|al)\s+)?(?:(?:un\s+)?(?P<cuarto>cuarto)|(?P<to>{_N})(?:\s+min(?:uto)?s?)?)"
    r"\s+para\s+las?"
    r"|(?:cuando\s+(?:sean?|den?)|a\s+eso\s+de|(?:por|ahi)\s+ahi\s+de|por\s+ahi\s+a"
    r"|ahi\s+a|tipo|hacia|sobre|como\s+a|a)\s+las?)\s+"
    rf"(?P<h>\d{{1,2}}|{_HOUR})\b"
    r"(?:\s?[:.]\s?(?P<m>\d{2})\b(?!\s*%)"
    rf"|\s+y\s+(?P<y>media|cuarto|{_N})\b(?P<mins>\s+minutos?)?"
    rf"|\s+menos\s+(?P<less>cuarto|{_N})\b"
    r"|\s+(?P<bare>quince|treinta|cuarenta(?:\s+y\s+cinco)?|\d{2})\b"
    r"(?!\s+(?!horas|hrs)[a-z]*s\b))?"
    r"(?:\s+en\s+punto)?" + _SUFFIX + r"(?:\s+en\s+punto)?")

# "5 pm", "15:30": a time with no "a las", because it can be nothing else.
_CLOCK_BARE = re.compile(
    r"(?<![\d:/.$])\b(?:(?P<h>\d{1,2})(?::(?P<m>\d{2}))?\s?(?P<ampm>[ap]\.?\s?m\b\.?)"
    r"|(?P<hh>\d{1,2}):(?P<mm>\d{2})\b(?![:/]))")

_PRE = rf"(?:(?P<limit>{_LIMIT})\s+|(?P<para>para)\s+)?"
_TOMORROW = re.compile(
    rf"\b{_PRE}(?:(?P<two>pasad[oa]\s+manana|pasando\s+manana)"
    r"|(?P<today>hoy(?:\s+mismo)?)|(?P<one>(?<!\bla\s)(?<!\besta\s)manana))"
    r"(?P<early>\s+temprano|\s+tempranito|\s+a\s+primera\s+hora)?\b")
_WEEK_IN = re.compile(
    r"\bde\s+(?P<from>hoy|manana)\s+en\s+(?P<n>ocho|8|quince|15)\b")
_NEXT_WEEK = re.compile(
    rf"\b{_PRE}(?:en\s+)?la\s+(?:(?:proxima|otra|siguiente)\s+semana|semana\s+{_NEXT})\b")
_DAY_N = (r"(?:primero|1ro|1o|1er|\d{1,2}|"
          + "|".join(sorted(_ONES + ["treinta y uno"], key=len, reverse=True)) + ")")
_OF = (rf"\s+(?:de|del)\s+(?:(?:mes\s+de\s+)?(?P<month>{_MONTH})"
       r"(?:\s+(?:de|del)(?:\s+ano)?\s+(?P<year>\d{4}))?"
       rf"|(?P<nextm>(?:proximo\s+mes|mes\s+{_NEXT}))|(?:este\s+|presente\s+)?mes)\b")
_WEEKDAY = re.compile(
    rf"\b{_PRE}(?:(?P<art>el|este|del|al)\s+)?(?P<prox>proximo\s+)?"
    rf"(?P<wd>{_WD})\b"
    rf"(?:\s*,?\s+(?:dia\s+)?(?P<d>{_DAY_N})\b(?![:/%])(?:{_OF})?"
    r"|\s+(?P<gone>pasado)\b(?!\s+manana)|\s+(?P<eight>en\s+(?:ocho|8))\b"
    rf"|\s+de\s+la\s+(?P<nextw>(?:proxima|otra)\s+semana|semana\s+{_NEXT})\b"
    rf"|\s+{_NEXT}\b)?")
_OF2 = _OF.replace("?P<month>", "?P<month2>").replace(
    "?P<year>", "?P<year2>").replace("?P<nextm>", "?P<nextm2>")
_DATE = re.compile(
    rf"\b{_PRE}(?P<art>el|del|al)\s+(?:dia\s+)?(?:"
    r"(?P<dd>\d{1,2})/(?P<mm>\d{1,2})(?:/(?P<yy>\d{4}|\d{2}))?\b"
    rf"|(?P<d>{_DAY_N})\b(?:{_OF2}"
    r"|(?!\s*(?:%|[:.,/]\d)|\s+(?:por|x)\b|\s+del?\s+(?:la|los|las|el)\b"
    r"|\s+de\s+[a-z]+)))")
_MONTH_END = re.compile(rf"\b{_PRE}(?:a|el)\s+(?:fin(?:es|al)?|ultimo(?:\s+dia)?)"
                        r"\s+(?:de|del)\s+(?:este\s+)?mes\b")
_PART = re.compile(
    r"\b(?:(?P<this>esta)\s+(?P<a>manana|tarde|noche|madrugada)"
    r"|(?:en|por|a)\s+la\s+(?P<b>manana|tarde|tardecita|noche|nochecita|madrugada)"
    r"|(?:al?|a\s+el)\s+(?P<c>medio\s?dia)|a\s+(?:la\s+)?(?P<e>media\s?noche))\b")
_REPEATS = re.compile(
    rf"\bcada\s+(?:{_N}\s+)?(?:{_UNIT}|{_WD}|manana|tarde|noche|quincena|tercer|otro)\b"
    rf"|\btod[oa]s\s+l[oa]s\s+(?:dias|{_WD}|mananas|tardes|noches|semanas|meses|anos)"
    rf"|(?<!\bde\s)\blos\s+(?:{_WD}|sabados|domingos|fines\s+de\s+semana)\b"
    r"|(?<!\bel\s)(?<!\bmi\s)(?<!\btu\s)(?<!\bun\s)(?<!\bdel\s)\bdiario\b"
    r"|\bdiariamente\b|\bmensualmente\b|\bsemanalmente\b"
    r"|\buna\s+vez\s+(?:al|por)\s+(?:dia|semana|mes)\b")

# The hour for a part of the day with none said.
_PART_HOUR = {"manana": 9, "tarde": 16, "noche": 20, "mediodia": 12,
              "medianoche": 24}

# Where a time can open: at the start, or after a day.
_OPENING = re.compile(rf"(?:^|\b(?:hoy|manana|{_WD}|recordatorio|recuerdame|para|avisame))[\s,:]*$")

# What may stand between two time phrases that are one time.
_JOIN = re.compile(r"[\s,]*(?:(?:como|y|tipo|mas\s+o\s+menos)\s+)?")


class _Phrase:
    def __init__(self, m, kind, value=None):
        self.start, self.end = m.span()
        self.kind, self.value = kind, value
        g = m.groupdict()
        self.para = bool(g.get("para"))
        if g.get("limit"):
            self.kind = "limit"


def _delta(m):
    if m["half"]:
        return ("s", 1800)
    if m["quarter"]:
        return ("s", 900)
    if m["three"]:
        return ("s", 2700)
    unit = m["unit"]
    if m["n"] is None and not m["plus"]:
        return None                             # "en horas de trabajo"
    n = number(m["n"]) if m["n"] else 1
    if m["plus"]:
        n += 0.25 if m["plus"] == "cuarto" else 0.5
    if unit.startswith("seg"):
        return ("s", n)
    if unit.startswith("min"):
        return ("s", n * 60)
    if unit.startswith("h"):
        return ("s", n * 3600 + (number(m["min"]) * 60 if m["min"] else 0))
    if unit.startswith("d"):
        if n in (8, 15):
            return None                         # a week, or eight days?
        return ("d", n)
    if unit.startswith("sem"):
        return ("d", n * 7)
    return ("m", n * (12 if unit.startswith("a") else 1))


def _clock(m):
    """{"h", "m", "mer"}: `m` counts from the hour and can be under zero."""
    h = NUMBERS[m["h"]] if m["h"] in NUMBERS else int(m["h"])
    mins = 0
    if m["cuarto"]:
        mins = -15
    elif m["to"]:
        mins = -int(number(m["to"]))
    if m["m"] or m["bare"]:
        mins += int(number(m["m"] or m["bare"]))
    elif m["y"]:
        mins += {"media": 30, "cuarto": 15}.get(m["y"]) or int(number(m["y"]))
    elif m["less"]:
        mins -= 15 if m["less"] == "cuarto" else int(number(m["less"]))
    if h > 24 or not -60 < mins < 60:
        return None
    mer = (m["part"] or ("dia" if m["noon"] else None)
           or ("24" if m["h24"] else None))
    if m["ampm"]:
        mer = "am" if m["ampm"][0] == "a" else "pm"
    return {"h": h, "m": mins, "mer": mer}


def _day_number(w):
    return 1 if w in ("primero", "1ro", "1o", "1er") else int(number(w))


def _find(f):
    """Every time phrase in `f`, in order, none overlapping another."""
    found = []

    def add(m, kind, value=None):
        p = _Phrase(m, kind, value)
        if all(p.end <= q.start or p.start >= q.end for q in found):
            found.append(p)

    for m in _REPEATS.finditer(f):
        add(m, "repeats")
    for m in _BEFORE_IT.finditer(f):
        add(m, "vague")
    for m in _WEEK_IN.finditer(f):
        add(m, "date", ("in", (m["from"] == "manana")
                        + (7 if m["n"] in ("ocho", "8") else 14)))
    for m in _CLOCK.finditer(f):
        # "10 para las 5" is a time; "compra 3 para las 5" is not.
        if m["to"] and (number(m["to"]) % 5 or not (
                re.match(r"al?\s|.*\bmin", m[0]) or _OPENING.search(f[:m.start()]))):
            continue
        if m["y"] and m["y"] not in ("media", "cuarto") and not m["mins"] \
                and number(m["y"]) % 5:
            continue
        v = _clock(m)
        add(m, "clock" if v else "vague", v)
    for m in _CLOCK_BARE.finditer(f):
        h, mins = int(m["h"] or m["hh"]), int(m["m"] or m["mm"] or 0)
        if h < 24 and mins < 60:
            add(m, "clock", {"h": h, "m": mins,
                             "mer": m["ampm"] and m["ampm"][0] + "m"})
    clocks = list(found)

    def by_a_clock(m):
        return any(p.kind == "clock" and (
            _JOIN.fullmatch(f[m.end():p.start] or " ") if p.start >= m.end()
            else _JOIN.fullmatch(f[p.end:m.start()] or " ")) for p in clocks)

    for m in _AFTER.finditer(f):
        v = _delta(m)
        if v:
            add(m, "delta" if v[0] == "s" else "date",
                v[1] if v[0] == "s" else
                (("after", v[1]) if v[0] == "d" else ("months", v[1])))
        elif m["n"]:
            add(m, "vague")
    for m in _WEEKDAY.finditer(f):
        if m["gone"]:
            continue
        # "La tarea del viernes" is which task, not when. "En la mañana del
        # viernes" and "la cita del viernes a las 5" are when. And Domingo is
        # also a name.
        before = f[:m.start()]
        if m["art"] in ("del", "al") and not re.search(
                r"\b(?:manana|tarde|noche)\s+$", before):
            if not m["limit"] and not (m["art"] == "del" and by_a_clock(m)):
                continue
        if not (m["art"] or m["prox"] or m["para"] or m["limit"]):
            if before.strip() and not re.search(
                    r"\b(?:hoy|manana|recuerdame)[\s,]*$", before):
                continue
        wd = DAYS[m["wd"]]
        if m["d"]:
            add(m, "date", ("day", _day_number(m["d"]), m["month"], m["year"],
                            bool(m["nextm"]), wd))
        else:
            add(m, "date", ("weekday", wd, 7 if m["eight"] else 0,
                            bool(m["nextw"]), m["art"] == "este"))
    for m in _DATE.finditer(f):
        if m["art"] != "el" and not m["limit"] and not (
                m["art"] == "del" and by_a_clock(m)):
            continue
        if m["dd"]:
            mm = int(m["mm"])
            if not 1 <= mm <= 12:
                add(m, "vague")
                continue
            yy = m["yy"]
            add(m, "date", ("day", int(m["dd"]), mm,
                            yy and (int(yy) + 2000 if len(yy) == 2 else yy),
                            False, None))
        else:
            add(m, "date", ("day", _day_number(m["d"]), m["month2"],
                            m["year2"], bool(m["nextm2"]), None))
    for m in _MONTH_END.finditer(f):
        add(m, "date", ("end",))
    for m in _TOMORROW.finditer(f):
        add(m, "date", ("in", 2 if m["two"] else 0 if m["today"] else 1,
                        "manana" if m["early"] else None))
    for m in _NEXT_WEEK.finditer(f):
        add(m, "date", ("in", 7))
    for m in _PART.finditer(f):
        part = m["a"] or m["b"] or m["c"] or m["e"]
        part = part.replace(" ", "").replace("cita", "")
        add(m, "part", ({"tarde": "tarde", "noche": "noche"}.get(part, part),
                        bool(m["this"])))
    return sorted(found, key=lambda p: p.start)


# ── from the phrases to a moment ────────────────────────────────────────────

def _add_months(d, n):
    month = d.month - 1 + n
    year, month = d.year + month // 12, month % 12 + 1
    return d.replace(year=year, month=month,
                     day=min(d.day, calendar.monthrange(year, month)[1]))


def _day_of(v, today):
    """The day a date phrase names. ValueError when there is none."""
    kind = v[0]
    if kind in ("in", "after"):
        if v[1] != int(v[1]):
            raise ValueError("half a day")
        return today + timedelta(days=int(v[1]))
    if kind == "months":
        if v[1] != int(v[1]):
            raise ValueError("half a month")
        return _add_months(today, int(v[1]))
    if kind == "end":
        last = calendar.monthrange(today.year, today.month)[1]
        return today.replace(day=last)
    if kind == "weekday":
        _, wd, more, next_week, this = v
        if next_week:
            return today + timedelta(days=7 - today.weekday() + wd)
        ahead = (wd - today.weekday()) % 7
        # "El viernes", said on a Friday, is the next one.
        if ahead == 0 and not this:
            ahead = 7
        return today + timedelta(days=ahead + more)
    _, day, month, year, next_month, wd = v
    if month:
        month = MONTHS.get(month, month)
        if year:
            d = today.replace(year=int(year), month=month, day=day)
        else:
            d = today.replace(month=month, day=day)
            if d < today:
                d = d.replace(year=d.year + 1)
    elif next_month:
        d = _add_months(today.replace(day=1), 1).replace(day=day)
    else:
        d = None
        for ahead in range(3):
            first = _add_months(today.replace(day=1), ahead)
            try:
                got = first.replace(day=day)
            except ValueError:
                continue                        # the 31st of a 30-day month
            if got > today:
                d = got
                break
        if d is None:
            raise ValueError("no such day")
    if wd is not None and d.weekday() != wd:
        raise ValueError("the day and the date disagree")
    return d


def _hour(c, part):
    """(hour, could it also be twelve hours later). The hour is None when what
    was said does not settle it, and 24 is the midnight that ends the day."""
    h, mer = c["h"], c["mer"] or part
    if h == 0 or h > 12:
        return h, False
    if mer == "24":
        return h, False
    if mer == "am":
        return h % 12, False
    if mer in ("pm", "tarde", "mediodia", "dia"):
        # "Las 11 del día" is before noon; "la 1 del día" is after.
        if mer == "dia" and 6 <= h < 12:
            return h, False
        return h % 12 + 12, False
    if mer == "manana":
        return (None if h == 12 else h), False
    if mer == "madrugada":
        return h % 12, False
    if mer in ("noche", "medianoche"):
        return (24 if h == 12 else h if h < 6 else h + 12), False
    # Nothing said which half of the day: "a las 3" is the afternoon, as in
    # English.
    return (h + 12 if h < 8 else h), 8 <= h


def _moment(chosen, now):
    """The time these phrases name, or None to refuse."""
    if any(p.kind in ("vague", "repeats", "limit") for p in chosen):
        return None
    by = {}
    for p in chosen:
        by.setdefault(p.kind, []).append(p.value)
    if "delta" in by:
        return now + timedelta(seconds=by["delta"][0])
    midnight = now.replace(hour=0, minute=0, second=0, microsecond=0)
    part = this = None
    if "part" in by:
        part, this = by["part"][0]
    day, early = None, None
    try:
        days = {_day_of(v, midnight) for v in by.get("date", ())}
    except (ValueError, OverflowError):
        return None
    if len(days) > 1:
        return None                             # "mañana viernes", on a Friday
    if days:
        day = days.pop()
        v = by["date"][0]
        early = v[2] if v[0] == "in" and len(v) > 2 else None
        # "En tres días", with no hour, is this same hour.
        if v[0] in ("after", "months") and "clock" not in by and not part:
            return day.replace(hour=now.hour, minute=now.minute)
    if this and day is None:
        day = midnight
    part = part or early
    either = False
    if "clock" in by:
        hour, either = _hour(by["clock"][0], part)
        minute = by["clock"][0]["m"]
    elif part:
        hour, minute = _PART_HOUR.get(part), 0  # "en la madrugada": which hour?
    elif day is not None and day > midnight:
        hour, minute = 9, 0
    else:
        return None
    if hour is None:
        return None
    when = (day or midnight) + timedelta(hours=hour, minutes=minute)
    if when > now:
        return when
    # "A las 9", said at five in the afternoon, is tonight.
    if either and when + timedelta(hours=12) > now and (day is None
                                                        or day == midnight):
        return when + timedelta(hours=12)
    return when + timedelta(days=1) if day is None else None


def _choose(f, whole=False):
    """The phrases in `f` that say when: (phrases, None if there are none).

    A phrase that opens `f` is the reminder's. What follows a "que" after it
    is the thing to be reminded of, and keeps its own times.
    """
    found = _find(f)
    lead, at = [], _LEAD_IN.match(f).end()
    for p in found:
        if p.start == at or _JOIN.fullmatch(f[at:p.start]):
            lead.append(p)
            at = p.end
        else:
            break
    if lead and re.match(r"[\s,]*(?:de\s+)?que\b", f[at:]):
        return lead
    # ⚠️ "PARA" AFTER THE TASK IS THE TASK'S. "Reservar mesa para las 8" is a
    # table for eight, not a reminder at eight. The same for a limit: "llamar
    # antes de las 5" says nothing of when to be told.
    rest = [p for p in found if p not in lead
            and not p.para and p.kind != "limit"]
    chosen = list(lead)
    if any(p.kind in ("delta", "vague", "limit", "repeats") for p in lead):
        return chosen
    have = {p.kind for p in lead}
    for p in rest:
        near = chosen and _JOIN.fullmatch(f[chosen[-1].end:p.start] or " ")
        if p.kind in ("delta", "vague"):
            if not have:
                return [p]
            if p.kind == "vague" and near:
                chosen.append(p)
            continue
        if p.kind == "repeats":
            chosen.append(p)
        elif p.kind not in have or (p.kind == "date" and near):
            have.add(p.kind)
            chosen.append(p)
    return chosen


_LEAD_IN = re.compile(rf"(?:[\s,:;.!¿¡-]|{POLITE}\b|(?:para|que\s+sea)\s+(?=a\s))*")


# ── the request ─────────────────────────────────────────────────────────────

# ⚠️ TWO STRENGTHS. "Recuérdame" is a reminder even with no time in it, and
# then Mati asks when. "Avísame cuando acabes" and "¿me recuerdas?" are not
# reminders at all, so those need a time.
_LO = r"(?:l[oa]s?)?"
_ASKED = re.compile(
    rf"\b(?:(?:recuerda|acuerda)me{_LO}|recuerdes?me{_LO}"
    r"|me\s+(?:l[oa]\s+)?(?:recuerdes|acuerdes)"
    r"|(?P<can>(?:me\s+(?:l[oa]\s+)?(?:puedes|podrias|pudieras|quieres)\s+recordar"
    rf"|(?:puedes|podrias|pudieras|quieres)\s+recordarme{_LO}))"
    r"|hazme\s+(?:acordar|recordar)|no\s+(?:me\s+)?dejes\s+que\s+se\s+me\s+olvide"
    r"|(?:pon|ponme|crea|creame|agrega|agregame|haz|hazme|programa|programame|anota"
    r"|anotame|quiero|necesito|me\s+(?:pones|creas|haces)|(?:poner|crear|hacer)(?:me)?)"
    r"\s+(?:un\s+|otro\s+|el\s+)?recordatorio"
    r"|^\W*recordatorio)\b")
_MAYBE = re.compile(
    rf"\b(?:avisame{_LO}|me\s+(?:l[oa]\s+)?(?:avisas|recuerdas|avises)"
    rf"|(?:recordar|avisar)me{_LO}|me\s+(?:puedes|podrias)\s+avisar"
    r"|(?:para\s+)?que\s+no\s+se\s+me\s+"
    r"(?:olvide|vaya\s+a\s+olvidar)|no\s+me\s+dejes\s+olvidar)\b")
_NOT_ASKED = re.compile(
    r"\bno\s+(?:(?:quiero|necesito|hace\s+falta|es\s+necesario)\s+(?:que\s+)?)?$")
# Someone else doing the reminding: "mi mamá va a avisarme".
_THEIRS = re.compile(r"\b(?:va|van|iba|iban|suele|quedo|quedaron|prometio|"
                     r"olvido|olvidaron)\s+(?:a\s+|en\s+|de\s+|con\s+)?$")

# Straight after it, a question: "recuérdame, ¿qué día es?"
_ASKS_ACCENT = re.compile(rf"(?:(?:a|de|en|con|por|para)\s+)?(?:{ASKING.pattern})", re.I)
_ASKS = re.compile(
    r"(?:(?:a|de|en|con|por|para)\s+)?(?:quien(?:es)?|cual(?:es)?|donde|cuant[oa]s?)\b"
    r"|como\s+(?!a\s|en\s|para\s)|si\s+(?:ya|es|tengo|te|hoy)\b"
    r"|cuando\s+(?:fue|es|era|hablamos|platicamos|tengo|naci|cumple)\b")
_ASKS_NOW = re.compile(
    r"(?:en\s+|a\s+)?que\s+(?:dia|horas?|fecha|mes|ano)(?:\s+de\s+la\s+semana)?"
    r"\s+(?:es|son|estamos)\b|(?:la|el)\s+(?:hora|fecha|dia)\s*(?:$|[?.!]|de\s+hoy)")
_IF = re.compile(r"(?:si|cuando(?!\s+(?:sean?|den?)\s+las?\b)|en\s+cuanto|nada\s+mas)\b")

# "Que tengo que pagar" is "pagar".
_HAVE_TO = re.compile(r"(?:que\s+)?(?:tengo\s+que|debo(?:\s+de)?|hay\s+que"
                      r"|necesito(?=\s+[a-z]+[aei]r(?:me|l[oa]s?|les?)?\b))\s+")
# ⚠️ "QUE" STAYS BEFORE A VERB SAID AS AN ORDER ("que compre leche"), which on
# its own would read as Mati telling someone else to do it.
_THAT = re.compile(
    r"que\s+(?=(?:hay|es|son|esta|estan|va|voy|vamos|viene|vienen|llega|llegan|tengo"
    r"|tenemos|tiene|empieza|sale|cierra|cierran|vence|toca|mi|mis|el|la|los|las|un"
    r"|una|hoy|manana)\b)")
_OPENS = re.compile(rf"(?:[\s,:;.!¿¡-]|{POLITE}\b|(?:de\s+que|de|para\s+que|para|acerca\s+de"
                    r"|sobre)\s+)+")
_CLOSES = re.compile(rf"(?:[\s,:;.!?¿¡-]|(?<=\s){POLITE}|\s+(?:para|y|como|ok|va|si))+$")


# "El partido que empieza a las 7": without its time it says nothing.
_NEEDS_IT = re.compile(r"\b(?:empieza|comienza|es|sale|cierra|abre|llega|termina"
                       r"|vence|acaba)\s+$")


def _cut(text, f, phrases):
    """`text` and `f` without the time phrases."""
    for p in sorted(phrases, key=lambda p: -p.start):
        if _NEEDS_IT.search(f[:p.start]):
            continue
        text = text[:p.start] + " " + text[p.end:]
        f = f[:p.start] + " " + f[p.end:]
    return text, f


def _what(text, phrases):
    """What to be reminded of, as the person wrote it."""
    text = tidy(_cut(text, plain(text), phrases)[0])
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = text[:len(_CLOSES.sub("", plain(text)))]
    m = _OPENS.match(plain(text))
    text = text[m.end():] if m else text
    for rx in (_HAVE_TO, _THAT):
        m = rx.match(plain(text))
        if m:
            text = text[m.end():]
            break
    return "" if plain(text) in ("y", "que", "para", "de", "a") else text


def _split(text):
    """(text, before, after) round the words that ask, or None."""
    text = tidy(text)
    f = plain(text)
    m, sure = _ASKED.search(f), True
    if not m:
        m, sure = _MAYBE.search(f), False
    if not m:
        return None
    if _NOT_ASKED.search(f[:m.start()]):
        # "¿No me puedes recordar…?" asks for one all the same.
        if sure and not m["can"]:
            return None
        sure = False
    if not sure and _THEIRS.search(f[:m.start()]):
        return None
    return text, m.start(), m.end(), sure


# ⚠️ HOW FAR FROM THE REQUEST A TIME IS LOOKED FOR, in letters. A message can
# hold a whole pasted page, and comparing every time in it takes many seconds.
_NEAR_AFTER, _NEAR_BEFORE = 600, 200


def _pick(f, start, end):
    """Where the time is: (phrases before the request, phrases after it)."""
    after = _choose(f[end:end + _NEAR_AFTER])
    far = max(0, start - _NEAR_BEFORE)
    if far:
        far = f.find(" ", far, start) + 1 or start
        before, after = _pick(f[far:end + _NEAR_AFTER], start - far, end - far)
        for p in before:
            p.start, p.end = p.start + far, p.end + far
        return before, after
    # What stands against the request, with no comma, goes with it: "mañana a
    # las 5 recuérdame…". Beyond a comma it counts only when nothing after says.
    before = f[:start]
    clause = re.split(r"[,.;:!?¿¡]", before)[-1]
    joined, at = [], len(before)
    if clause.strip():
        for p in reversed(_find(before)):
            if _JOIN.fullmatch(before[p.end:at]) or not before[p.end:at].strip():
                joined.insert(0, p)
                at = p.start
            else:
                break
    if not after:
        return joined or _choose(before), []
    have = {p.kind for p in after}
    if have & {"delta", "vague", "limit", "repeats"}:
        return [], after
    return [p for p in joined if p.kind not in have], after


def reminder(text, now=None):
    """(what, when), ("…", None) when there is no time to be read, or None
    when this is not a request for a reminder. What is "" when nothing was
    said about it."""
    got = _split(text)
    if not got:
        return None
    text, start, end, sure = got
    f = plain(text)
    rest = _LEAD_IN.sub("", f[end:], count=1)
    if _ASKS_NOW.match(rest):
        return None
    here = datetime.fromtimestamp(now or time.time())
    before, after = _pick(f, start, end)
    when = _moment(before + after, here) if before or after else None
    asks = (_ASKS.match(rest)
            or _ASKS_ACCENT.match(text[len(text) - len(rest):]))
    if asks and (when is None or text.endswith("?")):
        return None
    if not sure:
        if not (before or after) or _IF.match(rest):
            return None
        if re.match(r"(?:mucho\s+)?a\s+(?!las?\s+(?:\d|" + _HOUR + r")|medi)", rest):
            return None                         # "me recuerdas a mi papá"
    what = _what(text[end:], after)
    if not what and (re.search(r"mel[oa]s?$", f[start:end])
                     or len(f[:start].split()) > 3):
        # "Mañana tengo cita, recuérdamelo."
        said, _ = _cut(text[:start], f[:start], before)
        what = _what(said, [])
    return what, (when.timestamp() if when else None)


def read(text, now=None):
    """The time a text names, as a unix time, or None."""
    got = _split(text)
    text = tidy(text)
    f = plain(text)
    here = datetime.fromtimestamp(now or time.time())
    if got:
        before, after = _pick(f, got[1], got[2])
        chosen = before + after
    else:
        if _ONLY_AFTER.fullmatch(f):
            f = "en " + f.strip()               # "2 horas"
        chosen = _choose(f[:_NEAR_AFTER])
    when = _moment(chosen, here) if chosen else None
    return when.timestamp() if when else None


def repeats(text):
    """Is this a reminder that should come round again and again?"""
    got = _split(text)
    if not got:
        return False
    before, after = _pick(plain(got[0]), got[1], got[2])
    return any(p.kind == "repeats" for p in before + after)
