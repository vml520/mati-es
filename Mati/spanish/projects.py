"""
What is said about a project, in Spanish: opening one, its aim and steps, and
the sentences that settle something.

`projects.py` asks here first when the language is Spanish. The rules there
hold: code spots the sentence, and only the person's answer changes anything.

It reads Mati's own replies too (`ADVICE`, `CLAIM`), because in Spanish the
model advises in Spanish, and what is settled must not be advised again.
"""

from __future__ import annotations

import re

from . import plain, rx

# ── words ───────────────────────────────────────────────────────────────────

# Without accents. They say nothing of which project is meant.
STOP = frozenset(
    "a al ante aqui asi ayuda ayudame ayudar bien buena bueno cada casi claro como con "
    "cosa cosas creo cual cuando cuanto da dame de del desde dime donde dos e el ella en "
    "entonces entre era es esa ese eso esta estaba estan este esto estoy favor fue gracias "
    "ha hace hacer hacerlo haz hay he hola hoy idea la las le les listo lista lo los mas "
    "mati me meta metas mi mis muy necesito ni no nos nuestra nuestro nueva nuevo o oye "
    "otra otro para pero perfecto plan planes poder podemos porfa porque por primer primero "
    "proximo proyecto proyectos puedes puedo que quiero se sea ser si siguiente sin sobre "
    "solo son su sus tal tambien tan tarea tareas te tengo tener ti tiene todo todos toda "
    "todas tu tus un una uno unos unas va vale vamos ver voy y ya yo paso pasos objetivo "
    "hecho hecha".split())

_SUFFIX = re.compile(r"(?:iendo|ando|ados?|adas?|idos?|idas?|[aei]r|es|[aeo]s?|s)$")


def stem(w):
    """"boletos" and "boleto", "comprar", "compré" and "comprado" are one."""
    short = _SUFFIX.sub("", w)
    return short if len(short) >= 3 else w


def yours(title):
    """"mi mudanza" is "tu mudanza" when said back."""
    title = rx(r"\bmis\b|\bnuestr[oa]s\b").sub("tus", title)
    return rx(r"\bmi\b|\bnuestr[oa]\b").sub("tu", title)


def theirs(title):
    title = rx(r"\bmis\b|\btus\b|\bnuestr[oa]s\b").sub("sus", title)
    return rx(r"\bmi\b|\btu\b|\bnuestr[oa]\b").sub("su", title)


_ORDINALS = {"primer": 1, "segund": 2, "tercer": 3, "cuart": 4, "quint": 5}


def ordinals(text, count):
    """"la primera y la última": [1, count]."""
    return [count if w == "ultim" else _ORDINALS[w] for w in re.findall(
        r"\b(?:el|la|los|las)\s+(primer|segund|tercer|cuart|quint|ultim)[oa]?s?\b",
        plain(text))]


NONE = rx(r"^(?:no|ningun[oa]?|nada|deja(?:lo|la)?\s+(?:asi|como\s+(?:esta|uno))|asi\s+"
          r"dejalo)\b")
ALL = rx(r"^(?:si,?\s+)?(?:tod[oa]s|amb[oa]s|l[oa]s\s+(?:dos|tres|cuatro|cinco)"
         r"|guardal[oa]s?)\b")
NEVER_MIND = rx(r"^(?:olvidal[oa]|no\s+importa|dejal[oa]|mejor\s+no|ya\s+no)\b")
CALLED = rx(r"\b(?:llama(?:l[oa]|le)|pon(?:le|gale)(?:\s+(?:de\s+nombre|por\s+nombre"
            r"|el\s+nombre\s+(?:de\s+)?))?|nombral[oa]|que\s+se\s+llame|se\s+llama)\s+"
            r"(.{2,60}?)[.!?]*$")
NAME_LEAD = rx(r"^(?:(?:es|sera|que\s+sea|mejor)\s+)")
QUESTION = rx(r"^\W*(?:puedes|podrias|debo|deberia)\b|^¿")

# ── what the reply says ─────────────────────────────────────────────────────

