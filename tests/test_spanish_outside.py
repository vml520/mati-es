"""
The morning report, weather, news, directions, events and sums, in Spanish.

    python3 -m unittest tests.test_spanish_outside

Only what is heard is checked; nothing is sent anywhere.
"""

import os
import tempfile
import time
import unittest

os.environ["MATI_HOME"] = tempfile.mkdtemp(prefix="mati-outside-")

from Mati import config as C, directions, ollin, reckon, report, weather, world  # noqa: E402
from Mati.spanish import plain  # noqa: E402

LONG = "El viento, que hace tiempo no sopla, y la lluvia y el camino. " * 400


class Base(unittest.TestCase):
    language = "es"

    def setUp(self):
        C.save_settings(language=self.language, country="MX")

    def check(self, hears, yes, no, unaccented=True):
        for text in yes:
            with self.subTest(text):
                self.assertTrue(hears(text))
                if unaccented:
                    self.assertTrue(hears(plain(text)), "without accents")
        for text in no:
            with self.subTest(text):
                self.assertFalse(hears(text))
        start = time.time()
        hears(LONG)
        self.assertLess(time.time() - start, 1)


class Report(Base):
    def test_asked_for(self):
        self.check(report.asks_for_report, (
            "Dame el informe de la mañana", "Dame el reporte de la mañana", "mi reporte, por favor",
            "¿Me das mi informe?", "Quiero el resumen del día", "Ponme al día", "¿Qué me perdí?",
            "¿Qué tienes para mí?", "¿Cómo estuvo tu noche?", "¿Qué pasó anoche?", "¿Qué hay de nuevo?",
            "reporte matutino", "Give me the morning report",
        ), (
            "Tengo que entregar mi reporte de ventas", "Dame el reporte de ventas de marzo",
            "Ponme al día con el proyecto", "¿Qué me perdí de la película?", "¿Qué pasó anoche en el juego?",
            "Mi jefe quiere un informe", "¿En qué nos quedamos?", "¿Qué tengo para hoy?",
        ))

    def test_what_is_left(self):
        for text, left in (
                ("Dame el informe de la mañana", ""),
                ("Buenos días, Mati. Dame mi reporte, por favor.", ""),
                ("Dame el informe de la mañana y pon música", "pon música"),
                ("Ponme al día, y luego dime qué es el Tonalpohualli",
                 "dime qué es el Tonalpohualli"),
                ("Reporte de la mañana. ¿Cuántos años tiene Ángel?", "Cuántos años tiene Ángel?"),
                ("Give me the morning report", "")):
            with self.subTest(text):
                self.assertEqual(report.without_request(text).lstrip("¿"), left)
                self.assertEqual(report.is_only_request(text), not left)


class Outside(Base):
    def test_weather(self):
        self.check(weather.asks_about_weather, (
            "¿Cómo está el clima?", "¿Va a llover mañana?", "¿Está lloviendo?", "¿Qué tiempo hace?",
            "¿Hace frío?", "¿Hace mucho calor afuera?", "¿Cuál es el pronóstico para hoy?",
            "¿Qué temperatura hace?", "¿Llevo paraguas?", "¿Necesito chamarra?", "¿Me llevo un suéter?",
            "¿A qué hora se mete el sol?", "¿A qué hora amanece?", "¿Va a estar nublado?",
            "¿Cómo está el tiempo en Puebla?", "¿Cómo está afuera?", "What's the weather like?",
        ), (
            "Pienso en ella todo el tiempo", "¿Cuánto tiempo falta?", "Hace mucho tiempo que no la veo",
            "El clima laboral está horrible", "Necesito un abrigo nuevo", "El bebé tiene temperatura del cuerpo alta",
            "¿Tienes tiempo?", "El pronóstico médico es bueno", "Toma sol", "Horno a temperatura del horno media",
        ))

    def test_news(self):
        self.check(world.asks_about_news, (
            "¿Qué noticias hay?", "Dame las noticias", "¿Hay alguna noticia interesante?", "noticias",
            "Noticias de hoy", "¿Cuáles son las últimas noticias?", "¿Qué hay de nuevo?", "Léeme los titulares",
            "¿Qué está pasando en el mundo?", "¿Qué pasó hoy?", "¿Hay novedades?", "any news?",
        ), (
            "Tengo buenas noticias", "Me dieron malas noticias", "¿Qué hay de nuevo en el proyecto?",
            "¿Qué pasó hoy con Laura?", "Trabajé en un noticiero", "Te tengo una gran noticia",
        ))

    def test_directions(self):
        self.check(directions.asks_about_directions, (
            "¿Cómo llego al aeropuerto?", "¿Cómo llego a Coyoacán?", "¿Qué tan lejos está Puebla?",
            "¿A qué distancia está Toluca?", "¿Cuánto se hace en coche a Cuernavaca?", "Llévame a Bellas Artes",
            "¿Cuánto tardo en llegar a Querétaro?", "¿Hay una farmacia cerca de mí?", "¿Hay algo por aquí cerca?",
            "¿Dónde está el cajero más cercano?", "Dame indicaciones para llegar al centro",
            "¿Cómo le hago para llegar a la Condesa?", "How do I get to the airport?",
        ), (
            "¿Cómo llegó a la presidencia?", "Como llego tarde, empieza sin mí", "Está cerca de mi corazón",
            "Llegamos a un acuerdo", "Hay que tomar otro camino en la vida", "¿Cómo llegamos a fin de mes?",
        ), unaccented=False)
        self.assertTrue(directions.asks_about_directions("como llego al aeropuerto"))

    def test_events(self):
        self.check(ollin.asks_about_events, (
            "¿Hay conciertos este fin?", "¿Qué hay esta noche?", "¿Qué podemos hacer este fin de semana?",
            "¿Hay eventos cerca?", "Quiero boletos para el teatro", "¿Dónde hay música en vivo?", "any events?",
        ), ("Es una tarea gigante", "El evento de tu boda fue bonito", "Compré boletos para Oaxaca"))


