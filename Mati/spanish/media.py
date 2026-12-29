"""
Music, radio, podcasts and films, asked for in Spanish.

`media.hears` asks here first when the language is Spanish. What comes back is
what the English patterns return, so everything after it is shared.

⚠️ "PON" IS NOT "PLAY". People also "ponen" the table, the washing, an example
and a reminder. So it starts something only when what follows is media: a
word for it ("una película", "la radio"), a kind of music ("cumbias"), "algo
de…", or a name written as a name. ⚠️ A MISS COSTS ONE SENTENCE; SOUND NOBODY
ASKED FOR COSTS THE ROOM.

⚠️ EVERY COMMAND STARTS THE MESSAGE. A verb found anywhere would make "anoche
puse música y me dormí" an order.
"""

from __future__ import annotations

import re

from . import POLITE, plain, tidy

# ── words ───────────────────────────────────────────────────────────────────

_KINDS = (
    ("film", r"peliculas?|pelis?|filmes?|films?|largometrajes?|videos?|documentales|documental"
             r"|caricaturas?|cortometrajes?|cortos|noticieros?|cine|clips?|westerns?|movies?"),
    ("podcast", r"podcasts?|episodios?|capitulos?|audiolibros?"),
    ("radio", r"radio|estacion(?:es)?|emisoras?|radioemisoras?|radiodifusoras?|en\s+vivo"),
    ("track", r"musica|musiquita|cancion(?:es)?|cancioncitas?|rolas?|rolitas?|album(?:es)?"
              r"|discos?|melodias?|artistas?"),
)
_KIND = {k: re.compile(rf"\b(?:{p})\b") for k, p in _KINDS}
_ANY_KIND = "|".join(p for _, p in _KINDS)
_FEATURE = re.compile(r"\b(?:peliculas?|pelis?|filmes?|films?|largometrajes?|cine|movies?)\b")
_DOCUMENTARY = re.compile(r"\bdocumental(?:es)?\b")

# What it is called, and the tag stations carry in the directory.
_TAGS = {
    r"(?:musica\s+)?clasica": "classical", r"(?:musica\s+)?electronica": "electronic",
    r"noticias": "news", r"deportes": "sports",
    r"rancheras?": "ranchera", r"nortenas?|nortenos?": "norteña", r"banda": "banda",
    r"cumbias?": "cumbia", r"salsas?": "salsa", r"bachatas?": "bachata",
    r"merengues?": "merengue", r"regg?a?eton|regueton": "reggaeton",
    r"boleros?": "bolero", r"mariachis?": "mariachi", r"corridos?(?:\s+tumbados)?": "corridos",
    r"baladas?": "baladas", r"trova": "trova", r"grupera": "grupera",
    r"huapangos?": "huapango", r"son(?:es)?\s+jarochos?": "son jarocho",
    r"tangos?": "tango", r"flamenco": "flamenco", r"rock\s+en\s+espanol": "rock en español",
    r"(?:musica\s+)?mexicana|regional\s+mexican[oa]": "mexican",
    r"(?:musica\s+)?romantica": "romantica", r"(?:musica\s+)?infantil|para\s+ninos": "kids",
    r"(?:musica\s+)?disco": "disco", r"opera": "opera", r"barroca|barroco": "baroque",
    r"(?:musica\s+)?(?:ambiental|relajante|tranquila)"
    r"|para\s+(?:dormir|relajar(?:me|nos|se)?|meditar|estudiar|concentrar(?:me|nos|se)?)":
        "ambient",
    **{w: w for w in ("jazz", "rock", "pop", "blues", "reggae", "metal", "techno", "house",
                      "folk", "country", "rap", "soul", "funk", "punk")},
    r"lo-?\s?fi": "lofi", r"hip[- ]?hop": "hip hop", r"bossa(?:\s?nova)?": "bossa",
}
_TAG = [(re.compile(rf"(?:{p})\b(?P<rest>.*)"), tag) for p, tag in
        sorted(_TAGS.items(), key=lambda x: -len(x[0]))]
_ANY_TAG = "|".join(_TAGS)

