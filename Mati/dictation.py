from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading

from . import config as C
from .text import t as _t

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(HERE, "hearing")
SOURCES = ("Listening.swift", "Info.plist")
# ⚠️ THE FOLDER'S NAME IS WHAT A PERSON READS in Privacy & Security, and it and
# the identifier in Info.plist are not the original Mati's: two apps with one
# identifier would share, and take from each other, the permission to listen.
APP = os.path.abspath(os.path.join(C.CACHE_DIR, "Dictado de Mati.app"))
EXE = os.path.join(APP, "Contents", "MacOS", "Listening")

MAX_BYTES = 8 * 1024 * 1024
WAIT_S = 150

_LOCALE = re.compile(r"[a-z]{2,3}(?:[-_][A-Z]{2})?")
# Tried in this order. ⚠️ A MAC RECOGNISES ONLY THE LANGUAGES IT HAS, and one
# set up in the United States may have es-US and not es-MX.
SPANISH = ("es-MX", "es-US", "es-419", "es-ES")
_build_lock = threading.Lock()
_one_at_a_time = threading.Lock()


def _stamp():
    h = hashlib.sha256()
    for name in SOURCES:
        with open(os.path.join(SRC_DIR, name), "rb") as f:
            h.update(name.encode() + b"\0" + f.read())
    return h.hexdigest()


def _stamp_path(app=None):
    return os.path.join(app or APP, "Contents", "Resources", "source.sha256")


def built():
    try:
        with open(_stamp_path()) as f:
            same = f.read().strip() == _stamp()
    except OSError:
        return False
    return same and os.access(EXE, os.X_OK)


def build():
    with _build_lock:
        if built():
            return True, "ready"
        swiftc = shutil.which("swiftc")
        if not swiftc:
            return False, (_t("dictation.needs_tools"))
        tmp = APP + ".building"
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(os.path.join(tmp, "Contents", "MacOS"))
        os.makedirs(os.path.join(tmp, "Contents", "Resources"))
        shutil.copyfile(os.path.join(SRC_DIR, "Info.plist"),
                        os.path.join(tmp, "Contents", "Info.plist"))
        try:
            out = subprocess.run(
                [swiftc, "-O", "-framework", "Speech", "-o",
                 os.path.join(tmp, "Contents", "MacOS", "Listening"),
                 os.path.join(SRC_DIR, "Listening.swift")],
                capture_output=True, text=True, timeout=600)
        except subprocess.TimeoutExpired:
            shutil.rmtree(tmp, ignore_errors=True)
            return False, _t("dictation.build_slow")
        if out.returncode:
            shutil.rmtree(tmp, ignore_errors=True)
            last = (out.stderr.strip().splitlines() or [_t("dictation.no_reason")])[-1]
            return False, _t("dictation.not_built", last=last)
        with open(_stamp_path(tmp), "w") as f:
            f.write(_stamp() + "\n")
        sign = subprocess.run(["codesign", "--force", "--sign", "-", tmp],
                              capture_output=True, text=True, timeout=120)
        if sign.returncode:
            shutil.rmtree(tmp, ignore_errors=True)
            last = (sign.stderr.strip().splitlines() or [_t("dictation.no_reason")])[-1]
            return False, _t("dictation.not_signed", last=last)
        shutil.rmtree(APP, ignore_errors=True)
        os.rename(tmp, APP)
        return True, "built"


def kind_of(audio):
    if not isinstance(audio, (bytes, bytearray)) or len(audio) < 12:
        return None
    if audio[:4] == b"RIFF" and audio[8:12] == b"WAVE":
        return "wav"
    if audio[4:8] == b"ftyp":
        return "m4a"
    return None


def locales(browser=""):
    """The languages to listen for, best first.

    ⚠️ MATI'S OWN LANGUAGE, NOT THE BROWSER'S. A Mac in English would otherwise
    write Spanish down as English words. In English the browser still says
    which English.
    """
    if C.language() == "es":
        return list(SPANISH)
    if (isinstance(browser, str) and _LOCALE.fullmatch(browser)
            and re.split("[-_]", browser)[0] == "en"):
        return list(dict.fromkeys((browser, "en-US")))
    return ["en-US"]


def transcribe(audio, browser=""):
    ext = kind_of(audio)
    if ext is None:
        return {"error": _t("dictation.not_audio"), "code": "format"}
    if len(audio) > MAX_BYTES:
        return {"error": _t("dictation.too_long"),
                "code": "long"}
    ok, said = build()
    if not ok:
        return {"error": said, "code": "build"}
    with _one_at_a_time:
        work = tempfile.mkdtemp(prefix="listening-")
        try:
            wav = os.path.join(work, "said." + ext)
            heard = os.path.join(work, "heard.json")
            with open(wav, "wb") as f:
                f.write(audio)
            try:
                subprocess.run(["open", "-W", "-g", "-n", "-a", APP,
                                "--args", wav, heard,
                                ",".join(locales(browser))],
                               capture_output=True, timeout=WAIT_S)
            except subprocess.TimeoutExpired:
                return {"error": _t("dictation.no_answer"),
                        "code": "timeout"}
            try:
                with open(heard) as f:
                    got = json.load(f)
            except (OSError, ValueError):
                return {"error": _t("dictation.stopped"),
                        "code": "crashed"}
        finally:
            shutil.rmtree(work, ignore_errors=True)
    if "text" in got:
        return {"text": " ".join(str(got["text"]).split())}
    code = str(got.get("code") or "recognizer")
    # The recognizer's own words are English; these two have ours.
    ours = {"locale": "dictation.no_language", "timeout": "dictation.no_answer"}
    if code in ours:
        return {"error": _t(ours[code]), "code": code}
    return {"error": str(got.get("error") or _t("dictation.not_heard")),
            "code": code}
