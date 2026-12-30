"""
What is said to Mati about Mati, in Spanish: whether it remembers, who it is,
"repite eso", "eso no es cierto", a hello, and somebody's name.

For `continuity`, `bridge`, `selfdoc`, `notes`, `correction`, `rapport`,
`smalltalk`, `speaker` and `clarify`.
"""

from __future__ import annotations

import re

from . import ASKING, POLITE, is_question, plain, tidy


def f_(text):
    return plain(tidy(text))


# ── does it remember ────────────────────────────────────────────────────────

# ⚠️ "RECUÉRDAME" AND "ACUÉRDATE DE" ASK FOR A REMINDER, not about memory.
_NOT_MEMORY = re.compile(r"\b(?:recuerd[ae](?:me|nos|le)|recordatorios?|acuerdate\s+de|acuerdame|recordarme"
                         r"|me\s+recuerdas\s+(?:que|de)|no\s+(?:se\s+)?(?:te\s+)?(?:me\s+)?olvides)\b")
_TALKS = r"(?:conversacion(?:es)?|platicas?|charlas?|sesion(?:es)?)"
_PURE_P = (
    r"memoria\s+(?:continua|persistente|a\s+largo\s+plazo|permanente)"
    r"|(?:tienes|guardas|conservas)\s+(?:(?:buena|una|algun|alguna|mis|los|tus)\s+)?(?:memorias?|recuerdos?)"
    r"|(?<!me\s)puedes\s+(?:recordar|acordarte)|tu\s+memoria(?!\s+usb)"
    r"|(?:empiezas|comienzas|empezamos|partes|inicias)\s+(?:siempre\s+)?(?:de|desde)\s+cero"
    rf"|borron\s+y\s+cuenta\s+nueva|entre\s+(?:(?:una|nuestras|las)\s+)?{_TALKS}"
    r"|(?:se\s+te\s+)(?:olvida|borra)(?:n)?\s+(?:todo|las\s+cosas|lo\s+que)"
)
_PURE = re.compile(rf"\b(?:{_PURE_P})\b")
_MEMORY = re.compile(
    rf"\b(?:{_PURE_P}|te\s+acuerdas\s+(?:de\s+(?:mi|eso|esto|nosotros|algo|que|lo\s+que|cuando|nuestr[oa]s?"
    r"|la\s+ultima)|que)|(?:que|cuanto|que\s+tanto)\s+(?:te\s+acuerdas|recuerdas)|(?:me\s+)?recuerdas\s+"
    r"(?:lo\s+que|cuando|algo|eso|nuestr[oa]s?|la\s+ultima|de\s+(?:mi|que|lo\s+que|nosotros))"
    r"|que\s+sabes\s+(?:de|sobre)\s+mi(?!\s+\w)|cuanto\s+(?:tiempo\s+)?(?:llevamos|tenemos)\s+(?:de\s+)?"
    r"(?:conocernos|platicando|hablando|juntos)|(?:de|lo)\s+que\s+(?:hablamos|platicamos|dijimos)|que\s+(?:fue\s+lo\s+que\s+)?te\s+(?:dije"
    r"|conte|platique)|(?:lo\s+que\s+)?(?:hablamos|platicamos)\s+(?:de\s+\w+\s+)?(?:ayer|anoche|antes"
    r"|la\s+semana\s+pasada|la\s+otra\s+vez)(?!\s+con\b))\b")
_HOW_MANY = re.compile(
    rf"\bcuant[oa]s\s+(?:recuerdos|memorias(?!\s+usb)|{_TALKS}|notas(?=\s+(?:tienes|guardas|hay)\b))\b"
    r"|\b(?:cuanto|que\s+tanto|cuantas\s+cosas)\s+(?:recuerdas|te\s+acuerdas|guardas|tienes\s+guardado)\b"
    r"|\bde\s+que\s+tamano\s+es\s+tu\s+memoria\b")
_LEFT = set("""recordar acordarte acuerdas recuerdas memoria memorias recuerdos algo cosas entre conversaciones
    conversacion platicas platica charlas sesiones sesion hablamos platicamos antes ayer guardas tienes conservas
    empiezas comienzas empezamos cero cada vez siempre nuevo otra o y e u de del la el los las lo que cual como
    tu tus te me mi mis se nos nuestras nuestra una un es esta eso esto si no ya aun todavia realmente verdad
    acaso hola oye por favor dime puedes a en con para mati todo todas todos olvida borra dices dijimos cuando
    desde ti yo tambien ahora sobre haces hay""".split())


def not_memory(text):
    return bool(_NOT_MEMORY.search(f_(text)))


def memory(text):
    return bool(_MEMORY.search(f_(text))) and not not_memory(text)


def how_many(text):
    return bool(_HOW_MANY.search(f_(text)))


