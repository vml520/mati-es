"""
What is said to Mati about itself, what it has read and what is being written,
in Spanish.

    python3 -m unittest tests.test_spanish_itself
"""

import os
import tempfile
import time
import unittest

HOME = tempfile.mkdtemp(prefix="mati-itself-")
os.environ["MATI_HOME"] = HOME

from Mati import (bridge, clarify, config as C, continuity, correction, desk, drafts,  # noqa: E402
                  encyclopedia, library, notes, rapport, selfdoc, smalltalk, speaker)
from Mati.spanish import plain  # noqa: E402

LONG = "No sé si recuerdas la historia de la carta que escribí, no el libro. " * 350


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


class Itself(Base):
    def test_memory(self):
        self.check(continuity.asked, (
            "¿Te acuerdas de mí?", "¿Tienes memoria?", "¿Recuerdas lo que te dije?", "¿De qué hablamos ayer?",
            "¿Qué sabes de mí?", "¿Te acuerdas de lo que hablamos antes, o empiezas de cero cada vez?",
            "¿Se te olvida todo entre conversaciones?", "¿Qué recuerdas?", "Do you remember me?",
        ), (
            "Recuérdame pagar la luz", "¿Me puedes recordar mañana a las 9 llamar a mi mamá?",
            "Hablamos ayer con el banco", "Cada vez que hablamos me río", "Acuérdate de comprar leche", "No olvides la cita",
            "Hazme un recordatorio de lo que hablamos", "Mi abuela perdió la memoria", "¿Qué hora es?",
        ))
        for text, only in (
                ("¿Tienes memoria?", True), ("Hola, ¿guardas recuerdos entre conversaciones?", True),
                ("¿Te acuerdas de lo que hablamos antes, o empiezas de cero cada vez?", True),
                ("¿Qué sabes de mí?", False), ("¿Tienes memoria? ¿Cómo se llama mi perro?", False)):
            with self.subTest(text):
                self.assertEqual(continuity.is_only_question(text), only)
        self.check(continuity.asks_how_many,
                   ("¿Cuántos recuerdos tienes?", "¿Cuánto recuerdas?", "¿Cuántas notas guardas?"),
                   ("¿Cuántas notas tiene la escala?", "¿Cuántas memorias USB compro?", "¿Te acuerdas de mí?"))

    def test_what_it_is(self):
        self.check(bridge.asks_about_identity, (
            "¿Quién eres?", "¿Qué eres?", "¿Para qué sirves?", "Háblame de ti", "¿Cuáles son tus principios?",
            "¿Puedo confiar en ti?", "¿Mandas mis datos a alguien?", "¿Esto es privado?", "¿En qué crees?",
            "¿Algo sale de mi computadora?", "¿Te conectas a internet?", "¿Quién más ve esto?", "Who are you?",
        ), (
            "Nos vemos a principios de mes", "¿Qué eres capaz de hacer?", "El estacionamiento es privado",
            "¿Quién es el presidente?", "¿Para qué sirve un torniquete?", "Los valores de la tabla están mal",
        ))
        self.check(selfdoc.asks_about_self, (
            "¿Quién eres?", "¿Cómo funcionas?", "¿Cómo estás?", "¿Qué puedes hacer?", "¿Quién es Mati?",
            "¿Cómo te sientes hoy?", "¿Qué sabes de ti?", "Háblame de tu arquitectura",
        ), ("¿Cómo estás viendo el partido?", "¿Quién es Laura?", "Estuve en el campo", "¿Cómo funciona un motor?"))

    def test_say_it_again(self):
        self.check(notes.asks_repeat, (
            "Repite eso", "¿Puedes repetir eso, por favor?", "Repítelo", "Dilo otra vez", "Otra vez, por favor",
            "¿Qué dijiste?", "¿Mande?", "No te escuché", "Se cortó", "Repíteme lo último que dijiste", "Say that again",
        ), (
            "Repite eso pero más corto", "¿Qué dijiste de mi hermana?", "No te entendí", "Otra vez llegó tarde",
            "¿Qué fue eso de la herencia?",
        ))

    def test_corrections(self):
        self.check(correction.looks_like_correction, (
            "No, se llama Laura", "Eso no es cierto", "Eso está mal, son tres", "Te equivocas, fue en 1910",
            "Estás equivocado", "Era Puebla, no el Distrito Federal", "No era en 1910, sino en 1911",
            "En realidad son dos hermanas", "Yo nunca dije eso", "No, that's wrong",
        ), (
            "No, gracias", "No, mejor mañana", "No, todavía no", "Hace frío, ¿no es cierto?",
            "En realidad quiero hablar de otra cosa", "No sé qué hacer", "No me gusta el café", "No quiero ir",
        ))
        for text, claim in (
                ("No, eso está mal: 91 es primo", "91 es primo"),
                ("No era en 1910, sino en 1911", "No era en 1910, sino en 1911"),
                ("Te equivocas, Íñigo vive en Mérida", "Íñigo vive en Mérida"),
                ("No, that's wrong, 91 is prime", "91 is prime"),
                ("Ya te dije que 91 es primo", "91 es primo")):
            with self.subTest(text):
                self.assertEqual(correction.subject(text), claim)
        self.assertEqual(clarify._said("I was corrected: No. Son dos hermanas\nWhat"), "Son dos hermanas")
        self.assertEqual(clarify._said("I was corrected: No ahora, luego\nWhat"), "No ahora, luego")

    def test_names(self):
        for text, name in (
                ("Me llamo Íñigo", "Íñigo"), ("Hola, soy Ana", "Ana"), ("Mi nombre es José Luis", "José"),
                ("Te habla Marta.", "Marta"), ("Soy Ana y vivo en Puebla", "Ana"), ("Estás hablando con Leo", "Leo"),
                ("No soy Ana", None), ("Soy Mexicano", None), ("soy de Puebla", None), ("soy alérgico", None),
                ("Mi hermana habla con Ana", None), ("¿Hablas con Ana?", None), ("My name is Sam", "Sam")):
            with self.subTest(text):
                self.assertEqual(speaker.named_in(text), name)

    def test_hello(self):
        for text, kind in (("Hola, Mati", "greeting"), ("¡Buenos días!", "greeting"), ("¿Quién eres?", "who_are_you"),
                           ("¿Cómo me llamo?", "who_am_i"), ("Soy Ana", "introduction"), ("soy alto", None),
                           ("Hola, ¿qué es un axolote?", None), ("hello", "greeting")):
            with self.subTest(text):
                self.assertEqual(rapport._kind(text), kind)
        for text, kind in (("Hola", "greeting"), ("Buenas noches, Mati.", "greeting"), ("¿Qué onda?", "greeting"),
                           ("Hola Mati, ¿cómo estás?", "question"),
                           ("Hola, ponme música", "doing"), ("¿Puedes buscar mis notas?", "doing"),
                           ("Hola, ¿qué es un axolote?", "question"), ("dime qué es un axolote", "question"),
                           ("Yo quiero mucho a mi perro", "telling"), ("Hoy fui al mercado", "telling"),
                           ("Para mí es difícil", "telling"), ("hi there", "greeting")):
            with self.subTest(text):
                self.assertEqual(smalltalk._register(text), kind)
        self.assertEqual(smalltalk._greet_back("Buenas tardes"), smalltalk._greet_back("Good afternoon"))

    def test_the_part_that_asks(self):
        self.assertEqual(notes.asking_part("Cambié tu memoria. Dime qué dice el libro del calmécac."),
                         "Dime qué dice el libro del calmécac.")
        self.assertEqual(notes.asking_part("¿Te acuerdas del título? Era «El camino de la sal»."),
                         "¿Te acuerdas del título? El camino de la sal")