# Collections of old films, by the names `archive_org` has for them.
_SHELVES = [(re.compile(rf"\b(?:{p})\b"), shelf) for p, shelf in (
    (r"caricaturas?", "cartoons"), (r"cortos|cortometrajes?", "shorts"),
    (r"(?:de\s+)?cine\s+negro", "noir"), (r"mud[oa]s?", "silent"),
    (r"noticieros?", "newsreels"), (r"(?:de\s+)?vaqueros|westerns?|del\s+oeste", "westerns"),
    (r"(?:de\s+)?(?:ciencia\s+ficcion|terror|horror)", "scifi"),
    (r"(?:de\s+la\s+)?nasa", "nasa"), (r"(?:del?\s+)?espaci(?:o|ales?)", "space"),
    (r"educativ[oa]s?", "educational"), (r"(?:de\s+)?computadoras", "computers"))]
_OLD = re.compile(r"^(?:(?:muy\s+)?(?:viej|antigu|clasic)[oa]s?|gratis|de\s+dominio\s+publico"
                  r"|de\s+archivo|de\s+antes|de\s+epoca)$")

# ── the shape of a request ──────────────────────────────────────────────────

_LEAD = (rf"^[\W_]*(?:(?:oye|oiga|a\s+ver|bueno|ok(?:ay)?|ahora|ahorita|ya|mejor|mati|entonces"
         rf"|hola|{POLITE})\b[\s,.!]*)*")
_TAIL = rf"(?:[\s,]+(?:{POLITE}|ya|ahora|mati|un\s+rato|un\s+ratito))*[\s.!?]*$"

_PUT = (r"(?:pon(?:me|nos|le|te)?|toca(?:me|nos|te)?|reproduce(?:me)?|sintoniza(?:me)?"
        r"|prende(?:me|le)?|enciende(?:me)?|echa(?:te|me)|busca(?:me|nos)?)")
_ASK = (r"(?:(?:me|nos)\s+)?(?:puedes|podrias|puede|pudieras|quieres|vas\s+a)\s+"
        r"(?:poner|tocar|reproducir|sintonizar|prender|encender|buscar)(?:me|nos)?"
        r"|(?:me|nos)\s+pones|pones(?=\s+(?:musica|la\s+radio|el\s+radio|una))")
_WANT = (r"(?:(?:yo\s+)?(?:quiero|queremos|quisiera|quisieramos)|(?:me|nos)\s+gustaria"
         r"|tengo\s+ganas\s+de|se\s+me\s+antoja|vamos\s+a|dejame|dejanos)\s+(?:que\s+(?:me\s+|nos\s+)?"
         r"(?P<that>pongas|toques|reproduzcas)|(?P<do>oir|escuchar|ver|poner))"
         r"|(?P<lets>escuchemos|oigamos|veamos|pongamos)")
_REQUEST = re.compile(rf"{_LEAD}(?:(?P<put>{_PUT})|(?P<ask>{_ASK})|(?P<want>{_WANT}))\b\s*")

# What is put, played or looked for without being media.
_NOT_MEDIA = re.compile(
    r"\b(?:recordatorios?|alarmas?|temporizador|presupuestos?|proyectos?|citas?|notas?|tareas?"
    r"|calendario|agenda|ejemplos?|atencion|lista\s+de(?!\s+reproduccion))\b")
# "Quiero ver una película con mi mamá el sábado" is a plan, not an order.
_PLAN = re.compile(
    r"\b(?:manana|pasado\s+manana|(?:el|este|la|esta)\s+(?:proxim[oa]\s+)?(?:lunes|martes"
    r"|miercoles|jueves|viernes|sabado|domingo|fin\s+de\s+semana|semana)|luego|despues|al\s+rato"
    r"|cuando|algun\s+dia|al\s+cine|en\s+el\s+cine|pero|porque|si\s+(?:me|puedo|tengo|hay)"
    r"|con\s+(?:mis?|el|la|los|las|un|una)\s+(?!musica|cancion)[a-z]+)\b")
_PLACE_AFTER = re.compile(r"\s+(?:en|sobre|a)\s+(?:el|la|los|las|mi|tu|su|una?)\s+"
                          r"(?!radio\b|musica\b|fondo\b|principio\b)[a-z]+")