ADVICE = rx(
    r"\b(?:deberias|debes|tienes\s+que|tendrias\s+que|podrias|puedes|necesitas"
    r"|necesitaras|hay\s+que|(?:te\s+)?conviene|(?:te\s+)?(?:recomiendo|sugiero|aconsejo)"
    r"|asegurate|empieza\s+(?:por|con)|comienza\s+(?:por|con)|procura|no\s+olvides"
    r"|recuerda|acuerdate\s+de|(?:primer|siguiente|proximo)\s+paso|trata\s+de|intenta"
    r"|es\s+(?:buena\s+idea|importante|recomendable|mejor)|vale\s+la\s+pena"
    r"|ponte\s+en\s+contacto)\b"
    # An order, and not the noun: "consulta con…", "la consulta".
    r"|(?<!\bla\s)(?<!\buna\s)(?<!\btu\s)(?<!\besa\s)(?<!\besta\s)\b(?:considera|investiga"
    r"|revisa|checa|verifica|consulta|contacta|solicita|tramita|junta|reune|prepara"
    r"|reserva|agenda|programa|visita|busca|averigua|compara|haz\s+una\s+lista)\b")
AGAIN = rx(
    r"\b(?:repite(?:me|l[oa]s?|mel[oa]s?)?|(?:dime|di)(?:l[oa]s?)?\s+(?:otra\s+vez|de\s+nuevo)"
    r"|vuelve(?:me)?\s+a\s+(?:decir|dar)(?:me)?(?:l[oa]s?)?|recuerdame\s+(?:que|cuales)"
    r"|que\s+(?:me\s+)?(?:sugeriste|recomendaste|dijiste|has\s+(?:sugerido|recomendado))"
    r"|cuales\s+eran\s+(?:las|tus)\s+(?:opciones|sugerencias)"
    r"|(?:tus|las)\s+(?:sugerencias|opciones)\s+(?:otra\s+vez|de\s+nuevo))\b")

_KEPT = r"(?:proyectos?|metas?|tareas?)"
_CLAIM = rx(
    rf"\b(?:guardad|anotad|agregad|registrad)[oa]s?\s+(?:como|en|a)\s+(?:un\s+|una\s+|tus?\s+"
    rf"|l[oa]s?\s+|el\s+)?(?:nuev[oa]\s+)?(?:{_KEPT}|plan|lista\s+de\s+{_KEPT})\b"
    r"|\b(?:he|hemos)\s+(?:cread|guardad|anotad|agregad|anadid|registrad|marcad"
    rf"|actualizad|cerrad|iniciad|abiert)o\b[^.!?]{{0,60}}?\b{_KEPT}\b"
    rf"|\b{_KEPT}\s+(?:ha\s+sido|fue|quedo|ya\s+esta|esta)\s+(?:cread|guardad|abiert"
    r"|agregad|actualizad|marcad|registrad|cerrad|iniciad)[oa]s?\b"
    r"|\bla\s+meta\s+de\s+[^.!?:]{1,60}:|\basi\s+vamos\s+con\s+\S"
    r"|\b(?:voy\s+a|vamos\s+a)\s+(?:crear|guardar|agregar|anadir|anotar|abrir|registrar"
    rf"|marcar|actualizar)(?:l[oa]s?|te)?\b[^.!?]{{0,80}}?\b{_KEPT}\b"
    r"|\b(?:creare|guardare|agregare|anadire|anotare|registrare|marcare|actualizare)\b"
    rf"[^.!?]{{0,80}}?\b{_KEPT}\b"
    r"|\b(?:agreguemos|guardemos|anotemos|anadamos|registremos)(?:l[oa]s?)?\b"
    rf"[^.!?]{{0,80}}?\b{_KEPT}\b"
    rf"|\blista\s+de\s+{_KEPT}\s+(?:actualizada|nueva)\b|\(desde\s+el\s+\d{{1,2}}\s")
# ⚠️ WITH THE ACCENT. "Guardé" is Mati saying it did; "¿quieres que lo guarde?"
# is not.
_I_DID = re.compile(
    r"\b(?:creé|abrí|guardé|anoté|agregué|añadí|registré|marqué|actualicé|cerré|inicié)\b"
    rf"[^.!?]{{0,60}}?\b{_KEPT}\b", re.I)


def claims(sentence):
    return bool(_CLAIM.search(sentence or "") or _I_DID.search(sentence or ""))


# ── what the person says of it ──────────────────────────────────────────────

