"""The installer, run for real against a pretend Mac in a temp folder.

The Mac's own commands are replaced by small stand-ins, so this runs on Linux
too. What it holds: the Spanish Mati lands in its own place, an original Mati
on the same Mac is not changed by a single byte, and an update keeps memories.

    python3 -m unittest tests.test_installer
"""

import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from unittest import mock

os.environ.setdefault("MATI_HOME", tempfile.mkdtemp(prefix="mati-installer-"))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

INSTALLER = os.path.join(ROOT, "Instalar Mati.command")
START = os.path.join(ROOT, "installer", "start-mati.sh")
# macOS ships bash 3.2; set this to one to check against it on another system.
BASH = os.environ.get("TEST_BASH", "/bin/bash")
APP = "Mati en español"

STUBS = {
    "uname": 'if [ "$1" = -s ]; then echo Darwin; else echo arm64; fi',
    "sysctl": "echo 17179869184",
    "sw_vers": "echo 15.2",
    "df": 'printf "Filesystem 1G Used Available\\n/dev/disk1 500 100 400\\n"',
    "xcode-select": "echo /Library/Developer/CommandLineTools",
    "mktemp": 'mkdir -p "$FAKE/tmp" && echo "$FAKE/tmp"',
    "clear": ":", "sips": "exit 1", "iconutil": "exit 1", "lsof": "exit 1",
    "open": 'echo "$@" >> "$FAKE/opened"',
    "osacompile": 'mkdir -p "$2/Contents/Resources" && cp "$3" "$2/source.applescript"',
    "ditto": 'mkdir -p "$4" && "$REAL_PY" -m zipfile -e "$3" "$4"',
    # Ollama answers and has the model; a download serves the test's zip.
    "curl": 'case "$*" in\n'
            '  *api/version*) printf 200 ;;\n'
            '  *api/tags*) echo \'{"models":[{"name":"llama3.2:3b"}]}\' ;;\n'
            '  *archive*) echo "$@" >> "$FAKE/downloads"; cp "$FAKE/mati.zip" "$3" ;;\n'
            '  *) printf 000 ;;\nesac',
    "python-for-mati":
            'case "$*" in\n'
            '  *"import numpy"*) exit 0 ;;\n'
            '  *Mati.setup*) echo "$PWD home=${MATI_HOME:-none} port=${MATI_PORT:-none}"'
            ' >> "$FAKE/setup" ;;\n'
            '  *) exec "$REAL_PY" "$@" ;;\nesac',
}


def snapshot(folder):
    out = {}
    for d, _dirs, files in os.walk(folder):
        for f in files:
            p = os.path.join(d, f)
            with open(p, "rb") as fh:
                out[os.path.relpath(p, folder)] = (
                    hashlib.sha256(fh.read()).hexdigest(), os.stat(p).st_mtime_ns)
    return out


class FakeMac(unittest.TestCase):
    def setUp(self):
        self.fake = os.path.realpath(tempfile.mkdtemp(prefix="mati-mac-"))
        self.addCleanup(shutil.rmtree, self.fake, True)
        self.home = os.path.join(self.fake, "home")
        self.bin = os.path.join(self.fake, "bin")
        os.makedirs(self.home)
        os.makedirs(self.bin)
        for name, body in STUBS.items():
            p = os.path.join(self.bin, name)
            with open(p, "w") as f:
                f.write("#!/bin/bash\n" + body + "\n")
            os.chmod(p, 0o755)
        self.download = os.path.join(self.fake, "Downloads", "mati-es-main")
        os.makedirs(self.download)
        for name in ("Mati", "app", "installer", ".cache"):
            shutil.copytree(os.path.join(ROOT, name), os.path.join(self.download, name),
                            ignore=shutil.ignore_patterns("__pycache__", "gpt2", "assets"))
        with open(INSTALLER, encoding="utf-8") as f:
            text = f.read()
        self.assertIn("\nPY=/usr/bin/python3\n", text)
        self.script = os.path.join(self.download, "Instalar Mati.command")
        with open(self.script, "w", encoding="utf-8") as f:
            f.write(text.replace("\nPY=/usr/bin/python3\n",
                                 f"\nPY={self.bin}/python-for-mati\n"))

    def original(self):
        """An original Mati, already installed, with memories and its app."""
        d = os.path.join(self.home, "Mati")
        for p, text in (("Mati/server.py", "original"), (".cache/mati_notes.db", "memories"),
                        ("installer/start-mati.sh", "original start")):
            p = os.path.join(d, p)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w") as f:
                f.write(text)
        app = os.path.join(self.home, "Applications", "Mati.app")
        os.makedirs(app)
        with open(os.path.join(app, "main.scpt"), "w") as f:
            f.write("original app")
        return d, app

    def run_it(self, script=None, **env):
        full = {"HOME": self.home, "FAKE": self.fake, "REAL_PY": sys.executable,
                "PATH": self.bin + ":" + os.environ["PATH"], "LC_ALL": "C.UTF-8"}
        full.update(env)
        p = subprocess.run([BASH, script or self.script], env=full, cwd=self.fake,
                           stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=120)
        return p.returncode, p.stdout.decode("utf-8")

    def read(self, *parts):
        with open(os.path.join(self.fake, *parts), encoding="utf-8") as f:
            return f.read()