# "Pon Puebla en vez de Oaxaca" is about a text.
_EDITS = re.compile(r"\b(?:en\s+(?:vez|lugar)\s+de|al\s+(?:principio|final|inicio)|con\s+mayuscula"
                    r"|entre\s+comillas|en\s+(?:negritas|cursivas))\b")

_EDGE = re.compile(
    rf"(?:algo|algun[oa]?s?|un|una|unos|unas|el|la|los|las|lo|de|del|a|al|que\s+sea|mi|mis|me|otr[oa]s?"
    rf"|poco|poquit[oa]|tantit[oa]|mas|buen[oa]?s?|alguna|cualquier|llamad[oa]s?|que\s+se\s+llama"
    rf"|titulad[oa]|favorit[oa]s?|{_ANY_KIND})\b[\s,:]*")
_END = re.compile(
    rf"[\s,]*\b(?:{POLITE}|ahora(?:\s+mismo)?|ahorita|ya|un\s+rato|un\s+ratito|de\s+fondo|mati"
    r"|(?:en|por)\s+(?:el|la)\s+radio|en\s+vivo|de\s+nuevo|otra\s+vez)[\s.!?]*$")
_ABOUT = re.compile(r"\b(?:sobre|acerca\s+de|que\s+hable[n]?\s+de)\s+(?=\S)")
_FROM_START = re.compile(
    r"[\s,]*\b(?:otra\s+vez\s+|de\s+nuevo\s+)?(?:desde\s+(?:el|su)\s+(?:principio|inicio|comienzo)"
    r"|desde\s+cero|de\s+principio\s+a\s+fin)\b")
RESTART = re.compile(
    rf"{_LEAD}(?:(?:pon|reproduce|empieza|toca)(?:l[ao])?\s+)?(?:otra\s+vez\s+|de\s+nuevo\s+)?"
    rf"desde\s+(?:el\s+(?:principio|inicio|comienzo)|cero){_TAIL}")

_FILES = r"(?:carpetas?|archivos|disco(?:\s+duro)?|compu(?:tadora)?|mac|usb)"
_MINE_STRONG = re.compile(rf"\s*\b(?:que\s+(?:tengo|esta)\s+)?(?:de|en)\s+mis?\s+{_FILES}"
                          r"(?:\s+de\s+(?:archivos|medios|musica|videos))?\b")
_MINE_SOFT = re.compile(rf"\bmis?\s+(?:propi[oa]s?\s+)?(?:{_ANY_KIND})\b")


def _strip(text):
    """The name in a request: no article, kind or courtesy at its edges.

    ⚠️ A CAPITAL IS PART OF A NAME, so "Los Ángeles Azules" keeps its "Los"
    and "Radio Fórmula" its "Radio".
    """
    t = text.strip(" .,;:!?¡¿\"“”'")
    while True:
        m = _END.search(plain(t))
        if not m or not m[0].strip():
            break
        t = t[:m.start()]
    while t:
        m = _EDGE.match(plain(t))
        if not m or not m[0] or (t[:1].isupper() and t[m.end():]):
            break
        t = t[m.end():]
    if re.fullmatch(rf"(?:{_ANY_KIND})", plain(t)):
        return ""
    return t.strip(" .,;:!?¡¿\"“”'")


def _tag(subject):
    """(tag, all of it is the genre) for "cumbias" or "jazz suave"."""
    f = plain(subject)
    for pat, tag in _TAG:
        m = pat.match(f)
        if m:
            rest = m["rest"].strip()
            if not rest or re.match(r"(?:suave|tranquil|viej|clasic|modern|instrumental|de\s+los"
                                    r"|mexican|colombian|para|romantic|latin|movid|alegre)", rest):
                return tag
    return None


def _names(obj):
    """Is this written as a name? "Café Tacvba", "a Luis Miguel"."""
    o = re.sub(r"^(?:a|al|algo\s+de|de|el|la|los|las)\s+", "", obj)
    return bool(re.match(r"[A-ZÁÉÍÓÚÑ0-9][\w'.&áéíóúüñÁÉÍÓÚÑ-]*", o)) and len(obj.split()) <= 8