def only_memory(text):
    """As `continuity.is_only_question`: nothing else was asked."""
    f = f_(text)
    if not memory(text) or not _PURE.search(f):
        return False
    rest = re.findall(r"[a-z]+", _MEMORY.sub(" ", f))
    return all(w in _LEFT for w in rest)


# ── what it is ──────────────────────────────────────────────────────────────

_WHO = (r"quien\s+eres|que\s+eres(?!\s+(?:capaz|bueno|mal))|que\s+(?:clase|tipo)\s+de\s+(?:cosa|ser)\s+eres"
        r"|(?:hablame|cuentame|platicame|dime\s+algo)\s+(?:de|sobre|acerca\s+de)\s+ti"
        r"|describete|presentate|para\s+que\s+(?:sirves|estas(?=\s*(?:$|[?.!,])|\s+aqui)|existes"
        r"|(?:te|fuiste)\s+(?:hicieron|crearon|hech[oa]|cread[oa]))|cual\s+es\s+tu\s+(?:proposito|funcion"
        r"|mision|objetivo)")
_IDENTITY = re.compile(
    rf"\b(?:{_WHO}|tus\s+(?:principios|valores)|tu\s+(?:mision"
    r"|etica|proposito|manifiesto|credo)|en\s+que\s+crees|que\s+defiendes|como\s+(?:debo|deberia)\s+verte"
    # What is private, and what leaves the computer.
    r"|puedo\s+confiar\s+en\s+ti|(?:mandas|envias|compartes|subes|vendes)\s+(?:(?:mis?|algun[oa]s?|los)\s+)?"
    r"(?:datos?|informacion|algo|conversaciones|lo\s+que|cosas)|(?:(?:es|queda)\s+(?:todo\s+)?esto|(?:todo\s+)?esto\s+(?:es|queda)|lo\s+que\s+(?:te\s+)?(?:digo|cuento|escribo)\s+(?:es|queda)|conversacion(?:es)?\s+(?:es|son|quedan?))\s+"
    r"(?:privad[oa]s?|confidencial(?:es)?)|salen?\s+de\s+(?:mi|la|esta)\s+(?:compu(?:tadora)?|mac|maquina)"
    r"|(?:te\s+conectas|funcionas|trabajas)\s+(?:a|sin)\s+internet|estas\s+conectad[oa]\s+a\s+internet"
    r"|quien\s+mas\s+(?:ve|lee|puede\s+(?:ver|leer))|se\s+suben?\s+(?:algo\s+)?a\s+(?:internet|la\s+nube)"
    r"|(?:guardas|usas)\s+mis\s+datos)\b")
_SELF = re.compile(
    rf"\b(?:{_WHO}|(?:sabes|piensas|opinas)\s+(?:de|sobre)\s+ti(?:\s+mism[oa])?|ti\s+mism[oa]"
    r"|tu\s+(?:proposito|memoria|campo|entrenamiento|arquitectura|salud|funcionamiento|mision)"
    r"|tus\s+(?:principios|recuerdos)|como\s+(?:funcionas|trabajas|estas\s+hech[oa]|te\s+hicieron"
    r"|fuiste\s+(?:hech|cread)[oa]|te\s+sientes|has\s+estado|amaneciste|estas(?=\s*(?:$|[?.!,])|\s+hoy"
    r"|\s+tu\b)|andas)|que\s+(?:sabes|puedes)\s+hacer|a\s+que\s+te\s+dedicas|conocete)\b")


def identity(text):
    return bool(_IDENTITY.search(f_(text)))


def about(text, name):
    f = f_(text)
    return bool(_SELF.search(f)) or bool(re.search(rf"\b(?:quien|que)\s+es\s+{re.escape(plain(name))}\b", f))


# ── say that again ──────────────────────────────────────────────────────────

_AGAIN = r"(?:otra\s+vez|de\s+nuevo|una\s+vez\s+mas)"
_LAST = (r"(?:eso|esto|lo|lo\s+ultimo|lo\s+(?:ultimo\s+)?que\s+(?:me\s+)?dijiste|(?:la|tu)\s+(?:ultima\s+)?"
         r"(?:respuesta|contestacion)|el\s+(?:ultimo\s+)?mensaje)")