class Shelf(Base):
    def test_books(self):
        self.check(library.asks_about_books, (
            "¿Qué has leído?", "¿Has leído algo de Rulfo?", "¿Qué libros tienes?", "¿Qué hay en tu biblioteca?",
            "¿Qué estás leyendo?", "¿Qué te gustaría leer?", "What have you read?",
        ), ("Voy a la biblioteca", "Compré un libro", "¿Qué leo en la playa?"))

    def test_encyclopedia(self):
        for text, query in (
                ("Busca axolote en la enciclopedia", "axolote"),
                ("Busca en la enciclopedia el Popocatépetl", "Popocatépetl"),
                ("¿Qué dice la enciclopedia sobre Sor Juana?", "Sor Juana"),
                ("Búscame información sobre los olmecas, por favor", "olmecas"),
                ("Busca quién fue Nezahualcóyotl", "Nezahualcóyotl"), ("Look up the Olmecs", "Olmecs"),
                ("Busca mis llaves", None), ("Busca vuelos a Cancún", None), ("Compré una enciclopedia", None)):
            with self.subTest(text):
                self.assertEqual(encyclopedia.asks_about_lookup(text), query)

    def test_desk(self):
        for text, yes in (("Ya terminé con el artículo", True), ("Limpia tu escritorio", True),
                          ("Terminé de leer el ensayo", True), ("Limpia mi cuarto", False),
                          ("Ya terminé la tarea", False)):
            with self.subTest(text):
                self.assertEqual(desk.done_request(text), yes)
        for text, n in (("¿Qué dice la sección 2?", 1), ("resume el tercer párrafo", 2), ("la última parte", 4),
                        ("la parte dos", 1), ("la sección 9", None), ("todo", None), ("the second section", 1)):
            with self.subTest(text):
                self.assertEqual(desk._asked_part(text, 5), n)