def _play(t, f):
    m = _REQUEST.match(f)
    if not m:
        return None
    seeing = bool(m["want"] and (m["do"] == "ver" or m["lets"] == "veamos"))
    seeking = bool(re.match(r"busca", m["put"] or "") or "buscar" in (m["ask"] or ""))
    obj, o = t[m.end():], f[m.end():]
    restart = bool(_FROM_START.search(o))
    if restart:
        cut = _FROM_START.search(o)
        obj, o = obj[:cut.start()] + obj[cut.end():], o[:cut.start()] + o[cut.end():]
    if not o.strip(" .!?") or _NOT_MEDIA.search(o):
        return None
    if m["want"] and (_PLAN.search(o) or _PLACE_AFTER.search(o)):
        return None
    if seeking and not re.match(rf"(?:un[ao]?s?\s+|el\s+|l[ao]s?\s+|algun\w*\s+)?(?:{_ANY_KIND})\b", o):
        return None

    base = {"verb": "play", "restart": restart, "feature": None, "documentary": None,
            "genre": None}
    hits = sorted((k.start(), name) for name, p in _KIND.items() for k in [p.search(o)] if k)
    # The kind stands near the verb: "un poco de música", not "la mesa para la
    # película".
    near = " ".join(o.split()[:4])
    hits = hits if any(p.search(near) for p in _KIND.values()) else []
    kind = hits[0][1] if hits else None

    if _MINE_STRONG.search(o) and (kind or not seeking):
        cut = _MINE_STRONG.search(o)
        want = _strip(obj[:cut.start()] + obj[cut.end():])
        if kind or want:
            return dict(base, kind="local", what=want, mine="strong", mine_what=want,
                        mine_kind=_mine_kind(kind, seeing))

    about = _ABOUT.search(o)
    # After "sobre", a word for media is the topic: "un podcast sobre películas".
    name = (re.sub(r"^(?:el|la|los|las|un|una)\s+(?=[a-z])", "",
                   obj[about.end():].strip(" .,;:!?¡¿"))
            if about and kind else _strip(obj))
    tag = _tag(name) if kind in (None, "radio", "track") else None
    some = re.match(r"(?:algo|un\s+poco|un\s+poquito|una|un\s+disco|lo\s+mejor|lo\s+nuevo)\s+de\s+\S", o)
    if kind is None:
        if seeing or seeking:
            return None
        # ⚠️ NO KIND WAS SAID, so something else has to show this is media.
        if tag:
            if _PLACE_AFTER.search(o):
                return None
        elif _EDITS.search(o) or not ((some and _names(obj[some.end() - 1:])) or _names(obj)
                  or re.match(r"(?:reproduce|sintoniza)", m["put"] or "")):
            return None
        elif _PLACE_AFTER.search(o) and not re.match(r"(?:reproduce|sintoniza)", m["put"] or ""):
            return None
        if some and not tag:
            name = _strip(obj[some.end() - 1:])
    elif re.match(r"prende|enciende", m["put"] or "") and kind not in ("radio", "track"):
        return None

    if tag:
        # The station directory is searched by its own tag, and the person is
        # answered in their own words.
        return dict(base, kind="radio" if kind != "track" else kind, what=name, genre=tag,
                    said=re.sub(r"^para\s+", "", name))
    out = dict(base, kind=kind, what=name)
    if kind == "track" and not name:
        out["kind"] = "radio"
    if kind == "film":
        out["feature"] = bool(_FEATURE.search(o))
        out["documentary"] = bool(_DOCUMENTARY.search(o))
        if not about:
            out["what"] = _shelf(name, o)
    soft = _MINE_SOFT.search(o)
    if soft and not re.search(r"\bfavorit", o):
        out.update(mine="soft", mine_what=name, mine_kind=_mine_kind(kind, seeing))
    elif not out["what"]:
        if kind == "film" and not out["documentary"]:
            out["folder"] = "video"
        elif kind == "track" and not _KIND["radio"].search(o):
            out["folder"] = "sound"
    return out


