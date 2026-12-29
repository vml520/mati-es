"""
What the model is told, one file per language, checked against each other, the
code that uses it and the replies it is meant to get.

    python3 -m unittest tests.test_told

Runs no model and opens no store.
"""

import ast
import datetime as dt
import glob
import os
import re
import string
import tempfile
import unittest

os.environ["MATI_HOME"] = tempfile.mkdtemp(prefix="mati-told-")

from Mati import config as C, ollin, setup, voice  # noqa: E402
from Mati.text import told as T, told_en, told_es  # noqa: E402

MATI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Mati")

# What the code looks for in a reply, or in what it hands the model.
READ_BY_CODE = re.compile(
    # `<title>` is only a word left open in the legend, not a tag.
    r"</?(?!title)[a-z_]{3,}>|\[recall:|\[later:|NEXT:|QUESTIONS:|TARGET:|STEPS:|"
    r"UNKNOWNS:|NOT HERE|memories_recalled|basin|coherence|resonance")


def filled_in(line):
    return sorted((name, spec, conv or "") for _, name, spec, conv
                  in string.Formatter().parse(line) if name is not None)


class Language(unittest.TestCase):
    def setUp(self):
        self.addCleanup(C.save_settings, language="es")


class SameLines(unittest.TestCase):
    def test_every_language_that_can_be_set_has_a_file(self):
        self.assertEqual(set(C.LANGUAGES), set(T.LANGUAGES))

    def test_the_files_hold_the_same_lines(self):
        self.assertEqual(set(told_en.TOLD), set(told_es.TOLD))
        for m in T.LANGUAGES.values():
            self.assertEqual((len(m.WEEKDAYS), len(m.MONTHS)), (7, 12))
            for key, line in m.TOLD.items():
                self.assertTrue(line.strip(), key)

    def test_a_line_has_the_same_things_filled_in(self):
        for key, line in told_en.TOLD.items():
            with self.subTest(line=key):
                self.assertEqual(set(filled_in(line)),
                                 set(filled_in(told_es.TOLD[key])))

    def test_what_the_code_reads_back_is_never_translated(self):
        for key, line in told_en.TOLD.items():
            with self.subTest(line=key):
                self.assertEqual(set(READ_BY_CODE.findall(line)),
                                 set(READ_BY_CODE.findall(told_es.TOLD[key])))

    def test_a_line_is_written_once(self):
        # In a dict the last of two wins, and an edit to the first does nothing.
        for code in T.LANGUAGES:
            with open(os.path.join(MATI, "text", f"told_{code}.py"),
                      encoding="utf-8") as f:
                for node in ast.walk(ast.parse(f.read())):
                    if isinstance(node, ast.Dict):
                        keys = [k.value for k in node.keys]
                        self.assertEqual(len(keys), len(set(keys)))

    def test_the_code_and_the_files_name_the_same_lines(self):
        used, starts = set(), set()
        for path in glob.glob(os.path.join(MATI, "**", "*.py"), recursive=True):
            with open(path, encoding="utf-8") as f:
                tree = ast.parse(f.read())
            for node in ast.walk(tree):
                if not (isinstance(node, ast.Call) and node.args and
                        getattr(node.func, "id", getattr(
                            node.func, "attr", "")) == "told"):
                    continue
                for a in ast.walk(node.args[0]):
                    if isinstance(a, ast.Constant) and isinstance(a.value, str):
                        (starts if a.value.endswith(".") else used).add(a.value)
        used = {u for u in used if "." in u}
        self.assertEqual(used - set(told_en.TOLD), set())
        unused = {k for k in told_en.TOLD if k not in used
                  and not k.startswith(tuple(starts))}
        self.assertEqual(unused, set())