_ENDED = (r"(?:list|hech|terminad|acabad|complet|junt|reservad|pagad|comprad|firmad"
          r"|enviad|mandad|entregad|resuelt|agendad|contratad)[oa]s?")
_SETTLE = rx(
    r"\bya\s+(?:(?:me|te|le|les|nos|se|l[oa]s?)\s+){0,2}(?:tengo|tenemos|hice|hicimos"
    r"|quedo|quedaron|termine|acabe|compre|pague|reserve|mande|envie|entregue|llame"
    r"|consegui|junte|reuni|saque|firme|visite|solicite|tramite|agende|llene|renove"
    r"|inscribi|contrate|fui|hable|terminamos|acabamos|compramos|pagamos|reservamos"
    r"|mandamos|conseguimos)\b"
    rf"|\b(?:tengo|tenemos)\b.{{0,60}}?\b{_ENDED}\b"
    rf"|\b(?:esta|estan|quedo|quedaron)\s+(?:ya\s+|tod[oa]s?\s+)?{_ENDED}\b")
# "Compré" is done; "que compre" is not, and only the accent tells them apart.
_SETTLE_DID = re.compile(
    r"\b(?:terminé|acabé|compré|pagué|reservé|mandé|envié|entregué|llamé|conseguí|junté"
    r"|reuní|saqué|firmé|visité|solicité|tramité|agendé|llené|renové|contraté|hice)\b", re.I)
_NOT_YET = rx(
    r"\b(?:cuando|en\s+cuanto|despues\s+de|si|hasta|antes|voy\s+a|vamos\s+a|quiero|tengo"
    r"\s+que|necesito|espero|todavia\s+no|aun\s+no|no(?!,))\b")


def settled(sentence):
    # "Sí, ya los compré": that "sí" is no condition.
    s = rx(r"^\W*(?:si|no)\s*,\s*").sub("", sentence)
    m = _SETTLE.search(s) or _SETTLE_DID.search(s)
    before = s[:m.start()] if m else ""
    # "Si" with its accent is "yes".
    return bool(m and not _NOT_YET.search(re.sub(r"\bsí\b", "", before, flags=re.I)))


CHOOSE = rx(
    r"\b(?:vamos\s+con(?!\s+mis?\b)|vamonos\s+con|me\s+quedo\s+con|nos\s+quedamos\s+con|elijo|escojo"
    r"|elegimos|escogimos|prefiero(?!\s+no\b)|me\s+decid[io]\s+por|nos\s+decidimos\s+por"
    r"|opto\s+por|quiero\s+irme\s+con)\s+(.{2,60}?)(?:[.!?,]|$)")
DECLINE = rx(
    r"\b(?:prefiero\s+no|ya\s+no\s+quiero|no\s+quiero|no\s+voy\s+a|no\s+vamos\s+a"
    r"|descarta(?:r|mos)?|descartemos|olvidate\s+de)\s+(.{2,60}?)(?:[.!?,]|$)")
_FIND_OUT = (r"(?:investigar|averiguar|checar|pensar|preguntar|revisar|consultar|ver"
             r"|platicar|hablar|esperar)(?:l[oa]s?|le)?")
HALT = rx(
    r"\b(?:ahor(?:it)?a\s+no|al\s+rato|mas\s+tarde|en\s+otro\s+momento|otro\s+dia"
    r"|(?<!\bla\s)manana|la\s+(?:proxima\s+semana|semana\s+que\s+(?:viene|entra))"
    r"|(?:luego|despues)\s+(?:l[oa]\s+)?(?:seguimos|sigo|continuo|continuamos|vemos|veo"
    r"|retomo|retomamos|regreso|te\s+(?:digo|aviso|cuento))"
    r"|(?:seguimos|sigo|continuo|continuamos|vemos|veo|retomo|retomamos|regreso|te\s+(?:digo"
    r"|cuento))\s+(?:luego|despues)"
    r"|paremos|hagamos\s+una\s+pausa|(?:en|una)\s+pausa|en\s+espera"
    r"|dej(?:emos|amos|a)l[oa]\s+(?:aqui|ahi|por\s+hoy|asi)|te\s+aviso"
    rf"|(?:voy\s+a|dejame|tengo\s+que|necesito|dejeme)\s+{_FIND_OUT}"
    r"|(?:es|seria)\s+todo\s+por\s+(?:hoy|ahora)|por\s+(?:hoy|ahora)\s+es\s+todo"
    r"|estoy\s+esperando|cuando\s+(?:regrese|vuelva|tenga|sepa|termine))\b"
    r"|\b(?:luego|despues)\s*(?:$|[.!])")