class Sums(Base):
    def test_routed(self):
        for text, problem in (
                ("Factoriza 91", "factor 91"), ("¿Cuáles son los factores de 360?", "factor 360"),
                ("¿Es primo 97?", None), ("¿Es 97 primo?", "is prime 97"), ("¿El 97 es primo?", "is prime 97"),
                ("El 91 es primo", None), ("¿Es 97 un número primo?", "is prime 97"),
                ("máximo común divisor de 12 y 18", "gcd 12 18"),
                ("mínimo común múltiplo de 4 y 6", "lcm 4 6"), ("¿Cuál es el factorial de 5?", "factorial 5"),
                ("¿Cuánto es 5 por 5?", "evaluate 5 * 5"), ("¿Cuánto es 1,500 entre 3?", "evaluate 1500 / 3"),
                ("cuánto es 7 más 8 menos 2", "evaluate 7 + 8 - 2"),
                ("¿Cuánto es el 15% de 300?", "evaluate 300 * 15 / 100"),
                ("tabla de verdad de p y q", "truth table p and q"),
                ("p implica q, p, por lo tanto q", "inference p implies q, p therefore q"),
                ("¿p o q es equivalente a q o p?", "equiv p or q ; q or p"),
                ("¿Es 1 kilo equivalente a 2 libras?", None), ("¿Qué es un número primo?", None),
                ("Mi primo tiene 23 años", None), ("Bajó 30% de 2023 a 2024", None),
                ("Fui 3 veces por 2 días", None), ("Estoy cansado, por lo tanto me voy", None),
                ("factoriza 99999999", None), ("What is 3 + 4?", "evaluate 3 + 4")):
            with self.subTest(text):
                if text == "¿Es primo 97?":
                    problem = "is prime 97"
                self.assertEqual(reckon.route(text), problem)
        self.assertEqual(reckon.reckon("¿Cuánto es 12 por 12?")["result"], 144)
        self.assertIs(reckon.reckon("p implica q, p, por lo tanto q")["result"], True)
        start = time.time()
        reckon.route(LONG)
        self.assertLess(time.time() - start, 1)


class English(Base):
    """With the language set to English, none of this is heard."""
    language = "en"

    def test_nothing_spanish(self):
        for hears, text in (
                (report.asks_for_report, "Dame el informe de la mañana"),
                (weather.asks_about_weather, "¿Llevo paraguas?"),
                (world.asks_about_news, "Léeme los titulares"),
                (directions.asks_about_directions, "Llévame a Bellas Artes"),
                (ollin.asks_about_events, "¿Dónde hay música en vivo?"),
                (reckon.route, "Factoriza 91")):
            with self.subTest(text):
                self.assertFalse(hears(text))


if __name__ == "__main__":
    unittest.main()
