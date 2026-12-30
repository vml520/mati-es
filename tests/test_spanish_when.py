"""
Reminders and questions about the clock, asked in Spanish.

    python3 -m unittest tests.test_spanish_when

Runs no model. The clock is held at Wednesday 6 January 2027, 10:00.
"""

import datetime as dt
import os
import tempfile
import time
import unittest

os.environ["MATI_HOME"] = tempfile.mkdtemp(prefix="mati-when-")

from Mati import clock, schedule  # noqa: E402
from Mati import config as C  # noqa: E402
from Mati.text import told  # noqa: E402

NOW = dt.datetime(2027, 1, 6, 10, 0)


def asked(text, hour=10):
    """"what @ day hour", "what @ ?" with no time, None for no reminder."""
    got = schedule.read_reminder(text, now=NOW.replace(hour=hour).timestamp())
    if got is None:
        return None
    what, when = got
    if when is None:
        return f"{what} @ ?"
    return f"{what} @ {dt.datetime.fromtimestamp(when):%d/%m %H:%M}"


class Spanish(unittest.TestCase):
    def setUp(self):
        C.save_settings(language="es")
        self.addCleanup(C.save_settings, language="es")

    def each(self, cases, hour=10):
        for text, want in cases.items():
            with self.subTest(said=text):
                self.assertEqual(asked(text, hour), want)


