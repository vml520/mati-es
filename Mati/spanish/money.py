"""
Money said in Spanish: a budget, a purchase, and a budget told in pieces.

`accountant` and `budget_intake` ask here first when the language is Spanish.
Their rule holds: a wrong number is worse than a miss, so nothing is recorded
without a verb of one's own and an amount that is plainly money.

⚠️ LA QUINCENA IS A PERIOD OF ITS OWN, because it is how most people in Mexico
are paid: the 1st to the 15th, and the 16th to the end of the month.

⚠️ DOLLARS ARE NOT PESOS. Stored amounts carry no currency, so with the country
set to Mexico "20 dólares" is asked about and not filed as twenty pesos.
"""

from __future__ import annotations

import re

from . import plain, rx, tidy

# ── amounts ─────────────────────────────────────────────────────────────────

_UNITS = {w: i for i, w in enumerate(
    "uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce "
    "quince dieciseis diecisiete dieciocho diecinueve veinte veintiuno veintidos "
    "veintitres veinticuatro veinticinco veintiseis veintisiete veintiocho "
    "veintinueve".split(), 1)} | {"un": 1, "una": 1}
_TENS = {"treinta": 30, "cuarenta": 40, "cincuenta": 50, "sesenta": 60,
         "setenta": 70, "ochenta": 80, "noventa": 90}
_HUNDREDS = {"cien": 100, "ciento": 100, "doscientos": 200, "trescientos": 300,
             "cuatrocientos": 400, "quinientos": 500, "seiscientos": 600,
             "setecientos": 700, "ochocientos": 800, "novecientos": 900}
_SMALL = _UNITS | _TENS | _HUNDREDS
_W = "|".join(sorted([*_SMALL, "mil"], key=len, reverse=True))
_DIGITS = r"\d{1,3}(?:,\d{3})+(?:\.\d{1,2})?|\d+(?:\.\d{1,2})?(?![\d.]*\d)"
# "1,500", "2 mil", "5k", "mil quinientos", "cuarenta y cinco"
NUM = (rf"(?:(?:{_DIGITS})(?:\s*(?:mil|k))?"
       rf"|(?:{_W})(?:\s+(?:y\s+)?(?:{_W}))*)")


def number(said):
    """"dos mil quinientos" is 2500. None if it is no number."""
    said = " ".join(plain(said).split())
    m = re.fullmatch(rf"({_DIGITS})\s*(mil|k)?", said)
    if m:
        return float(m[1].replace(",", "")) * (1000 if m[2] else 1)
    total = part = 0
    for w in said.split():
        if w == "y":
            continue
        if w == "mil":
            total, part = total + (part or 1) * 1000, 0
        elif w in _SMALL:
            # "Dos tres" is two numbers, or "more or less".
            if part and _SMALL[w] >= (10 if part % 100 == 0 else
                                      10 if part % 10 == 0 else 0) and not (
                    part % 100 == 0 and _SMALL[w] < 100):
                return None
            part += _SMALL[w]
        else:
            return None
    return total + part or None


def cents(said):
    n = number(said)
    return None if n is None else int(round(n * 100))


_PESOS = r"(?:pesos?|pesitos|varos?|baros?|bolas|mxn|m\.n\.)"
_DOLLARS = r"(?:dolar(?:es)?|dlls|usd)"
MARKED = re.compile(
    rf"\$\s*(?P<a>{NUM})(?:\s*(?P<us1>{_DOLLARS})\b)?"
    rf"|\b(?P<b>{NUM})\s*(?:{_PESOS}|(?P<us2>{_DOLLARS}))(?!\w)"
    r"|(?<![\d.,$])\b(?P<c>\d+\.\d{2})\b(?![\d.])")


def _value(m):
    g = m.groupdict()
    return cents(next(g[k] for k in "abc" if g.get(k)))


def foreign(text):
    """Is an amount in dollars, where money is in pesos?"""
    from .. import region
    return region.currency() == "MXN" and any(
        m["us1"] or m["us2"] for m in MARKED.finditer(plain(text or "")))


# ── periods ─────────────────────────────────────────────────────────────────