# ⚠️ THE WHOLE MESSAGE, as in English: "repite eso pero más corto" is new.
_REPEAT = re.compile(
    rf"^\W*(?:(?:{POLITE}|oye|perdon|disculpa|me|nos|puedes|podrias)\b[\s,]*)*(?:"
    rf"repit(?:e|elo|ela|eme|emelo|eselo)(?:\s+{_LAST})?(?:\s+{_AGAIN})?"
    rf"|repetir(?:me|lo|la|melo)?(?:\s+{_LAST})?(?:\s+{_AGAIN})?"
    rf"|(?:di(?:lo|melo|me)?|muestra(?:me|melo|lo)?|ensena(?:me|melo)?|decir(?:lo|melo)?)(?:\s+{_LAST})?\s+{_AGAIN}"
    rf"|{_AGAIN}|que\s+(?:me\s+)?(?:dijiste|fue\s+eso)|como\s+(?:dijiste|dices)|mande"
    r"|no\s+(?:te\s+)?(?:oi|escuche|alcance\s+a\s+(?:leer|ver|oir)(?:lo|te)?|lo\s+(?:vi|lei|oi))(?:\s+(?:bien|eso"
    r"|nada))?|se\s+(?:corto|me\s+fue)(?:\s+(?:eso|tu\s+respuesta))?"
    r"|(?:la|tu)\s+(?:ultima\s+)?respuesta(?:\s+anterior)?"
    rf")(?:[\s,]+{POLITE})?\W*$")


def repeat(text):
    return bool(_REPEAT.match(f_(text)))


# ── "that is not right" ─────────────────────────────────────────────────────

_NOT_A_REFUSAL = (r"(?!(?:muchas\s+)?gracias|mejor|todavia|aun|por\s+favor|esta\s+bien|luego|despues|ahorita"
                  r"|ahora|nada|no\s+te\s+preocupes|no\s+hace\s+falta|asi|solo|nomas|hoy|manana|espera|quiero"
                  r"|prefiero|dejalo|yo\s+no)")
_REJECT = (r"(?:no|nel|incorrecto|falso|error|mal|te\s+equivocas)\s*[,.!:;—-]+\s*")
_WRONG = (r"(?:(?:eso|esto)\s+)?no\s+(?:es|fue)\s+(?:correcto|cierto|verdad|asi|exacto)"
          r"|eso\s+(?:esta\s+mal|es\s+(?:falso|incorrecto|mentira|un\s+error))"
          r"|(?:te\s+equivocas(?:te)?|estas\s+(?:muy\s+)?(?:equivocad[oa]|confundid[oa])"
          r"|(?:te\s+confundes|te\s+confundiste|lo\s+confundiste))")
_CORRECTS = re.compile(
    rf"^\W*{_REJECT}{_NOT_A_REFUSAL}\w"
    r"|^\W*en\s+realidad\b(?!\s*,?\s*(?:mejor|vamos|quiero|quisiera|prefiero|me\s+gustaria|podemos|puedes|no\s+se))"
    # Not the tag at the end of a question: "es tarde, ¿no es cierto?"
    rf"|(?<!¿)\b(?:{_WRONG})\b(?!\s*\?)"
    r"|\b(?:era|fue|es|eran|fueron|son)\s+[^.!?,]{1,40},\s*no\s+(?:el|la|los|las|un|una|en|de|del|a|al|por"
    r"|con|\d+)\b(?!\s+(?:que|vez))"
    r"|\bno\s+(?:era|fue|es|eran|fueron|son)\s+[^.!?]{1,40}?\bsino\b"
    r"|\b(?:quise\s+decir|me\s+refiero\s+a|me\s+referia\s+a|yo\s+dije)\b.{0,40}\bno\b"
    r"|\beso\s+nunca\s+paso\b|\b(?:yo\s+)?nunca\s+(?:dije|te\s+dije|te\s+conte)\b|\byo\s+no\s+(?:te\s+)?dije\s+eso\b"
    r"|\b(?:lo\s+)?recuerdas\s+mal\b")
_STRIP = re.compile(
    rf"^\W*(?:{_REJECT}|(?:{_WRONG})\b[\s,.!:;—-]*|en\s+realidad\b[\s,]*|(?:ya\s+te\s+(?:dije|lo\s+dije)|te\s+repito"
    r"|como\s+te\s+dije|te\s+lo\s+digo\s+otra\s+vez|otra\s+vez(?=\s*[,:]))(?:\s+que\b)?[\s,.!:;—-]*)")


def corrects(text):
    return bool(_CORRECTS.search(f_(text)))


def claim(text):
    """What is asserted once the refusal is taken off: "No, eso está mal: 91
    es primo" is "91 es primo"."""
    t = whole = tidy(text)
    while True:
        m = _STRIP.match(plain(t))
        if not m or not m.end():
            break
        t = t[m.end():]
    return t.strip(" .,;:—-¡!") or whole


# ── hello, and names ────────────────────────────────────────────────────────

_HELLO = re.compile(
    r"^\W*(?:(?P<tod>buenos\s+dias|buen\s+dia|buenas\s+tardes|buenas\s+noches)|hola|holi|buenas|que\s+onda"
    r"|quiubo|que\s+hubo|que\s+tal|como\s+(?:estas|andas|te\s+va)|que\s+hay(?=\W*$))\b")