def _mine_kind(kind, seeing):
    return ("video" if kind == "film" or seeing else
            "sound" if kind in ("track", "podcast") else None)


def _shelf(name, o):
    """"caricaturas" and "películas viejas" name a collection, not a title."""
    if _OLD.match(plain(name)):
        return "old"
    # A name in capitals is a title: "La Caricatura".
    if name[:1].isupper() and not re.match(r"NASA\b", name):
        return name
    for pat, shelf in _SHELVES:
        if pat.search(o):
            f = plain(name)
            m = pat.search(f)
            rest = _strip(name[:m.start()] + name[m.end():]) if m else name
            return f"{shelf} {rest}".strip()
    return name


# ── controls, stations kept, and what a search found ────────────────────────

_THING = (r"(?:\s+(?:a\s+)?(?:l[ao]s?|el|es[ae]|est[ae]|mi)?\s*(?:musica|radio|cancion|rola|video"
          r"|pelicula|peli|estacion|podcast|episodio|audio|sonido|todo|eso|esto))")
_SOUND = r"(?:volumen|musica|radio|sonido|audio|rola|cancion|pelicula|video)"
_TO = rf"(?:\s+(?:al?|el|la)(?:\s+la)?\s+{_SOUND})?"
_AMOUNT = r"(?:\s+(?:un\s+(?:poco|poquito)|tantito|mas|bastante|mucho))*"
_ORD = {"primera": 1, "segunda": 2, "tercera": 3, "cuarta": 4, "quinta": 5}
_NUM = {w: i for i, w in enumerate(
    "uno dos tres cuatro cinco seis siete ocho nueve diez".split(), 1)} | {"una": 1}
_N = r"(?P<n>10|[1-9]|" + "|".join(_NUM) + ")"
_FAV = r"favorit[oa]s?"
_GIVEN = (r"(?:me\s+)?(?:encontraste|dijiste|diste|ofreciste|mencionaste|mostraste|pusiste)")

_PART = r"\s+(?:en|por|a)\s+la\s+(?:manana|tarde|noche)"
_WHEN = (rf"(?P<when>ayer(?:{_PART})?|anoche|hoy(?:{_PART})?|esta\s+(?:manana|tarde|noche)"
         rf"|hace\s+(?:un\s+)?rat(?:o|ito)|(?:el\s+)?(?:lunes|martes|miercoles|jueves|viernes|sabado"
         rf"|domingo)(?:\s+pasado)?(?:{_PART})?)")


def _c(body):
    return re.compile(_LEAD + body + _TAIL)