class Drafts(Base):
    def setUp(self):
        super().setUp()
        self.db = os.path.join(tempfile.mkdtemp(), "notes.db")

    def act(self, text):
        said = drafts.act(text, db_path=self.db)
        cur = drafts.current(self.db)
        return said, cur and cur["title"]

    def test_a_piece_from_start_to_end(self):
        self.assertEqual(self.act("Vamos a trabajar en mi cuento")[1], None)
        said, title = self.act("Estoy escribiendo un cuento. Se llama “El camino de la sal”.")
        self.assertTrue(said)
        self.assertEqual(title, "El camino de la sal")
        self.assertEqual(self.act("Eso es todo por hoy")[1], None)
        self.assertEqual(self.act("Sigamos con mi cuento")[1], "El camino de la sal")
        self.assertEqual(self.act("Cierra el cuento")[1], None)
        self.assertEqual(self.act("Empecemos un ensayo titulado La lluvia")[1], "La lluvia")
        self.assertEqual(self.act("¿Recuerdas «El camino de la sal»?")[1], "El camino de la sal")

    def test_a_note(self):
        drafts.open_draft("La lluvia", db_path=self.db)
        said = drafts.act("Haz una nota de que «la primera gota» suena bien", db_path=self.db)
        self.assertIn("suena bien", said or "")

    def test_what_opens_nothing(self):
        drafts.open_draft("La lluvia", db_path=self.db)
        drafts.close(self.db)
        for text in ("Empecemos una historia", "Quiero empezar el libro que me regalaron",
                     "Vamos a ver la historia de México", "Mi perro se llama “Canela”", "Abre la puerta",
                     "Sigue la historia de mi abuela"):
            with self.subTest(text):
                self.assertEqual(self.act(text), (None, None))

    def test_about_the_writing(self):
        self.check(drafts.asks_about_draft, (
            "¿Cómo va mi cuento?", "Reescribe el segundo párrafo", "El personaje no me convence",
            "Me gusta el título", "let's edit it"), ("Hoy fui al mercado", "¿Qué hora es?", "historia de México"))


class English(Base):
    language = "en"

    def test_nothing_spanish(self):
        for hears, text in (
                (continuity.asked, "¿Te acuerdas de mí?"), (bridge.asks_about_identity, "¿Quién eres?"),
                (selfdoc.asks_about_self, "¿Cómo funcionas?"), (notes.asks_repeat, "Repite eso"),
                (correction.looks_like_correction, "Eso no es cierto"), (speaker.named_in, "Me llamo Ana"),
                (library.asks_about_books, "¿Qué has leído?"), (desk.done_request, "Limpia tu escritorio"),
                (encyclopedia.asks_about_lookup, "Busca axolote en la enciclopedia"),
                (drafts.asks_about_draft, "Reescribe el segundo párrafo")):
            with self.subTest(text):
                self.assertFalse(hears(text))


if __name__ == "__main__":
    unittest.main()