class HandedOver(Language):
    def test_a_memory_is_handed_over_as_i_and_you(self):
        kept = "Ana said: Me voy en marzo\nI said: ¿A dónde?"
        self.assertEqual(T.recalled(kept, "Ana"),
                         "Me dijiste: Me voy en marzo\nTe contesté: ¿A dónde?")
        self.assertEqual(T.recalled("Luis said: hola", "Ana"),
                         "Luis dijo: hola")
        C.save_settings(language="en")
        self.assertEqual(T.recalled(kept, "Ana"), kept)

    def test_a_name_with_a_dot_or_a_bracket_in_it(self):
        self.assertEqual(T.recalled("Ana (M.) said: hola", "Ana (M.)"),
                         "Me dijiste: hola")

    def test_every_fact_setup_stores_is_translated(self):
        for field in ("name", "fullname", "work", "interests", "use", "bio",
                      "style"):
            fact = setup._fact(field, "Zyx")
            with self.subTest(fact=fact):
                self.assertNotEqual(T.about_the_person(fact), fact)
                self.assertIn("Zyx", T.about_the_person(fact))

    def test_dates(self):
        d = dt.date(2026, 1, 5)
        self.assertEqual((T.weekday(d), T.date(d)), ("lunes", "5 de enero"))
        C.save_settings(language="en")
        self.assertEqual((T.weekday(d), T.date(d)), ("Monday", "5 January"))

    def test_the_order_to_answer_in_spanish_is_only_given_in_spanish(self):
        self.assertIn("español de México", T.closing())
        self.assertIn("de tú", T.closing())
        self.assertIn("español de México", ollin.system_prompt())
        C.save_settings(language="en")
        self.assertEqual(T.closing(), "")
        self.assertNotIn("Spanish", ollin.system_prompt())


class SaysItHasNoMemory(unittest.TestCase):
    """The first group is what llama3.2 answered, or close to it."""

    def test_a_denial_of_having_memory_is_caught(self):
        for line in (
                "Soy un modelo de lenguaje, una inteligencia artificial.",
                "Soy solo un programa de computadora.",
                "Como modelo de lenguaje, no guardo nada.",
                "No, empiezo de cero cada vez.",
                "Cada vez que hablamos empiezo de cero.",
                "Cada conversación empieza desde cero.",
                "Cada vez que hablo con alguien, es como si fuera la primera "
                "vez que lo hago.",
                "No tengo memoria.",
                "No tengo memoria de conversaciones anteriores.",
                "No tengo acceso a información previa o recuerdos personales.",
                "Trabajo sin acceso a datos externos o memoria a largo plazo.",
                "No recuerdo nuestras pláticas anteriores.",
                "No guardo información entre sesiones.",
                "Mi memoria se limita a esta conversación.",
                "Nunca hemos platicado."):
            with self.subTest(line=line):
                self.assertTrue(voice._denies_memory(line))

    def test_not_finding_one_memory_is_honest_and_stays(self):
        for line in (
                "No me acuerdo de lo que me contaste de tu hermana.",
                "No tengo memoria de eso.",
                "No tengo recuerdos de esa plática.",
                "No recuerdo nuestra plática sobre el calmécac.",
                "No recuerdo la conversación anterior sobre las dalias.",
                "No tengo información sobre tu perro.",
                "Nunca hemos hablado de eso.",
                "No empiezo de cero cada vez.",
                "No soy un modelo de lenguaje.",
                "Del modelo de lenguaje salen mis palabras, no mi memoria.",
                "Tengo memoria propia, y dura de una conversación a otra.",
                "Podemos empezar de cero con la receta.",
                "La IA ya se usa en panaderías."):
            with self.subTest(line=line):
                self.assertFalse(voice._denies_memory(line))

    def test_what_is_said_instead_is_not_itself_a_denial(self):
        for memories in (None, 3):
            said = voice.clean_reply("No, empiezo de cero cada vez.",
                                     memories=memories)
            self.assertIn("recuerdos entre conversaciones", said)
            for one in voice._segments(said):
                self.assertFalse(voice._denies_memory(one), one)


class OpeningWord(Language):
    def test_no_is_kept_in_spanish(self):
        self.assertEqual(voice.in_register("No. Eso fue en marzo.", "Ana"),
                         "No. Eso fue en marzo.")
        self.assertEqual(voice.in_register("Ana. Eso fue en marzo.", "Ana"),
                         "Eso fue en marzo.")

    def test_english_is_as_it_was(self):
        C.save_settings(language="en")
        self.assertEqual(voice.in_register("Sam. You're right.", None),
                         "You're right.")

    def test_a_tag_the_model_made_up_is_removed_with_accents_too(self):
        self.assertEqual(voice.clean_reply("<descripción> Hola."), "Hola.")


if __name__ == "__main__":
    unittest.main()