_COMMANDS = (
    ("restart", RESTART),
    ("what", _c(r"(?:(?:y\s+)?que\s+(?:esta\s+sonando|suena|se\s+oye|(?:estoy|estamos)\s+(?:oyendo"
                r"|escuchando)|pusiste|hay\s+puesto|(?:cancion|rola|estacion|musica|pelicula)\s+(?:es"
                r"(?:\s+(?:est?a|la\s+que\s+suena))?|esta\s+sonando|suena|pusiste))"
                r"|como\s+se\s+llama\s+est[ae]\s+(?:cancion|rola|estacion)|quien\s+(?:canta|toca)"
                r"(?:\s+est[ao])?)(?:\s+ahorita|\s+ahora)?")),
    ("pause", _c(rf"(?:(?:pausa|pausala|pausalo|ponle\s+pausa|haz\s+(?:una\s+)?pausa"
                 rf"|(?:pon(?:la|lo)?|deja(?:la|lo)?)\s+en\s+pausa){_THING}?"
                 rf"|pon{_THING}\s+en\s+pausa)")),
    ("resume", _c(rf"(?:(?:reanuda(?:la|lo)?|despausa(?:la|lo)?|(?:dale|ponle)\s+play"
                  rf"|quita(?:le)?\s+la\s+pausa){_THING}?"
                  rf"|(?:continua|siguele|sigue|prosigue)(?:\s+con)?{_THING}"
                  rf"|(?:continua|sigue)\s+(?:tocando|reproduciendo|sonando){_THING}?)")),
    ("stop", _c(rf"(?:(?:para|parale|deten|detenla|detenlo|quita|quitale|apaga|apagale|corta"
                rf"|calla){_THING}|para(?:la|lo|le)?(?:\s+ya)?|detente|detenla|detenlo|apagal[ao]"
                rf"|quital[ao]|silencio|callate|(?:ya\s+)?basta|alto|ya\s+estuvo|stop"
                rf"|ya\s+no\s+(?:pongas|toques|quiero(?:\s+(?:oir|escuchar))?)(?:\s+mas)?{_THING})")),
    ("louder", _c(rf"(?:(?:un\s+poco\s+|un\s+poquito\s+)?mas\s+(?:fuerte|alto|volumen)|subele"
                  rf"{_AMOUNT}{_TO}{_AMOUNT}"
                  rf"|sube(?:me)?\s+(?:el|la)\s+{_SOUND}{_AMOUNT})")),
    ("softer", _c(rf"(?:(?:un\s+poco\s+|un\s+poquito\s+)?(?:mas\s+(?:baj(?:o|ito)|qued(?:o|ito)"
                  rf"|suave|suavecito)|menos\s+volumen)|bajale{_AMOUNT}{_TO}{_AMOUNT}"
                  rf"|baja(?:me)?\s+(?:el|la)\s+{_SOUND}{_AMOUNT}"
                  rf"|(?:la|el)\s+{_SOUND}\s+esta\s+(?:muy|demasiado)\s+(?:fuerte|alt[ao]))")),
    ("setup_music", _c(r"(?:configura|prepara|lee|importa|revisa|escanea)\s+mi\s+(?:musica|biblioteca"
                       r"(?:\s+de\s+musica)?)")),
    # ⚠️ "Favorita" is a word for anything liked, so what is kept has to be
    # "this" or a station, never "mi receta".
    ("save_preset", _c(rf"(?:(?:guarda|agrega|anade|mete|deja|pon|fija|marca)(?:l[ao])?"
                       rf"(?:\s+(?:est[aeo]|(?:est?a|la)\s+(?:estacion|emisora|radio)))?"
                       rf"\s+(?:como|en|entre|a|de)\s+(?:mis?\s+|la\s+|las\s+|el\s+|los\s+)?{_FAV}"
                       rf"(?:\s+(?:numero\s+)?{_N})?"
                       rf"|guarda\s+(?:esta|la|esa)\s+(?:estacion|emisora)|hazla\s+(?:mi\s+)?{_FAV})")),
    ("preset", _c(rf"(?:(?:(?:pon|toca|sintoniza)(?:me)?|cambia(?:le)?\s+a|vete\s+a|pasa(?:te)?\s+a)"
                  rf"\s+(?:(?:mi|la|el)\s+)?(?:(?:{_FAV}|estacion|boton|numero)\s+)?(?:numero\s+)?{_N}"
                  rf"|(?:(?:mi|la)\s+)?(?:estacion\s+)?{_FAV}\s+(?:numero\s+)?"
                  rf"{_N.replace('?P<n>', '?P<m>')})")),
    ("played_when", _c(rf"(?:(?:pon(?:me|nos)?|quiero|toca)\s+)?(?:otra\s+vez\s+)?(?:(?:la|esa|aquella)"
                       rf"\s+(?:estacion|emisora|musica)|lo|la)\s+(?:de|del|que\s+(?:puse|pusiste|"
                       rf"pusimos|escuche|escuchamos|oi|oimos|sonaba|(?:estaba|estabamos|estuve)\s+"
                       rf"(?:oyendo|escuchando)|tenia(?:mos)?(?:\s+puest[ao])?))\s+{_WHEN}")),
    ("played_when", _c(rf"que\s+(?:musica\s+|estacion\s+)?(?:puse|escuche|oi|sonaba|(?:estaba|estuve"
                       rf"|estabamos)\s+(?:oyendo|escuchando))\s+{_WHEN}")),
    ("back", _c(r"(?:(?:pon(?:me)?|regresa(?:te)?|regresale|vuelve|devuelvete)\s+(?:a\s+)?(?:la|otra\s+vez"
                r"\s+la)\s+(?:(?:estacion\s+)?(?:anterior|de\s+antes|pasada))"
                r"|la\s+(?:estacion\s+)?anterior|(?:la\s+)?estacion\s+(?:anterior|de\s+antes))")),
    ("nth", _c(rf"(?:(?:pon(?:me)?|toca(?:me)?|quiero(?:\s+(?:oir|escuchar))?|regresa\s+a|vuelve\s+a)\s+"
               rf"(?:otra\s+vez\s+)?la\s+(?P<ord>{'|'.join(_ORD)})(?:\s+estacion)?(?:\s+(?:de\s+[\w\s]{{1,30}}"
               rf"?)?(?:que\s+{_GIVEN})?)?|la\s+(?P<ord2>{'|'.join(_ORD)})\s+(?:estacion|que\s+{_GIVEN}))")),
    ("listing", _c(rf"(?:(?:que|cuales)\s+estaciones\s+(?:{_GIVEN}|hay|son|tienes|quedan)"
                   rf"|(?:lista|dime|muestra)(?:me)?\s+las\s+estaciones(?:\s+que\s+{_GIVEN})?"
                   rf"|cuales\s+{_GIVEN})")),
    ("next", _c(r"(?:(?:(?:pon(?:me)?|pasa(?:le)?|cambia(?:le)?|vete)\s+(?:a\s+)?)?(?:la\s+)?(?:siguiente"
                r"|proxima)(?:\s+(?:estacion|emisora))?|(?:(?:pon(?:me)?|busca(?:me)?|quiero)\s+)?otra\s+"
                r"(?:estacion|emisora)(?:\s+(?:diferente|distinta))?|pon(?:me)?\s+(?:otra(?:\s+cosa)?|algo"
                r"\s+(?:diferente|distinto))|cambia(?:le)?\s+(?:de|la)\s+(?:estacion|emisora)"
                r"|(?:pon(?:me)?\s+)?la\s+que\s+sigue|salta(?:te)?(?:la|\s+esta))")),
    ("presets", _c(rf"(?:(?:(?:cuales\s+son|dime|lista(?:me)?|muestra(?:me)?|ensena(?:me)?|lee(?:me)?)\s+)?"
                   rf"mis\s+(?:estaciones\s+)?(?:{_FAV}|estaciones\s+guardadas)"
                   rf"|que\s+(?:estaciones\s+)?{_FAV}\s+tengo|que\s+(?:tengo|hay)\s+en\s+(?:mis\s+)?{_FAV}"
                   rf"|que\s+estaciones\s+tengo(?:\s+guardadas)?)")),
    ("playlists", _c(r"(?:[a-z]+\s+){0,3}?mis\s+(?:playlists?|listas\s+de\s+(?:reproduccion|musica))")),
    ("rate", _c(r"(?:ponle|dale|califica\w*)\s+(?:.{0,60}?\s)?(?P<stars>[1-5])\s+estrellas?(?:\s+.{0,60})?")),
    ("mine_list", _c(rf"(?:que\s+(?:hay|tengo)\s+en\s+mis?\s+(?:carpetas?|archivos)(?:\s+de\s+\w+)?"
                     r"|que\s+(?:musica|canciones|peliculas|pelis|videos)\s+tengo"
                     r"|(?:muestra(?:me)?|lista(?:me)?|ensena(?:me)?|abre)\s+mis?\s+(?:carpetas?|archivos)"
                     r"(?:\s+de\s+(?:archivos|medios|musica|videos))?)")),
    ("folders_forget", _c(r"(?:olvida|borra|quita)(?:te\s+de)?\s+(?:todas\s+)?mis\s+carpetas"
                          r"(?:\s+de\s+(?:archivos|medios))?")),
)
_FOLDER = r"mis?\s+carpetas?(?:\s+de\s+(?:archivos|medios|musica|videos|peliculas))?"
_FOLDERS = (
    ("folder_set", re.compile(rf"{_LEAD}(?:{_FOLDER}\s+(?:es|esta\s+en)|usa\s+{_FOLDER}\s+en)\s+"
                              r"(?P<path>[~/].*?)[\s.!]*$")),
    ("folder_add", re.compile(rf"{_LEAD}(?:agrega|anade|usa|incluye|mete)\s+(?P<path>[~/].*?)\s+(?:a|en|como)"
                              rf"\s+(?:{_FOLDER}|carpeta\s+de\s+(?:archivos|medios))[\s.!]*$")),
    ("folder_remove", re.compile(rf"{_LEAD}(?:quita|saca|elimina)\s+(?P<path>.+?)\s+de\s+{_FOLDER}[\s.!]*$")),
)
_SPANISH = re.compile(r"\b(?:el|la|los|las|un|una|de|del|que|mi|mis|para|con|en|por|y|se|es|su|al|lo"
                      r"|yo|hay|muy|esta|este|fue|hice|hicimos)\b")
