"""
What this Mac can actually do, measured before anything is promised.

    python3 -m Mati.machine            what this machine can run

⚠️ THIS EXISTS SO NOTHING LATER HAS TO APOLOGISE. Step 0 of setup: the checks
are not preferences — they are whether Mati can run at all, stated up front
rather than discovered halfway through. A 4 GB Mac should be told, not left to
find out by being slow.

⚠️ AND IT CHOOSES THE AVATAR DEFAULT. The avatar is set by the machine's specs,
and off on the slowest. The animation is a React component rendering every
frame beside a 3B model and a phase field — on 8 GB that is real contention,
so the default is derived here rather than fixed.

⚠️ NO psutil, NO DEPENDENCIES. `sysctl` and `shutil` are already on the
machine; a spec check that needs installing before it can tell you whether you
can install is not a spec check.
"""

from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
from .text import t

# ⚠️ 8 GB IS THE FLOOR, NOT A SUGGESTION — it is the number the README and the
# release plan both commit to. Below it Mati runs; it just runs badly, and
# saying so is the point of this module.
RAM_FLOOR_GB = 8.0
RAM_COMFORTABLE_GB = 16.0
# The checkpoint, the vocab and room for the store to grow.
DISK_NEEDED_GB = 2.0


def _sysctl(key):
    try:
        out = subprocess.run(["/usr/sbin/sysctl", "-n", key],
                             capture_output=True, text=True, timeout=5)
        return out.stdout.strip() or None
    except Exception:
        return None


def ram_gb():
    """Physical memory in GB, or None if it cannot be read."""
    raw = _sysctl("hw.memsize")
    try:
        return round(int(raw) / (1024 ** 3), 1) if raw else None
    except (TypeError, ValueError):
        return None


def cpu_name():
    return _sysctl("machdep.cpu.brand_string") or platform.processor() or "?"


def apple_silicon():
    """⚠️ `platform.machine()` reports x86_64 under Rosetta."""
    if platform.machine() == "arm64":
        return True
    return _sysctl("sysctl.proc_translated") == "1"


def free_disk_gb(path=None):
    from . import config as C
    try:
        return round(shutil.disk_usage(path or C.CACHE_DIR).free / (1024 ** 3), 1)
    except Exception:
        return None


def ollama_ready():
    """(reachable, [model names]). ⚠️ Not 'installed' — reachable.

    ⚠️ `setup._pulled_models()` RETURNS `([(name, size), ...], error)` — a pair,
    where the first element is a list of TUPLES. Treated as a list of dicts,
    `.get("name")` raises, the exception is swallowed, and Step 0 reports
    "Ollama is not reachable" on a machine that has just served a reply. A
    false blocker in Step 0 stops setup dead on a working install, which is
    worse than having no check at all.
    """
    try:
        from . import setup as _s
        pulled, err = _s._pulled_models()
    except Exception:
        return (False, [])
    if err and not pulled:
        return (False, [])
    names = []
    for m in pulled or []:
        # Tolerate either shape rather than assume the one seen today.
        if isinstance(m, (tuple, list)) and m:
            names.append(str(m[0]))
        elif isinstance(m, dict) and m.get("name"):
            names.append(str(m["name"]))
        elif isinstance(m, str):
            names.append(m)
    return (True, names)


def profile():
    """Everything Step 0 needs, as one dict."""
    ram = ram_gb()
    reachable, models = ollama_ready()
    return {
        "macos": platform.system() == "Darwin",
        "release": platform.mac_ver()[0] or None,
        "arm": apple_silicon(),
        "cpu": cpu_name(),
        "ram_gb": ram,
        "disk_gb": free_disk_gb(),
        "ollama": reachable,
        "models": models,
    }


def avatar_default(p=None):
    """`on` | `still` | `off`, chosen from the machine.

    ⚠️ THE THREE TIERS ARE NOT ARBITRARY, and they are deliberately cautious
    on the boundary. The animation competes with the model for the same cores:

        < 8 GB or Intel        off     the model is already the problem
        8-16 GB Apple silicon  still   art without a render loop
        16 GB+ Apple silicon   on

    ⚠️ Intel is `off` at ANY memory size. The 3B takes 55-102s to a complete
    reply there, and spending frames on an axolotl during that is the wrong
    trade.
    """
    p = p or profile()
    ram = p.get("ram_gb") or 0
    if not p.get("arm") or ram < RAM_FLOOR_GB:
        return "off"
    if ram < RAM_COMFORTABLE_GB:
        return "still"
    return "on"


def blockers(p=None):
    """What would stop Mati running. [] means it will run."""
    p = p or profile()
    out = []
    if not p["macos"]:
        out.append(t("machine.not_mac", system=platform.system()))
    if not p["ollama"]:
        out.append(t("machine.no_ollama"))
    elif not p["models"]:
        out.append(t("machine.no_model"))
    if p["disk_gb"] is not None and p["disk_gb"] < DISK_NEEDED_GB:
        out.append(t("machine.no_space", disk_needed_gb=DISK_NEEDED_GB,
                     disk_gb=p['disk_gb']))
    return out


def warnings(p=None):
    """What will work but will disappoint. Said BEFORE, never after."""
    p = p or profile()
    out = []
    ram = p.get("ram_gb")
    if ram is not None and ram < RAM_FLOOR_GB:
        out.append(t("machine.little_memory", ram=ram,
                     ram_floor_gb=RAM_FLOOR_GB))
    elif ram is not None and not p["arm"]:
        # ⚠️ THE MEASURED NUMBER, not a hedge — the honest-latency moment:
        # a slow machine is told how slow, before it is used.
        out.append(t("machine.intel"))
    return out


def describe(p=None):
    p = p or profile()
    chip = "Apple silicon" if p["arm"] else "Intel"
    ram = f"{p['ram_gb']} GB" if p["ram_gb"] else "? GB"
    lines = [
        t("machine.chip", chip=chip, ram=ram, disk=p["disk_gb"])
        if p["disk_gb"] is not None
        else t("machine.chip_only", chip=chip, ram=ram),
        f"  {p['cpu']}",
        f"  macOS {p['release'] or '?'}",
        t("machine.ollama_on" if p["ollama"] else "machine.ollama_off")
        + (t("machine.models", count=len(p["models"]),
             names=", ".join(p["models"][:4])) if p["models"] else ""),
        t("machine.avatar", avatar=t(f"machine.avatar.{avatar_default(p)}")),
    ]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    p = profile()
    if a.json:
        import json
        print(json.dumps({**p, "avatar_default": avatar_default(p),
                          "blockers": blockers(p), "warnings": warnings(p)},
                         indent=2))
        return 0
    print(t("machine.title"))
    print(describe(p))
    for b in blockers(p):
        print(f"\n  ⚠️ {b}")
    for w in warnings(p):
        print(f"\n  {w}")
    if not blockers(p):
        print(t("machine.ok"))
        return 0
    print()
    return 1


if __name__ == "__main__":
    sys.exit(main())