PERIODS = (
    ("day", re.compile(r"\b(?:(?:al|por|cada)\s+dia|diari[oa]s?|diariamente"
                       r"|tod[oa]s\s+l[oa]s\s+dias)\b")),
    ("week", re.compile(r"\b(?:a\s+la\s+semana|(?:por|cada)\s+semana|semanal(?:es"
                        r"|mente)?|tod[oa]s\s+las\s+semanas)\b")),
    ("fortnight", re.compile(r"\b(?:a\s+la\s+quincena|(?:por|cada)\s+quincena"
                             r"|quincenal(?:es|mente)?|cada\s+(?:15|quince)\s+dias)\b")),
    ("month", re.compile(r"\b(?:al\s+mes|(?:por|cada)\s+mes|mensual(?:es|mente)?"
                         r"|tod[oa]s\s+los\s+meses)\b")),
)
_YEAR = re.compile(r"\b(?:al\s+ano|por\s+ano|cada\s+ano|anual(?:es)?)\b")


def period(f):
    return next((name for name, p in PERIODS if p.search(f)), None)


# ── a purchase, or a budget set in one sentence ─────────────────────────────

_ABOUT = r"(?:(?:como|casi|unos|unas|alrededor\s+de|mas\s+de|menos\s+de|solo|nomas|en)\s+)*"
_ASKING = re.compile(
    r"^\W*(?:y\s+)?(?:cuant[oa]s?|que|cual|donde|cuando|como|en\s+que|sabes|puedo|debo"
    r"|me\s+alcanza)\b|\bcuanto\s+(?:he|llevo|gaste|gastamos|me\s+queda|puedo)\b"
    r"|\?\s*$")
_OWN = re.compile(
    r"(?:(?:^|[.!?;,:]\s*|\b(?:yo|ya|hoy|ayer|antier|anoche|tambien|apenas|nomas|solo|y|total"
    r"|manana|tarde|noche|semana|mes|lunes|martes|miercoles|jueves|viernes|sabado|domingo)\s+)"
    r"(?:(?:me|nos|le|les|lo|la|los|las|se)\s+){0,2}"
    r"(?P<verb>gaste|pague|compre|gastamos|pagamos|compramos)"
    r"|\b(?:he|hemos)\s+(?P<verb2>gastado|pagado|comprado)"
    r"|\bacab(?:o|amos)\s+de\s+(?P<verb3>gastar|pagar|comprar))\b")
# The accent makes it one's own and past, wherever it stands.
_OWN_ACCENT = re.compile(r"\b(?P<verb>gasté|pagué|compré)\b", re.I)
_COST = re.compile(
    r"\b(?:(?:me|nos)\s+)?(?:(?<!\bel\s)(?<!\bun\s)(?<!\bsu\s)(?P<verb>costo|costaron)"
    r"|(?P<verb2>sali(?:o|eron)\s+en|cobraron))\b")
_NOT_MINE = re.compile(r"\bno\s+(?:(?:me|nos|le|les|lo|la|los|las|se)\s+){0,2}$")
_NOT_MONEY = re.compile(
    r"\bpag(?:ue|amos|ado|ar)\s+(?:(?:muy\s+)?(?:car[oa]|las\s+consecuencias|el\s+precio"
    r"|los\s+platos|con\s+la\s+misma\s+moneda|justos))\b"
    r"|\bcompr(?:e|amos|ado|ar)\s+(?:tiempo|la\s+idea|el\s+cuento)\b"
    r"|\bcosto\s+(?:mucho\s+)?(?:trabajo|esfuerzo|la\s+vida|caro|un\s+ojo|tiempo)\b")
# "Gasté 200 en el súper": a number alone is money right after the verb, and
# not in "pagué 3 de los 5 recibos".
_BARE = re.compile(
    rf"(?:gast|pag|cost|sali|cobr)[a-z]*\s+{_ABOUT}(?P<a>(?!un\b|una\b|uno\b){NUM})"
    r"(?=\s*(?:$|[.,;!?]|(?:en|por|para|hoy|ayer|anoche|cada|total|con|al|del|y|el|la)\b"
    r"|de(?!\s+(?:los|las|ellos|mis)\b)\b|de\s+(?:los|las)\s+(?!\d)[a-z]+\s*(?:$|[.,;])))")
# "Pagué el internet 599": said of something people pay for, with the number last.
_LAST = re.compile(
    rf"pag[a-z]*\s+(?:(?:el|la|los|las|mi|mis)\s+)?(?:ITEM)\s+{_ABOUT}(?P<a>{NUM})"
    r"\s*(?:$|[.,;!])".replace("(?:ITEM)", "[a-z]+(?:\\s+[a-z]+)?"))