class Reminders(Spanish):
    def test_the_ways_of_asking(self):
        self.each({
            "Recuérdame pagar la luz mañana a las 5": "pagar la luz @ 07/01 17:00",
            "recuerdame pagar la luz manana a las 5": "pagar la luz @ 07/01 17:00",
            "acuérdame de llamar a Íñigo en 2 horas": "llamar a Íñigo @ 06/01 12:00",
            "avísame en 20 minutos que saque el pan":
                "que saque el pan @ 06/01 10:20",
            "¿Me puedes recordar mañana a las 9 llamar a mi mamá?":
                "llamar a mi mamá @ 07/01 09:00",
            "ponme un recordatorio para mañana a las 8 de la noche para llamar "
            "a José": "llamar a José @ 07/01 20:00",
            "recuérdame que tengo que pagar la renta el 1":
                "pagar la renta @ 01/02 09:00",
            "mañana tengo cita con el doctor, recuérdamelo en la noche":
                "mañana tengo cita con el doctor @ 06/01 20:00",
            "mañana a las 5 recuérdame llamar a Ana": "llamar a Ana @ 07/01 17:00",
        })

    def test_the_hour(self):
        self.each({
            "recuérdame a las tres y media salir": "salir @ 06/01 15:30",
            "recuérdame al cuarto para las 3 salir": "salir @ 06/01 14:45",
            "recuérdame diez para las cinco salir": "salir @ 06/01 16:50",
            "recuérdame a las 7 menos cuarto salir": "salir @ 06/01 18:45",
            "recuérdame a las 15:30 salir": "salir @ 06/01 15:30",
            "recuérdame a las 6 p.m. salir": "salir @ 06/01 18:00",
            "recuérdame a las dos de la madrugada salir": "salir @ 07/01 02:00",
            "recuérdame a las 12 del día salir": "salir @ 06/01 12:00",
            "recuérdame a las 12 de la noche salir": "salir @ 07/01 00:00",
            "recuérdame en hora y media salir": "salir @ 06/01 11:30",
            "recuérdame en tres cuartos de hora salir": "salir @ 06/01 10:45",
            "recuérdame a las 8 salir": "salir @ 06/01 20:00",
        })

    def test_the_day(self):
        self.each({
            "recuérdame mañana en la mañana salir": "salir @ 07/01 09:00",
            "recuérdame en la mañana salir": "salir @ 07/01 09:00",
            "recuérdame pasado mañana salir": "salir @ 08/01 09:00",
            "recuérdame el viernes a las 5 salir": "salir @ 08/01 17:00",
            "recuérdame el miércoles salir": "salir @ 13/01 09:00",
            "recuérdame el lunes que entra salir": "salir @ 11/01 09:00",
            "recuérdame el lunes 11 de enero salir": "salir @ 11/01 09:00",
            "recuérdame el 15/02 salir": "salir @ 15/02 09:00",
            "recuérdame de hoy en ocho salir": "salir @ 13/01 09:00",
            "recuérdame a fin de mes salir": "salir @ 31/01 09:00",
            "recuérdame en 3 días salir": "salir @ 09/01 10:00",
            "recuérdame hoy en la tarde salir": "salir @ 06/01 16:00",
        })

    def test_a_time_that_belongs_to_the_task_stays_in_it(self):
        self.each({
            "recuérdame mañana que el viernes a las 5 tengo cita":
                "el viernes a las 5 tengo cita @ 07/01 09:00",
            "recuérdame a las 8 que mañana tengo examen":
                "mañana tengo examen @ 06/01 20:00",
            "recuérdame mañana reservar mesa para las 8":
                "reservar mesa para las 8 @ 07/01 09:00",
            "recuérdame llamar mañana antes de las 5":
                "llamar antes de las 5 @ 07/01 09:00",
            "recuérdame hacer la tarea del viernes":
                "hacer la tarea del viernes @ ?",
            "recuérdame llamar a Domingo mañana": "llamar a Domingo @ 07/01 09:00",
        })

    def test_refused_rather_than_guessed(self):
        self.each({
            "recuérdame comprar leche": "comprar leche @ ?",
            "recuérdame ahorita comprar leche": "ahorita comprar leche @ ?",
            "recuérdame comprar leche al rato": "comprar leche al rato @ ?",
            "recuérdame en ocho días pagar": "pagar @ ?",
            "recuérdame antes de las 5 pagar": "pagar @ ?",
            "recuérdame reservar mesa para las 8": "reservar mesa para las 8 @ ?",
            "recuérdame el 31 de febrero pagar": "pagar @ ?",
            "recuérdame el martes 11 de enero pagar": "pagar @ ?",
            "recuérdame mañana viernes pagar": "pagar @ ?",
            "recuérdame una hora antes de la junta": "la junta @ ?",
        })
        self.each({"recuérdame hoy a las 3 pm pagar": "pagar @ ?",
                   "recuérdame hoy a las 9 pagar": "pagar @ 06/01 21:00"}, 17)

    def test_one_that_repeats_is_not_taken_as_one_that_does_not(self):
        for text in ("recuérdame todos los días a las 8 tomar la pastilla",
                     "recuérdame tomar la pastilla cada 8 horas",
                     "recuérdame los lunes sacar la basura"):
            with self.subTest(said=text):
                self.assertTrue(asked(text).endswith("@ ?"))
                self.assertTrue(schedule.asks_to_repeat(text))
        for text in ("recuérdame comprar el diario mañana",
                     "recuérdame mañana que los lunes hay junta"):
            with self.subTest(said=text):
                self.assertFalse(schedule.asks_to_repeat(text))
                self.assertIn("07/01 09:00", asked(text))

    def test_what_is_not_a_reminder(self):
        for text in ("¿Me recuerdas?", "me recuerdas a mi hermano",
                     "avísame cuando termines", "avísame si llueve mañana",
                     "no me recuerdes eso mañana", "recuérdame, ¿qué día es hoy?",
                     "recuérdame que día es", "recuérdame cómo se llama mi doctor",
                     "mi mamá va a recordarme mañana la cita",
                     "¿te acuerdas de lo que te dije mañana?"):
            with self.subTest(said=text):
                self.assertIsNone(asked(text))

    def test_english_still_works(self):
        self.assertEqual(asked("remind me to call Ana tomorrow at 5 pm"),
                         "call Ana @ 07/01 17:00")

    def test_a_pasted_page_does_not_hold_up_the_turn(self):
        for text in ("recuérdame " + "a las 5 mañana el viernes " * 4000,
                     "a las 5 mañana " * 3000 + "recuérdame",
                     "qué día y " * 9000):
            start = time.time()
            schedule.read_reminder(text)
            clock.route(text)
            self.assertLess(time.time() - start, 2)

    def test_a_far_day_is_said_with_its_date(self):
        today = NOW.date()
        self.assertEqual(told.when_day(NOW + dt.timedelta(2), today), "viernes")
        self.assertEqual(told.when_day(NOW + dt.timedelta(9), today),
                         "viernes 15 de enero")