class Install(FakeMac):
    def test_beside_the_original(self):
        folder, app = self.original()
        before = snapshot(folder), snapshot(app)
        code, out = self.run_it()
        self.assertEqual(code, 0, out)
        self.assertIn("Ya tienes el Mati original", out)
        self.assertIn("Mati ya está instalado", out)
        self.assertEqual((snapshot(folder), snapshot(app)), before)
        here = os.path.join(self.home, "Mati-es")
        self.assertTrue(os.path.isfile(os.path.join(here, "Mati", "text", "es.py")))
        self.assertEqual(sorted(os.listdir(os.path.join(self.home, "Applications"))),
                         [APP + ".app", "Mati.app"])
        source = self.read("home", "Applications", APP + ".app", "source.applescript")
        self.assertIn(os.path.join(here, "installer", "start-mati.sh"), source)
        self.assertIn(f'with title "{APP}"', source)

    def test_a_clean_mac(self):
        code, out = self.run_it()
        self.assertEqual(code, 0, out)
        self.assertNotIn("original", out)
        self.assertEqual(sorted(os.listdir(self.home)), ["Applications", "Mati-es"])

    def test_update_keeps_memories(self):
        self.assertEqual(self.run_it()[0], 0)
        here = os.path.join(self.home, "Mati-es")
        notes = os.path.join(here, ".cache", "mati_notes.db")
        with open(notes, "w") as f:
            f.write("mis recuerdos")
        with open(os.path.join(here, "Mati", "server.py"), "w") as f:
            f.write("old")
        code, out = self.run_it()
        self.assertEqual(code, 0, out)
        self.assertIn("tus recuerdos no se tocaron", out)
        with open(notes) as f:
            self.assertEqual(f.read(), "mis recuerdos")
        self.assertGreater(os.path.getsize(os.path.join(here, "Mati", "server.py")), 1000)
        self.assertEqual(self.read("setup").count("\n"), 1)      # asked once only

    def test_never_over_the_original(self):
        folder, app = self.original()
        before = snapshot(folder)
        code, out = self.run_it(MATI_DEST=folder)
        self.assertEqual(code, 1)
        self.assertIn("no es la versión en español", out)
        self.assertEqual(snapshot(folder), before)

    def test_setup_does_not_open_another_matis_memories(self):
        code, out = self.run_it(MATI_HOME=os.path.join(self.home, "Mati", ".cache"),
                                MATI_PORT="8756")
        self.assertEqual(code, 0, out)
        self.assertIn("home=none port=none", self.read("setup"))


class Download(FakeMac):
    """The installer on its own, as `bash -c "$(curl …)"` runs it."""

    def alone(self, *, spanish):
        with zipfile.ZipFile(os.path.join(self.fake, "mati.zip"), "w") as z:
            for d, _dirs, files in os.walk(self.download):
                for f in files:
                    p = os.path.join(d, f)
                    rel = os.path.relpath(p, os.path.dirname(self.download))
                    if spanish or not rel.endswith("text/es.py"):
                        z.write(p, rel)
        lonely = os.path.join(self.fake, "alone", "Instalar Mati.command")
        os.makedirs(os.path.dirname(lonely))
        shutil.copy(self.script, lonely)
        return self.run_it(lonely)

    def test_gets_the_spanish_version(self):
        code, out = self.alone(spanish=True)
        self.assertEqual(code, 0, out)
        self.assertIn("https://github.com/vml520/mati-es/archive/", self.read("downloads"))
        self.assertTrue(os.path.isdir(os.path.join(self.home, "Mati-es", "Mati")))

    def test_refuses_the_original(self):
        code, out = self.alone(spanish=False)
        self.assertEqual(code, 1, out)
        self.assertIn("no es la versión en español", out)
        self.assertFalse(os.path.exists(os.path.join(self.home, "Mati-es", "Mati")))


class Apart(unittest.TestCase):
    """What the two versions would otherwise share on one Mac."""

    def test_one_port_and_not_the_originals(self):
        from Mati import config, encyclopedia
        if "MATI_PORT" not in os.environ:
            self.assertEqual(config.SERVER_PORT, 8757)
        self.assertNotEqual(encyclopedia.DEFAULT_PORT, 8099)
        with open(START, encoding="utf-8") as f:
            self.assertIn('PORT="${MATI_PORT:-8757}"', f.read())
        with open(os.path.join(ROOT, "app", "index.html"), encoding="utf-8") as f:
            self.assertEqual(set(re.findall(r"127\.0\.0\.1:(\d+)", f.read())), {"8757"})

    def test_a_new_key_has_this_versions_label(self):
        from Mati import vault
        calls = []
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "mati_vault.json")
            real = subprocess.run

            def run(cmd, *a, **k):
                if cmd[0] != "security":
                    return real(cmd, *a, **k)
                calls.append(cmd)
                return subprocess.CompletedProcess(cmd, 0, b"", b"")
            with mock.patch.object(vault, "VAULT_PATH", p), \
                    mock.patch.object(vault, "_DEFAULT_VAULT_PATH", p), \
                    mock.patch.object(vault, "_key", None), \
                    mock.patch.object(vault.subprocess, "run", run):
                vault.setup()
                self.assertEqual(vault._keychain_ids()[0], "mati-es-vault")
        self.assertEqual([c[c.index("-s") + 1] for c in calls], ["mati-es-vault"])

    def test_a_vault_from_the_original_keeps_its_label(self):
        from Mati import vault
        doc = {"keychain": {"service": "ollin-vault", "account": "data-key-abc"}}
        with mock.patch.object(vault, "_read_vault", lambda: doc):
            self.assertEqual(vault._keychain_ids(), ("ollin-vault", "data-key-abc"))


if __name__ == "__main__":
    unittest.main()