# "200 en comida y 300 en gasolina": the second number is money as well.
_ANOTHER = re.compile(rf"\b(?:y|mas|,)\s+(?!un\b|una\b|uno\b){NUM}\s+(?:en|de|por|para)\s")

_STOP = (r"(?=\s*(?:$|[.,;!?]|\b(?:en|por|para|hoy|ayer|antier|anoche|con|al|del|cada|este"
         r"|esta|que|y|a\s+la)\b|\$|\d|(?:" + _W + r")\b))")
_THE = r"(?:(?:el|la|los|las|un|una|unos|unas|mi|mis)\s+)"
_IN = rx(r"\ben\s+(?P<art>(?:el|la|los|las|mi|un|una)\s+)?(?P<x>(?!total\b)[a-z][\w'&. -]{1,28}?)"
         r"(?=\s*(?:$|[,;!?]|\.(?:\s|$)|\b(?:por|para|hoy|ayer|antier|anoche|con|de\s+la\s+manana"
         r"|cada|este|esta|que|y|en)\b|\$|\d))")
_OF = rx(rf"\b(?:del?|por|para)\s+{_THE}?(?P<x>(?!pesos)[a-z][\w' -]{{1,28}}?){_STOP}")
_THING = rx(rf"(?:compr[a-z]+|pag[a-z]+)\s+{_THE}?(?P<x>[a-z][\w' -]{{1,28}}?)"
            rf"(?:\s+de(?=\s*(?:\$|\d))|{_STOP})")
_COST_WHAT = rx(rf"\b{_THE}(?P<x>[a-z][\w' -]{{1,28}}?)\s+(?:(?:me|nos)\s+)?"
                r"(?:costo|costaron|salio|salieron)\b")
_COST_AFTER = rx(rf"^\s*(?:pesos?|varos?)?\s*{_THE}(?P<x>[a-z][\w' -]{{1,28}}?){_STOP}")

# What people budget for. "En la renta" is one of these; "en el Oxxo" is a place.
ITEM = re.compile(
    r"\b(desayunos?|comidas?|almuerzos?|cenas?|cafe|despensa|mandado|super|antojitos"
    r"|botanas?|bebidas|transporte|pasajes?|camion|metro|taxis?|uber|renta|hipoteca|hotel"
    r"|hospedaje|vuelos?|boletos?|avion|luz|agua|gas|internet|telefono|celular|servicios"
    r"|seguro|medicos?|medicinas?|salud|diversion|entretenimiento|salidas|ropa|casa|hogar"
    r"|mascotas?|coche|carro|gasolina|escuela|colegiaturas?|utiles|regalos?|alimentos"
    r"|gimnasio|limpieza)\b")
_PLACE = {"super", "metro"}


def _name(text):
    """An envelope or a thing bought, as kept: lowercase, no article."""
    x = " ".join((text or "").split()).strip(" .,'").lower()
    return re.sub(r"^(?:(?:el|la|los|las|un|una|unos|unas|mi|mis)\s+)+", "", x)


def singular(name):
    """"tacos" and "taco" are one envelope. ⚠️ ONLY THE EASY PLURALS: "luces"
    and "camiones" stay, because a name spelled wrong is worse."""
    words = name.split()
    if not words:
        return name
    w = words[-1]
    if len(w) >= 5 and re.search(r"[aeo]s$", w) and not re.search(
            r"(?:[nrldzc]es)$", plain(w)):
        w = w[:-1]
    return " ".join(words[:-1] + [w])


def same(a, b):
    """Is this the same envelope? With or without its accent."""
    return plain(singular(_name(a))) == plain(singular(_name(b)))


_BUDGET = re.compile(r"\bpresupuesto\b")
_SET = re.compile(
    r"\b(?:pon|haz|crea|arma|fija|abre|dame|establece|quiero|necesito|hagamos|pongamos"
    r"|sube|baja|cambia|deja|poner|hacer|crear)(?:me|le|l[oa])?\b[^.?!]{0,40}?\bpresupuesto\b"
    r"|\bpresupuesto\b[^.?!]{0,40}?(?:\b(?:de|es|sea|a|en|son)\b|:)")
# "El presupuesto de la película fue de 200 millones" sets nothing.
_STORY = re.compile(r"\bpresupuesto\b.*\b(?:fue|era|tuvo|millon(?:es)?)\b")
_AFTER_NAME = (r"(?=\s*(?:$|[.,;:]|\b(?:de|es|sea|a|al|en|por|cada|semanal|mensual|quincenal"
               r"|diario|son|con|que)\b|\$|\d|(?:" + _W + r")\b))")
