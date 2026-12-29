"""
The text files, one per language, checked against each other and the code.

    python3 -m unittest tests.test_text

Runs no model and opens no store.
"""

import io
import json
import os
import re
import string
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

os.environ["MATI_HOME"] = tempfile.mkdtemp(prefix="mati-text-")

from Mati import config, setup, text  # noqa: E402
from Mati.text import en  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OTHERS = {code: m for code, m in text.LANGUAGES.items() if m is not en}


def placeholders(line):
    """What a line has filled in, with its format: {"time:%H:%M"}.

    ⚠️ THE FORMAT COUNTS. `{size}` where English has `{size:.0f}` would show a
    person "61.38291 MB".
    """
    return {f"{name}!{conv or ''}:{spec}"
            for _, name, spec, conv in string.Formatter().parse(line)
            if name is not None}


class SameLines(unittest.TestCase):
    def test_every_language_that_can_be_set_has_a_file(self):
        self.assertEqual(set(config.LANGUAGES), set(text.LANGUAGES))

    def test_every_line_exists_in_every_language(self):
        for code, m in OTHERS.items():
            for table in ("TEXT", "ANSWERS"):
                with self.subTest(language=code, table=table):
                    a, b = set(getattr(en, table)), set(getattr(m, table))
                    self.assertEqual(a - b, set(), f"missing from {code}")
                    self.assertEqual(b - a, set(), f"only in {code}")

    def test_every_line_has_the_same_placeholders(self):
        for code, m in OTHERS.items():
            for key in set(en.TEXT) & set(m.TEXT):
                with self.subTest(language=code, line=key):
                    self.assertEqual(placeholders(en.TEXT[key]),
                                     placeholders(m.TEXT[key]))

    def test_no_line_is_empty(self):
        for code, m in text.LANGUAGES.items():
            for key, line in list(m.TEXT.items()) + list(m.ANSWERS.items()):
                with self.subTest(language=code, line=key):
                    self.assertTrue(line)

    def test_a_line_is_written_once_in_each_file(self):
        # A repeated name in a dict is not an error in Python: the last one
        # wins, and an edit to the first does nothing.
        for code in text.LANGUAGES:
            path = os.path.join(HERE, "..", "Mati", "text", f"{code}.py")
            with open(path, encoding="utf-8") as f:
                names = re.findall(r'^    "([\w.]+)":', f.read(), re.M)
            self.assertEqual(sorted(names), sorted(set(names)), code)


class UsedByTheCode(unittest.TestCase):
    def test_setup_asks_only_for_lines_that_exist_and_uses_all_of_them(self):
        with open(setup.__file__, encoding="utf-8") as f:
            used = set(re.findall(r'"(setup\.[a-z_.]+)"', f.read()))
        # These two are built from a value, so no search finds them whole.
        used |= {f"setup.question.{field}" for field, _ in setup.QUESTIONS}
        used |= {"setup.place.units.metric", "setup.place.units.imperial"}
        have = {k for k in (*en.TEXT, *en.ANSWERS) if k.startswith("setup.")}
        self.assertEqual(used, have)


class ThePage(unittest.TestCase):
    """`app/index.html`, which the server fills in with the `app.` lines."""

    def setUp(self):
        with open(os.path.join(HERE, "..", "app", "index.html"),
                  encoding="utf-8") as f:
            self.source = f.read()
        self.lines = {k for k in en.TEXT if k.startswith("app.")}

    def test_it_asks_only_for_lines_that_exist_and_uses_all_of_them(self):
        used = set(re.findall(r"\{\{(app\.[\w.]+)\}\}", self.source))
        used |= set(re.findall(r'"(app\.[\w.]+\w)"', self.source))
        used.discard("app.webmanifest")          # a file, not a line
        for stem in re.findall(r'\bTn\("(app\.[\w.]+)"', self.source):
            used -= {stem}
            used |= {stem + "_one", stem + "_many"}
        fired = re.search(r"WHAT_FIRED = \[(.*?)\]", self.source, re.S).group(1)
        used |= {"app.fired." + k for k in re.findall(r'"(\w+)"', fired)}
        self.assertEqual(used, self.lines)

    def test_its_lines_have_no_format_the_script_cannot_do(self):
        for code, m in text.LANGUAGES.items():
            for key in self.lines:
                with self.subTest(language=code, line=key):
                    self.assertEqual(re.findall(r"\{[^{}]*\W[^{}]*\}|\{\{|\}\}",
                                                m.TEXT[key]), [])

    def test_nothing_is_left_to_fill_in_and_the_script_gets_its_table(self):
        for code in text.LANGUAGES:
            with self.subTest(language=code), \
                    mock.patch.object(config, "language", return_value=code):
                got = text.page(self.source)
                self.assertNotRegex(got, r"\{\{[\w.]+\}\}")
                table = re.search(r'id="text">(.*?)</script>', got, re.S)
                self.assertEqual(set(json.loads(table.group(1))), self.lines)

    def test_a_line_cannot_put_markup_in_the_page(self):
        nasty = "</script><img src=x onerror=alert(1)>"
        with mock.patch.dict(text.es.TEXT, {"app.done": nasty}), \
                mock.patch.object(config, "language", return_value="es"):
            self.assertNotIn(nasty, text.page(self.source))


class InSpanish(unittest.TestCase):
    def setUp(self):
        config.save_settings(language="es")
        self.addCleanup(config.save_settings, language=None)

    def confirm(self, typed):
        out = io.StringIO()
        with mock.patch("builtins.input", return_value=typed), \
                redirect_stdout(out):
            return setup._confirm_recorded("a b c", only=True), out.getvalue()

    def test_the_line_shown_is_the_spanish_one(self):
        self.assertEqual(text.t("setup.vault.which"), "1, 2 o 3")

    def test_the_risk_is_confirmed_in_the_words_it_asks_for(self):
        asked = text.t("setup.risk.confirm")
        word = re.search(r"'(.+?)'", asked).group(1)
        for typed in (word, word.lower(), f"'{word}'"):
            self.assertTrue(self.confirm(typed)[0], typed)

    def test_an_empty_line_does_not_confirm_the_risk(self):
        ok, shown = self.confirm("")
        self.assertFalse(ok)
        self.assertIn("No lo confirmaste", shown)

    def test_a_line_missing_from_spanish_is_shown_in_english(self):
        with mock.patch.dict(text.es.TEXT):
            del text.es.TEXT["setup.vault.which"]
            self.assertEqual(text.t("setup.vault.which"), "1, 2 or 3")


if __name__ == "__main__":
    unittest.main()
