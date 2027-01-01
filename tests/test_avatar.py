"""
The avatar: how Mati is drawn, and the colors he comes in.

    python3 -m unittest tests.test_avatar

Runs no model, opens no store and draws nothing.
"""

import http.client
import json
import os
import re
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from unittest import mock

os.environ.setdefault("MATI_HOME", tempfile.mkdtemp(prefix="mati-avatar-"))

from Mati import config as C  # noqa: E402
from Mati import expression as E  # noqa: E402
from Mati import server  # noqa: E402

APP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "app")
HERE = {"idle", "attending", "thinking", "dreaming"}      # he is seen
GONE = {"asleep", "away", "locked"}                       # only the water is


def path(*parts):
    return os.path.join(APP, *parts)


def read(*parts):
    with open(path(*parts), encoding="utf-8") as fh:
        return fh.read()


def reel():
    """The map of the reel, from reel.js."""
    body = read("avatar", "reel.js").split("window.MATI_REEL =", 1)[1]
    body = re.sub(r"(\w+):", r'"\1":', body.strip().rstrip(";"))
    return json.loads(body)


class TheColors(unittest.TestCase):

    def test_the_drawing_and_the_server_know_the_same_colors(self):
        block = re.search(r"const COLORS = \{(.*?)\n  \};",
                          read("avatar", "mati-live.js"), re.S).group(1)
        self.assertEqual(re.findall(r"^    (\w+): \[\[", block, re.M),
                         list(C.AVATAR_COLORS))

    def test_settings_offers_every_color(self):
        block = re.search(r'<select id="avatarColor".*?</select>',
                          read("index.html"), re.S).group(0)
        self.assertEqual(re.findall(r'value="(\w+)"', block),
                         list(C.AVATAR_COLORS))

    def test_there_is_a_still_for_every_mood(self):
        for name in C.AVATAR_COLORS:
            with self.subTest(color=name):
                self.assertEqual({f[:-4] for f in os.listdir(
                    path("assets", "stills", name))}, HERE)
        for name in GONE:
            self.assertTrue(os.path.isfile(
                path("assets", "stills", name + ".jpg")), name)


class TheMoods(unittest.TestCase):

    def scene(self):
        block = re.search(r"const SCENE = \{(.*?)\};", read("index.html"),
                          re.S).group(1)
        return dict(re.findall(r'(\w+): "(\w+)"', block))

    def test_every_state_has_a_mood_that_exists(self):
        self.assertEqual(set(self.scene()), set(E.CLIPS))
        self.assertLessEqual(set(self.scene().values()), HERE | GONE)

    def test_the_app_and_the_player_agree_on_where_he_is_not(self):
        app = re.search(r"const WITHOUT_HIM = \[(.*?)\]", read("index.html"))
        player = re.search(r"const EMPTY = \{(.*?)\};",
                           read("avatar", "mati-live.js"))
        self.assertEqual(set(re.findall(r'"(\w+)"', app.group(1))), GONE)
        self.assertEqual(set(re.findall(r"(\w+):", player.group(1))), GONE)

    def test_the_reel_holds_every_mood_he_is_seen_in(self):
        r = reel()
        self.assertEqual({m for m, p in r["moods"].items() if "hold" in p},
                         HERE | {"turn"})
        self.assertIn("excited", r["moods"])

    def test_no_part_of_the_reel_overlaps_another_or_runs_past_the_end(self):
        r = reel()
        parts = sorted(tuple(p[k]) for p in r["moods"].values()
                       for k in ("go", "back", "hold") if k in p)
        for (at, many), (then, _) in zip(parts, parts[1:]):
            self.assertLessEqual(at + many, then)
        self.assertLessEqual(sum(parts[-1]), r["frames"])


class ThePage(unittest.TestCase):

    def test_everything_the_frame_loads_is_in_its_folder(self):
        frame = read("avatar", "frame.html")
        wanted = re.findall(r'(?:src="|src: ")\./([\w.-]+)"', frame)
        self.assertIn("reel.mp4", wanted)
        for name in wanted:
            self.assertTrue(os.path.isfile(path("avatar", name)), name)

    def test_the_water_is_loaded_before_the_player(self):
        frame = read("avatar", "frame.html")
        self.assertLess(frame.index("mati-water.js"),
                        frame.index("mati-live.js"))


class OverTheWire(unittest.TestCase):

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        p = mock.patch.object(C, "SETTINGS_PATH",
                              os.path.join(folder.name, "mati_settings.json"))
        p.start()
        self.addCleanup(p.stop)

        class Quiet(server.Handler):
            service = None

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Quiet)
        self.addCleanup(self.httpd.server_close)
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        self.addCleanup(self.httpd.shutdown)

    def post(self, **body):
        c = http.client.HTTPConnection("127.0.0.1", self.httpd.server_port,
                                       timeout=10)
        c.request("POST", "/settings", json.dumps(body),
                  {"Content-Type": "application/json"})
        r = c.getresponse()
        got = json.loads(r.read())
        c.close()
        return r.status, got

    def test_a_color_is_kept(self):
        status, got = self.post(avatar_color="black")
        self.assertEqual((status, got["avatar_color"]), (200, "black"))
        self.assertEqual(C._settings()["avatar_color"], "black")

    def test_an_unknown_color_is_refused_and_changes_nothing(self):
        self.post(avatar_color="gold")
        status, _ = self.post(avatar_color="plaid")
        self.assertEqual(status, 400)
        self.assertEqual(C._settings()["avatar_color"], "gold")

    def get(self, url, **headers):
        c = http.client.HTTPConnection("127.0.0.1", self.httpd.server_port,
                                       timeout=10)
        c.request("GET", url, headers=headers)
        r = c.getresponse()
        got = r.read()
        c.close()
        return r, got

    def test_a_part_of_the_reel_can_be_asked_for(self):
        with open(path("avatar", "reel.mp4"), "rb") as fh:
            whole = fh.read()
        r, got = self.get("/avatar/reel.mp4", Range="bytes=1000-1999")
        self.assertEqual((r.status, got), (206, whole[1000:2000]))
        self.assertEqual(r.getheader("Content-Range"),
                         f"bytes 1000-1999/{len(whole)}")
        self.assertEqual(r.getheader("Content-Type"), "video/mp4")
        r, got = self.get("/avatar/reel.mp4", Range="bytes=-10")
        self.assertEqual((r.status, got), (206, whole[-10:]))
        r, got = self.get("/avatar/reel.mp4")
        self.assertEqual((r.status, got), (200, whole))
        r, _ = self.get("/avatar/reel.mp4", Range=f"bytes={len(whole)}-")
        self.assertEqual(r.status, 416)

    def test_a_video_outside_the_app_cannot_be_asked_for(self):
        r, _ = self.get("/app/../secret.mp4")
        self.assertEqual(r.status, 404)


if __name__ == "__main__":
    unittest.main()