_BUDGET_NAMES = [rx(p) for p in (
    rf"\bpara\s+{_THE}?(?P<x>[a-z][\w' -]{{1,24}}?){_AFTER_NAME}",
    rf"\bpresupuesto\s+(?:(?:mensual|semanal|quincenal|nuevo)\s+)?(?:de(?:l)?|en)\s+{_THE}?"
    rf"(?P<x>[a-z][\w' -]{{1,24}}?){_AFTER_NAME}",
    rf"\b(?:al|del)\s+(?P<x>[a-z][\w' -]{{1,24}}?){_AFTER_NAME}",
)]
_NO_NAME = re.compile(
    rf"^(?:{_W}|mes|semana|quincena|dia|pesos?|esto|eso|mi|nosotros|hoy|manana|mas|menos"
    r"|el|la|todo|total)\b")


def _budget_name(text):
    for shape in _BUDGET_NAMES:
        for m in shape.finditer(text):
            name = _name(m["x"])
            if name and not _NO_NAME.match(plain(name)):
                return singular(name)
    return None


def _amounts(f):
    out = [(m.start(), m.end(), _value(m)) for m in MARKED.finditer(f)]
    return [a for a in out if a[2] is not None]


def hears(text):
    """As `accountant.hears_money`, with "why" the name of a line to say.

    None when it is no instruction; False when it is a question about money, so
    that no other pattern makes an entry of it.
    """
    t = tidy(text)
    f = plain(t)
    if not f:
        return None
    if _ASKING.search(re.sub(r"^[¿¡\s]+", "", f)):
        return False

    if _BUDGET.search(f) and _SET.search(f) and not _STORY.search(f):
        got = _amounts(f)
        if not got:
            for m in re.finditer(rf"\b(?!un\b|una\b|uno\b){NUM}(?!\s*(?:personas|dias"
                                 r"|semanas|meses|anos|%))", f):
                if cents(m[0]) is not None:
                    got = [(m.start(), m.end(), cents(m[0]))]
                    break
        name, per = _budget_name(t), period(f)
        def ask(line):
            return {"verb": "unclear", "why": line, "kind": "budget"}
        if not got:
            return ask("money.need.amount")
        if foreign(t):
            return ask("money.need.in_pesos")
        if not name:
            return ask("money.need.for")
        if per == "day" or _YEAR.search(f):
            return ask("money.need.period")
        return {"verb": "budget", "name": name, "cents": got[0][2],
                "period": per or "month"}

    verbs = [m for m in (*_OWN.finditer(f), *_OWN_ACCENT.finditer(t),
                         *_COST.finditer(f))
             if not _NOT_MINE.search(f[:m.end()].rsplit(" ", 1)[0] + " ")]
    if not verbs:
        return None

    def at(m):
        g = m.groupdict()
        return next(m.start(k) for k in ("verb", "verb2", "verb3") if g.get(k))

    start = min(at(m) for m in verbs)
    word = f[start:].split()[0]
    got = [a for a in _amounts(f) if a[0] > start]
    bare = _BARE.match(f, start) or _LAST.match(f, start)
    if bare and cents(bare["a"]) is not None and not any(
            a < bare.end("a") and b > bare.start("a") for a, b, _ in got):
        got.insert(0, (bare.start("a"), bare.end("a"), cents(bare["a"])))
    if not got:
        # "Gasté toda la mañana" is time; "compré leche" and "pagué la luz"
        # cost something.
        if _NOT_MONEY.search(f) or word.startswith("gast") or word.startswith("sali"):
            return None
        return {"verb": "unclear", "why": "money.need.how_much", "kind": "spend"}
    if foreign(t):
        return {"verb": "unclear", "why": "money.need.in_pesos", "kind": "spend"}
    # ⚠️ ONE ENTRY A MESSAGE. "200 de comida y 300 de gasolina" recorded as 200
    # would lose the rest without a word.
    if len(got) > 1 or _ANOTHER.search(f, got[0][1]):
        return {"verb": "unclear", "why": "money.need.one_by_one", "kind": "spend"}

    a, b, value = got[0]
    merchant = item = None
    for m in _IN.finditer(t, start):
        x = m["x"].strip(" .")
        if plain(x).split()[0] in _SMALL or number(x):
            continue
        kind = ITEM.match(plain(x))
        if x[:1].isupper() or (m["art"] and (not kind or kind[1] in _PLACE)):
            merchant = merchant or ((m["art"] or "") + x)
        else:
            item = item or _name(x)
    if word.startswith(("cost", "sali")) and not item:
        m = _COST_AFTER.search(t[b:]) or _COST_WHAT.search(t)
        item = _name(m["x"]) if m else None
    if not item:
        m = _OF.search(t, b)
        if m and not _NO_NAME.match(plain(m["x"])):
            item = _name(m["x"])
    if not item and word.startswith(("compr", "pag")):
        m = _THING.match(t, start)
        x = _name(m["x"]) if m else ""
        if x and not number(x) and not re.match(r"(?:en|por|como|casi|mas)\b", plain(x)):
            item = x
    return {"verb": "spend", "cents": value, "merchant": merchant, "item": item}


