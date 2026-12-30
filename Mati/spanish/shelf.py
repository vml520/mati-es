"""
What Mati has read, the encyclopedia, a text on the desk and a piece being
written, asked for in Spanish. For `library`, `encyclopedia`, `desk`, `drafts`.
"""

from __future__ import annotations

import re

from . import plain, rx, tidy

_BOOKS = re.compile(
    r"\bque\s+(?:libros?\s+)?(?:has|haz)\s+leido\b|\b(?:has|haz)\s+leido\b|\bque\s+(?:libros?\s+)?leiste\b"
    r"|\bleiste\s+(?:algo|algun|el\s+libro)\b|\b(?:que|cuales|cuantos)\s+(?:son\s+tus\s+)?libros\b(?!\s+(?:me|"
    r"debo|deberia|recomiend))|\btu\s+biblioteca\b|\btus\s+libros\b|\btu\s+lista\s+de\s+lectura\b"
    r"|\bque\s+(?:libro\s+)?estas\s+leyendo\b|\bque\s+(?:libros?\s+)?(?:quieres|te\s+gustaria)\s+leer\b")

THE_BOOK = re.compile(r"\b(?:el|del|al|ese|este)\s+(?:libro|texto|documento)\b")
TITLE_FILLER = {"libro", "para", "como", "sobre", "desde", "entre", "hasta"}


def books(text):
    return bool(_BOOKS.search(plain(tidy(text))))


# ── the encyclopedia ────────────────────────────────────────────────────────

_ON = r"(?:sobre|acerca\s+de|de|del)"
_LOOK = [rx(p) for p in (
    rf"\bque\s+dice\s+(?:la\s+|tu\s+)?(?:enciclopedia|wikipedia)\s+{_ON}\s+(?P<q>.+)$",
    rf"\b(?:busca(?:me|lo)?|consulta(?:me)?|checa|revisa|mira|ve)\s+(?:en\s+)?(?:la\s+|tu\s+)?"
    rf"(?:enciclopedia|wikipedia)\b[\s:,]*(?:{_ON}\s+|que\s+dice\s+{_ON}\s+)?(?P<q>.+)$",
    rf"\b(?:busca(?:me|r)?|consulta|investiga(?:me)?)\s+(?P<q>.+?)\s+en\s+(?:la\s+|tu\s+)?"
    r"(?:enciclopedia|wikipedia)\b",
    rf"\ben\s+(?:la\s+|tu\s+)?enciclopedia\b[\s:,]*(?:{_ON}\s+)?(?P<q>.+)$",
    # ⚠️ "BUSCA MIS LLAVES" IS NOT A LOOKUP, so a plain "busca" needs a word
    # for knowing something.
    rf"\bbusca(?:me)?\s+(?:informacion|info|datos)\s+(?:{_ON})\s+(?P<q>.+)$",
    r"\bbusca(?:me)?\s+(?:que|quien|quienes)\s+(?:es|son|fue|fueron|era|eran|significa)\s+(?P<q>.+)$",
)]


def lookup(text):
    """What to look up, as typed. None if nothing was asked for."""
    t = tidy(text)
    for p in _LOOK:
        m = p.search(t)
        if m:
            q = re.sub(r"\s*,?\s*(?:por favor|porfa(?:vor)?|gracias)\W*$", "", m["q"], flags=re.I)
            q = q.strip(" .¿?¡!,:;\"'“”«»")
            q = re.sub(r"^(?:el|la|los|las|un|una)\s+(?=\w)", "", q, flags=re.I)
            return q or None
    return None


# ── a piece being written ───────────────────────────────────────────────────

_PIECE = (r"(?:borrador|ensayo|capitulo|articulo|carta|cuento|relato|novela|guion|poema|esquema"
          r"|manuscrito|libro|cronica|resena|tesis|(?<!esta\s)historia(?!\s+(?:de\s+(?:mexico|la\s+"
          r"humanidad|europa|america|roma|espana)|clinica|universal|antigua)))")