_ENGLISH = re.compile(r"\b(?:the|my|please|to|of|this|that|it|some|by|from|what|play|watch|listen)\b")


def hears(text):
    """As `media.hears`. False when it is Spanish and asks nothing of the
    media, so that an English word in it ("un stop", "una playlist") is not
    taken for an order."""
    t = tidy(text)
    if not t:
        return None
    if len(t) <= 300:
        got = _hears(t, plain(t))
        if got:
            return got
    f = plain(t[:300])
    if len(_SPANISH.findall(f)) >= 2 and not _ENGLISH.search(f):
        return False
    return None


def _hears(t, f):
    for verb, pat in _FOLDERS:
        m = pat.match(f)
        if m:
            return {"verb": verb, "path": t[m.start("path"):m.end("path")]}
    for verb, pat in _COMMANDS:
        m = pat.match(f)
        if not m:
            continue
        g = m.groupdict()
        if verb == "preset":
            n = g["n"] or g["m"]
            return {"verb": "play", "slot": _NUM.get(n) or int(n), "kind": "radio",
                    "what": None, "genre": None}
        if verb == "save_preset":
            n = g["n"]
            return {"verb": verb, "slot": (_NUM.get(n) or int(n)) if n else None}
        if verb == "nth":
            return {"verb": verb, "n": _ORD[g["ord"] or g["ord2"]]}
        if verb == "played_when":
            return {"verb": verb, "when": t[m.start("when"):m.end("when")].lower()}
        if verb == "rate":
            return {"verb": verb, "what": "", "stars": float(g["stars"])}
        return {"verb": verb}
    return _play(t, f)


