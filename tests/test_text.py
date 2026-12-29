"""
The text files, one per language, checked against each other and the code.

    python3 -m unittest tests.test_text

Runs no model and opens no store.
"""

import ast
import datetime as dt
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

from Mati import asks, config, projects, report, setup, text  # noqa: E402
from Mati.text import en  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OTHERS = {code: m for code, m in text.LANGUAGES.items() if m is not en}


def placeholders(line):
    """What a line has filled in, with its format: {"time:%H:%M"}.

    ⚠️ THE FORMAT COUNTS. `{size}` where English has `{size:.0f}` would show a
    person "61.38291 MB". In a date only the parts count: `%-d %B` is
    `%-d de %B` in Spanish.
    """
    def parts(spec):
        return " ".join(sorted(re.findall(r"%-?\w", spec))) or spec

    return {f"{name}!{conv or ''}:{parts(spec or '')}"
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
                    self.assertEqual(shared(key, en.TEXT[key]),
                                     shared(key, m.TEXT[key]))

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


def shared(key, line):
    """`placeholders`, less the ones a language may leave out.

    The line for exactly one may say "un recordatorio" with no number in it.
    """
    out = placeholders(line)
    return out - {"count!:"} if key.endswith("_one") else out


def calls():
    """Every `t(...)`, `tn(...)` and `answers(...)` in the code: (where, call)."""
    root = os.path.join(HERE, "..", "Mati")
    for folder, _, files in os.walk(root):
        for name in files:
            if name.endswith(".py") and os.path.basename(folder) != "text":
                path = os.path.join(folder, name)
                with open(path, encoding="utf-8") as f:
                    tree = ast.parse(f.read())
                for node in ast.walk(tree):
                    if (isinstance(node, ast.Call)
                            and isinstance(node.func, ast.Name)
                            and node.func.id in ("t", "_t", "tn", "_tn",
                                                 "answers")
                            and node.args):
                        yield f"{name}:{node.lineno}", node


def keys(node):
    """The lines a call can ask for: names, and patterns where part of a name
    comes from a value."""
    if isinstance(node, ast.IfExp):
        return keys(node.body) + keys(node.orelse)
    if isinstance(node, ast.Constant):
        return [re.escape(node.value)]
    if isinstance(node, ast.JoinedStr):
        return ["".join(re.escape(p.value) if isinstance(p, ast.Constant)
                        else r"[\w.-]+" for p in node.values)]
    return []


def asked(call):
    """`keys`, with both endings for a `tn(...)`."""
    found = keys(call.args[0])
    if call.func.id.endswith("tn"):
        return [k + end for k in found for end in ("_one", "_many")]
    return found


class UsedByTheCode(unittest.TestCase):
    def test_the_code_asks_only_for_lines_that_exist(self):
        have = set(en.TEXT) | set(en.ANSWERS)
        for where, call in calls():
            for pattern in asked(call):
                with self.subTest(where=where, line=pattern):
                    self.assertTrue(
                        any(re.fullmatch(pattern, k) for k in have))

    def test_the_code_gives_a_line_what_it_has_to_fill_in(self):
        for where, call in calls():
            given = {k.arg for k in call.keywords}
            if call.func.id.endswith("tn"):
                given.add("count")
            if call.func.id == "answers" or None in given:
                continue
            for pattern in asked(call):
                for key in (k for k in en.TEXT if re.fullmatch(pattern, k)):
                    with self.subTest(where=where, line=key):
                        wanted = {n for _, n, _, _ in
                                  string.Formatter().parse(en.TEXT[key]) if n}
                        self.assertEqual(wanted - given, set())

    def test_every_line_is_used(self):
        # A name counts as used wherever the code has it as a string, because
        # some are kept in a table and looked up later.
        used, patterns = set(), []
        root = os.path.join(HERE, "..", "Mati")
        for folder, _, files in os.walk(root):
            for name in files:
                if name.endswith(".py") and name[:-3] not in text.LANGUAGES:
                    with open(os.path.join(folder, name),
                              encoding="utf-8") as f:
                        used |= set(re.findall(r'"([\w.-]+)"', f.read()))
        for _, call in calls():
            if isinstance(call.args[0], ast.JoinedStr) or call.func.id.endswith("tn"):
                patterns += asked(call)
        for key in (*en.TEXT, *en.ANSWERS):
            if key.startswith("app."):
                continue                     # `ThePage` looks after these
            with self.subTest(line=key):
                self.assertTrue(key in used or any(re.fullmatch(p, key)
                                                   for p in patterns))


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

    def test_it_finds_the_reason_a_resume_failed_in_every_language(self):
        """The script takes the reason out of the server's sentence."""
        opening = re.search(r"/\^\(\?:(.+?)\): ", self.source).group(1)
        for code, m in text.LANGUAGES.items():
            with self.subTest(language=code):
                self.assertIn(m.TEXT["media.not_resumed"].split(":")[0],
                              opening.split("|"))

    def test_a_line_cannot_put_markup_in_the_page(self):
        nasty = "</script><img src=x onerror=alert(1)>"
        with mock.patch.dict(text.es.TEXT, {"app.done": nasty}), \
                mock.patch.object(config, "language", return_value="es"):
            self.assertNotIn(nasty, text.page(self.source))


def speaking(code):
    return mock.patch.object(config, "language", return_value=code)


class Dates(unittest.TestCase):
    def test_every_language_names_every_day_and_month(self):
        for code, m in text.LANGUAGES.items():
            for key, n in (("days", 7), ("days_short", 7), ("months", 12),
                           ("months_short", 12)):
                with self.subTest(language=code, line=key):
                    self.assertEqual(len(m.TEXT[f"date.{key}"].split()), n)

    def test_a_date_is_written_in_the_language(self):
        when = dt.datetime(2026, 1, 7, 6, 5)              # a Wednesday
        for code, said in (("en", "My report for Wednesday 7 January, "
                                  "made at 06:05."),
                           ("es", "Mi informe del miércoles 7 de enero, "
                                  "hecho a las 06:05.")):
            with self.subTest(language=code), speaking(code):
                self.assertEqual(text.t("report.title", when=when), said)


class ReadBack(unittest.TestCase):
    """Text the code recognizes after it has been shown."""

    def report(self, code):
        sections = tuple((name, lambda db_path=None: ["x"])
                         for name, _ in report.SECTIONS)
        with speaking(code), mock.patch.object(report, "SECTIONS", sections):
            return report.text(when=dt.datetime(2026, 1, 7, 6, 5))

    def test_a_report_can_be_read_after_the_language_changes(self):
        for wrote in text.LANGUAGES:
            body = self.report(wrote)
            for now in text.LANGUAGES:
                with self.subTest(written=wrote, read=now), speaking(now):
                    kept = report.for_person(body)
                    for name in report.MATI_ONLY:
                        self.assertNotIn(
                            text.LANGUAGES[wrote].TEXT[name] + ":", kept)
                    self.assertIn(
                        text.LANGUAGES[wrote].TEXT["report.money"] + ":", kept)
                    said = report.spoken(kept)
                    self.assertIn(text.t("report.money.said"), said)
                    self.assertIn(
                        text.t("report.reminders.said_one", count="one"), said)

    def test_its_own_lines_are_not_taken_for_advice(self):
        for code, m in text.LANGUAGES.items():
            for key in ("report.title", "projects.kept", "projects.kept_as",
                        "projects.kept_one", "projects.kept_many",
                        "projects.kept_parts", "projects.kept_under_one",
                        "projects.kept_under_many", "projects.where",
                        "projects.before_plan", "projects.planning"):
                with self.subTest(language=code, line=key):
                    self.assertTrue(projects._assistants_own(m.TEXT[key]))


class YesAndNo(unittest.TestCase):
    def test_a_question_can_be_answered_in_the_language_it_was_asked(self):
        with speaking("es"):
            for said in ("Sí", "sí, por favor", "Claro que sí", "si", "dale"):
                with self.subTest(said=said):
                    self.assertTrue(asks._said_yes(said))
            for said in ("No", "no, gracias", "ahorita no"):
                with self.subTest(said=said):
                    self.assertTrue(asks._declined(said))
                    self.assertFalse(asks._said_yes(said))
            self.assertFalse(asks._said_yes("si puedo, mañana te digo"))
            self.assertFalse(asks._said_yes("claro que no"))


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
