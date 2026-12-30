"""
Money, told in Spanish: purchases, budgets and a budget in pieces.

    python3 -m unittest tests.test_spanish_money
"""

import os
import tempfile
import time
import unittest
from unittest import mock

os.environ["MATI_HOME"] = tempfile.mkdtemp(prefix="mati-money-")

from Mati import accountant, budget_intake  # noqa: E402
from Mati import config as C  # noqa: E402
from Mati.spanish import money  # noqa: E402


class Heard(unittest.TestCase):
    def setUp(self):
        C.save_settings(language="es", country="MX")
        budget_intake.clear()

    def test_numbers(self):
        for said, n in (("1,500", 1500), ("2 mil", 2000), ("mil quinientos", 1500),
                        ("cuarenta y cinco", 45), ("dos mil quinientos", 2500),
                        ("24.50", 24.5)):
            self.assertEqual(money.number(said), n, said)

    def test_purchases(self):
        for text, cents, item, merchant in (
                ("gasté 350 en comida", 35000, "comida", None),
                ("gaste 200 en el súper", 20000, None, "el súper"),
                ("gasté 200 pesos en el Oxxo", 20000, None, "el Oxxo"),
                ("me costó 80 el corte de pelo", 8000, "corte de pelo", None),
                ("me salió en 450 la cena", 45000, "cena", None),
                ("pagué el internet 599", 59900, "internet", None),
                ("acabo de pagar 500 del gimnasio", 50000, "gimnasio", None),
                ("Ya pagué la renta de 8,500", 850000, "renta", None)):
            got = accountant.hears_money(text)
            self.assertEqual(got, {"verb": "spend", "cents": cents, "item": item,
                                   "merchant": merchant}, text)

    def test_asks_rather_than_guess(self):
        for text, why in (
                ("gasté 200 en comida y 300 en gasolina", "uno por uno"),
                ("pagué la luz", "cuánto"),
                ("pagué 20 dólares en Amazon", "en pesos"),
                ("crea un presupuesto de 500", "para"),
                ("pon un presupuesto de café de 50 al día", "quincena")):
            got = accountant.hears_money(text)
            self.assertEqual(got["verb"], "unclear", text)
            self.assertIn(why, accountant.act(got), text)

    def test_not_an_instruction(self):
        for text in ("¿Cuánto gasté en comida?", "cuánto he gastado este mes",
                     "gasté toda la mañana en esto", "no gasté 200 en comida",
                     "el presupuesto de la película fue de 200 millones",
                     "mi hermana gastó 300 en zapatos", "me costó mucho trabajo"):
            self.assertIsNone(accountant.hears_money(text), text)

    def test_budgets(self):
        for text, name, cents, period in (
                ("pon un presupuesto de 4000 al mes para comida", "comida", 400000,
                 "month"),
                ("ponme un presupuesto de súper de 1500 a la quincena", "súper", 150000,
                 "fortnight"),
                ("quiero un presupuesto de gasolina de 800 por semana", "gasolina",
                 80000, "week")):
            self.assertEqual(accountant.hears_money(text), {
                "verb": "budget", "name": name, "cents": cents, "period": period}, text)

    def test_words_that_only_contain_a_money_word(self):
        self.assertFalse(accountant.asks_about_money("¿Puedes darme un billete ideal?"))
        self.assertTrue(accountant.asks_about_money("¿Cuánto me queda para comida?"))

    def test_fortnight_starts(self):
        for day, start in ((1, "01"), (15, "01"), (16, "16"), (31, "16")):
            now = time.strptime(f"2026-12-{day:02d}", "%Y-%m-%d")
            with mock.patch.object(accountant.time, "localtime", return_value=now):
                self.assertEqual(accountant._period_start("fortnight"),
                                 f"2026-12-{start}T00:00:00")

    def test_a_purchase_finds_its_envelope(self):
        with tempfile.TemporaryDirectory() as d:
            db = os.path.join(d, "money.db")
            for text in ("pon un presupuesto de súper de 1500 a la quincena",
                         "gasté 200 en el super"):
                said = accountant.act(accountant.hears_money(text), db_path=db)
            self.assertIn("1,300", said)


class InPieces(unittest.TestCase):
    def setUp(self):
        C.save_settings(language="es", country="MX")
        budget_intake.clear()

    def told(self, *texts):
        for text in texts:
            held = budget_intake.absorb(text)
        return held

    def test_answers_fill_the_gaps(self):
        held = self.told("ayúdame a hacer un presupuesto para mi viaje a Oaxaca",
                         "un café para el desayuno por persona al día, comida de 0 a 500 "
                         "pesos al día, y la cena 200 por persona al día",
                         "100 pesos", "somos dos", "tres meses")
        self.assertEqual(held["label"], "Oaxaca")
        self.assertEqual((held["people"], held["days"]), (2, 90))
        self.assertEqual(budget_intake.total_cents(held), 9900000)
        self.assertEqual(budget_intake.missing(held), [])

    def test_an_open_budget_leaves_the_rest_alone(self):
        self.told("ayúdame con un presupuesto: cena 200 al día")
        for text in ("hola, ¿cómo estás?", "la cena estuvo rica", "gasté 200 en comida",
                     "compré una casa para dos personas",
                     "el doctor me recetó dos medicinas por tres días"):
            self.assertIsNone(self.told(text), text)
        self.assertEqual(self.told("cambia la cena a 250 al día")["items"]["cena"]["cents"],
                         25000)

    def test_an_open_budget_in_english(self):
        C.save_settings(language="en", country="US")
        self.told("help me create a budget", "dinner at $40 per person per day; "
                  "breakfast per person every day")
        for text in ("what's the weather?", "I spent 40 on groceries",
                     "I bought a house for two people"):
            self.assertIsNone(self.told(text), text)
        held = self.told("12 a day", "for two people", "it should span three months")
        self.assertEqual(budget_intake.total_cents(held), 936000)


if __name__ == "__main__":
    unittest.main()