_MY = r"(?:un|una|el|la|mi|nuestr[oa]|est[ea]|es[ea])"
_QUOTE = r"[\"“‘«'](?P<{0}>[^\"”’»']{{2,80}})[\"”’»'](?![A-Za-z])"
_NAMED = rx(
    rf"\b(?:se\s+llama(?:ra)?|se\s+titula(?:ra)?|se\s+va\s+a\s+llamar|(?:el|su|mi)\s+titulo\s+(?:del?\s+"
    rf"(?:\w+\s+){{1,3}})?(?:es|sera|va\s+a\s+ser)|(?:l[oa]|la\s+historia)\s+voy\s+a\s+llamar"
    rf"|(?:llamad|titulad)[oa])\s*:?\s*" + _QUOTE.format("title"))
_OPEN = rx(
    r"\b(?P<verb>(?:vamos\s+a\s+|quiero\s+|voy\s+a\s+|ayudame\s+a\s+|hay\s+que\s+)?(?:empezar|empecemos"
    r"|empieza|comenzar|comencemos|iniciar|iniciemos|abrir|abre|abramos|trabajar|trabajemos|sigamos"
    r"|seguir|seguimos|sigue|continuar|continuemos|continua|retomar|retomemos|volver|volvamos|escribir"
    rf"|escribamos))\b[^.?!¿¡]{{0,48}}?\b(?P<art>{_MY})\s+{_PIECE}\b"
    r"(?:\s+(?:que\s+se\s+(?:llama|titula|llamara)|llamad[oa]|titulad[oa]|con\s+el\s+titulo(?:\s+de)?)"
    r"\s+(?P<title>[^.?!¿¡\n]{2,80}))?")
_CLOSE = re.compile(
    r"\b(?:eso\s+es|es|seria)\s+todo\s+por\s+(?:hoy|ahora|esta\s+noche)\b"
    r"|\b(?:hasta\s+aqui|ya\s+estuvo|ahi\s+la\s+dejamos|dejemoslo\s+aqui)\s+por\s+(?:hoy|ahora)\b"
    r"|\bya\s+(?:termine|terminamos|acabe|acabamos)\s+(?:con\s+)?(?:el|la|mi|nuestr[oa]|est[ea])\s+"
    r"(?:borrador|ensayo|capitulo|articulo|carta|cuento|relato|novela|guion|poema|historia|tesis|cronica)\b"
    r"|\b(?:cierra|cerremos|cerrar|dejemos)\s+(?:el|la|mi|nuestr[oa]|est[ea])\s+"
    r"(?:borrador|ensayo|capitulo|articulo|carta|cuento|relato|novela|guion|poema|historia|tesis|cronica)\b")
_NOTE = rx(
    r"\b(?:haz(?:me)?|pon(?:me|le)?|agrega(?:le)?|deja(?:me|le)?|escribe|anade(?:le)?)\s+una\s+(?:nota|anotacion)"
    r"\b[^\w]*(?:de\s+que|que\s+diga(?:\s+que)?|diciendo\s+que|sobre|que|:)?\s*(?P<note>.+)$"
    r"|^nota\s*:\s*(?P<note2>.+)$|\b(?:anota|apunta)\s+(?:aqui\s+)?que\s+(?P<note3>[^\d]+)$")
_ABOUT_WRITING = re.compile(
    rf"\b(?:{_PIECE}|parrafos?|escribi|escribo|escribir|escribiendo|escrito|escribimos|escribe|edita(?:r)?"
    r"|reescrib\w+|redact\w+|redaccion|prosa|trama|escenas?|personajes?|titulo|frases?|oracion(?:es)?"
    r"|primera\s+linea|narrador)\b")
QUOTED = re.compile(r"[«“\"]([^»”\"]{2,120})[»”\"]")


def quoted(text):
    return re.findall(r"«([^»]{2,80})»", text or "")


def writing(text, title=None):
    """Is this about the writing? By its words, or by the piece's own title."""
    f = plain(tidy(text))
    return bool(title and plain(tidy(title)) in f or _ABOUT_WRITING.search(f))


