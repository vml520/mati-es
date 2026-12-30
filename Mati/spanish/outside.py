"""
The report, the sky, the news, the way somewhere and what is on, in Spanish.

Each name here answers the question its English list answers in `report`,
`weather`, `world`, `directions` and `ollin`.

⚠️ THE WEATHER IS A NETWORK REQUEST WITH A PLACE IN IT, and "tiempo" is mostly
hours and not sky, so "todo el tiempo" must not send one.
"""

from __future__ import annotations

import re

from . import POLITE, plain, tidy

# ── the morning report ──────────────────────────────────────────────────────

_REPORT = re.compile(
    r"\b(?:informe|reporte|resumen)\s+(?:de\s+(?:la\s+manana|hoy|esta\s+manana)|del\s+dia(?!\s+del?\b)|matutino"
    r"|diario|de\s+noticias\s+y\s+pendientes)\b"
    # ⚠️ "MI REPORTE DE VENTAS" IS WORK OF THE PERSON'S OWN.
    r"|\b(?:dame|dime|leeme|muestrame|ensename|quiero|veamos|a\s+ver|quiero\s+ver|puedes\s+darme"
    r"|me\s+das|ya\s+esta|tienes)\s+(?:mi|el|tu)\s+(?:informe|reporte)\b"
    r"(?!\s+(?:del?|para|sobre|que)\b)"
    rf"|^\W*(?:{POLITE}\W+)?(?:mi|el|tu)\s+(?:informe|reporte)(?:\W+{POLITE})?\W*$"
    r"|\bpon(?:me|nos)\s+al\s+(?:dia|corriente|tanto)\b(?!\s+(?:con|de|sobre|en)\b)"
    r"|\bque\s+me\s+perdi\b(?!\s+(?:de|en)\b)|\bque\s+me\s+tienes\b(?=\s*(?:$|[?.!,]|para\s+hoy))|\bque\s+tienes\s+para\s+mi\b"
    # "What's new" is the report as well as the news, as in English.
    r"|\bque\s+hay\s+de\s+nuevo\b(?!\s+(?:en|con|de|sobre)\b)"
    r"|\bque\s+paso\s+(?:anoche|en\s+la\s+noche)\s*(?=$|[?.!,])"
    r"|\bcomo\s+(?:estuvo|pasaste|te\s+fue\s+en)\s+(?:tu|la)\s+noche\b")
_FILLER = re.compile(
    rf"\b(?:{POLITE}|puedes|podrias|quiero|dame|dime|darme|muestrame|leeme|ensename|me|mi|el|la|los"
    r"|las|un|una|es|esta|este|esto|hoy|manana|hola|buenos|buenas|buen|dias?|tardes|noches|oye|ok"
    r"|bueno|y|e|luego|despues|ahora|ahorita|ya|de|del|en|a|al|ver|para|lo|que|tambien|primero"
    r"|si|se|como)\b")
_JOIN = re.compile(r"([^,;.?!]*?)\s*(?:[,;.?!]|\b(?:y|e|luego|despues|tambien)\b)\s*")


def asks_for_report(text):
    return bool(_REPORT.search(plain(tidy(text))))


def _substantive(text):
    from .. import config as C
    t = _FILLER.sub(" ", plain(text))
    t = re.sub(rf"\b{re.escape(plain(C.assistant_name()))}\b", " ", t)
    return bool(re.search(r"[a-z0-9]", t))


def without_request(text):
    """As `report.without_request`: what is left to answer, as it was typed."""
    t = tidy(text)
    for m in reversed(list(_REPORT.finditer(plain(t)))):
        t = t[:m.start()] + " " + t[m.end():]
    t = tidy(t)
    while True:
        m = _JOIN.match(plain(t))
        if not m or not m.end() or _substantive(t[:m.end(1)]):
            break
        t = t[m.end():]
    t = t.strip(" ,.;:-—–")
    return t if _substantive(t) else ""


# ── the sky ─────────────────────────────────────────────────────────────────

_WEATHER = re.compile(
    r"\bclima\b(?!\s+(?:laboral|organizacional|politico|social|de\s+(?:miedo|tension|confianza"
    r"|trabajo|violencia)))"
    r"|\bpronostico\b(?!\s+(?:medico|reservado|de\s+vida))"
    r"|\btemperatura\b(?!\s+(?:corporal|del\s+(?:cuerpo|horno|agua|bebe)))"
    r"|\b(?:va\s+a|ira\s+a|puede|podria|quiere|sigue|esta|estaba|empezo\s+a)\s+(?:llover|lloviendo"
    r"|nevar|nevando|granizar|granizando|lloviznar|lloviznando)\b|\b(?:llueve|llovera|nevara)\b"
    r"|\blluvias?\s+(?:hoy|manana|en\s+la\s+(?:tarde|noche))\b|\bprobabilidad\s+de\s+lluvia\b"
    r"|\b(?:hace|hara|haciendo|va\s+a\s+hacer|hay)\s+(?:(?:mucho|tanto|bastante|un\s+poco\s+de|muchisimo"
    r"|algo\s+de)\s+)?(?:frio|calor|sol|viento)\b"
    r"|\bque\s+(?:tanto|tan)\s+(?:frio|calor|caliente|humedo)\b|\bque\s+tiempo\s+(?:hace|hara|va\s+a\s+hacer)\b"
    r"|\bcomo\s+(?:esta|estara|va\s+a\s+estar|viene)\s+(?:el\s+(?:tiempo|dia|cielo)|(?:alla\s+)?afuera)\b"
    r"|\b(?:llev(?:o|ar|arme|e)|necesit(?:o|are)|ocupo|sac(?:o|ar)|hace\s+falta|va\s+a\s+hacer\s+falta|"
    r"me\s+pongo)\s+(?:(?:el|la|un|una|mi)\s+)?(?:paraguas|sombrilla|chamarra|sueter|abrigo|impermeable)"
    r"\b(?!\s+(?:nuev|para\s+(?:la|el)\s+(?:boda|fiesta)))"
    r"|\b(?:esta|estara|va\s+a\s+estar|sigue)\s+(?:(?:muy|medio|algo)\s+)?(?:nublado|soleado|despejado"
    r"|lluvioso|humedo)\b"
    r"|\ba\s+que\s+hora\s+(?:(?:sale|se\s+mete|se\s+pone|se\s+oculta)\s+el\s+sol|amanece|anochece"
    r"|oscurece|se\s+hace\s+de\s+noche)\b|\bpuesta\s+de(?:l)?\s+sol\b|\bsalida\s+del\s+sol\b")