# ── what the person asks for outright ───────────────────────────────────────

_NOUNS = {"proyecto": "project", "meta": "goal", "objetivo": "goal", "plan": "plan",
          "tarea": "task"}
_NOUN = r"(?P<noun>proyecto|meta|objetivo|plan|tarea)"
_A = r"(?:(?:un|una|otro|otra|mi|nuestr[oa])\s+)(?:nuev[oa]\s+)?"
_LO = r"(?:me|nos)?(?:l[oa]s?)?"
_MOD = r"(?:\s+(?P<mod>(?!para\b|de\b|del\b|sobre\b|llamad|que\b|con\b|por\b|ahora\b)[a-z]+))?"
_MAKE = (r"(?:(?:crea|abre|empieza|inicia|arma|haz|hagamos|armemos|empecemos|abramos|creemos"
         r"|crear|abrir|empezar|iniciar|armar|hacer)(?:me|nos)?|quiero|necesito|quisiera"
         r"|me\s+gustaria\s+tener|quiero\s+tener)")
_END = r"(?=\s*(?:[.!?,]|$|(?:por\s+favor|porfa|ahora|con\s+(?:esto|eso)|de\s+(?:esto|eso))\b))"
_OPEN = [rx(p) for p in (
    rf"\b(?:convierte|convertir|convirtamos|transforma|vuelve){_LO}\s+(?:(?P<x>.{{1,60}}?)"
    rf"\s+)?en\s+(?:{_A})?{_NOUN}\b",
    rf"\b(?:haz|hagamos|hacer)\s+de\s+(?P<x>.{{1,60}}?)\s+{_A}{_NOUN}\b",
    rf"\b(?:haz|hagamos|hacer|considera)\s+(?P<x>(?:esto|eso|todo\s+esto|mi\s|la\s|el\s"
    rf"|los\s|las\s).{{0,56}}?)\s+(?:como\s+)?{_A}{_NOUN}\b",
    r"\b(?:guard|anot|apunt|registr|trat|manej|agreg|tom|llev|consider)(?:a|ar|emos)"
    rf"{_LO}\s+(?:(?P<x>.{{1,60}}?)\s+)?como\s+(?:{_A})?(?:nuev[oa]\s+)?{_NOUN}\b",
    rf"\b{_MAKE}\s+(?:(?:hacer|armar|crear|empezar|abrir|tener)\s+)?{_A}{_NOUN}{_MOD}\s+"
    r"(?:para|sobre|llamad[oa]|que\s+se\s+llame|con\s+el\s+nombre\s+(?:de\s+)?"
    r"|(?<!^)de(?!\s+(?:esto|eso)\b))\s+(?P<x>[^.!?;,]{2,60})",
    rf"\b{_MAKE}\s+(?:(?:hacer|armar|crear|empezar|abrir|tener)\s+)?{_A}{_NOUN}"
    rf"(?:\s+nuev[oa])?{_MOD}{_END}(?P<x>)",
    rf"\b(?:agrega|anade|pon|mete|apunta|anota){_LO}\s+(?:(?P<x>.{{1,60}}?)\s+)?(?:a|en|entre)"
    r"\s+(?:(?:mi|la|nuestra)\s+lista\s+de\s+|mis\s+|nuestr[oa]s\s+)" + _NOUN + r"(?:s|es)?\b",
    rf"\bque\s+(?P<x>(?:esto|eso|mi\s|la\s|el\s).{{0,56}}?)\s+(?:sea|se\s+vuelva)\s+"
    rf"{_A}{_NOUN}\b",
    r"^\s*(?:un\s+)?(?:nuev[oa]\s+" + _NOUN + r"|" + _NOUN.replace("noun", "noun2")
    + r"\s+nuev[oa])\s*[:–—-]\s*(?P<x>.{2,60}?)\s*$",
)]
# ⚠️ "QUIERO UN PLAN DE…" BUYS ONE: a phone plan, a health plan. With "de" it
# takes a verb that makes something.
_BUYS = rx(r"^(?:quiero|necesito|quisiera)\s+(?:un|una|otro|otra)\s+(?:nuev[oa]\s+)?\w+\s+"
           r"(?:\w+\s+)?de\s")
