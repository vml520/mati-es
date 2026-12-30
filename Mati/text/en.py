"""
What Mati shows, in English.

One entry per line or block, under the name the code asks for it by. `es.py`
holds the same names. A `{word}` in braces is filled in by the code and has to
appear in both files; `tests/test_text.py` fails when the two differ.

`TEXT` is what is shown. `ANSWERS` is what the person may type back, lowercase
and without apostrophes.
"""

TEXT = {
    # ── the questions about the person ───────────────────────────────────────
    "setup.ask.needed": "  (needed)",
    "setup.question.name": "What should Mati call you?",
    "setup.question.fullname": "And your full name? (optional)",
    "setup.question.work": "What do you work on? (one line)",
    "setup.question.interests":
        "What are you interested in? (a few topics)",
    "setup.question.use": "What will you use Mati for?",
    "setup.question.bio":
        "Anything you'd like to tell Mati about yourself? (optional)",
    "setup.question.style":
        "How do you want it to talk to you? (e.g. plainly, no filler)",

    # ── the language model ───────────────────────────────────────────────────
    "setup.model.title": "\n  Mati — language model\n",
    "setup.model.unreachable": "cannot reach Ollama at {url} ({reason})",
    "setup.model.bad_reply": "unexpected reply from {url}: {error}",
    "setup.model.none":
        "  Mati speaks through a local model, and {why}.\n"
        "  Install it from https://ollama.com, then:\n"
        "\n"
        "      ollama pull llama3.2:3b\n"
        "\n"
        "  Keeping '{model}' for now — Mati will say so plainly\n"
        "  if it still cannot reach it when you start talking.\n",
    "setup.model.intro":
        "  Mati speaks through a language model on THIS machine.\n"
        "  Nothing you say is sent anywhere. Models already installed:\n",
    "setup.model.in_use": "  <- in use",
    "setup.model.size_note":
        "  Bigger is more fluent and slower, and it shares memory with the\n"
        "  field simulation. On 8 GB, a 3B is the comfortable ceiling.\n",
    "setup.model.which": "Which one? (1-{count}, return for {default})",
    "setup.model.not_listed": "  {number} is not on the list — keeping {model}.",
    "setup.model.no_match": "  No model matches '{answer}' — keeping {model}.",
    "setup.model.checking": "\n  Checking {model} responds…",
    "setup.model.failed":
        "  {model} did not check out: {detail}\n"
        "  Leaving {current} in place.\n",
    "setup.model.chosen":
        "  Mati will speak through {model}. Change it any time with\n"
        "  `python3 -m Mati.setup --model`, or for one run only:\n"
        "      MATI_MODEL=other:tag python3 -m Mati.server\n"
        "  In the window, with the terminal switched on, the arrow beside\n"
        "  the model's name changes it too. Mati can connect to most\n"
        "  popular models.\n",

    # ── what the assistant is called ─────────────────────────────────────────
    "setup.name.intro":
        "  This assistant is called {current}. You can call it something\n"
        "  else — it is yours. The app and the commands stay 'Mati'.",
    "setup.name.which":
        "What should it be called? (return keeps {current})",
    "setup.name.kept": "  Keeping {current}.\n",
    "setup.name.too_long":
        "  That is too long for a name — keeping {current}.\n",
    "setup.name.chosen": "  It will call itself {name} from now on.\n",

    # ── locking the memories ─────────────────────────────────────────────────
    "setup.vault.already":
        "  Memories are already encrypted. Leaving the key alone.\n"
        "  (`python3 -m Mati.vault --setup --force` replaces it, which makes\n"
        "   every existing memory unreadable.)\n",
    "setup.vault.choices_touch_id":
        "  Lock Mati's memories?\n"
        "    1  Touch ID, with a recovery passphrase  (recommended)\n"
        "    2  passphrase only\n"
        "    3  not yet",
    "setup.vault.choices_no_touch_id":
        "  There is no Touch ID on this Mac. Lock Mati's memories?\n"
        "    1  yes — Mati keeps the key in your keychain and opens it\n"
        "       by itself  (recommended)\n"
        "    2  passphrase only — typed every time Mati starts\n"
        "    3  not yet — memories stay readable on this disk",
    "setup.vault.which": "1, 2 or 3",
    "setup.vault.declined":
        "\n"
        "  Leaving memories unencrypted. Anything Mati remembers is\n"
        "  readable by anything that can read this disk. You can change\n"
        "  this later with `python3 -m Mati.vault --setup`.\n",
    "setup.vault.passphrase":
        "  Mati's memories are encrypted now.\n"
        "\n"
        "  RECOVERY PASSPHRASE — write this down before continuing:\n"
        "\n"
        "      {phrase}\n",
    "setup.vault.only_key":
        "  This passphrase is the ONLY way into Mati's memories. There\n"
        "  is no key in the keychain — that is what makes this mode\n"
        "  worth anything. Lose it and the memories are gone for good.\n"
        "  Nothing can recover it for you, and it will not be shown again.\n"
        "\n"
        "  Mati starts locked each time. Open it with the passphrase:\n"
        "      python3 -m Mati.vault --unlock",
    "setup.vault.touch_id_key":
        "  Touch ID unlocks Mati day to day. This passphrase is the\n"
        "  only way back if the keychain is ever lost — a wiped Mac\n"
        "  or a new machine. Nothing can recover it for you, and it\n"
        "  will not be shown again.",
    "setup.vault.keychain_key":
        "  Mati opens its own key from your keychain when it starts, so\n"
        "  there is nothing to type. That protects these memories if the\n"
        "  files leave this Mac — a backup, a copied folder, another\n"
        "  account, a lost disk. It does not protect them from software\n"
        "  running as you.\n"
        "\n"
        "  This passphrase is the only way back if the keychain is ever\n"
        "  lost — a wiped Mac or a new machine. Nothing can recover it for\n"
        "  you, and it will not be shown again.",
    "setup.vault.migrated": "\n  {count} existing memories encrypted.",

    # ── the passphrase warning ───────────────────────────────────────────────
    "setup.risk.title": "  ⚠️  WHAT YOU CAN LOSE, PLAINLY\n",
    "setup.risk.only_key":
        "  This passphrase is the ONLY key to Mati's memories. There is\n"
        "  no copy in the keychain and no Touch ID fallback. If you lose\n"
        "  it, every memory Mati has is unreadable — permanently, by\n"
        "  anyone, including you. It cannot be reset or recovered, and\n"
        "  it will not be shown again.\n",
    "setup.risk.keychain":
        "  Touch ID opens Mati day to day, so you will rarely type\n"
        "  this. But it is the only way back if the keychain is ever\n"
        "  lost — a wiped Mac, a new machine, a reset Touch ID. Without\n"
        "  it, every memory is unreadable permanently. It cannot be\n"
        "  reset or recovered, and it will not be shown again.\n",
    "setup.risk.kit":
        "  ⭐ So that this is not your only copy, after setup:\n"
        "\n"
        "        python3 -m Mati.vault --recovery-kit <path>\n"
        "\n"
        "  That writes the key to a file you keep somewhere else — a drive\n"
        "  in a drawer, a password manager — so remembering a passphrase\n"
        "  stops being the only way in.\n",
    "setup.risk.confirm": "  Type 'I understand' to continue: ",
    "setup.risk.no_input":
        "\n"
        "  ⚠️ nothing on stdin — risk not acknowledged. If this was\n"
        "  not a test, write the passphrase down NOW.\n",
    "setup.risk.not_confirmed":
        "\n"
        "  ⚠️ Not acknowledged — continuing anyway. The passphrase is\n"
        "  above and this is the last time it is shown.\n",

    # ── the place, for weather ───────────────────────────────────────────────
    "setup.place.intro":
        "  Mati can tell you the weather. To do that it has to ask a\n"
        "  weather service about a place — the ONLY thing in Mati that\n"
        "  goes out to the internet on your behalf.\n"
        "\n"
        "  The same place sets when Mati's morning starts: an hour before\n"
        "  sunrise there, worked out on this Mac with nothing sent.\n"
        "\n"
        "  A town or city is enough. It is rounded to about a kilometre\n"
        "  before it is saved, kept out of the field so it can be deleted,\n"
        "  and never sent with anything else. Press return to skip.\n",
    "setup.place.where": "Roughly where are you? (town or city, optional)",
    "setup.place.skipped":
        "  Skipped — Mati will say it doesn't know the weather rather\n"
        "  than guess, and its morning starts at {time:%H:%M}.\n",
    "setup.place.unavailable":
        "  {error}. Skipping for now; set it later with `/weather set`.\n",
    "setup.place.no_match":
        "  Nothing matched '{name}'. You can set it later with\n"
        "  `/weather set <place>`.\n",
    "setup.place.several": "\n  More than one place is called that:\n",
    "setup.place.which": "\nWhich one? (1-{count}, return for 1)",
    "setup.place.not_listed": "  {number} is not on the list — using {place}.",
    "setup.place.not_number": "  Not a number — using {place}.",
    "setup.place.saved":
        "\n"
        "  Weather for {place}.\n"
        "  Saved as {latitude}, {longitude} — about a\n"
        "  kilometre, in {units} units. Remove it any time with\n"
        "  `/weather forget`.\n"
        "  Mornings start an hour before sunrise there — {time:%H:%M} today.\n",
    "setup.place.units.metric": "metric",
    "setup.place.units.imperial": "imperial",
    "setup.place.failed": "  Skipping the weather question ({error}).\n",

    # ── the offline encyclopedia ─────────────────────────────────────────────
    "setup.encyclopedia.ready":
        "  Offline encyclopedia: {count} file(s), {size:.0f} MB. "
        "Mati can search these without going online.\n",
    "setup.encyclopedia.missing":
        "  Offline encyclopedia: not set up, and optional.\n"
        "  Mati can search Wikipedia offline if you install `kiwix-serve`\n"
        "  and drop a .zim file in {folder}.\n"
        "  Subject builds are small — mathematics is under 60 MB — and\n"
        "  nothing goes online once a file is there. In the window,\n"
        "  Commands → Encyclopedia shows what is missing at any time.\n",
    "setup.encyclopedia.failed":
        "  Skipping the encyclopedia check ({error}).\n",

    # ── learning the answers ─────────────────────────────────────────────────
    "setup.learn.start":
        "  Learning {count} thing(s) — this is a real imprint into the\n"
        "  field, so it takes about half a minute each.\n",
    "setup.learn.fact": "  learning: {fact}",
    "setup.learn.topics":
        "\n  Mati will look into these on its own when idle:",
    "setup.dream.start": "  Sleeping on it — {cycles} dream cycles.",
    "setup.dream.result":
        "\n"
        "  It slept on it for {cycles} cycles. Settling on\n"
        "  what you told it: {seed_before:.4f} -> {seed_after:.4f}\n"
        "  on an unrelated topic:  "
        "{control_before:.4f} -> {control_after:.4f}\n"
        "  (One observation, not evidence — the dream shapes where the\n"
        "   field sits, it does not teach Mati about your topics.)",

    # ── the run as a whole ───────────────────────────────────────────────────
    "setup.start": "\n  Mati — first run\n",
    "setup.blocked": "  Fix the above and run setup again.\n",
    "setup.known": "  Mati already knows {count} thing(s) about you:",
    "setup.add_more": "Add more? (y/N)",
    "setup.questions_intro":
        "  A few questions, so Mati knows who it is talking to.\n"
        "  Only the first is needed — press return to skip any other.\n",
    "setup.nothing_added":
        "  Nothing added. Mati will meet you as it goes.",
    "setup.done":
        "\n"
        "  Done — {count} learned.\n"
        "  See what Mati knows about you any time with\n"
        "      python3 -m Mati.setup --show",

    # ── `--show` ─────────────────────────────────────────────────────────────
    "setup.show.vault_on": "  vault      : set up",
    "setup.show.vault_off": "  vault      : NOT set up",
    "setup.show.biometrics_on": "  biometrics : available",
    "setup.show.biometrics_off": "  biometrics : no",
    "setup.show.profile_empty":
        "  profile    : empty — Mati does not know who you are",
    "setup.show.profile": "  profile    : {count} fact(s)",

    # ── the Touch ID window, where macOS writes "Mati is trying to" first ────
    "setup.touch_id.show": "show what Mati knows about you",
    "setup.touch_id.setup": "set up Mati",

    # ── `--help` ─────────────────────────────────────────────────────────────
    "setup.help.description": "Set Mati up for the first time",
    "setup.help.profile_only":
        "add facts about yourself; leave the vault alone",
    "setup.help.vault_only": "encrypt the memories; skip the questions",
    "setup.help.model": "choose which local model Mati speaks through",
    "setup.help.force": "run even if Mati holds the field (unsafe)",
}

ANSWERS = {
    "setup.yes": ("y", "yes"),
    "setup.risk.understood": ("i understand", "understand"),
}