class TheClock(Spanish):
    def said(self, text):
        r = clock.route(text)
        return r and clock.say(r, text, NOW.timestamp())[0]

    def test_now(self):
        for text, want in {
            "¿Qué hora es?": "Son las 10:00 (10:00 am).",
            "que horas son": "Son las 10:00 (10:00 am).",
            "¿Qué día es hoy?": "Hoy es miércoles 6.",
            "¿A cuántos estamos?": "Hoy es miércoles 6 de enero de 2027.",
            "¿En qué mes estamos?": "Estamos en enero.",
            "Mati, dime la fecha de hoy": "Hoy es miércoles 6 de enero de 2027.",
            "¿Hoy es lunes?": "No, hoy es miércoles.",
            "¿Es de día o de noche?": "Es de mañana.",
        }.items():
            with self.subTest(said=text):
                self.assertEqual(self.said(text), want)
                self.assertTrue(clock.only(text))

    def test_when_they_talked(self):
        for text, want in {
            "¿Cuántos años tienes?": {"kind": "first", "age": True},
            "¿Cuándo nos conocimos?": {"kind": "first", "age": False},
            "¿Cuándo hablamos por última vez?": {"kind": "last", "how_long": False},
            "¿Hace cuánto que no hablamos?": {"kind": "last", "how_long": True},
            "¿De qué hablamos ayer?": {"kind": "day", "day": "yesterday"},
            "¿Qué platicamos el lunes?": {"kind": "day", "day": "monday"},
            "¿Platicamos la semana pasada?": {"kind": "week", "week": "last"},
        }.items():
            with self.subTest(said=text):
                self.assertEqual(clock.route(text), want)

    def test_not_for_this_clock(self):
        for text in ("¿Qué hora es en Tokio?", "¿Qué día es la junta?",
                     "¿Qué día es mañana?", "¿Qué año fue la Revolución?",
                     "¿Cuándo hablamos por última vez de física?",
                     "Hablamos ayer con el banco", "buenos días", "qué día tan bonito",
                     "Cuando nos conocimos hacía frío.", "¿El examen es lunes?"):
            with self.subTest(said=text):
                self.assertIsNone(clock.route(text))

    def test_a_question_with_more_in_it_goes_to_the_model_too(self):
        text = "¿Qué hora es y cómo está el clima?"
        self.assertTrue(clock.route(text))
        self.assertFalse(clock.only(text))
        self.assertIn("miércoles 6 de enero", clock.block(
            clock.route(text), NOW.timestamp()))

    def test_english_still_works(self):
        self.assertEqual(self.said("What day is it?"), "Hoy es miércoles 6.")


class Questions(Spanish):
    def test_turning_matis_questions_off_and_on(self):
        for text, want in {
            "Ya no me hagas preguntas": "off", "deja de preguntarme": "off",
            "ya no puedes hacerme preguntas": "off",
            "ya puedes hacerme preguntas": "on",
            "hazme preguntas otra vez": "on",
            "no me preguntes por qué": None, "tengo dos preguntas": None,
        }.items():
            with self.subTest(said=text):
                self.assertEqual(schedule.reads_ask_control(text), want)


class English(unittest.TestCase):
    def test_nothing_spanish_is_heard_in_english(self):
        C.save_settings(language="en")
        self.addCleanup(C.save_settings, language="es")
        self.assertIsNone(asked("recuérdame pagar la luz mañana a las 5"))
        self.assertIsNone(clock.route("¿Qué hora es?"))
        self.assertIsNone(schedule.reads_ask_control("ya no me hagas preguntas"))


if __name__ == "__main__":
    unittest.main()