_PLAIN_ADJ = rx(r"^(?:nuev|grande|pequen|chic|segund|tercer|diferent|sencill|simple|rapid"
                r"|complet|detallad|buen|bonit|mejor|clar|concret|realist|seri|especific"
                r"|largo|corto|juntos|personal)")
_PRONOUN = rx(r"^(?:esto|eso|este|ese|esta|esa|tod[oa](?:\s+(?:esto|eso))?|lo\s+(?:anterior"
              r"|de\s+arriba|que\s+(?:hablamos|platicamos|dijimos))|tod[oa]\s+lo\s+que\s+"
              r"(?:hablamos|platicamos))?$")
_WHEN = rx(r"^(?:(?:el\s+)?(?:lunes|martes|miercoles|jueves|viernes|sabado|domingo)|hoy"
           r"|manana|pasado\s+manana|luego|despues|la\s+(?:proxima\s+semana|semana\s+que)"
           r"|est[ae]\s+(?:semana|fin|mes|noche|tarde)|el\s+(?:fin|proximo))\b")
_TRAIL = rx(r"\s+(?:por\s+favor|porfa|para\s+mi|ahora|tambien|ya|entonces)$")


def open_request(text):
    """As `projects.open_request`: (noun, name, where, modifier), or None."""
    for shape in _OPEN:
        m = shape.search(text)
        if not m:
            continue
        g = m.groupdict()
        if _BUYS.match(m[0]):
            continue
        noun = _NOUNS[plain(g.get("noun") or g.get("noun2"))]
        mod = g.get("mod") or ""
        if _PLAIN_ADJ.match(mod):
            mod = ""
        x = (g.get("x") or "").strip(" .!?,;:¿¡\"'“”«»")
        x = _TRAIL.sub("", x)
        if _PRONOUN.match(x) or _WHEN.match(x):
            x = ""
        if mod and x:
            x = f"{g.get('noun')} {mod} para {x}"
        return noun, x, m.span(), mod
    return None


SUBJECT = rx(
    r"\b(?:ayud(?:a|ame|arme|enme)\s+(?:con|a\s+(?:planear|organizar|preparar))|trabaj(?:ar"
    r"|ando|emos)\s+en|plane(?:ar|ando|emos|o)|organiz(?:ar|ando|emos|o)|prepar(?:ar|ando)"
    r"|(?:habl|platic)(?:ar|ando|emos|amos|ue?mos)\s+(?:de|sobre)|acerca\s+de|sobre|con|para)"
    r"\s+(?P<s>(?:mi|mis|nuestr[oa]s?|el|la|los|las)\s+[^.?!,;:]{2,58})")
SUBJECT_ENDS = rx(r"\s+(?:y|pero|asi\s+que|porque|que|si|cuando|por\s+favor|porfa)(?:\s+|$)")
TASK_LEAD = rx(r"^\W*(?:(?:hola|oye|ok|bueno|bien|genial|perfecto|si|va|mati)\b[\s,.!]*)+")
TASK = rx(r"(?:ayud(?:a|ame|arme)\s+(?:con|a(?:\s+(?:planear|organizar|preparar))?)"
          r"|trabaj(?:ar|emos)\s+en|plane(?:ar|emos)|organiz(?:ar|emos)|hablemos\s+de"
          r"|quiero\s+ayuda\s+con|como\s+(?:puedo|le\s+hago\s+para))\s+(.+)")
TASK_WANT = rx(r"\b(?:quiero|necesito|me\s+gustaria|quisiera)\s+(.+)")

