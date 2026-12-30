"""
Music, radio, podcasts and films, asked for in Spanish.

    python3 -m unittest tests.test_spanish_media

Plays nothing and asks no directory: both are stood in for.
"""

import datetime
import os
import tempfile
import time
import unicodedata
import unittest
from unittest import mock

os.environ["MATI_HOME"] = tempfile.mkdtemp(prefix="mati-media-")

from Mati import archive_org, dj, local_media, media, positions, radio  # noqa: E402
from Mati import config as C  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        C.save_settings(language="es", country="MX")
        media._CARRIED_ON.clear()


class Heard(Base):
    def heard(self, text, **want):
        got = media.hears(text)
        self.assertIsNotNone(got, text)
        self.assertEqual({k: got.get(k) for k in want}, want, text)

    def test_play(self):
        for text, kind, what, genre in (
                ("pon música", "radio", "", None),
                ("prende el radio", "radio", "", None),
                ("ponme unas cumbias por favor", "radio", "cumbias", "cumbia"),
                ("¿puedes poner música clásica?", "track", "clásica", "classical"),
                ("pon algo de Alicia Keys", None, "Alicia Keys", None),
                ("pon Los Ángeles Azules", None, "Los Ángeles Azules", None),
                ("pon Radio Fórmula", "radio", "Radio Fórmula", None),
                ("pon el podcast Radio Ambulante", "podcast", "Radio Ambulante", None),
                ("pon un podcast sobre películas actuales", "podcast",
                 "películas actuales", None),
                ("quiero ver un documental sobre Teotihuacán", "film", "Teotihuacán",
                 None),
                ("pon una película de vaqueros", "film", "westerns", None),
                ("pon películas viejas", "film", "old", None),
                ("reproduce luis miguel", None, "luis miguel", None)):
            self.heard(text, verb="play", kind=kind, what=what, genre=genre)

    def test_ones_own_files(self):
        self.heard("pon mis videos", mine="soft", mine_kind="video")
        self.heard("pon La Bamba de mis archivos", mine="strong", mine_what="La Bamba")
        self.heard("agrega ~/Movies a mis carpetas", verb="folder_add", path="~/Movies")
        self.heard("¿qué hay en mis carpetas?", verb="mine_list")

    def test_controls(self):
        for verb, texts in {
                "pause": ("pausa", "ponle pausa a la película"),
                "resume": ("reanuda", "sigue con la música"),
                "stop": ("para la música", "apaga el radio", "cállate"),
                "louder": ("súbele", "súbele un poco al volumen"),
                "softer": ("baja el volumen", "más bajito"),
                "what": ("¿qué está sonando?", "¿qué canción es esta?"),
                "next": ("siguiente estación", "pon otra cosa"),
                "back": ("la anterior", "regresa a la estación anterior"),
                "listing": ("¿qué estaciones encontraste?",),
                "presets": ("¿cuáles son mis favoritas?",),
                "setup_music": ("lee mi música",)}.items():
            for text in texts:
                self.heard(text, verb=verb)
        self.heard("guárdala como favorita 3", verb="save_preset", slot=3)
        self.heard("guarda esta estación", verb="save_preset", slot=None)
        self.heard("pon la favorita tres", verb="play", slot=3)
        self.heard("pon la segunda", verb="nth", n=2)
        self.heard("pon la estación de ayer", verb="played_when", when="ayer")

    def test_ordinary_talk_starts_nothing(self):
        for text in (
                "pon la mesa", "pon la ropa en la lavadora", "ponme un ejemplo",
                "ponme al día", "ponme un recordatorio para ver la película",
                "pon un presupuesto de 500 para música", "toca la guitarra muy bien",
                "quiero ver a mi mamá", "quiero ver una película con mi mamá el sábado",
                "anoche puse música y me dormí", "¿qué película me recomiendas?",
                "hice una playlist para mi boda", "hicimos un stop en Puebla",
                "para el lunes necesito la presentación", "continúa con el cuento",
                "guarda mi receta favorita", "apaga la luz", "no pongas música",
                "pon Puebla en vez de Oaxaca", "vamos a ver qué pasa",
                "¿qué recuerdas de nuestra conversación anterior?",
                "busca información sobre la película Roma"):
            self.assertIsNone(media.hears(text), text)

    def test_english_still_works(self):
        self.heard("play some jazz", verb="play", genre="jazz")
        self.heard("next station", verb="next")
        C.save_settings(language="en")
        self.assertIsNone(media.hears("pon música"))

    def test_long_text_is_read_quickly(self):
        start = time.time()
        for piece in ("pon la ", "mas ", "la estacion ", "por favor "):
            media.hears(piece * 5000)
        self.assertLess(time.time() - start, 2)


class Done(Base):
    def test_the_directory_gets_its_tag_and_the_person_their_word(self):
        with mock.patch.object(radio, "near", return_value=[]) as near, \
                mock.patch.object(radio, "by_genre", return_value=[]), \
                mock.patch.object(radio, "search", return_value=[]):
            said = media.answer(media.hears("pon música clásica"))
        self.assertEqual(near.call_args.kwargs["tag"], "classical")
        self.assertIn("“clásica”", said)

    def test_from_the_beginning_after_a_film_was_picked_up(self):
        film = {"say": "Roma.", "play_video": {"url": "/media/file/1", "title": "Roma"}}
        for language, words in (("es", "desde el principio"),
                                ("en", "from the beginning")):
            C.save_settings(language=language)
            media._CARRIED_ON.clear()
            self.assertIsNone(media.hears(words))
            with mock.patch.object(media, "_answer", return_value=film), \
                    mock.patch.object(positions, "place", return_value=600), \
                    mock.patch.object(positions, "forget") as forget:
                first = media.answer({"verb": "play"})
                self.assertEqual(first["play_video"]["start"], 600)
                self.assertIn(words, first["say"])
                again = media.answer(media.hears(words))
            forget.assert_called_once()
            self.assertEqual(again["play_video"], film["play_video"])
            self.assertIsNone(media.hears(words))

    def test_yesterday_afternoon(self):
        at = datetime.datetime.now().astimezone().replace(hour=15) \
            - datetime.timedelta(days=1)
        rows = [{"name": "Noche", "when": at.replace(hour=22)},
                {"name": "Tarde", "when": at}]
        with mock.patch.object(dj, "history", return_value=rows):
            self.assertEqual(dj.what_played("ayer en la tarde")["name"], "Tarde")
            self.assertEqual(dj.what_played("anoche")["name"], "Noche")
            self.assertIsNone(dj.what_played("hoy"))

    def test_titles_match_without_accents(self):
        shows = [{"title": "La Película"}, {"title": "Café Tacvba en vivo"}]
        self.assertEqual(media._best_match("cafe tacvba", shows), shows[1])
        apart = unicodedata.normalize("NFD", "Canción Mixteca")
        self.assertEqual(local_media._words(apart), ["mixteca"])

    def test_films(self):
        self.assertTrue(archive_org.asks_about_films("¿Qué podemos ver hoy?"))
        self.assertTrue(archive_org.asks_about_films("quiero una peli"))
        self.assertFalse(archive_org.asks_about_films("a ver qué dice el doctor"))


if __name__ == "__main__":
    unittest.main()
