"""
Listening and speaking in Mati's own language.

    python3 -m unittest tests.test_spanish_voice

Stand-ins take the place of the Mac: a `say` with a list of voices, and a
recognizer that writes down what it was asked. No sound is made.
"""

import json
import os
import plistlib
import tempfile
import unittest
from unittest import mock

os.environ["MATI_HOME"] = tempfile.mkdtemp(prefix="mati-voice-")

from Mati import config, dictation, natural_voice as NV, speech  # noqa: E402

MAC = """\
Albert              en_US    # Hello! My name is Albert.
Bad News            en_US    # Hello! My name is Bad News.
Bubbles             en_US    # Hello! My name is Bubbles.
Eddy (English (US)) en_US    # Hello! My name is Eddy.
Eddy (Spanish (Spain)) es_ES    # ¡Hola! Me llamo Eddy.
Eddy (Spanish (Mexico)) es_MX    # ¡Hola! Me llamo Eddy.
Mónica              es_ES    # ¡Hola! Me llamo Mónica.
Paulina             es_MX    # ¡Hola! Me llamo Paulina.
Tünde               hu_HU    # Üdvözlöm! A nevem Tünde.
"""


class Voices(unittest.TestCase):
    def setUp(self):
        self.said = os.path.join(config.CACHE_DIR, "said.jsonl")
        self.say = os.path.join(config.CACHE_DIR, "say")
        self.mac(MAC)
        for p in (mock.patch.object(speech, "_SAY", self.say),
                  mock.patch.object(speech, "_duck", lambda: 0),
                  mock.patch.object(speech, "_unduck", lambda *a: False)):
            p.start()
            self.addCleanup(p.stop)
        self.settings(voice_on=True)

    def mac(self, listing):
        with open(self.say + ".list", "w", encoding="utf-8") as f:
            f.write(listing)
        with open(self.say, "w") as f:
            f.write("#!/usr/bin/env python3\n"
                    "import json, sys\n"
                    "if sys.argv[1:] == ['-v', '?']:\n"
                    f"    sys.stdout.buffer.write(open({self.say + '.list'!r}, 'rb').read())\n"
                    "else:\n"
                    f"    open({self.said!r}, 'a').write(json.dumps(sys.argv[1:]) + '\\n')\n")
        os.chmod(self.say, 0o755)
        speech._TABLE.update(at=0.0, rows=[])
        if os.path.exists(self.said):
            os.remove(self.said)

    def settings(self, **kw):
        with open(config.SETTINGS_PATH, "w") as f:
            json.dump(kw, f)

    def heard(self):
        if speech._proc is not None:
            speech._proc.wait(timeout=10)
        with open(self.said) as f:
            return [json.loads(line) for line in f]

    def test_spanish_offers_the_mexican_voices(self):
        self.assertEqual(speech.voices(),
                         ["Paulina", "Eddy (Spanish (Mexico))"])

    def test_english_offers_the_english_ones(self):
        self.settings(language="en")
        self.assertEqual(speech.voices(), ["Albert", "Bad News", "Bubbles",
                                           "Eddy (English (US))"])
        self.assertEqual(speech.voice_name(), "Bubbles")

    def test_every_voice_is_read_with_its_whole_name(self):
        self.assertEqual(len(speech.voices(lang=None)), 9)
        self.assertIn("Tünde", speech.voices(lang=None))

    def test_a_better_recording_comes_first(self):
        self.mac(MAC + "Juan (Enhanced)     es_MX    # Hola.\n"
                       "Paulina (Enhanced)  es_MX    # Hola.\n")
        self.assertEqual(speech.voice_name(), "Paulina (Enhanced)")
        self.mac(MAC + "Paulina (mejorada)  es_MX    # Hola.\n")
        self.assertEqual(speech.voice_name(), "Paulina (mejorada)")
        self.mac(MAC + "Juan (Premium)      es_MX    # Hola.\n"
                       "Paulina (Enhanced)  es_MX    # Hola.\n")
        self.assertEqual(speech.voice_name(), "Juan (Premium)")

    def test_another_spanish_when_there_is_no_mexican_one(self):
        self.mac("Bubbles  en_US # Hello.\nMónica   es_ES # Hola.\n")
        self.assertEqual(speech.voice_name(), "Mónica")

    def test_no_spanish_voice_is_said_in_settings(self):
        self.mac("Bubbles  en_US # Hello.\n")
        self.assertIsNone(speech.voice_name())
        self.assertIn("Descarga una", speech.about_voices())

    def test_a_reply_is_read_by_the_mexican_voice_at_the_chosen_pace(self):
        self.settings(voice_on=True, voice_rate="210")
        self.assertTrue(speech.say("Buenos días. ¿Cómo estás?"))
        self.assertEqual(self.heard(), [["-v", "Paulina", "-r", "210", "--",
                                         "Buenos días. ¿Cómo estás?"]])

    def test_the_persons_choice_is_kept(self):
        self.settings(voice_on=True, voice_name="Eddy (Spanish (Mexico))")
        self.assertTrue(speech.say("Hola."))
        self.assertEqual(self.heard()[0][:2], ["-v", "Eddy (Spanish (Mexico))"])

    def test_an_english_voice_never_reads_spanish(self):
        for chosen in ("Bubbles", NV.DEFAULT_ID, "Gone From This Mac"):
            with self.subTest(chosen=chosen), \
                    mock.patch.object(NV, "ready", lambda: True), \
                    mock.patch.object(NV, "install_async") as fetch:
                self.settings(voice_on=True, voice_name=chosen)
                self.assertEqual(speech._engine(), ("say", "Paulina"))
                fetch.assert_not_called()

    def test_a_spanish_voice_never_reads_english(self):
        self.settings(language="en", voice_name="Paulina")
        self.assertEqual(speech.voice_name(), "Bubbles")

    def test_english_still_has_the_natural_voices(self):
        self.settings(language="en", voice_name=NV.PREFIX + "Leonel")
        self.assertEqual(speech.voice_name(), NV.PREFIX + "Leonel")
        with mock.patch.object(NV, "ready", lambda: True):
            self.settings(language="en")
            self.assertEqual(speech.voice_name(), NV.DEFAULT_ID)

    def test_natural_voices_are_not_downloaded_in_spanish(self):
        with mock.patch.object(NV, "install_async") as fetch:
            self.assertFalse(speech.sample(NV.DEFAULT_ID))
            ok, said, _ = NV.add_voice("x", b"x" * 100)
            self.assertFalse(ok)
            self.assertIn("inglés", said)
            fetch.assert_not_called()

    def test_a_sample_is_the_voices_own_sentence(self):
        self.assertTrue(speech.sample("Paulina"))
        self.assertEqual(self.heard(),
                         [["-v", "Paulina", "--", "¡Hola! Me llamo Paulina."]])
        self.assertFalse(speech.sample("Nadie"))