_THE = r"(?:el|la|los|las|mi|mis|este|esta|ese|nuestr[oa]s?)"
SHOW = rx(
    r"\b(?:muestra|ensena|da|lista|abre|pon)(?:me|nos)?\s+(?:la\s+lista\s+de\s+)?(?:tod[oa]s\s+)?"
    rf"{_THE}\s+(?:proyectos?|planes|plan|metas?|tareas)\b"
    r"|\b(?:quiero\s+ver|dejame\s+ver|a\s+ver|dime|cuentame\s+de|recuerdame)\s+(?:tod[oa]s\s+)?"
    r"(?:mis|los|las|el|mi|la|nuestros)\s+(?:proyectos?|planes|metas)\b"
    r"|\b(?:como\s+vamos|en\s+que\s+(?:vamos|nos\s+quedamos|quedamos))\s+con\b"
    r"|\bcomo\s+va(?:n)?\s+(?:el|mi|los|mis|este|nuestro)\s+(?:proyectos?|plan|planes|metas?)\b"
    r"|\bque\s+me\s+(?:has\s+(?:sugerido|recomendado)|sugeriste|recomendaste)\b"
    r"|\bestado\s+del\s+proyecto\b"
    r"|^\W*(?:mis|los|nuestros)\s+(?:proyectos|metas|planes)\W*$"
    r"|\b(?:que|cuales|cuantos|cuantas|algun|algunos|hay)\s+(?:son\s+)?(?:mis\s+|los\s+)?"
    r"(?:proyectos?|metas)\s*(?:$|[?.!]|\b(?:tengo|tenemos|hay|abiert|pendient|activ))"
    r"|\b(?:mis|nuestros|los)\s+(?:proyectos|metas|planes|tareas)\s+(?:abiert|pendient|activ"
    r"|actual)")
EVERY = rx(r"\b(?:que|cuales|cuant[oa]s|algun|algunos|lista|tod[oa]s|mis|nuestros|los|hay)\b"
           r"[^.?!]*\b(?:proyectos|metas|tareas|planes)\b")
TARGET = rx(r"\b(?:(?:la|mi|nuestra)\s+meta|(?:el|mi|nuestro)\s+objetivo|a\s+(?:lo\s+que|donde)\s+"
            r"quiero\s+llegar)\s*(?:es(?:\s+a)?\b|:)\s*(.{3,200}?)\s*$"
            r"|\bquiero\s+llegar\s+a\s+(.{3,200}?)\s*$")
STEP = rx(r"\b(?:(?:agrega|anade|anota|pon|apunta)(?:le)?\s+(?:un|otro|el|este)\s+(?:siguiente\s+)?"
          r"paso\b|(?:el\s+)?(?:siguiente|proximo)\s+paso\s*(?:es\b|:)|lo\s+que\s+sigue\s+es\b)"
          r"\s*:?\s*(.{3,160}?)\s*$")
_IT = r"(?:el|este|ese|mi|nuestro)\s+proyecto"
FINISH = rx(
    rf"\b{_IT}(?:\s+de(?:l)?\s+[^.?!]{{2,50}}?)?\s+(?:ya\s+)?(?:esta|quedo)\s+(?:ya\s+)?{_ENDED}\b"
    rf"|\bya\s+(?:termine|acabe|terminamos|acabamos)\s+(?:con\s+)?{_IT}\b"
    rf"|\b(?:cierra|termina|da\s+por\s+terminado|cancela|abandona|elimina|borra|quita|deja"
    rf"|cerrar|terminar|cancelar|abandonar)\s+{_IT}\b")
WITHDRAW = rx(r"\b(?:cancel|abandon|elimin|borr|quit|dej)(?:a|ar)\b")

# ── parts ───────────────────────────────────────────────────────────────────

PARTS = {
    "travel": rx(r"\b(?:mudar\w*|mudanza|viaj\w*|vuelos?|avion|autobus|camion|boletos?"
                 r"|transporte)\b"),
    "budget": rx(r"\b(?:ahorr\w*|dinero|lana|cuesta|costos?|presupuesto|gast\w*|ingresos?"
                 r"|pension|fondos?|financ\w*|pagar)\b"),
    "paperwork": rx(r"\b(?:visas?|pasaportes?|ciudadania|residencia|tramit\w*|documentos?"
                    r"|papeles|papeleo|permisos?|consulado|licencias?|actas?)\b"),
    "housing": rx(r"\b(?:casa|departamento|depa|rent(?:a|ar)|vivienda|donde\s+vivir)\b"),
    "work": rx(r"\b(?:trabajo|empleo|chamba|puesto)\b"),
}
SPLIT = rx(
    r"\b(?:divid(?:e|ir|amos)|separa(?:r)?|separemos|desglosa(?:r)?"
    rf"|parte(?=l[oa]\b|\s+(?:esto|{_IT})\b))(?:me)?(?:l[oa])?\s+"
    rf"(?:{_THE}\b[^.?!]{{0,50}}?\s+|esto\s+|eso\s+)?en\s+(?P<into>[^.?!]{{3,80}})")