# ── the news ────────────────────────────────────────────────────────────────

_NEWS = re.compile(
    rf"\b(?:que|hay|las|los|ultimas|alguna|algunas|dame|dime|leeme|cuentame|quiero|tienes|traes|sabes)\s+"
    rf"(?:(?!buenas|malas|grandes)[a-z]+\s+){{0,2}}noticias?\b|^\W*noticias\b"
    rf"|\bnoticias\s+(?:de\s+(?:hoy|ultima\s+hora|mexico|esta\s+(?:manana|semana))|del\s+(?:dia|mundo|pais))\b"
    r"|\b(?:los\s+)?titulares\b(?=\s*(?:$|[?.!,]|de\s+hoy|del\s+dia))|\bencabezados\s+del?\s+(?:hoy|dia)\b"
    r"|\bque\s+hay\s+de\s+nuevo\b(?!\s+en\s+(?:el|mi|la)\s+(?:proyecto|trabajo))"
    r"|\b(?:que|algo|hay)\s+(?:de\s+)?novedades\b|^\W*(?:hay\s+)?(?:algo\s+nuevo|novedades)\W*$"
    r"|\bque\s+(?:esta|ha|anda)\s+pasa(?:ndo|do)\s+(?:hoy\s+)?en\s+(?:el\s+mundo|el\s+pais|mexico)\b"
    r"|\bque\s+paso\s+(?:hoy(?=\s*(?:$|[?.!,]))|(?:hoy\s+)?en\s+el\s+(?:mundo|pais)\b)"
    r"|\bactualidad\s+(?:mundial|nacional|del\s+(?:mundo|pais))\b")

def weather(text):
    return bool(_WEATHER.search(plain(tidy(text))))


def news(text):
    return bool(_NEWS.search(plain(tidy(text))))


# ── the way there ───────────────────────────────────────────────────────────

_WAY = re.compile(
    r"\bcomo\s+(?:llego|llegamos|se\s+llega|puedo\s+llegar|podemos\s+llegar|le\s+hago\s+para\s+llegar"
    r"|me\s+voy|nos\s+vamos|puedo\s+ir)\s+(?:a|al|hasta|de|desde)\b(?!\s+(?:tiempo|un\s+acuerdo|fin\s+de))"
    r"|\bque\s+tan\s+(?:lejos|cerca)\b|\ba\s+que\s+distancia\b|\bcuant[oa]s?\s+(?:kilometros|cuadras)\b"
    r"|\bcuanto\s+(?:tiempo\s+)?(?:se\s+hace|me\s+hago|nos\s+hacemos|hago|tardo|tarda|se\s+tarda|falta"
    r"|es)\s+(?:(?:en|para)\s+)?(?:llegar\s+a|en\s+(?:coche|carro|camion|metro|bici|auto)\s+a|de\s+aqui\s+a"
    r"|caminando)"
    r"|\b(?:ruta|camino)\s+(?:mas\s+\w+\s+)?(?:para|a|al|hacia|hasta)\s+(?:llegar|ir|el|la|mi|casa)\b"
    r"|\bllevame\s+(?:a|al|hasta)\b|\bindicaciones\s+para\s+(?:llegar|ir)\b|\bpor\s+donde\s+me\s+voy\b"
    r"|\bcerca\s+de\s+(?:aqui|mi(?=\s*(?:$|[?.!,]))|mi\s+(?:casa|trabajo|oficina|hotel))\b"
    r"|\b(?:aqui|por\s+aqui)\s+cerca\b|\bpor\s+aqui\b(?=\s*[?])|\bmas\s+cercan[oa]s?\b")


def way(text):
    # "Cómo llegó" is somebody else arriving.
    t = tidy(text)
    m = _WAY.search(plain(t))
    return bool(m) and "llegó" not in t[m.start():m.end()].lower()


_EVENTS = re.compile(
    r"\b(?:conciertos?|tocadas?|cartelera|musica\s+en\s+vivo|palenques?)\b"
    r"|\bque\s+(?:hay|se\s+puede\s+hacer|podemos\s+hacer|puedo\s+hacer|hacemos)\s+(?:de\s+bueno\s+)?"
    r"(?:esta\s+noche|hoy\s+en\s+la\s+noche|este\s+fin(?:\s+de\s+semana)?|en\s+la\s+ciudad)\b"
    r"|\beventos?\s+(?:cerca|hoy|esta\s+noche|este\s+fin|en\s+la\s+ciudad)\b|\bhay\s+(?:algun\s+)?eventos?\b"
    r"|\bboletos\s+para\s+(?:el\s+|la\s+)?(?:show|teatro|obra|partido|lucha|festival|funcion)")


def events(text):
    return bool(_EVENTS.search(plain(tidy(text))))