ASKS = re.compile(
    r"\b(?:presupuestos?|gast(?:e|o|os|ado|amos|ar|ando)|me\s+queda(?:n)?|cuanto\s+(?:dinero|llevo"
    r"|debo)|(?:me|nos)\s+alcanza|mi\s+(?:dinero|lana)|recibos?|pagos?|deudas?|las\s+cuentas"
    r"|ofertas?|descuentos?|en\s+rebaja|rebajas|mas\s+barat[oa]s?|precio\s+de|lista\s+de"
    r"(?:l\s+super|\s+compras)|cupon(?:es)?|quincena|me\s+pase)\b")

# ── a budget told in pieces ─────────────────────────────────────────────────

_MEALS = re.compile(r"(?:desayuno|comida|almuerzo|cena)s?$")
_HEADING = {"comidas", "alimentos", "casa", "servicios"}
_N = rf"(?:\d{{1,3}}|{_W})"
_RANGE = re.compile(
    rf"\b(?:de|desde|entre)\s+\$?\s*(?:{NUM}|cero)\s*(?:{_PESOS}\s*)?(?:a|hasta|y)\s+"
    rf"\$?\s*(?P<top>{NUM})|\bhasta\s+\$?\s*(?P<top2>{NUM})(?!\s*(?:personas|dias|meses))")
_PER_PERSON = re.compile(r"\b(?:(?:por|cada)\s+persona|por\s+cabeza|cada\s+(?:uno|quien)"
                         r"|por\s+cada\s+uno)\b|\bc/u\b")
_PEOPLE = re.compile(
    rf"\b(?P<n>{_N})\s+(?:personas?|adultos?)\b|\bsomos\s+(?P<n2>{_N})\b"
    rf"|\bnosotros\s+(?P<n3>{_N})\b"
    r"|\bmi\s+(?:esposa|esposo|marido|pareja|novia|novio|mujer)\s+y\s+(?P<two>yo|para\s+mi)\b")
_SPAN_UNIT = {"dia": 1, "semana": 7, "quincena": 15, "mes": 30, "ano": 365}
_SPAN = re.compile(
    rf"\b(?:por|durante|para|de|dure|cubra|son|cubrir)\s+(?P<n>{_N})\s+"
    r"(?P<u>dia|semana|quincena|mes|ano)(?:s|es)?\b")
_BARE_IN = re.compile(
    rf"\b(?!un\b|una\b|uno\b){NUM}(?=\s*(?:$|[.,;]|(?:por|al|a\s+la|cada|diari[oa]s?|mensual(?:es)?"
    r"|semanal(?:es)?|quincenal(?:es)?|para)\b))")
_CLAUSES = re.compile(
    r"(?<=[.;\n])\s+|,\s*(?=(?:y\s+)?(?:(?:para|el|la|los|las|de|en)\s+)*(?:ITEM))"
    r"|\s+y\s+(?=(?:(?:para|el|la|los|las|de|en)\s+)*(?:ITEM))".replace(
        "ITEM", ITEM.pattern[3:-3].replace("(", "", 1)))
_WANTS = re.compile(
    r"\b(?:ayudame|ayudanos|ayudas|quiero|quisiera|hagamos|armemos|puedes|necesito|vamos\s+a"
    r"|me\s+gustaria|haz|arma|crea|planea|prepara)(?:me|nos)?\b[^.?!]{0,40}?\bpresupuesto\b")
