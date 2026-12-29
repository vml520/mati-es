"""
What changes with the country: the crisis line, units, dates, money, services.

The country and the language are two settings, `config.country()` and
`config.language()`, and neither is worked out from the other here. Someone in
Tucson may want Spanish, and still needs US stores and 988.

⚠️ NOTHING ELSE MAY HOLD ITS OWN CRISIS LINE. A number written in two places is
a number that will be wrong in one of them.

⚠️ A SERVICE THAT IS OFF MUST SAY SO, never answer with an empty list: "no
deals near you" would be a claim about shops nobody looked at.
"""

from __future__ import annotations

from . import config as C
from .text import t

# `date` and `short_date` name lines in `text/`. The words belong to the
# language, not to the country, so only the order is chosen here.
#
# ⚠️ BOTH COUNTRIES WRITE MONEY AS $1,234.50. What the sign means is `currency`,
# and stored amounts carry no currency: changing country relabels them and
# converts nothing.
_FACTS = {
    "US": {
        # Call, text or chat, 24 hours, free and confidential. In Spanish:
        # press 2 on a call, or text AYUDA.
        # https://www.samhsa.gov/mental-health/988
        # https://988lifeline.org/interpretation-services/servicios-en-espanol/
        "crisis": {"name": "988 Suicide & Crisis Lifeline", "number": "988",
                   "emergency": "911"},
        "units": "imperial",
        "currency": "USD", "money": "${}",
        "date": "date.day_month", "short_date": "date.day_month_short",
        "off": frozenset(),
    },
    "MX": {
        # Free, confidential, open 24 hours, every day of the year:
        # https://www.gob.mx/conasama/articulos/linea-de-la-vida-800-911-2000
        # https://www.morelos.gob.mx/ultimas-noticias/refuerzan-autoridades-sanitarias-medidas-de-prevencion-ante-conductas-suicidas-durante-este-fin-de-ano
        # https://www.cndh.org.mx/sites/default/files/documentos/2025-09/FRI_SEPT_10-1.pdf
        "crisis": {"name": "Línea de la Vida", "number": "800 911 2000",
                   "emergency": "911"},
        "units": "metric",
        "currency": "MXN", "money": "${}",
        "date": "date.day_month", "short_date": "date.day_month_short",
        # Flipp takes any five digits, and Mexican postal codes have five, so
        # it could answer a Mexican code with a US town's deals.
        "off": frozenset({"flipp"}),
    },
}


def _facts():
    return _FACTS[C.country()]


def crisis_line():
    """{"country", "name", "number", "emergency"} for the country Mati is set to."""
    return dict(_facts()["crisis"], country=C.country())


def other_crisis_line():
    """The other country's line while no country has been chosen, else None.
    Until then Mati does not know which one can be dialled."""
    if C.country_is_chosen():
        return None
    other = next(c for c in _FACTS if c != C.country())
    return dict(_FACTS[other]["crisis"], country=other)


def service_on(name):
    """False when a service does not cover this country. Known by module name."""
    return name not in _facts()["off"]


def units(place_units=None):
    """"imperial" or "metric". `place_units` is what the saved place uses.

    ⚠️ THE PLACE DECIDES UNTIL A COUNTRY IS CHOSEN. Someone who has never opened
    the setting, and saved Tucson, reads Fahrenheit; the starting country must
    not switch them to Celsius.
    """
    if C.country_is_chosen():
        return _facts()["units"]
    return place_units or "metric"


def currency():
    """The ISO 4217 code of the money amounts are in."""
    return _facts()["currency"]


def money(cents):
    """Integer cents as this country writes money: "$1,234.50", "-$3.00"."""
    if cents is None:
        return "—"
    c = abs(int(cents))
    amount = _facts()["money"].format(f"{c // 100:,}.{c % 100:02d}")
    return f"-{amount}" if cents < 0 else amount


def date(d, short=False):
    """A day and its month, in this country's order: "14 March", "14 Mar"."""
    return t(_facts()["short_date" if short else "date"], d=d)