def named(text):
    """The title in "se llama “El camino de la sal”", or None."""
    m = _NAMED.search(tidy(text))
    return m["title"].strip(" .,;:") if m else None


def opens(text):
    """(asked, title): asked to work on a piece, and its title if it was said.

    ⚠️ "UNA HISTORIA" WITHOUT A NAME IS NOT THE LAST ONE. "Mi historia" is, so
    only the second takes up a piece again.
    """
    m = _OPEN.search(tidy(text))
    if not m:
        return False, None
    title = (m["title"] or "").strip(" \"'“”«»,;:")
    if not title and plain(m["art"]) in ("un", "una"):
        return False, None
    # "El libro" can be anybody's: it has to be written, or be the person's.
    if not title and not plain(m["art"]).startswith(("mi", "nuestr")) \
            and re.search(r"\b(?:libro|historia|articulo|carta|cuento|novela|poema)$", plain(m[0])) \
            and not re.search(r"trabaj|escrib|retom", plain(m["verb"])):
        return False, None
    return True, title or None


def closes(text):
    return bool(_CLOSE.search(plain(tidy(text))))


def note(text):
    m = _NOTE.search(tidy(text))
    return next((g for g in m.groups() if g), None) if m else None


# ── a text on the desk ──────────────────────────────────────────────────────

_DOC = (r"(?:articulo|texto|ensayo|capitulo|manuscrito|documento|borrador|cuento|historia|informe"
        r"|reporte|carta|transcripcion|seccion|pasaje|escrito|correo|contrato)")
REFERS = re.compile(rf"\b(?:el|del|al|la|este|esta|ese|esa|tu|mi|su)\s+(?:\w+\s+)?{_DOC}\b(?!\s+(?:de\s+(?:la\s+manana|hoy|mexico)|universal|clinica))"
                    rf"|\b(?:los|las|estos|estas|esos|esas|tus|mis|sus)\s+(?:\w+\s+)?{_DOC}s\b")
ADDRESSED = re.compile(
    r"[?¿]|\b(?:tu|te|est[aeo]s?|aqui\s+(?:esta|va|te)|lee(?:lo|la|me)?|mira|checa|revisa(?:lo|la)?|dime"
    r"|opinas|piensas|parece|opinion|resum\w+|analiza\w*|coment\w+|platiquemos|traduc\w+|corrige\w*)\b")
DONE = re.compile(
    rf"\b(?:ya\s+)?(?:termine|terminamos|acabe|acabamos)\s+(?:con|de\s+(?:leer|ver|revisar))\s+(?:el|la|est[ea]"
    rf"|es[ea]|mi|tu)\s+(?:\w+\s+)?{_DOC}\b"
    rf"|\b(?:limpia|despeja|vacia|desocupa)\s+(?:el|tu|mi)\s+escritorio\b"
    rf"|\bquita\s+(?:el|la|es[ea]|est[ea])\s+(?:\w+\s+)?{_DOC}\s+de(?:l|\s+tu|\s+mi)\s+escritorio\b")
_ORD = {"primer": 1, "segund": 2, "tercer": 3, "cuart": 4, "quint": 5, "sext": 6, "septim": 7,
        "octav": 8, "noven": 9, "decim": 10, "ultim": -1}
_PART = r"(?:seccion|parte|parrafo|argumento|punto|apartado|capitulo)"
_NUM = "uno dos tres cuatro cinco seis siete ocho nueve diez".split()


def part(text, n):
    """Which of `n` parts was asked for, from 0. None if none was."""
    f = plain(tidy(text))
    m = re.search(rf"\b{_PART}\s+(?:numero\s+)?(\d{{1,2}}|{'|'.join(_NUM)})\b", f)
    if m:
        k = int(m[1]) if m[1].isdigit() else _NUM.index(m[1]) + 1
        return k - 1 if 1 <= k <= n else None
    m = re.search(rf"\b({'|'.join(_ORD)})(?:o|a)?\s+{_PART}\b", f)
    if m:
        k = _ORD[m[1]]
        return n - 1 if k == -1 else (k - 1 if k <= n else None)
    return None