_TOD = {"buenos dias": "morning", "buen dia": "morning", "buenas tardes": "afternoon",
        "buenas noches": "evening"}
_EXTRAS = r"de\s+nuevo|otra\s+vez|que\s+tal|there|again"
_DOING = re.compile(
    rf"^\W*(?:(?:{POLITE}|oye|me|nos|puedes|podrias|quiero\s+que|necesito\s+que)\b[\s,]*)*"
    r"(?:(?:pon|toca|reproduce|abre|empieza|inicia|muestra|ensena|busca|encuentra|agrega|anade|importa|lee"
    r"|estudia|pausa|salta|crea|guarda|anota|apunta|borra|quita|apaga|prende|recuerda|haz)(?:me|nos|le|lo|la"
    r"|los|las|melo|mela)?|recuerdame|(?:poner|abrir|buscar|mostrar|leer|agregar|guardar|anotar|crear"
    r"|recordar|hacer)(?:me|nos|lo|la|melo)?|(?:pongas|abras|busques|muestres|leas|agregues|guardes|anotes))\b")


def after_hello(text, name):
    """What came after the greeting: "" for a bare one, None for none."""
    t = tidy(text)
    m = _HELLO.match(plain(t))
    if not m:
        return None
    rest = t[m.end():]
    gone = re.match(rf"(?:[^\w]*\b(?:{_EXTRAS}|{re.escape(plain(name))})\b)*", plain(rest))
    return re.sub(r"^[\s,!.?—–-]+", "", rest[gone.end():])


def part_of_day(text):
    m = _HELLO.match(f_(text))
    return _TOD.get(m["tod"]) if m else None


def doing(text):
    return bool(_DOING.match(f_(text)))


def settled(text, name):
    """The kind of everyday exchange, as `rapport._kind`. The whole message."""
    f = f_(text)
    if re.fullmatch(rf"\W*(?:hola|buenos\s+dias|buen\s+dia|buenas(?:\s+(?:tardes|noches))?)\b[\s,!.]*"
                    rf"(?:{re.escape(plain(name))})?[\s,!.]*", f):
        return "greeting"
    if re.fullmatch(r"\W*(?:y\s+)?(?:tu\s+)?quien\s+eres(?:\s+tu)?\W*", f):
        return "who_are_you"
    if re.fullmatch(r"\W*(?:quien\s+soy(?:\s+yo)?|como\s+me\s+llamo|cual\s+es\s+mi\s+nombre)\W*", f):
        return "who_am_i"
    if introduced(text) and re.fullmatch(r"\W*(?:hola\W+)?(?:yo\s+)?(?:soy|me\s+llamo|mi\s+nombre\s+es)\s+\w+\W*", f):
        return "introduction"
    return None


_NOT_A_NAME = set("""mexicano mexicana capricornio acuario piscis aries tauro geminis cancer leo virgo libra
    escorpio sagitario ingeniero ingeniera maestro maestra doctor doctora yo tu el ella muy un una de del
    dios feliz""".split())


def introduced(text):
    """The name somebody just gave as theirs, or None. ⚠️ With its capital:
    "soy de Puebla" and "soy alérgico" are no names."""
    from .. import accents
    m = re.search(rf"(?i:(?<!\bno )(?:\b(?:yo\s+)?(?:me\s+llamo|mi\s+nombre\s+es|te\s+habla"
                  rf"|(?:hablas|platicas|est[aá]s\s+(?:hablando|platicando))\s+con)|\b(?:yo\s+)?soy))\s+({accents.NAME})\b(?=\s*(?:$|[.,;!]|y\b|[{accents.UPPER}]))",
                  tidy(text))
    # Only after "soy" is it anything else: "soy Leo" is a sign, "me llamo Leo" is not.
    if m and plain(m[0]).split()[-2] == "soy" and plain(m[1]) in _NOT_A_NAME:
        return None
    return m and m[1]


_LEAD = re.compile(r"\W*(?:dime|cuentame|explicame|explica|platicame|sabes|puedes|podrias)\b")


def leads_with_asking(text):
    """Does it open with a word that asks? "No sé qué hacer" does not."""
    t = tidy(text).lstrip("¿¡ ")
    return bool(ASKING.match(t) or _LEAD.match(plain(t)))


_REFUSAL = re.compile(rf"^\W*(?:no|nel|incorrecto|falso|{_WRONG})\s*[.!,;:]+\s*")


def after_refusal(text):
    t = tidy(text)
    m = _REFUSAL.match(plain(t))
    return t[m.end():] if m else t


def asks(text):
    """Is an answer wanted?"""
    return is_question(tidy(text)) or bool(re.match(
        r"\W*(?:dime|cuentame|explicame|explica|platicame)\b", f_(text)))
