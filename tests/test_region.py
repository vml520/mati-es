"""
Language and country: two settings, and what the country changes.

    python3 -m unittest tests.test_region

Uses a store of its own in a temporary folder, runs no model, and asks the
network for nothing.
"""

import datetime as dt
import http.client
import json
import os
import tempfile
import threading
import unittest
from unittest import mock

os.environ["MATI_HOME"] = tempfile.mkdtemp(prefix="mati-region-")

from Mati import (accountant, brief, budget_intake, daylog, directions,  # noqa: E402
                  flipp, projects, region, server, weather)
from Mati import config as C  # noqa: E402

TORONTO = {"weather_place": "Toronto", "weather_lat": 43.65,
           "weather_lon": -79.38, "weather_units": "metric",
           "weather_country": "CA"}
TUCSON = {"weather_place": "Tucson", "weather_lat": 32.22,
          "weather_lon": -110.97, "weather_units": "imperial",
          "weather_country": "US"}


class Settings(unittest.TestCase):
    """Each test starts from the settings it names, and from nothing else."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        p = mock.patch.object(C, "SETTINGS_PATH",
                              os.path.join(folder.name, "mati_settings.json"))
        p.start()
        self.addCleanup(p.stop)
        flipp._cache.clear()


class TheTwoSettings(Settings):

    def test_nothing_chosen_is_spanish_in_mexico(self):
        self.assertEqual((C.language(), C.country()), ("es", "MX"))
        self.assertEqual(region.crisis_line()["number"], "800 911 2000")
        self.assertFalse(region.service_on("flipp"))
        self.assertFalse(C.country_is_chosen())

    def test_every_pair_can_be_chosen(self):
        for lang in C.LANGUAGES:
            for country in C.COUNTRIES:
                with self.subTest(lang=lang, country=country):
                    C.save_settings(language=lang, country=country)
                    self.assertEqual((C.language(), C.country()),
                                     (lang, country))

    def test_changing_one_leaves_the_other(self):
        C.save_settings(country="MX")
        C.save_settings(language="es")
        self.assertEqual(C.country(), "MX")
        C.save_settings(country="US")
        self.assertEqual(C.language(), "es")

    def test_a_value_mati_does_not_know_falls_back(self):
        C.save_settings(language="fr", country="ZZ")
        self.assertEqual((C.language(), C.country()), ("es", "MX"))

    def test_each_language_has_a_starting_country_and_a_choice_beats_it(self):
        for lang, start, other in (("en", "US", "MX"), ("es", "MX", "US")):
            with self.subTest(lang=lang):
                C.save_settings(language=lang, country="")
                self.assertEqual(C.country(), start)
                C.save_settings(country=other)
                self.assertEqual(C.country(), other)

    def test_every_country_and_language_is_described(self):
        self.assertEqual(set(region._FACTS), set(C.COUNTRIES))
        self.assertEqual(set(C.STARTING_COUNTRY), set(C.LANGUAGES))


class CrisisLine(Settings):

    def test_it_follows_the_country_and_not_the_language(self):
        for lang in C.LANGUAGES:
            with self.subTest(lang=lang):
                C.save_settings(language=lang, country="US")
                self.assertEqual(region.crisis_line()["number"], "988")
                C.save_settings(country="MX")
                self.assertEqual(region.crisis_line(), {
                    "country": "MX",
                    "name": "Línea de la Vida", "number": "800 911 2000",
                    "emergency": "911"})


class Units(Settings):

    def test_the_saved_place_decides_until_a_country_is_chosen(self):
        C.save_settings(language="en")
        for place, units in ((TORONTO, "metric"), (TUCSON, "imperial")):
            C.save_settings(**place)
            self.assertEqual(weather.where()["units"], units)
        self.assertEqual(directions.distance(1609.34), "1.0 miles")

    def test_no_place_and_no_country_is_metric(self):
        self.assertEqual(directions.distance(2000), "2.0 km")

    def test_a_chosen_country_decides(self):
        C.save_settings(country="MX", **TUCSON)
        self.assertEqual(weather.where()["units"], "metric")
        self.assertEqual(directions.distance(2000), "2.0 km")
        C.save_settings(country="US", **TORONTO)
        self.assertEqual(weather.where()["units"], "imperial")


class MoneyAndDates(Settings):

    def test_amounts_read_the_same_in_both_and_mean_different_money(self):
        for country, code in (("US", "USD"), ("MX", "MXN")):
            with self.subTest(country=country):
                C.save_settings(country=country)
                self.assertEqual(accountant.money(123450), "$1,234.50")
                self.assertEqual(accountant.money(-300), "-$3.00")
                self.assertEqual(accountant.money(None), "—")
                self.assertEqual(budget_intake._money(123450), "$1,234.50")
                self.assertEqual(region.currency(), code)

    def test_the_default_dates_are_written_day_first(self):
        self.assertEqual(region.date(dt.date(2026, 3, 14)), "14 de marzo")
        C.save_settings(language="en")
        now = dt.datetime(2026, 3, 30)
        self.assertEqual(daylog.when_said("2026-03-14", now), "on 14 March")
        self.assertEqual(projects._day("2026-03-04T10:00:00"), "4 Mar")
        far = dt.date.today() + dt.timedelta(days=40)
        self.assertEqual(brief._due_phrase(far.isoformat()),
                         f" by {far.day} {far:%B}")


class StoreDeals(Settings):

    def setUp(self):
        super().setUp()
        p = mock.patch.object(flipp.urllib.request, "urlopen",
                              side_effect=OSError("no network in tests"))
        self.net = p.start()
        self.addCleanup(p.stop)
        C.save_settings(flipp_postal="85701")

    def test_on_in_the_us_in_either_language(self):
        for lang in C.LANGUAGES:
            self.net.reset_mock()
            C.save_settings(language=lang, country="US")
            with self.assertRaises(flipp.Unavailable):
                flipp.search("milk")
            self.net.assert_called_once()
        self.assertTrue(flipp.status()["on"])

    def test_off_in_mexico_without_asking_the_network(self):
        C.save_settings(country="MX")
        for look in (lambda: flipp.search("milk"),
                     lambda: flipp.search("milk", code="83000"),
                     lambda: accountant.local_deals("milk")):
            with self.assertRaises(flipp.Unavailable):
                look()
        self.net.assert_not_called()
        self.assertFalse(flipp.status()["on"])

    def test_deals_kept_from_the_us_are_not_shown_in_mexico(self):
        C.save_settings(country="US")
        flipp._cache[("85701", "milk")] = (flipp.time.time(), [{"cents": 1}])
        self.assertEqual(flipp.search("milk"), [{"cents": 1}])
        C.save_settings(country="MX")
        with self.assertRaises(flipp.Unavailable):
            flipp.search("milk")


class SettingsRoute(Settings):
    """The app's own way in, over loopback, with no field behind it."""

    def setUp(self):
        super().setUp()
        self.srv = server.make_server(mock.MagicMock(), port=0)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.addCleanup(self.srv.server_close)
        self.addCleanup(self.srv.shutdown)

    def ask(self, method, body=None):
        c = http.client.HTTPConnection("127.0.0.1", self.srv.server_address[1],
                                       timeout=10)
        self.addCleanup(c.close)
        c.request(method, "/settings",
                  json.dumps(body) if body is not None else None,
                  {"Content-Type": "application/json"})
        r = c.getresponse()
        return r.status, json.loads(r.read())

    def test_the_app_reads_and_writes_both(self):
        status, got = self.ask("GET")
        self.assertEqual((status, got["language"], got["country"]),
                         (200, "es", "MX"))
        status, got = self.ask("POST", {"country": "US"})
        self.assertEqual((status, got["language"], got["country"]),
                         (200, "es", "US"))
        self.assertEqual(C.country(), "US")

    def test_a_country_mati_does_not_know_is_refused(self):
        self.assertEqual(self.ask("POST", {"country": "ZZ"})[0], 400)
        self.assertFalse(C.country_is_chosen())


if __name__ == "__main__":
    unittest.main()