_CALLED = re.compile(r"\b(?:a|en|para|por)\s+((?:[A-ZÁÉÍÓÚÑ][\wáéíóúüñ]+)"
                     r"(?:\s+(?:de\s+)?[A-ZÁÉÍÓÚÑ][\wáéíóúüñ]+){0,2})")


# What a message about how many and how long is made of.
SIZE_WORDS = re.compile(
    rf"\b(?:{_N}|personas?|adultos?|somos|seriamos|seremos|nosotros|mi|espos[oa]|marido"
    r"|pareja|novi[oa]|mujer|y|yo|para|por|durante|de|dure|cubra|que|es|son|seria|serian"
    r"|dias?|semanas?|quincenas?|mes(?:es)?|anos?|el|la|los|las|en|total|solo|nomas)\b")


def people(text):
    m = _PEOPLE.search(plain(text or ""))
    if not m:
        return None
    if m["two"]:
        return 2
    n = number(m["n"] or m["n2"] or m["n3"])
    return int(n) if n else None


def span_days(text):
    m = _SPAN.search(plain(text or ""))
    n = number(m["n"]) if m else None
    return int(n * _SPAN_UNIT[m["u"]]) if n else None


def _figure(clause):
    """(cents, was it the top of a range)."""
    r = _RANGE.search(clause)
    if r:
        return cents(r["top"] or r["top2"]), True
    got = _amounts(clause)
    if got:
        return got[0][2], False
    m = _BARE_IN.search(clause)
    return (cents(m[0]) if m else None), False


def items(text):
    """As `budget_intake.items_in`."""
    t = tidy(text)
    f, out, at = plain(t), [], 0
    cuts = [(m.start(), m.end()) for m in _CLAUSES.finditer(f)] + [(len(f), len(f))]
    for a, b in cuts:
        clause, said, at = f[at:a], t[at:a], b
        found = list(ITEM.finditer(clause))
        if not found:
            continue
        meals = [m for m in found if _MEALS.match(m[1])]
        real = [m for m in found if m[1] not in _HEADING]
        m = (meals or real or found)[0]
        value, ranged = _figure(clause)
        out.append({"name": singular(said[m.start():m.end()].lower()), "cents": value,
                    "per_person": bool(_PER_PERSON.search(clause)),
                    "period": period(clause), "ranged": ranged, "said": said[:120],
                    "heading": m[1] in _HEADING or (m[1] == "comida" and value is None)})
    if any(not i["heading"] for i in out):
        out = [i for i in out if not i["heading"]]
    best = {}
    for it in out:
        it.pop("heading")
        prev = best.get(it["name"])
        if prev is None or (prev["cents"] is None and it["cents"] is not None):
            best[it["name"]] = it
    return list(best.values())


def looks_like_budget(text):
    """As `budget_intake.looks_like_budget`: from its shape."""
    f = plain(tidy(text))
    got = hears(text)
    # A purchase is not a budget, and one envelope with its amount is set
    # outright.
    if got and (got.get("kind", got["verb"]) == "spend" or got["verb"] == "budget"):
        return False
    found = items(text)
    # "Crea un presupuesto de 500" lacks only what it is for.
    if got and got.get("why") == "money.need.for" and not found:
        return False
    if _WANTS.search(f):
        return True
    figures = len(_amounts(f)) + bool(_RANGE.search(f)) or sum(
        i["cents"] is not None for i in found)
    signals = sum((len(found) >= 2, figures >= 2, bool(people(text)),
                   bool(span_days(text)), bool(_BUDGET.search(f))))
    return signals >= 2 and any(i["cents"] is not None for i in found)


def label(text):
    m = _CALLED.search(tidy(text))
    return m[1] if m else None


def amount(text):
    """The amount in a short answer: "100 pesos al día", "unos 200"."""
    f = plain(tidy(text))
    value, _ = _figure(f)
    if value is None:
        m = re.search(rf"\b{NUM}\b", f)
        value = cents(m[0]) if m else None
    return value


def count(text):
    """The number in a short answer: "dos", "somos 3"."""
    m = re.search(rf"\b{_N}\b", plain(tidy(text)))
    n = number(m[0]) if m else None
    return int(n) if n else None


def length(text):
    """"tres meses", "un mes": days, or None."""
    return span_days("por " + re.sub(r"^\W*(?:por|durante|como|unos|unas)\s+", "",
                                     plain(tidy(text))))