# ── the pieces other files need ─────────────────────────────────────────────

_WHEN_EN = (("ayer", "yesterday"), ("anoche", "last night"), ("hoy", "today"),
            ("esta manana", "this morning"), ("esta tarde", "this afternoon"),
            ("esta noche", "tonight"), ("hace", "earlier"), ("lunes", "monday"),
            ("martes", "tuesday"), ("miercoles", "wednesday"), ("jueves", "thursday"),
            ("viernes", "friday"), ("sabado", "saturday"), ("domingo", "sunday"),
            ("la manana", "morning"), ("la tarde", "afternoon"), ("la noche", "night"))


def when_words(said):
    """"ayer en la tarde" as `dj.what_played` reads it: "yesterday afternoon"."""
    f = plain(tidy(said))
    return " ".join(en for es, en in _WHEN_EN if re.search(rf"\b{es}\b", f)) or said


# Words that say nothing about which title is meant.
FILLER = set("el la los las lo un una unos unas de del al en con por para y mi mis cancion "
             "canciones rola musica video videos pelicula peliculas peli archivo archivos carpeta "
             "disco album algo podcast episodio programa que".split())


FILMS = re.compile(
    r"\b(?:una?|algun[ao]?|unas|otra)\s+(?:buena\s+)?(?:peli(?:cula)?s?|documental)\b"
    r"|\bpeli(?:cula)?s?\s+(?:gratis|viej|antigu|clasic|mud)|\balgo\s+(?:para|que)\s+ver\b"
    r"|\bque\s+(?:puedo|podemos)\s+ver\b|\bnoche\s+de\s+peli")