class Dictation(unittest.TestCase):
    def setUp(self):
        self.settings()

    def settings(self, **kw):
        with open(config.SETTINGS_PATH, "w") as f:
            json.dump(kw, f)

    def test_spanish_whatever_the_browser_says(self):
        for browser in ("en-US", "es-ES", "fr", "", None):
            self.assertEqual(dictation.locales(browser)[0], "es-MX")

    def test_english_whatever_the_browser_says(self):
        self.settings(language="en")
        self.assertEqual(dictation.locales("en-GB"), ["en-GB", "en-US"])
        self.assertEqual(dictation.locales("en-US"), ["en-US"])
        for browser in ("es-MX", "", None, "en-US; rm -rf"):
            self.assertEqual(dictation.locales(browser), ["en-US"])

    def ask(self, answer):
        asked = []

        def run(cmd, **kw):
            asked.extend(cmd)
            with open(cmd[-2], "w") as f:
                json.dump(answer, f)

        with mock.patch.object(dictation, "build", lambda: (True, "ready")), \
                mock.patch.object(dictation.subprocess, "run", run):
            return dictation.transcribe(b"RIFF\0\0\0\0WAVE", "en-US"), asked

    def test_the_recognizer_is_asked_for_mexican_spanish_first(self):
        got, asked = self.ask({"text": "recuérdame  llamar mañana"})
        self.assertEqual(got, {"text": "recuérdame llamar mañana"})
        self.assertEqual(asked[-1], "es-MX,es-US,es-419,es-ES")

    def test_a_mac_without_spanish_is_told_how_to_add_it(self):
        got, _ = self.ask({"error": "This Mac cannot…", "code": "locale"})
        self.assertEqual(got["code"], "locale")
        self.assertIn("Español (México)", got["error"])

    def test_the_permission_is_this_versions_own(self):
        with open(os.path.join(dictation.SRC_DIR, "Info.plist"), "rb") as f:
            info = plistlib.load(f)
        self.assertNotEqual(info["CFBundleIdentifier"],
                            "local.sidekick.listening")
        # What the person is told to look for is what the Mac shows.
        name = os.path.splitext(os.path.basename(dictation.APP))[0]
        self.assertEqual(info["CFBundleDisplayName"], name)
        from Mati.text import en, es
        for m in (en, es):
            self.assertIn(name, m.TEXT["app.mic.recognition_denied"])


if __name__ == "__main__":
    unittest.main()