SMALLER = rx(r"\s*(?:(?:varias?|varios|unas|unos|dos|tres|mas|otras|otros|diferentes|distint[oa]s)"
             r"\s+)*(?:sub-?)?(?:proyectos?|partes?|pedazos?)(?:\s+(?:mas\s+)?(?:pequen[oa]s?"
             r"|chic[oa]s?|separad[oa]s|distint[oa]s))?\s*")
_CHILD = r"(?:partes?|sub-?\s?proyectos?|proyectos?\s+hijos?)"
_X = r"(?P<x>[^.?!;]{1,60}?)"
_UNDER = r"(?:dentro\s+del?|debajo\s+del?|bajo)"
_PART_SHAPES = [rx(p) for p in (
    rf"\b(?:guarda|pon|mete|agrega|anade|haz|deja|archiva){_LO}\s+(?:{_X}\s+)?(?:como\s+)?"
    rf"(?:una?\s+)?{_CHILD}\s+(?:del?|{_UNDER}|en)\s+(?P<y>[^.?!;]{{2,60}})",
    rf"\b(?:guarda|pon|mete|agrega|coloca|deja|mueve|archiva){_LO}\s+(?:{_X}\s+)?{_UNDER}\s+"
    r"(?P<y>[^.?!;]{2,60})",
    rf"\b{_X}\s+(?:es|son|seria|serian|debe\s+ser|deben\s+ser|sera)\s+(?:una?\s+)?{_CHILD}\s+del?"
    r"\s+(?P<y>[^.?!;]{2,60})",
    rf"\b{_X}\s+(?:va|van|deberia\s+ir|deben\s+ir)\s+{_UNDER}\s+(?P<y>[^.?!;]{{2,60}})",
    rf"\b(?P<y>{_IT})\s+(?:incluye|contiene|lleva|debe\s+incluir)\s+(?P<x>[^.?!;]{{2,80}})",
)]
_POINTING = rx(r"^(?:est[oae]s?|es[oae]s?|ell[oa]s|tod[oa]s?(?:\s+(?:esto|eso|est[oa]s|es[oa]s))?"
               r"|amb[oa]s|l[oa]s\s+dos)?$")
_LEAD = rx(r"^(?:(?:creo\s+que|yo\s+creo\s+que|bueno|entonces|tambien|ok|si|claro|por\s+favor|y"
           r"|oye|ahora)\b[,\s]*)+")
_NAMES_OUT = rx(r"\b(?:sub-?)?(?:proyectos?|partes?|metas?|tareas?)\b")
_ARTICLE = rx(r"^(?:el|la|los|las|un|una|mi|mis|lo\s+de(?:l)?)\s+")


def named_parts(text):
    """"viaje, presupuesto y los papeles": the names."""
    names = [_ARTICLE.sub("", x.strip(" .,;:!?¿¡")) for x in
             re.split(r",|;|\s+[ye]\s+|&", _NAMES_OUT.sub("", text or ""), flags=re.I)]
    return [x for x in names if x and len(x.split()) <= 4 and not _POINTING.match(x)]


def part_request(text):
    """As `projects.part_request`: (names, under what, where), or None."""
    for shape in _PART_SHAPES:
        m = shape.search(text)
        if not m:
            continue
        x = _LEAD.sub("", (m["x"] or "").strip(" ,"))
        names = [] if _POINTING.match(x) else named_parts(x)
        if not names and not _POINTING.match(x):
            continue
        return names, m["y"].strip(" .,!?"), m.span()
    return None


def parent_words(words):
    """What names the parent: "el proyecto de la mudanza" is "la mudanza"."""
    return rx(r"\b(?:proyecto|meta|plan|tarea|principal|grande|general|completo)s?\b").sub(
        "", words or "")
