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

    # ══ app/index.html, the window ══════════════════════════════════════════════

    # ⚠️ THE PAGE FILLS THESE IN ITSELF, so a brace holds a bare {word} and no

    # # format. `{name}` is what the assistant is called.

    # the front
    "app.model_group": "Model and terminal",
    "app.open_terminal": "Open the terminal",
    "app.model_unnamed": "model",
    "app.change_model": "Change the model",
    "app.library": "Library",
    "app.commands": "Commands",
    "app.settings": "Settings",
    "app.patience": "Still thinking… please wait.",
    "app.axolotl": "axolotl",
    "app.play": "Play",
    "app.pause": "Pause",
    "app.stop": "Stop",
    "app.dismiss": "Dismiss",
    "app.stations_found": "Stations found",
    "app.stations": "Stations",
    "app.stations_close": "Close stations",
    "app.unlock.form": "Unlock memories",
    "app.unlock.locked": "Memories are locked.",
    "app.unlock.phrase": "Recovery passphrase",
    "app.unlock.go": "Unlock",
    "app.unlock.touch_id": "Use Touch ID",
    "app.entry.hint": "type or hold SPACEBAR to speak",
    "app.entry.label": "Message",
    "app.send": "Send",

    # the terminal
    "app.terminal": "Terminal",
    "app.back": "Back",
    "app.back_label": "Back to Mati",
    "app.field": "Field",
    "app.field.dream": "Dream now",
    "app.field.dream_cost": "Dreaming — a few minutes of idle work.",
    "app.field.study": "Study now",
    "app.field.study_cost": "Studying — about 30 seconds a passage.",
    "app.field.reindex": "Reindex",
    "app.field.reindex_cost":
        "Reindexing re-addresses the working set. Minutes, and it holds"
        " the field throughout.",
    "app.field.pack": "Pack",
    "app.field.pack_cost": "Packing writes everything to disk. Safe any time.",
    "app.record": "The record — what was said, and what it was composed with",

    # the library
    "app.library.close": "Close library",
    "app.done": "Done",
    "app.library.read": "What Mati has read",
    "app.library.give": "Give Mati something to read",
    "app.library.add": "Add",
    "app.library.paste": "…or paste text here",
    "app.library.hint":
        "Plain text. It says how long studying will take before "
        "anything starts.",

    # the film
    "app.film": "Film",
    "app.close": "Close",

    # the commands sheet
    "app.commands.hint":
        "Things to do now, not preferences. Each says what it costs "
        "before you choose it.",
    "app.sleep": "Sleep",
    "app.sleep.hint":
        "Keeps the field, consolidates the day, and dreams. Still "
        "answers if you speak to it.",
    "app.wake": "Wake",
    "app.wake.hint":
        "Ends a sleep. If the field was handed to the terminal, picks "
        "it back up — about two minutes.",
    "app.restart.label": "Restart Mati",
    "app.restart.hint":
        "Saves first, then starts fresh. About two minutes before it "
        "answers again.",
    "app.restart": "Restart",
    "app.media": "Your media",
    "app.media.hint": "A film, song or recording from your media folders.",
    "app.media.open": "Open…",
    "app.encyclopedia": "Encyclopedia",
    "app.checking": "Checking…",
    "app.check": "Check",
    "app.cancel": "Cancel",
    "app.media.reading": "Reading your folders…",
    "app.media.find_label": "Find in your media",
    "app.media.find": "Find",

    # the settings sheet
    "app.settings.hint":
        "The terminal keeps the transcript and shows where each answer "
        "came from. It is off until you ask for it.",
    "app.settings.terminal": "Show terminal",
    "app.settings.notify": "Notify me when Mati answers",
    "app.settings.notify_hint":
        "Only when you are looking elsewhere. An answer takes a couple "
        "of minutes, so the last line is held on screen until you come "
        "back whether or not this is on.",
    "app.settings.length": "How much Mati says",
    "app.settings.length_brief": "Brief — fastest, about 22s",
    "app.settings.length_normal": "Normal — about 32s",
    "app.settings.length_thorough": "Thorough — slowest",
    "app.settings.length_hint":
        "Shorter answers arrive sooner — roughly 20 seconds against a "
        "minute. Reply length is most of the wait.",
    "app.settings.speak": "Speak answers aloud",
    "app.settings.pace": "Speaking pace",
    "app.settings.pace_unhurried": "Unhurried",
    "app.settings.pace_normal": "Normal",
    "app.settings.pace_brisk": "Brisk",
    "app.settings.pace_quick": "Quick",
    "app.voice": "Voice",
    "app.voice.hint": "Made on this Mac; nothing you hear leaves it.",
    "app.voice.add": "Add a voice",
    "app.voice.add_hint": "A .safetensors voice file on this Mac.",
    "app.choose": "Choose…",
    "app.voice.remove_hint":
        "Only the copy kept here; your file stays where it is.",
    "app.remove": "Remove",
    "app.settings.name": "Name",
    "app.settings.country": "Country",
    "app.settings.country_hint":
        "Sets the crisis line, the units, and which services are on.",
    "app.country.MX": "Mexico",
    "app.country.US": "United States",
    "app.settings.avatar": "Avatar",
    "app.settings.avatar_on": "Animated",
    "app.settings.avatar_still": "Still frame",
    "app.settings.avatar_off": "Off",
    "app.settings.color": "Color",
    "app.settings.color_purple": "Purple",
    "app.settings.color_black": "Black",
    "app.settings.color_pink": "Pink",
    "app.settings.color_red": "Red",
    "app.settings.color_jade": "Jade",
    "app.settings.color_gold": "Gold",
    "app.settings.color_blue": "Blue",
    "app.folders": "Media folders",
    "app.folders.hint":
        "Folders of your own films, music and recordings. {name} reads "
        "them when you ask and copies nothing.",
    "app.folders.add": "Add a folder",

    # connecting another model
    "app.connect.title": "Connect another model",
    "app.connect.hint":
        "{name} can connect to most popular models. A key, if it needs "
        "one, is kept encrypted on this Mac.",
    "app.connect.kind": "Kind",
    "app.connect.openai": "OpenAI-compatible",
    "app.connect.address": "Address",
    "app.connect.address_hint": "the address the model gives you",
    "app.connect.model": "Model",
    "app.connect.model_hint": "the service's model name",
    "app.connect.label": "Name it",
    "app.connect.label_hint": "optional",
    "app.connect.key": "API key",
    "app.connect.key_hint": "not needed for a server on this Mac",
    "app.connect.warn_title": "Before you connect to a model on the internet",
    "app.connect.warn":
        "Every time you talk, it receives everything {name} is given: "
        "your memories, your profile, and today's conversation. {name} "
        "also uses it on its own while you are away — studying, its own"
        " questions, the night's reflection — and the service may bill "
        "each of those. What it receives is covered by that service's "
        "terms, not {name}'s.",
    "app.connect.understood": "I understand",
    "app.connect.go": "Connect",

    # talking
    "app.tap": "tap to dismiss",
    "app.unreachable": "I can't reach Mati. Is the server running?",
    "app.error_status": "Mati answered with an error ({status}).",
    "app.error": "Something went wrong: {error}",
    "app.stopped_early": "The answer stopped early.",
    "app.taken": "Mati is already open in another window.",
    "app.waking": "Waking up.",
    "app.here": "Here.",
    "app.mac_only": "On a Mac only.",

    # what happened in a turn, in the terminal
    "app.fired.weather_shown": "read the weather",
    "app.fired.money_shown": "read the budgets",
    "app.fired.directions_shown": "answered about getting somewhere",
    "app.fired.films_offered": "offered openly-licensed films",
    "app.fired.events_off": "could not look up events",
    "app.fired.library_shown": "read the shelf",
    "app.fired.report_shown": "gave the morning report",
    "app.fired.world_shown": "read the feeds",
    "app.fired.about_self": "described itself",
    "app.fired.correcting": "took a correction",
    "app.fired.challenging": "pushed back on something",
    "app.fired.interrupted": "was interrupted",
    "app.fired.delivered": "raised something it had set aside",
    "app.fired.will_research": "will look into it",
    "app.fired.reminder_at": "set a reminder",
    "app.record.empty": "Nothing yet this session.",
    "app.record.shaped": "what shaped this",
    "app.record.held": "held",
    "app.record.surfaced_one": "{count} memory surfaced",
    "app.record.surfaced_many": "{count} memories surfaced",
    "app.record.by_name": "{count} recalled by name",
    "app.record.settled": "settled at {value}",
    "app.record.counted":
        "counted by the server; naming the individual memories needs an"
        " endpoint that does not exist yet",

    # notifications
    "app.notify.none":
        "This browser has no notifications. The answer is still held on"
        " screen until you come back.",
    "app.notify.blocked":
        "Your browser is blocking notifications for this page. Allow "
        "them in its site settings, then turn this on again. The answer"
        " is held on screen either way.",
    "app.notify.when": "Only when you are looking elsewhere.",
    "app.notify.answered": "Mati answered.",

    # the voices
    "app.voice.too_large": "That file is far larger than a voice file.",
    "app.voice.trying": "Trying {file}…",
    "app.voice.not_added": "That file could not be added.",
    "app.voice.not_read": "That file could not be read.",
    "app.voice.remove_named": "Remove {voice}",
    "app.voice.natural": "Natural",
    "app.voice.add_item": "Add a voice…",
    "app.voice.mac": "This Mac",

    # commands, while they run
    "app.sleep.doing": "Going to sleep…",
    "app.wake.doing": "Waking…",
    "app.restart.doing": "Restarting…",
    "app.restart.gone":
        "Restarting — it will answer again in about two minutes.",
    "app.command.done": "Done.",
    "app.command.failed": "That did not work.",
    "app.command.no_answer": "No answer from Mati.",
    "app.command.run": "{cost}\n\nRun it?",
    "app.not_reached": "That did not reach Mati.",
    "app.server_not_reached": "That did not reach the server.",
    "app.server_silent": "The server did not answer.",

    # the library, as it changes
    "app.library.empty": "Nothing read yet.",
    "app.library.reference": "encyclopedia, {size} MB",
    "app.library.work": "{count} passages",
    "app.library.work_archived": "{count} passages · archived",
    "app.library.reshelf": "Reshelf",
    "app.library.deshelve": "Deshelve",
    "app.library.archive": "Archive",
    "app.library.silent": "The library did not answer.",
    "app.library.left": "Left alone.",
    "app.library.deleted": "{count} passages deleted.",
    "app.library.restored": "{count} passages back on the shelf.",
    "app.library.archived": "{count} passages archived.",
    "app.library.pasted": "pasted text",
    "app.library.nothing": "Nothing to read yet.",
    "app.library.queueing": "Queueing…",
    "app.library.queued":
        "{count} passages queued — about {minutes} minutes of reading.",

    # the model menu
    "app.model.remote":
        "Open the terminal — a model on the internet is answering",
    "app.model.local": "Open the terminal — the model is on this Mac",
    "app.model.standing_in": "{line}. Standing in, because: {reason}",
    "app.model.silent": "The server is not answering.",
    "app.model.on_mac": "On this Mac",
    "app.model.tight": "{size} GB — tight here",
    "app.model.delete": "delete",
    "app.model.delete_title": "Moves it to the Trash",
    "app.model.delete_label": "Delete {model}",
    "app.model.none": "No models in Ollama yet.",
    "app.model.others": "Other models",
    "app.model.internet": "internet",
    "app.model.network": "this network",
    "app.model.no_key": "internet — no key",
    "app.model.remove_label": "Remove {model}",
    "app.model.connect_another": "Connect another model…",
    "app.model.licence":
        "{model} — {licence}\n\n"
        "{text}\n\n"
        "The full licence: {link}\n\n"
        "Do you agree to its terms?",
    "app.model.remote_warning":
        "A model on the internet receives everything {name} is given "
        "each time you talk: your memories, your profile, and today's "
        "conversation. {name} also uses it on its own while you are "
        "away — studying, its own questions, the night's reflection — "
        "and the service may bill each of those. What it receives is "
        "covered by that service's terms, not {name}'s.\n\n"
        "Connect?",
    "app.model.switching": "Switching…",
    "app.model.unusable": "That model could not be used.",
    "app.model.delete_ask":
        "Delete {model}?\n\n"
        "It goes to the Trash. {name} cannot use it again unless you "
        "take it back out of the Trash or download it again.",
    "app.model.delete_ask_size":
        "Delete {model}?\n\n"
        "It goes to the Trash ({size} GB, freed when you empty the "
        "Trash). {name} cannot use it again unless you take it back out"
        " of the Trash or download it again.",
    "app.model.not_moved": "That model could not be moved.",
    "app.model.forget_ask": "Remove {model} and its key?",
    "app.connect.model_claude": "e.g. claude-haiku-5-5",
    "app.connect.key_claude": "your Anthropic API key",
    "app.connect.tick": "Read the warning above and tick “I understand” first.",
    "app.connect.checking": "Checking the connection…",
    "app.connect.failed": "That did not connect.",
    "app.connect.connected": "Connected — it answers from the next reply.",
    "app.connect.added": "Added, but it could not be used yet: {reason}",

    # the encyclopedia
    "app.encyclopedia.ready": "Ready — {files}",
    "app.encyclopedia.found": "Found, not open yet — {files}",
    "app.encyclopedia.no_program":
        "Needs kiwix-serve installed. Optional; nothing goes online "
        "once set up.",
    "app.encyclopedia.no_files":
        "No .zim files in {folder}. Subject builds are small — "
        "mathematics is 56 MB.",
    "app.encyclopedia.folder": "the folder",
    "app.encyclopedia.failed": "Could not check.",

    # the person's own files
    "app.folders.sound_one": "{count} sound file",
    "app.folders.sound_many": "{count} sound files",
    "app.folders.video_one": "{count} video",
    "app.folders.video_many": "{count} videos",
    "app.folders.other": "{count} that cannot play here",
    "app.folders.nothing": "Nothing here that plays",
    "app.folders.provided": "{line} — provided to start with",
    "app.samples": "Samples",
    "app.samples.fetching": "Fetching… about {size} MB.",
    "app.samples.failed": "They could not be fetched ({error}).",
    "app.samples.offer":
        "A Popeye cartoon and Mozart's Symphony No. 40, to start with —"
        " about {size} MB.",
    "app.try_again": "Try again",
    "app.samples.get": "Get",
    "app.folders.own": "Use your own folder",
    "app.folders.capped": "Only the first 20,000 files are read.",
    "app.folders.choose": "Choose a folder in the window that opens.",
    "app.media.failed": "Your media folders could not be read.",
    "app.media.no_play": "{place} · cannot play here",
    "app.media.found": "{count} found.",
    "app.media.choose": "Choose one to play.",
    "app.media.no_match": "Nothing matches.",
    "app.media.empty":
        "Nothing here yet. Add a folder in Settings → Media folders.",

    # what is playing
    "app.playing.music": "Music",
    "app.playing.podcast": "Podcast",
    "app.playing.radio": "Radio",
    "app.playing.tuning": "Tuning",
    "app.playing.paused": "Paused",
    "app.playing.not_started": "Didn't start: {reason}",
    "app.presets": "Presets",
    "app.station_unnamed": "(unnamed)",
    "app.film.muted": "muted — the radio keeps playing",

    # the microphone
    "app.entry.type_only": "Type something",
    "app.mic.opening": "Opening the microphone…",
    "app.mic.denied":
        "The microphone is not allowed for this page. Safari › Settings"
        " for This Website › Microphone.",
    "app.mic.none": "There is no microphone to listen with.",
    "app.mic.ready":
        "The microphone is ready. Hold the space bar while you talk.",
    "app.mic.no_record": "This browser cannot record here.",
    "app.mic.listening": "Listening… let go of the space bar when you are done",
    "app.mic.writing": "Writing down what you said…",
    "app.mic.no_recognizer": "I could not reach the recognizer.",
    "app.mic.nothing": "I did not catch anything. Hold the space bar and talk.",
    "app.mic.recognition_denied":
        "Speech Recognition is not allowed for Dictado de Mati. System "
        "Settings › Privacy & Security › Speech Recognition.",
    "app.mic.not_written": "That was not written down.",

    # opening the memories
    "app.unlock.open": "Memories open.",
    "app.unlock.type_phrase":
        "Memories are locked. Type the recovery passphrase to open them.",
    "app.unlock.too_many": "Too many tries. Wait a minute, then try again.",
    "app.unlock.wrong": "That passphrase did not open them.",
    "app.unlock.still":
        "Still locked. Try again, or type the recovery passphrase.",

    # ══ the vault, the machine and the models ═══════════════════════════════════

    # the vault, `python3 -m Mati.vault`
    "vault.none": "no vault — run: python3 -m Mati.vault --setup",
    "vault.passphrase_only":
        "this vault is passphrase-only — there is no key in the "
        "keychain by design. Unlock with:\n"
        "         python3 -m Mati.vault --unlock",
    "vault.touch_id_failed":
        "Touch ID declined or unavailable. Unlock with the recovery "
        "passphrase instead.",
    "vault.keychain_lost":
        "the keychain no longer holds Mati's key. Use the recovery "
        "passphrase: python3 -m Mati.vault --unlock",
    "vault.wrong_key": "that key does not open this vault",
    "vault.unlocked": "  [vault] unlocked",
    "vault.not_adopted":
        "  [vault] this Mac's keychain does not hold the key — Mati "
        "cannot open itself here until you run:\n"
        "         python3 -m Mati.vault --adopt",
    "vault.kit_beside":
        "refusing to write the key into {guard} — it sits beside the "
        "vault it opens. Choose a path on a drive you remove, or in a "
        "password manager.",
    "vault.kit_warning":
        "This file IS Mati's vault. Anyone holding it can read every "
        "memory. Keep it off the machine Mati runs on. To use it: "
        "python3 -m Mati.vault --restore-kit <this file>",
    "vault.not_a_kit": "{src} is not an Mati recovery kit",
    "vault.kit_nothing": "there is no vault here for this kit to open",
    "vault.kit_other":
        "this kit does not open THIS vault — it is probably from "
        "another install. Nothing was changed.",
    "vault.adopt_locked": "unlock first — there is no key to adopt",
    "vault.adopt_failed":
        "the key was written to the keychain but does not open the "
        "vault — nothing has changed. Check `security "
        "find-generic-password -s {keychain_service} -a "
        "{keychain_account}`",
    "vault.locked": "Mati's memories are locked",
    "vault.exists":
        "a vault already exists — --force replaces it, which makes "
        "every existing memory unreadable",
    "vault.sealed_table": "  [vault] sealed {done} of {count} in {table}.{col}",
    "vault.sealed_notes":
        "  [vault] encrypted {done} of {count} bodies ({count2} already were)",
    "vault.help.about": "Mati's memory vault",
    "vault.help.force": "with --setup: replace the key, losing every memory",
    "vault.help.unlock": "open the vault, and the Mati that is running",
    "vault.help.export": "write decrypted memories to a file you choose",
    "vault.help.kit":
        "write the key to a file you keep ELSEWHERE — the only thing "
        "that survives losing both the keychain and the passphrase",
    "vault.help.restore":
        "open this vault with a recovery kit and put the key back in "
        "the keychain",
    "vault.help.adopt":
        "after carrying Mati here: teach THIS Mac's keychain the key, "
        "so Touch ID works again",
    "vault.kit.none": "  there is no vault here to make a kit for",
    "vault.touch_id.kit": "write a recovery kit",
    "vault.kit.locked": "  the vault must be open to copy its key: {e}",
    "vault.kit.written":
        "\n"
        "  written: {dest}  (mode 0600)\n\n"
        "  ⚠️ THIS FILE IS THE VAULT. Anyone holding it reads every\n"
        "  memory — no passphrase, no Touch ID. It is worth having only\n"
        "  if it lives somewhere this machine is not: a drive you\n"
        "  remove, a password manager, paper in a drawer.\n\n"
        "  Move it off this machine now, then delete the copy here.\n\n"
        "  To use it later:  python3 -m Mati.vault --restore-kit <path>",
    "vault.kit.opened": "  the kit opened this vault",
    "vault.kit.not_saved":
        "  opened, but the keychain was not updated: {e}\n"
        "  the memories are readable in this process; Touch ID is not "
        "fixed",
    "vault.kit.adopted": "  adopted — Touch ID works again on this Mac",
    "vault.adopt.already": "  this Mac's keychain already holds the key",
    "vault.adopt.intro":
        "  Mati was carried here, so Touch ID has nothing to unlock "
        "with yet.\n"
        "  Enter the recovery passphrase to teach this Mac the key.\n",
    "vault.adopt.wrong": "\n  that passphrase did not open the vault: {e}",
    "vault.adopt.not_saved":
        "\n  unlocked, but the keychain was not updated: {e}",
    "vault.adopt.done":
        "  adopted — Touch ID will work on this Mac from now on",
    "vault.status.opens": "  opens with   : ",
    "vault.status.touch_id": "the keychain, after a fingerprint",
    "vault.status.keychain": "the keychain, by itself when Mati starts",
    "vault.status.passphrase": "the passphrase, typed each time Mati starts",
    "vault.status.key_none": "  keychain key : none, by design",
    "vault.status.carried": "  <- carried here? run --adopt",
    "vault.status.memories": "  memories     : {enc}/{count} encrypted",
    "vault.status.tightened": "  tightened    : {name} {was} -> 0o600",
    "vault.setup.done":
        "  Mati's memories are now encrypted.\n\n"
        "  RECOVERY PASSPHRASE — write this down now:\n\n"
        "      {phrase}\n",
    "vault.unlock.none": "  there is no vault here to unlock",
    "vault.unlock.phrase": "recovery passphrase",
    "vault.unlock.phrase_or_return":
        "recovery passphrase (or just return, to have Mati open its own key)",
    "vault.unlock.wrong": "  that passphrase did not open the vault: {e}",
    "vault.unlock.only_phrase": "  this vault opens only with its passphrase",
    "vault.unlock.other":
        "  a Mati is running on port {server_port}, but it is a "
        "different install — nothing was sent to it",
    "vault.touch_id.export": "export Mati's memories in the clear",
    "vault.exported":
        "  {count} memories written to {export} IN THE CLEAR (mode 0600)",
    "vault.touch_id.unlock": "unlock Mati's memories",
    "vault.status.on": "  vault        : set up",
    "vault.status.off": "  vault        : not set up",
    "vault.status.biometrics_on": "  biometrics   : available",
    "vault.status.biometrics_off": "  biometrics   : no",
    "vault.status.key_present": "  keychain key : present",
    "vault.status.key_absent": "  keychain key : absent",
    "vault.setup.warning_touch_id":
        "  Touch ID unlocks Mati day to day. This passphrase is the\n"
        "  ONLY way back if the keychain is lost — a wiped Mac or a new\n"
        "  machine. It is not stored anywhere you can read it again,\n"
        "  and nothing can recover it.",
    "vault.setup.warning_keychain":
        "  Mati opens its own key from your keychain when it starts. "
        "This passphrase is the\n"
        "  ONLY way back if the keychain is lost — a wiped Mac or a new\n"
        "  machine. It is not stored anywhere you can read it again,\n"
        "  and nothing can recover it.",
    "vault.unlock.not_running":
        "  no Mati is running on port {port} — start it, then run this again",
    "vault.unlock.right_not_running":
        "  the passphrase is right, but no Mati is running on port "
        "{port} — start it, then run this again",
    "vault.unlock.already": "  Mati is unlocked — it already was",
    "vault.unlock.done": "  Mati is unlocked and can read its memories now",
    "vault.unlock.failed": "  Mati stayed locked: {error}",
    "vault.unlock.no_reason": "no reason given",
    "vault.adopt.ask": "  passphrase: ",

    # whether this Mac can run Mati
    "machine.not_mac": "Mati runs on macOS only. This is {system}.",
    "machine.no_ollama":
        "Ollama is not reachable. Install it from https://ollama.com, "
        "then: ollama pull llama3.2:3b",
    "machine.no_model":
        "Ollama is running but no model is pulled. Try: ollama pull "
        "llama3.2:3b",
    "machine.no_space":
        "{disk_needed_gb} GB of free space is needed; {disk_gb} GB is free.",
    "machine.little_memory":
        "{ram} GB of memory is below the {ram_floor_gb:.0f} GB floor. A"
        " 1B model is the realistic choice here, and replies will still"
        " be slow.",
    "machine.intel":
        "On an Intel Mac a 3B model takes roughly 55-102 seconds to "
        "finish a reply. That is normal here, not a fault.",
    "machine.title": "\n  This machine\n",
    "machine.ok": "\n  Mati will run here.\n",
    "machine.chip": "  {chip}, {ram} memory, {disk} GB free",
    "machine.chip_only": "  {chip}, {ram} memory, ?",
    "machine.ollama_on": "  Ollama reachable",
    "machine.ollama_off": "  Ollama NOT reachable",
    "machine.models": ", {count} model(s): {names}",
    "machine.avatar": "  avatar default: {avatar}",
    "machine.avatar.on": "on",
    "machine.avatar.still": "still",
    "machine.avatar.off": "off",

    # when something else is using the field
    "busy.other":
        "{holder} (pid {pid}) is holding the field, so {tool} cannot "
        "open.\n"
        "  Two processes writing θ₀ would overwrite each other.\n"
        "  Close it, or re-run with --force if you know it is gone.",
    "busy.mati":
        "Mati is awake and holding the field, so {tool} cannot open.\n"
        "  Two processes writing θ₀ would overwrite each other.\n"
        "  Hand it over:  curl -X POST localhost:{server_port}/release\n"
        "    (with the terminal switched on in the app)\n"
        "  Or stop it, or re-run with --force if you know it is idle.",
    "busy.something": "something",
    "busy.refused": "[refused] {error}",

    # reaching the model
    "llm.ollama_down":
        "Can't reach Ollama at {url} ({reason}).\n"
        "  Start it:   ollama serve\n"
        "  Pull model: ollama pull {model}",
    "llm.ollama_silent": "Can't reach Ollama at {url}: {reason}",
    "llm.ollama_unreachable": "Ollama not reachable at {url} ({reason})",
    "llm.not_web": "'{url}' is not an http or https address",
    "llm.not_encrypted":
        "that address is plain http on the internet, and the key would "
        "travel unencrypted — use https",
    "llm.key_refused": "the key was refused",
    "llm.key_not_allowed": "the key may not use this model",
    "llm.not_found": "no such model or address",
    "llm.limited":
        "the service is rate-limiting or the account is out of credit",
    "llm.service_down": "Can't reach {label} at {url} ({reason})",
    "llm.service_unreachable": "{label} not reachable at {url} ({reason})",
    "llm.claude_no_key": "the Claude connection has no key yet",
    "llm.claude_down": "Can't reach {label} ({reason})",
    "llm.declined": "the model declined to answer",
    "llm.claude_unreachable": "{label} not reachable ({reason})",
    "llm.via_remote": "{model} via {label} (remote)",
    "llm.not_pulled":
        "model '{model}' not pulled. Have: {names}. Run: ollama pull {model}",
    "llm.no_models": "none",
    "llm.ready": "{model} ready",
    "llm.via_network": "{model} via {label} (on this network)",

    # moving a model to the Trash
    "trash.refused": "the Trash refused it",
    "trash.not_a_name": "That is not a model name.",
    "trash.not_here": "{name} is not in Ollama on this Mac.",
    "trash.no_list": "{name}'s list of files could not be read.",
    "trash.in_use":
        "{name} is the model in use. Choose another model first, then "
        "move this one to the Trash.",
    "trash.folder": "{replace} (Ollama model)",
    "trash.unfinished":
        "An earlier move of this model did not finish; its files are in"
        " {folder}.",
    "trash.note":
        "{name}, an Ollama model, moved to the Trash.\n\n"
        "To put it back, move the contents of this folder's blobs "
        "folder into\n"
        "  {list}\n"
        "and its manifest into\n"
        "  {manifest}\n\n"
        "Or download it again: ollama pull {name}\n",
    "trash.stuck":
        "{name} could not be moved to the Trash ({e}), and some of its "
        "files could not be put back; they are in {folder}.",
    "trash.failed": "{name} could not be moved to the Trash: {e}",
    "trash.done":
        "Moved {name} to the Trash ({gb:.1f} GB). The space comes back "
        "when you empty the Trash.",

    # licences a model asks for
    "licence.ask":
        "Before I use {model}, its licence has to be agreed to: {name}."
        " Choose it again with the arrow beside its name, or read it "
        "with `{read}`.",
    "licence.qwen-research.name": "Qwen Research Licence",
    "licence.qwen-research.text":
        "This model is licensed by Alibaba Cloud under the Qwen "
        "Research Licence: for non-commercial purposes only. Using it "
        "for anything commercial needs a separate licence from them.",
    "licence.qwen.name": "Qwen Licence",
    "licence.qwen.text":
        "This model is licensed by Alibaba Cloud under the Qwen "
        "Licence, which is not an open-source licence and has its own "
        "terms of use.",

    # keys for other services
    "keys.no_connection": "There is no model connection called '{s}'.",
    "keys.model": "the model {model} ({label})",
    "keys.model.where": "the service's own account page",
    "keys.model.cost": "billed by the service, per use — their prices",
    "keys.model.field": "API key",
    "keys.unknown": "I don't use a service called '{service}'. I know: {list}.",
    "keys.no_vault":
        "the vault is not set up, and a key must not be written in the "
        "clear — run `python3 -m Mati.vault setup` first",
    "keys.touch_id.store": "store your {service} key",
    "keys.locked": "the {s} key is stored, but the vault is locked",
    "keys.needed":
        "{what} needs a {field} from {where} ({cost}). Nothing is "
        "shipped with Mati — add yours with `/key set {service} "
        "<value>`.",
    "keys.none_shipped":
        "Mati ships no keys; every key-gated feature is off until the "
        "person adds their own",
    "keys.free_tier": "free tier",
    "keys.ebay.what": "eBay listings, including ones filtered to near you",
    "keys.ebay.where": "developer.ebay.com — free developer account",
    "keys.ebay.field": "App ID (Client ID)",
    "keys.foursquare.what": "places with richer detail than OpenStreetMap",
    "keys.foursquare.where": "location.foursquare.com/developer",
    "keys.foursquare.field": "API Key",
    "keys.refused.yelp":
        "Yelp Fusion has no free tier — $299/month minimum since 2024. "
        "Mati uses OpenStreetMap for places instead, which has no "
        "ratings, so it lists what is NEAR rather than what is best.",
    "keys.refused.google":
        "Google Places bills per request with a card on file. "
        "OpenStreetMap covers the same ground for free.",

    # ══ playing things ══════════════════════════════════════════════════════════

    # asking for something to play
    "media.preset.empty":
        "Preset {slot} is empty. Play a station and say “save as preset"
        " {slot}”.",
    "media.preset.also_free": " {free} is free too.",
    "media.preset.failed":
        "Preset {slot} is {name}, but it would not play — {msg}",
    "media.preset.nothing_on":
        "Nothing is playing, so there is nothing to save. Start a "
        "station first, then say “save as preset”.",
    "media.preset.full":
        "All {slots} buttons are taken. Say “save as preset 4” to replace one.",
    "media.could_not": "I could not: {msg}",
    "media.preset.none":
        "No presets yet. There are {slots} buttons — play a station and"
        " say “save as preset 1”.",
    "media.preset.all_set": " All ten are set.",
    "media.which_for":
        "Music, a station, a podcast or a film for “{what}”? I did not "
        "want to guess and start the wrong one.",
    "media.which":
        "Music, radio, a podcast or a film? I would rather ask than "
        "start the wrong thing.",
    "media.nothing_playing": "Nothing is playing.",
    "media.folders_forgotten":
        "I will not read any media folders now. Nothing in them was touched.",
    "media.no_folder": "No media folder was chosen.",
    "media.library_gone":
        "I do not read your music library any more — the radio is "
        "stations and presets now. Ask me for a station, or save one to"
        " a preset.",
    "media.found_only": "I only found {n} station(s) last time.",
    "media.no_list_pick": "I do not have a list of stations to pick from.",
    "media.not_looked": "I have not looked for stations yet this session.",
    "media.say_number": ". Say a number, or “next station”.",
    "media.nothing_to_adjust": "Nothing is playing here to adjust.",
    "media.not_started": "I could not start that ({name}).",
    "media.mine.no_folder":
        "Which folder are your files in? Add one in Settings → Media "
        "folders, or say “add ~/Movies to my media folders”.",
    "media.mine.or_radio": " For a station, say “play the radio”.",
    "media.mine.empty": "Your media folders have nothing in them I can play.",
    "media.mine.sample":
        " That is one of the samples; choose a folder of your own in "
        "Settings → Media folders.",
    "media.mine.no_match": "Nothing in your media folders matches “{want}”.",
    "media.mine.hear":
        " Say “what's in my media folder” to hear what is there.",
    "media.mine.no_videos":
        "There are no videos I can play in your media folders. Name a "
        "film, or say “play some old films”, and I will look on "
        "archive.org.",
    "media.mine.no_music":
        "There is no music in your media folders. For a station, say "
        "“play the radio”.",
    "media.mine.random": " Picked at random — name one to choose.",
    "media.back_on": "{msg}. Back on what you had last.",
    "media.lots_of": "{said} You have a lot of {genre} in your library.",
    "media.nowhere_to_start":
        "Nothing has been on yet and no presets are set. I have not "
        "read your music library — say “set up my music” and I will "
        "take the genres from it once, so I have somewhere to start.",
    "media.no_genres":
        "Nothing has been on yet, no presets are set, and your library "
        "gave me no genres to go on. Name one — “play some jazz” — and "
        "I will save it to a button.",
    "media.km_away": " — {km:.0f} km away",
    "media.more": " Say “next station” for one of {more} more.",
    "media.none_start":
        "I found {count} stations for “{want}” and none would start.",
    "media.one_failed": "{name} would not play — {msg}",
    "media.tried": "{rest} I tried {count} that would not start.",
    "media.skipped": " (skipped {count} that would not start)",
    "media.when.none":
        "I do not have a station in my record for “{when_words}”. Name "
        "a genre and I will find one.",
    "media.when.no_address":
        "I played {name} then, but I did not keep the station address.",
    "media.when.failed": "That was {name}, but it would not play now — {msg}",
    "media.when.playing": "{msg}. That is what you had on {when_words}.",
    "media.podcast.which": "Which show?",
    "media.podcast.no_feed":
        "{title} is listed but its feed would not load ({e}).",
    "media.podcast.no_episodes": "{title} has no episodes I can reach.",
    "media.podcast.failed":
        "I found {title} but the episode would not play — {msg}",
    "media.film.reel":
        "{count} shorts on a loop, silent era — starting with {title}.",
    "media.film.shelves": "I only look for films on shelves I know: ",
    "media.film.no_match": "Nothing on the public-domain shelves for “{what}”.",
    "media.film.nothing": "Nothing came back from the film shelves.",
    "media.film.not_playable": "{f} is listed but {why}.",
    "media.nothing_was": "Nothing was playing.",
    "media.not_resumed": "Could not resume: {msg}.",
    "media.the_film": "the film",
    "media.nothing_paused": "Nothing is paused.",
    "media.preset.free_one": " {free} button still free.",
    "media.preset.free_many": " {free} buttons still free.",
    "media.preset.playing": "Preset {slot}: {msg}",
    "media.volume": "Volume {percent}%.",
    "media.mine.which":
        "You have {count} videos — which one? For example: {names}.",
    "media.mine.which_sample":
        "The samples have {count} videos — which one? For example: {names}.",
    "media.unknown.station":
        "I do not know “{words}” as a station. Is it a genre, a place, "
        "or the name of something — or did I take the wrong part of "
        "what you said?",
    "media.unknown.podcast":
        "I do not know “{words}” as a podcast. Is it a genre, a place, "
        "or the name of something — or did I take the wrong part of "
        "what you said?",
    "media.unknown.film":
        "I do not know “{words}” as a film. Is it a genre, a place, or "
        "the name of something — or did I take the wrong part of what "
        "you said?",
    "media.stopped": "Stopped {name}.",
    "media.paused": "Paused {name}.",
    "media.playing": "Playing {name}.",
    "media.paused_line": "Paused {names}. Say “resume” to carry on.",
    "media.and": " and ",

    # the radio
    "radio.no_directory": "could not reach any radio directory ({name})",
    "radio.no_list": "I do not have a list of stations to move through.",
    "radio.first": "That was the first one I found.",
    "radio.no_audio": "the audio framework would not load",
    "radio.bad_address": "that stream address is not usable",
    "radio.not_yours":
        "that file is not a kept episode or in one of your media folders",
    "radio.no_match":
        "nothing here matched {station!r} — is that a genre, a place, "
        "or a station's name?",
    "radio.player_failed": "the player would not start: {e}",
    "radio.failed": "{name} would not play",
    "radio.timed_out":
        "{name} did not start within {ready_timeout:.0f}s — the stream "
        "may be down",
    "radio.nothing_paused": "nothing is paused",
    "radio.last": "That was the last of {count}.",
    "radio.last_for": "That was the last of {count} for “{wanted}”.",

    # podcasts
    "podcast.no_feed": "could not reach that feed ({name})",
    "podcast.bad_feed": "that feed is not readable XML",
    "podcast.no_size": "an unstated size",
    "podcast.no_file": "no file in that episode",
    "podcast.too_large":
        "that episode is {mb:.0f} MB, past the {max_episode_mb} MB limit",
    "podcast.kept_already": "already kept",
    "podcast.declared_large":
        "the server says it is {declared:.0f} MB, past the limit",
    "podcast.past_limit": "it kept going past the limit, so I stopped",
    "podcast.no_download": "it would not download ({name})",
    "podcast.kept": "  [podcast] kept {path} ({path2:.1f} MB)",
    "podcast.no_address": "there is no episode address to play",

    # the ten favourites
    "presets.range": "presets are 1 to {slots}",
    "presets.not_station": "that is not a station I can pin",
    "presets.saved": "{name} is preset {n}",
    "presets.replacing": ", replacing {name}",

    # the person's media folders
    "folders.refused":
        "macOS has not let me open {path}. It can be allowed in System "
        "Settings → Privacy & Security → Files and Folders.",
    "folders.no_open": "{path} would not open ({strerror}).",
    "folders.away": "{path} is on “{vol}”, which is not connected.",
    "folders.missing": "{path} is not there any more.",
    "folders.which": "Which folder? Give its path, like ~/Movies.",
    "folders.whole_disk":
        "Not the whole disk — choose the folder your media is in, like "
        "Movies or Music.",
    "folders.not_found": "I cannot find a folder at {path}.",
    "folders.already": "{p} is already one of your media folders.",
    "folders.not_yours": "{path} is not one of your media folders.",
    "folders.removed":
        "I will not read {p} any more. Nothing in it was touched.",
    "folders.replaced": "Now reading {p} instead. {summary_sentence}",
    "folders.no_chooser": "the folder chooser did not open",
    "folders.none": "No media folder is chosen yet.",
    "folders.cannot_play": "{other} I cannot play here",
    "folders.nothing": "nothing I can play",
    "folders.capped": " I stopped reading at {max_files} files.",
    "folders.none_add":
        "No media folder is chosen yet. Add one in Settings → Media "
        "folders, or say “add ~/Movies to my media folders”.",
    "folders.example": " For example: ",
    "folders.samples":
        " These are the samples; choose a folder of your own in "
        "Settings → Media folders.",
    "folders.wrong_kind":
        "I found {title} in {folder}, but it is {upper}, which I cannot"
        " play here. An app like IINA or VLC can.",
    "folders.failed": "{title} would not play — {msg}.",
    "folders.gone": "That file is not in your media folders any more.",
    "folders.added": "Added {p}. {summary}",
    "folders.choose": "Choose a folder of films, music or recordings",
    "folders.cancelled": "cancelled",
    "folders.playing": "{title}, from {folder}.{note}",

    # films from the archive
    "archive.down": "could not reach the archive ({name})",
    "archive.no_video": "that item has no playable video file",
    "archive.too_large":
        "the smallest copy is {mb:.0f} MB, past the {max_mb} MB limit",
    "archive.no_open": "that would not open",
    "archive.kept": "  [film] kept {safe} ({path:.1f} MB)",
    "media.carrying_on":
        "{say} Carrying on from {at}; say “from the beginning” to start over.",

    # the samples
    "samples.too_large": "a file was larger than it should be",
    "samples.wrong": "a file did not match its checksum",
    "samples.coming": "The samples are already on their way.",
    "samples.here": "The samples are here.",
    "samples.failed": "The samples could not be fetched ({e}).",
    "samples.none": "not here yet",

    # answers about what played
    "dj.taste.once":
        "I already read your library once, on {s}. I do not do it again.",
    "dj.taste.none_here": "the music library is not available on this machine",
    "dj.taste.not_open":
        "your music library is not answering yet — Music needs to be "
        "open. Try again in a moment.",
    "dj.taste.no_genres":
        "I reached your library but it gave me no genres — the tracks "
        "may be untagged. Nothing recorded, so you can ask me again.",
    "dj.taste.noted":
        "Noted {count} genres from your library, most common first: "
        "{list}. I will not read it again.",
    "dj.playlist.no_name": "a playlist needs a name",
    "dj.playlist.no_tracks": "no tracks named",
    "dj.playlist.exists": "“{n}” already exists — I will not overwrite it",
    "dj.playlist.failed": "Music would not make the playlist",
    "dj.playlist.made": "made “{n}” with {added} of {count} track(s)",
    "dj.playlist.made_empty":
        "made “{n}”, but none of those tracks are in the library",
    "dj.rating.range": "a rating is 0 to 5 stars",
    "dj.rating.no_track": "“{q}” is not in the library",
    "dj.rating.cleared": "{out} — rating cleared",
    "dj.not_recorded": "  [dj] could not record the play: {e!r}",
    "dj.stopped_closed": "Stopped, and closed {list}.",
    "dj.sealed":
        "I have played things, but the record is sealed just now and I "
        "cannot read it back.",
    "dj.no_record":
        "I do not have a record of what was playing then — tell me the "
        "station and I will remember it next time.",
    "dj.again": "{name} again. Here you go.",
    "dj.was_not_now": "That was {name}, but it will not start just now.",
    "dj.was": "That was {name}.",
    "dj.feed_failed": "I have {title} from {feed}, but it will not play.",
    "dj.no_directory": "I could not reach the radio directory ({e}).",
    "dj.none_start":
        "I found {count} {genre} stations and none of them would start "
        "— shall I look for something near you instead, or try another "
        "genre?",
    "dj.not_in_library":
        "“{what}” is not in the library. I can find a station instead "
        "if you name a kind of music.",
    "dj.times": " You have played it {played} times.",
    "dj.track": "{name} — {artist}.{extra} Here you go.",
    "dj.track_failed": "I found {name} but it would not play.",
    "dj.that_video": "That video — {title}, from {feed}. Here you go.",
    "dj.that_episode": "That episode — {title}, from {feed}. Here you go.",
    "dj.stopped": "Stopped.",
    "dj.rating.set": "{name} — {stars:g} star(s)",

    # ══ projects, money, reminders and the morning report ═══════════════════════
    "date.days": "Monday Tuesday Wednesday Thursday Friday Saturday Sunday",
    "date.days_short": "Mon Tue Wed Thu Fri Sat Sun",
    "date.months":
        "January February March April May June July August September "
        "October November December",
    "date.months_short": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec",
    "date.day_month": "{d:%-d %B}",
    "date.day_month_short": "{d:%-d %b}",

    # numbers and lists said out loud
    "speech.numbers":
        "zero one two three four five six seven eight nine ten eleven "
        "twelve thirteen fourteen fifteen sixteen seventeen eighteen "
        "nineteen twenty",
    "speech.and": " and ",

    # projects
    "projects.choosing": "still choosing between ",
    "projects.where": "Where we are with {title}: ",
    "projects.no_aim": "not said yet — tell me what it is aimed at",
    "projects.my_proposal":
        " (my proposal — tell me if it is not what you want)",
    "projects.part_of": "Part of: {title}",
    "projects.parts": "Parts, each a project of its own: ",
    "projects.told": "What you told me",
    "projects.asked": "What I asked, before planning — not answered yet",
    "projects.unknown": "Still to find out",
    "projects.choices": "Choices held, none confirmed",
    "projects.ruled_out": "Ruled out",
    "projects.advice": "What I have suggested, and what came of it",
    "projects.on_screen": "The record of {title} is on the screen.",
    "projects.no_steps": " No steps are set yet.",
    "projects.all_done": " All {total} steps are done.",
    "projects.one_done": " Its one step is done.",
    "projects.at_step": " It is at step {count} of {total}",
    "projects.ask.choose": "Shall I make “{what}” your choice for {title}?",
    "projects.ask.rule_out": "Shall I rule out “{what}” for {title}?",
    "projects.ask.done": "Shall I mark “{text}” as done for {title}?",
    "projects.ask.which": "Which part of {title} is that? {listed}",
    "projects.ask.or_new": " — or say “new” and I will note it as done.",
    "projects.ask.new": " Say “new” and I will note it as done.",
    "projects.ask.halted":
        "We stopped partway through {title}. Shall I keep it as a "
        "project, so we can pick up where we left off?",
    "projects.no_name": "All right — no {noun}, then.",
    "projects.kept_as": "Kept as a {noun}: {name}. ",
    "projects.tell_aim":
        "Tell me what it is aimed at, and I will hold it to that.",
    "projects.closed":
        "That project is no longer open, so I have not changed it.",
    "projects.stays_one":
        "All right — {title} stays one project. Ask me to break it into"
        " parts whenever you want.",
    "projects.already_all":
        "Those are already projects, so I have not changed anything.",
    "projects.kept_parts":
        "Kept, as projects of their own under {title}: {list}. Tell me "
        "what each is aimed at whenever you are ready.",
    "projects.start_with": " Let's start with {kept}.",
    "projects.unchanged": "All right — I have not changed anything.",
    "projects.done": "Done — “{text}”, for {title}.",
    "projects.noted_done": "Noted as done, for {title}: “{ev}”.",
    "projects.which_unclear":
        "I could not tell which one, so I have not changed anything.",
    "projects.decided": "Decided, for {title}: {text}.",
    "projects.ruled_out_for": "Ruled out, for {title}: {text}.",
    "projects.ask.parts":
        "Into which parts? Name them — for example: travel, budget.",
    "projects.ask.split":
        "That is several projects in one. Shall I keep these as "
        "projects of their own, under {title}?  {listed}  — say yes for"
        " all, or the numbers you want.",
    "projects.before_plan": "Before I plan it, I need to know a few things:\n",
    "projects.one_message": "\nTell me whatever you can, in one message.",
    "projects.ask.which_under":
        "Which ones shall I keep under {title}? Name them, and each "
        "will be a project of its own under it.",
    "projects.busy_under":
        "I have another question waiting for you first — answer that, "
        "then tell me again which to keep under {title}.",
    "projects.none":
        "There is no project open yet. Say “make this a project” when "
        "you want one kept.",
    "projects.name_one": "\nName one and I will show it.",
    "projects.already": "{title} is already a project.",
    "projects.ask.keep":
        "Shall I keep {title} as a {noun}? Say yes, or “call it …” to "
        "give it another name.",
    "projects.busy_keep":
        "I have another question waiting for you first — answer that, "
        "then ask me again to keep this as a {noun}.",
    "projects.target": "The target for {title}: {aim}.",
    "projects.next_for": "Next for {title}: {group}.",
    "projects.noun.project": "project",
    "projects.the_noun.project": "the project",
    "projects.noun.goal": "goal",
    "projects.the_noun.goal": "the goal",
    "projects.noun.plan": "plan",
    "projects.the_noun.plan": "the plan",
    "projects.noun.task": "task",
    "projects.the_noun.task": "the task",
    "projects.this": "this",
    "projects.section.open": "Still open",
    "projects.done_on": "{text} — done ({day})",
    "projects.next_is": "next: {text}",
    "projects.opened": "{title} — opened {day}",
    "projects.aim": "Aimed at: {aim}",
    "projects.kind": "Kind: {kind}",
    "projects.section.done": "Done",
    "projects.section.next": "Next",
    "projects.section.decided": "Decided",
    "projects.state.given": "no answer yet",
    "projects.state.done": "done",
    "projects.state.already_done": "already done",
    "projects.state.declined": "declined",
    "projects.state.taken": "taken",
    "projects.state.no_answer": "no answer",
    "projects.state.superseded": "superseded",
    "projects.not_kept_one": "All right — I have not kept it.",
    "projects.not_kept_many": "All right — I have not kept them.",
    "projects.noted_one": " I have noted the {count} suggestion I made so far.",
    "projects.noted_many":
        " I have noted the {count} suggestions I made so far.",
    "projects.kept": "Kept: {title}.{noted} ",
    "projects.tell_aim_show":
        "Tell me what it is aimed at, and I will hold it to that. Ask "
        "me to show the {noun} whenever you want to see it.",
    "projects.finished": "{title} is marked finished. It stays on record.",
    "projects.withdrawn": "{title} is marked withdrawn. It stays on record.",
    "projects.kept_one": "Kept as a project: {names}.{first} ",
    "projects.kept_many": "Kept as projects: {names}.{first} ",
    "projects.planning":
        "Thank you — that is what I needed. I am laying out the plan "
        "for {title} now; ask me to show the project in a minute or so.",
    "projects.already_under_one": "{names} is already under {title}.",
    "projects.already_under_many": "{names} are already under {title}.",
    "projects.kept_under_one":
        "Kept under {title}, as a project of its own: {names}.",
    "projects.kept_under_many":
        "Kept under {title}, each a project of its own: {names}.",
    "projects.listed": "  - {title} (since {day})",
    "projects.open_count_one": "You have {count} open project:",
    "projects.open_count_many": "You have {count} open projects:",
    "projects.ask.name": "What shall I call {noun}?",
    "projects.ask.finished": "Shall I mark {title} as finished?",
    "projects.ask.withdrawn": "Shall I mark {title} as withdrawn?",

    # what a big project can be split into; the name becomes the new project's title
    "projects.part.travel": "travel",
    "projects.part.travel.about": "getting there",
    "projects.part.budget": "budget",
    "projects.part.budget.about": "the money",
    "projects.part.paperwork": "paperwork",
    "projects.part.paperwork.about": "documents and applications",
    "projects.part.housing": "housing",
    "projects.part.housing.about": "where you will live",
    "projects.part.work": "work",
    "projects.part.work.about": "income from work",
    "projects.part_title": "{part} for {title}",

    # questions before a plan
    "planner.where":
        "Where will this happen — where are you, and where does it need to be?",
    "planner.when": "When does it need to be done by?",
    "planner.who": "Who else is involved?",
    "planner.have": "What do you already have for it?",
    "planner.spend": "What can you spend on it?",

    # money
    "money.price.unreadable": "I could not read that price.",
    "money.price.few": "I have only seen {count} price(s) for that.",
    "money.price.lowest": "that is the lowest I have seen, under {lo}.",
    "money.price.good": "below the {mid} I usually see.",
    "money.price.typical": "about the {mid} I usually see.",
    "money.price.high": "above the {hi} I have seen it at.",
    "money.over": "{name} is {value} over",
    "money.left": "{left_c} left in {name}",
    "money.due": "{count} payment(s) due this week",
    "money.budget.unclear":
        "I can set that up — I just need {why}. Say it like “a grocery "
        "budget of 400 a month”.",
    "money.spend.unclear":
        "I can record that — I just need {why}. Say it like “I spent "
        "24.50 at Safeway on groceries”.",
    "money.budget.no_name":
        "I have {cents} a {period}, but I am not sure what to call it. "
        "What should this budget be named?",
    "money.budget.set":
        "{cents} a {period} for {name}. Tell me what you spend and I "
        "will keep the running total.",
    "money.spend.how_much":
        "How much was that{where}? I did not catch the amount.",
    "money.spend.against":
        ", against {budget} — {cents_left} left of {limit_c}",
    "money.spend.no_budget": " for {item}, with no budget by that name",
    "money.need.amount": "an amount",
    "money.need.for": "what it is for",
    "money.need.period": "it as a week or a month",
    "money.need.in_pesos": "the amount in pesos",
    "money.need.one_by_one": "one purchase at a time",
    "money.need.how_much": "how much",
    "money.period.day": "day",
    "money.period.week": "week",
    "money.period.month": "month",
    "money.period.fortnight": "fortnight",
    "money.at": " at {merchant}",
    "money.on": " on {item}",
    "money.recorded": "Recorded {cents}",

    # a budget told in pieces
    "budget.need.amount": "what you want to allow for {name}",
    "budget.need.period": "whether {name} is per day, week or month",
    "budget.need.people": "how many people it covers",
    "budget.need.span": "how long it should span",
    "budget.no_figure": "  {name} — no figure yet",
    "budget.per_person": "per person",
    "budget.up_to": "up to ",
    "budget.head": "Budget so far",
    "budget.total": "  total over the span — {total}",
    "budget.still_need": "I still need {gap}.",
    "budget.yours": "Your budget so far",
    "budget.total_said": "{total} over the span",
    "budget.on_screen": "{what} is on the screen: {list}.",
    "budget.per": "per {period}",
    "budget.item": "  {name} — {upto}{amount}",
    "budget.for": " for {label}",
    "budget.people_one": ", {count} people",
    "budget.people_many": ", {count} people",
    "budget.months": ", {count} months",
    "budget.days_one": ", {count} days",
    "budget.days_many": ", {count} days",
    "budget.items_one": "{count} item",
    "budget.items_many": "{count} items",

    # reminders
    "reminder.today": " at {d:%H:%M}",
    "reminder.on": " on {d:%a %-d %b} at {d:%H:%M}",
    "reminder.nameless": "that thing",
    "reminder.line": "You asked me to remind you{when}: {what}.",

    # the calendar
    "calendar.no_permission":
        "no calendar permission (status {status}) — nothing imported, "
        "and nothing withdrawn",
    "calendar.nothing": "EventKit returned nothing at all",

    # the morning report
    "report.stale":
        "nothing newer than {world_fresh_hours}h — I have {stale} older"
        " item(s) but they are not today's",
    "report.part_way":
        "part way through {title} — {done:,} of {total:,} passages",
    "report.waiting": "waiting to read {title}",
    "report.questions":
        "{n} questions I am holding until their subject comes up",
    "report.predictions":
        "of {resolved} predictions that have resolved, {hits} were right",
    "report.not_well": " — I am not predicting this person well yet",
    "report.lately": "in the last week I have ",
    "report.settling":
        "my field has been settling at about {settledness_recent}",
    "report.title": "My report for {when:%A %-d %B}, made at {when:%H:%M}.",
    "report.on_screen": "{lead} is on the screen: {parts}.",
    "report.at": "{day:%a %H:%M}",
    "report.all_day": "{day:%a}, all day",
    "report.untitled": "(untitled)",
    "report.missed": "{d:%a} {date} {d:%H:%M} (missed)",

    # its headings
    "report.agenda": "On today",
    "report.reminders": "Reminders today",
    "report.outside": "Outside",
    "report.money": "Money",
    "report.news": "In the world",
    "report.thought": "What I turned over last night",
    "report.due": "Due now",
    "report.reading": "Reading",
    "report.asking": "Waiting to ask",
    "report.condition": "How I have been",
    "report.expected": "Predictions",
    "report.nothing": "There is nothing in it for you today.",

    # the same report, said out loud
    "report.agenda.said_one": "{count} thing on the calendar",
    "report.agenda.said_many": "{count} things on the calendar",
    "report.reminders.said_one": "{count} reminder for today",
    "report.reminders.said_many": "{count} reminders for today",
    "report.news.said_one": "{count} headline",
    "report.news.said_many": "{count} headlines",
    "report.due.said_one": "{count} thing due now",
    "report.due.said_many": "{count} things due now",
    "report.outside.said": "the weather",
    "report.money.said": "the money",
    "report.reading.said": "what I am reading",
    "report.lead": "My report",
    "report.not_made":
        "I have not made a morning report yet. I make one each day, an "
        "hour before sunrise.",
    "report.offer": "My morning report is ready. Would you like to see it?",

    # ══ the clock, the weather, routes, deals, drafts and the desk ══════════════

    # when it is, and when they last talked
    "clock.never": "We haven't talked before this.",
    "clock.last.today": "We talked earlier today, at {last}.",
    "clock.last.yesterday": "We last talked yesterday, at {last}.",
    "clock.last.how_long": "It's been {days} days: we last talked on {last}.",
    "clock.last.day": "We last talked on {last}, {days} days ago.",
    "clock.first_now":
        "We haven't talked before this: this is our first conversation.",
    "clock.age": "I was initiated on {bd}, so I'm {days} old.",
    "clock.first": "We first talked on {bd}, {days} ago.",
    "clock.since": " The last time was {last}, {days}.",
    "clock.not_today": "We haven't talked yet today.",
    "clock.earlier": "We talked earlier today: {n}.",
    "clock.not_that_day": "We didn't talk {label} ({d}).",
    "clock.that_day": "We talked {label}, {d}: {n}.",
    "clock.not_this_week": "We haven't talked this week, since {monday}.",
    "clock.this_week": "This week, since {monday}, we've had {n}.",
    "clock.not_last_week":
        "We didn't talk last week ({a} to {b}), or in the 7 days before today.",
    "clock.last_week":
        "Last week, {a} to {b}, we had {n_cal}; in the 7 days before "
        "today, {n_7}.",
    "date.ordinals":
        "1st 2nd 3rd 4th 5th 6th 7th 8th 9th 10th 11th 12th 13th 14th "
        "15th 16th 17th 18th 19th 20th 21st 22nd 23rd 24th 25th 26th "
        "27th 28th 29th 30th 31st",
    "clock.day": "{d:%A, %-d %B %Y}",
    "clock.day_no_year": "{d:%A, %-d %B}",
    "clock.weekday_nth": "{d:%A}, the {nth}",
    "clock.weekday": "{d:%A}",
    "clock.nth": "the {nth}",
    "clock.month_year": "{d:%B %Y}",
    "clock.month": "{d:%B}",
    "clock.year": "{d:%Y}",
    "clock.time": "{time}",
    "clock.on": "on {when}",
    "clock.in": "in {when}",
    "clock.just_day": "{when}",
    "clock.just_month": "{when}",
    "clock.now": "It's {said}.",
    "clock.yes": "Yes, it's {said}.",
    "clock.no": "No, it's {said}.",
    "clock.part.night": "the middle of the night",
    "clock.part.early": "early morning",
    "clock.part.morning": "morning",
    "clock.part.afternoon": "afternoon",
    "clock.part.evening": "evening",
    "clock.part.late": "late evening",
    "clock.ago.today": "today",
    "clock.ago.yesterday": "yesterday",
    "clock.ago.days": "{days} days ago",
    "clock.on_weekday": "on {d:%A}",
    "clock.days_one": "{count} day",
    "clock.days_many": "{count} days",

    # an exchange is one message and its reply
    "clock.exchanges_one": "{count} exchange",
    "clock.exchanges_many": "{count} exchanges",

    # the weather
    "weather.no_lookup": "could not look that place up ({name})",
    "weather.down": "could not reach the weather service ({name})",
    "weather.now": "{sky} and {now:.0f}{units} in {place}",
    "weather.range": ", between {low:.0f} and {high:.0f} today",
    "weather.rain": ", {rain_chance}% chance of rain",

    # the sky, by its WMO code
    "weather.sky.0": "clear",
    "weather.sky.1": "mostly clear",
    "weather.sky.2": "partly cloudy",
    "weather.sky.3": "overcast",
    "weather.sky.45": "foggy",
    "weather.sky.48": "freezing fog",
    "weather.sky.51": "drizzling lightly",
    "weather.sky.53": "drizzling",
    "weather.sky.55": "drizzling heavily",
    "weather.sky.56": "freezing drizzle",
    "weather.sky.57": "heavy freezing drizzle",
    "weather.sky.61": "raining lightly",
    "weather.sky.63": "raining",
    "weather.sky.65": "raining heavily",
    "weather.sky.66": "freezing rain",
    "weather.sky.67": "heavy freezing rain",
    "weather.sky.71": "snowing lightly",
    "weather.sky.73": "snowing",
    "weather.sky.75": "snowing heavily",
    "weather.sky.77": "snow grains",
    "weather.sky.80": "passing showers",
    "weather.sky.81": "showers",
    "weather.sky.82": "violent showers",
    "weather.sky.85": "snow showers",
    "weather.sky.86": "heavy snow showers",
    "weather.sky.95": "thunderstorms",
    "weather.sky.96": "thunderstorms with hail",
    "weather.sky.99": "thunderstorms with heavy hail",
    "weather.sky.unknown": "hard to characterise",

    # getting there
    "route.offline_off": "offline routing is off",
    "route.answering": "a routing engine is answering at {url}",
    "route.not_answering":
        "offline routing is on, but nothing is answering at {url} ({name})",
    "route.no_lookup":
        "I could not look that place up ({name}). Which town or country"
        " is it in?",
    "route.no_framework": "the map framework is not available here",
    "route.no_mapkit": "MapKit would not load",
    "route.too_long": "the route took too long to work out",
    "route.none":
        "no route came back for that. Are both places right, and should"
        " I be routing by car?",
    "route.unclear":
        "I could not get a route for those two. Can you give me the "
        "place names more exactly — a city or a street address?",
    "route.engine_silent": "the local routing engine did not answer ({name})",
    "route.engine_none": "the local engine returned no route",
    "route.no_start":
        "I don't know where to start from — set a place with /weather "
        "set, or name one",
    "route.miles": "{mi:.1f} miles",
    "route.feet": "{feet} feet",
    "route.summary": "{distance}, about {time}",
    "route.via": " via {via}",

    # places nearby
    "places.down": "could not reach the map data ({name})",
    "places.bad": "the map data came back in a shape I don't know",

    # store deals
    "deals.not_here": "store deals do not cover this country",
    "deals.down": "could not read the local flyers ({name})",
    "deals.bad": "the local flyers came back in a shape I don't know",
    "deals.at": " at {merchant}",
    "deals.was": " (was {was})",
    "deals.through": ", through {day}",

    # a piece of writing in hand
    "drafts.noted": "Noted, against {where}: {note}",
    "drafts.opened_about":
        "I'll keep “{title}” open as what we're working on, with what "
        "you just told me about it, until you say we're done.",
    "drafts.back": "Back to “{title}”.",
    "drafts.closed":
        "Closed “{title}” for now — it is kept, and “let's work on "
        "{title}” brings it back.",
    "drafts.open": "Open: “{title}”. I will keep it until you say we are done.",
    "drafts.at_end": "where the writing stops",
    "drafts.whole": "the piece as a whole",

    # a text pasted to talk about
    "desk.placeholder": "[pasted: “{title}” — {words:,} words, on your desk]",
    "desk.ack_one":
        "It's on my desk: “{title}” — {words:,} words, {count} section."
        " I have not read it into memory; I can look at any part of it "
        "while we talk. What would you like to start with?",
    "desk.ack_many":
        "It's on my desk: “{title}” — {words:,} words, {count} "
        "sections. I have not read it into memory; I can look at any "
        "part of it while we talk. What would you like to start with?",

    # ══ the server's messages, the voices, dictation, questions, greetings and feeds ═══

    # what the server answers
    "server.field_held":
        "\n"
        "  {holder} (pid {pid}) is holding the field.\n"
        "  Close it first — two processes writing θ₀ overwrite each "
        "other.\n",
    "server.unlock_reason": "unlock Mati's memories",
    "server.no_vault": "there is no vault",
    "server.too_many_tries":
        "too many wrong passphrases — wait a minute and try again",
    "server.no_successor":
        "could not launch a successor ({e}); nothing was stopped",
    "server.restarting":
        "stopping now; a fresh one will take about two minutes to wake",
    "server.restart_locked":
        "this Mac's keychain does not hold the key, so the new server "
        "will not be able to read your memories until you unlock it",
    "server.held_by":
        "the field is held by {who} — close it and Mati will take it back.",
    "server.something": "something else",
    "server.not_taken_back": "Mati could not take the field back. POST /wake.",
    "server.terminal_off": "the terminal is switched off",
    "server.terminal_how": "Settings → Show terminal, in the Mati app",
    "voices.too_large": "That file is far larger than a voice file.",
    "dictation.too_long": "That recording is longer than two minutes.",
    "server.model_missing": "that model is not in Ollama on this Mac",
    "server.no_connection": "no such connection",
    "server.licence": "its licence has to be agreed to",
    "server.model_unusable": "it could not be used",
    "server.model_needs": "a kind and a model name are needed",
    "server.claude_key": "Claude needs an API key",
    "server.warning_first": "the warning has to be accepted first",
    "server.key_not_stored": "the key could not be stored: {e}",
    "server.not_that_model": "that is not the model in use",
    "voices.not_whole": "That file did not arrive whole.",
    "dictation.not_whole": "That recording did not arrive whole.",
    "server.nothing_to_read": "nothing to read",
    "server.rtf":
        "that is RTF, not text. Convert it first:  textutil -convert "
        "txt <file>",
    "server.pasted": "pasted text",
    "server.no_file": "no file at {src!r}",
    "server.which_work": "which work?",
    "server.no_match": "nothing matches {title!r}",
    "server.would_delete":
        "{n} passages across {count} work(s) would be deleted for good."
        " Send again with confirm to do it.",
    "folders.not_opened":
        "The folder chooser did not open. Say “add ~/Movies to my media"
        " folders” instead.",
    "server.samples": "Fetching the samples — about {total_mb} MB.",
    "server.which_one": "which one? n starts at 1",
    "server.cannot_read": "cannot read: {e}",
    "server.text_or_path": "text or path required",
    "server.untitled": "an untitled document",
    "server.no_time": "could not read a time",
    "server.say_when": "say when, e.g. 'in 2 hours' or 'at 3pm'",
    "server.standing_in": " — standing in",
    "desk.done_one": "All right — I've cleared it from my desk.",
    "desk.done_many": "All right — I've cleared them from my desk.",

    # the natural voices
    "voices.only_mac": "they run only on a Mac",
    "voices.old_macos": "they need macOS 15 or later",
    "voices.other_chip": "this Mac's processor is not one they are built for",
    "voices.old_chip": "this Mac's processor is too old for them",
    "voices.unsupported": "Not available on this Mac: {supported}.",
    "voices.fetching":
        "Downloading, once: {done:.0f} of {total:.0f} MB. This Mac's "
        "voice speaks meanwhile.",
    "voices.failed":
        "The download failed ({error}). This Mac's voice speaks "
        "meanwhile; choose one to try again.",
    "voices.missing":
        "Made on this Mac. Choosing one downloads them once, about "
        "{download_mb} MB.",
    "voices.english_only": "Those voices speak only English.",
    "voices.mac":
        "One of this Mac's own; nothing you hear leaves it. To add more: "
        "System Settings › Accessibility, beside System voice.",
    "voices.mac_none":
        "This Mac has no Spanish voice. Download one, such as Paulina, in "
        "System Settings › Accessibility, beside System voice.",
    "voices.ready": "Made on this Mac; nothing you hear leaves it.",
    "voices.file_large": "a file was larger than it should be",
    "voices.file_sum": "a file did not match its checksum",
    "voices.no_program": "the program was not in the download",
    "voices.mine": "My voice",
    "voices.empty": "That file is empty.",
    "voices.recording":
        "That is a recording, not a voice file. This model cannot make "
        "a voice from a recording on this Mac; it takes a .safetensors "
        "voice file.",
    "voices.not_voice": "That is not a voice file.",
    "voices.not_safetensors": "That is not a voice file (a .safetensors file).",
    "voices.holds_none": "That file holds no voice.",
    "voices.holds_other": "That file holds something other than a voice.",
    "voices.damaged": "That file is damaged.",
    "voices.not_yet":
        "The natural voices are not on this Mac yet, so the file cannot"
        " be tried. They are downloading now; add it again in a minute.",
    "voices.name_taken":
        "There is already a voice called {name}. Rename the file and "
        "add it again.",
    "voices.already": "That voice is already here.",
    "voices.unusable": "That file is not a voice this model can use.",
    "voices.not_yours": "That is not one of the voices you added.",
    "voices.added": "Added {name}.",
    "voices.removed": "Removed {name}.",
    "voices.that": "that voice",

    # dictation
    "dictation.needs_tools":
        "Dictation needs Apple's Command Line Tools: run xcode-select "
        "--install in Terminal.",
    "dictation.build_slow": "Building the recognizer took too long.",
    "dictation.no_reason": "no reason given",
    "dictation.not_built": "The recognizer did not build: {last}",
    "dictation.not_signed": "The recognizer could not be signed: {last}",
    "dictation.not_audio": "That was not a recording.",
    "dictation.no_answer": "No answer from the recognizer.",
    "dictation.no_language":
        "This Mac cannot recognise English on its own yet. In System Settings"
        " › Keyboard › Dictation, turn Dictation on and add English under "
        "Languages.",
    "dictation.stopped": "The recognizer stopped without an answer.",
    "dictation.not_heard": "Not recognised.",

    # what Mati asks once, and what it says to the answer
    "asks.never": "All right — I will not ask again.",
    "asks.place.kept":
        "{label} — I will remember that. Ask me about the weather "
        "whenever you like.",
    "asks.voice.default":
        " I will use {assistant_name}'s default voice; there are "
        "{count} to choose from in settings.",
    "asks.voice.on": "I will read my replies out loud from now on.",
    "asks.idle.on":
        "I will use quiet moments to tidy what I know. Nothing leaves "
        "this machine, and you can stop it in settings.",
    "asks.idle.off": "I will stay idle unless you ask me for something.",
    "asks.interrupt.on":
        "I will speak up when something is due. Not during quiet hours "
        "— those win over this.",
    "asks.interrupt.off": "I will keep things until you ask.",
    "asks.reading.how":
        "Good — drop a plain text file in the library terminal with "
        "`read <path>`, and I will tell you how long it will take "
        "before I start.",
    "asks.encyclopedia.how":
        "Good. Two things, both one-off: install kiwix-serve, and put a"
        " .zim file in my encyclopedias folder — Encyclopedia, under "
        "Commands, shows you where it is and what is missing. The "
        "subject builds are small; mathematics is under 60 MB. Nothing "
        "about it goes online once it is there.",
    "asks.encyclopedia.off":
        "All right — I will answer from what I know instead.",
    "asks.encyclopedia.ask":
        "I do not have an encyclopedia on this machine, so I answered "
        "from memory. Would you like me to be able to look things up "
        "offline?",
    "asks.place.ask":
        "Where are you? I only need it once, and it stays on this machine.",
    "asks.voice.ask": "Would you like me to read my replies out loud?",
    "asks.idle.ask":
        "May I use quiet moments to go over what I know? It costs "
        "battery, and nothing leaves this machine.",
    "asks.interrupt.ask":
        "Something is due. May I tell you when things come up, or "
        "should I wait until you ask?",
    "asks.reading.ask":
        "Is there anything you would like me to read? I can study a "
        "text file in the background.",

    # what Mati says before a reply, and instead of one
    "clarify.ask":
        "Before I answer — I've had this wrong before, and what you "
        "told me was: “{said}”  Is that still right?",
    "voice.none_fits":
        "I do keep memories between conversations, and {n} of them "
        "surfaced just now. I can't tie any of them to what you're "
        "asking, though. Give me a word from it?",
    "voice.none_here":
        "I keep memories between conversations — that part is real. I "
        "just don't have anything on hand for this one. Tell me a "
        "detail and I'll look again.",
    "memory.first":
        "This is our first conversation, so there is nothing in it yet "
        "— but what we say stays with me.",
    "memory.kept": "Yes. What we say stays with me between conversations.",
    "memory.count": "{kept:,}, going back about {age}.",
    "memory.no_reply_yet": "I do not have an earlier reply to show you yet.",
    "memory.came_back_empty":
        "I went looking for that and came back with nothing I can stand"
        " behind. Ask me again with a word you are sure is in it, or "
        "tell me and I will keep it.",
    "memory.hours_one": "{count} hour",
    "memory.hours_many": "{count} hours",
    "memory.days_one": "{count} day",
    "memory.days_many": "{count} days",
    "memory.weeks_one": "{count} week",
    "memory.weeks_many": "{count} weeks",
    "memory.months_one": "{count} month",
    "memory.months_many": "{count} months",
    "segue.urgent": "Before you go — you asked me to tell you: {body}",

    # how long something would take to read
    "intake.short": "That is short — {words} words. I can take it in now.",
    "intake.hours": "about {wall:.0f} hours",
    "intake.days": "about {wall:.1f} days",
    "intake.long":
        "That is {words:,} words, roughly {passages:,} passages. "
        "Reading it properly takes {when} of quiet time, because I take"
        " each passage in separately and only while nothing else is "
        "happening. I can summarise it now and read it in the "
        "background.",

    # greetings
    "greet.morning": "Good morning",
    "greet.afternoon": "Good afternoon",
    "greet.evening": "Good evening",
    "greet.hello": "Hello",
    "rapport.hello": "{hello}. I am here.",
    "rapport.hello_name": "{hello}, {who}. I am here.",
    "rapport.who_i_am":
        "I am {name}. I run entirely on this computer, I make no "
        "outbound network connections by default, and what I hold is "
        "stored here and changes as we talk.",
    "rapport.you_are": "You are {who}.",
    "rapport.no_name":
        "I do not have your name yet — tell me and I will keep it.",
    "rapport.name_missed":
        "Hello. I did not catch the name — say it again and I will keep it.",
    "rapport.taken":
        "Hello, {said}. I will file this under your name; I have no way"
        " to check it, so I am taking your word.",

    # what Mati says while it thinks
    "smalltalk.hey": "Hey.",
    "smalltalk.hi": "Hi.",
    "smalltalk.hello": "Hello.",
    "smalltalk.hey_there": "Hey there.",
    "smalltalk.think": "Let me think.",
    "smalltalk.hm": "Hm.",
    "smalltalk.sit": "Let me sit with that a second.",
    "smalltalk.sure": "Sure thing.",
    "smalltalk.of_course": "Of course.",
    "smalltalk.right": "Right.",
    "smalltalk.on_it": "On it.",
    "smalltalk.look": "Let me look.",
    "smalltalk.here": "Here you go.",
    "smalltalk.moment": "One moment.",
    "smalltalk.second": "Give me a second.",
    "smalltalk.together": "Let me pull that together.",

    # a voice's own demo, and what is on the screen
    "speech.this_voice": "this voice",
    "speech.demo_added": "Hello! This is {who}, the voice you added.",
    "speech.demo": "Hello! I'm {who}. This is how I sound.",
    "speech.demo_mac": "Hello! My name is {name}.",
    "speech.code": "some code",
    "speech.screen": "It is on the screen.",
    "speech.there_is": "There's {bits} on the screen.",
    "speech.list_one": "a list of {count}",
    "speech.list_many": "a list of {count}",
    "speech.table_one": "a table with {count} row",
    "speech.table_many": "a table with {count} rows",

    # the encyclopedia on this machine
    "encyclopedia.not_http":
        "the encyclopedia must be plain http on this machine, not {scheme!r}",
    "encyclopedia.not_here":
        "the encyclopedia must be on this machine; {host!r} is somewhere else",
    "encyclopedia.none":
        "I have no encyclopedia. It needs the kiwix-serve program and "
        "at least one .zim file — I ship neither, and nothing about "
        "this goes online once it is set up.",
    "encyclopedia.no_files":
        "kiwix-serve is installed, but there are no .zim files in "
        "{zim_dir} yet.",
    "encyclopedia.no_program_one":
        "I can see {count} encyclopedia file but not the kiwix-serve "
        "program needed to read them.",
    "encyclopedia.no_program_many":
        "I can see {count} encyclopedia files but not the kiwix-serve "
        "program needed to read them.",
    "encyclopedia.have_one":
        "I have {count} offline encyclopedia here — {names} — {mb:.0f} "
        "MB in all, and I can search the full text without going "
        "online.",
    "encyclopedia.have_many":
        "I have {count} offline encyclopedias here — {names} — {mb:.0f}"
        " MB in all, and I can search the full text without going "
        "online.",
    "encyclopedia.kind.mini": "article introductions",
    "encyclopedia.kind.nopic": "full text",
    "encyclopedia.kind.maxi": "full text with pictures",
    "encyclopedia.when": "{month} {year}",
    "encyclopedia.title":
        "Encyclopedia of {subject} ({source}, {what}, {when})",

    # addresses and news feeds
    "outbound.no_host": "that has no host",
    "outbound.local": "that address is on this machine, not the world",
    "outbound.resolves_local": "{host} resolves to this machine or its network",
    "outbound.unresolved": "{host} did not resolve",
    "outbound.no_connection": "could not connect to {host}",
    "outbound.only_http": "only http and https addresses",
    "outbound.need_http": "that has to be an http or https address",
    "outbound.not_found": "that address could not be found ({name})",
    "feeds.already": "already subscribed",
    "feeds.added": "subscribed to {name}",
    "feeds.page_down": "that page could not be read ({name})",
    "feeds.is_one": "that page is already a feed",
    "feeds.published": "the page publishes one",
    "feeds.known": "a known feed address for that site",
    "feeds.none": "that page does not publish a feed",
    "feeds.silent": "that page says nothing about itself",
    "feeds.down": "could not reach {feed_url} ({name})",
    "feeds.bad": "{feed_url} is not readable XML",

    # what the picture is doing, as its tooltip
    "expression.attending": "you have my attention",
    "expression.thinking": "working on it",
    "expression.away": "busy with something of its own",
    "expression.dreaming": "dream cycle running; NOT the idle animation",
    "expression.asleep":
        "asleep — the field is snapshotted and let go, but Mati is still here",
    "expression.shutdown":
        "not running — memories snapshotted, safe to copy away",
    "expression.locked": "vault sealed, waiting to be let in",
    "expression.idle": "awake, nothing in hand",

    # ══ backups, moving to another computer and the terminal client ═════════════

    # backups, printed in the terminal
    "backup.made":
        "\n"
        "  snapshot: {name}\n"
        "  {count} file(s), {total:.1f} MB, {notes} notes",
    "backup.absent": "    (absent in this install, skipped: {m})",
    "backup.restoring": "restoring a backup",
    "backup.replaced_by": "replaced by {name}",
    "backup.restored":
        "\n"
        "  restored {name}  ({notes} notes, {count} file(s))\n"
        "  the state you just replaced is kept: {safety}\n"
        "  {marked} address(es) marked stale — Mati re-files them when "
        "it next idles",
    "backup.vault_note":
        "\n"
        "  NOTE: this snapshot carries an encrypted vault. If this "
        "Mac's\n"
        "  keychain never held its key, the recovery passphrase is the "
        "only way in.",
    "backup.pruned": "  removed {count}, kept {count2}",
    "backup.help": "Snapshot Mati's memory, and go back to one",
    "backup.help_label": "a word to remember this one by",
    "backup.help_force": "restore even if Mati holds the field (unsafe)",
    "backup.list": "\n  {count} snapshot(s) in {root}\n",
    "backup.unknown": "  no snapshot called {restore!r} — see --list",
    "backup.manual": "manual",
    "backup.row": "    {name:<44} {notes:>4} notes  {age:5.1f}h  {why}",
    "backup.note":
        "A snapshot of Mati's whole memory.\n\n"
        "taken   {when}\n"
        "notes   {notes}\n"
        "reason  {why}\n\n"
        "Restore with:  python3 -m Mati.backup --restore {name}\n"
        "Mati must be asleep first. The database and the field are one\n"
        "set — restoring either without the other leaves every address\n"
        "pointing into a field that no longer exists.\n",

    # moving Mati to another computer
    "transfer.no_field":
        "no field supplied — addresses NOT refreshed; the copy may "
        "carry stale recall",
    "transfer.readdressed": "  [transfer] re-addressed {reindexed} episodes",
    "transfer.wal_in": "  [transfer] write-ahead log folded in",
    "transfer.wal_left":
        "  [transfer] ⚠️  the -wal still holds data — copy the sidecars"
        " too, or stop everything and retry",
    "transfer.no_vault": "no vault — memories travel unencrypted",
    "transfer.lost": "missing and unrecoverable: {name}",
    "transfer.wal":
        "the write-ahead log holds {wal} bytes not yet in the database "
        "— run --prepare or copy it too",
    "transfer.keychain":
        "the keychain does NOT travel — on the new machine the recovery"
        " passphrase is the ONLY way in. Confirm it is written down "
        "first",
    "transfer.paths":
        "{n} absolute path(s) stored in the database — informational, "
        "but they will not resolve elsewhere",
    "transfer.help": "Carry Mati somewhere else",
    "transfer.help_check": "is this install safe to copy right now?",
    "transfer.help_manifest": "what to copy",
    "transfer.help_prepare":
        "checkpoint the database (does NOT reindex — the server does "
        "that on /shutdown, where it has the field)",
    "transfer.travels": "  what travels — {total_bytes:.1f} MB\n",
    "transfer.checking": "  portability check\n",
    "transfer.fine": "    ok   nothing in the way",
    "transfer.what.notes": "every memory, correction and reminder",
    "transfer.what.field": "θ₀ — the field shaped by those conversations",
    "transfer.what.space": "the space those memories are filed in",
    "transfer.what.vault":
        "the wrapped key; without it the memories stay sealed",
    "transfer.what.checkpoint": "the trained checkpoint",
    "transfer.what.baseline": "the baseline θ₀",
    "transfer.what.vocabulary": "the vocabulary",
    "transfer.missing": "missing: {name} ({why})",
    "transfer.group.irreplaceable": "irreplaceable",
    "transfer.group.replaceable": "replaceable",
    "transfer.level.fail": "FAIL",
    "transfer.level.warn": "warn",
    "transfer.level.info": "info",
    "transfer.safe": "safe to copy",
    "transfer.not_safe": "NOT safe to copy",

    # the terminal client
    "client.unreachable":
        "Can't reach Mati at {base} ({reason}).\n"
        "  Start it:  python3 -m Mati.server",
    "client.unknown": "unknown error",
    "client.hello":
        "Mati — {llm}, {episodes} episodes, session {session!r}\n"
        "Ctrl-D to leave.  /new clears the session, /state shows the "
        "field.\n",
    "client.locked":
        "  ⚠️ Mati's memories are locked, so it can neither read nor "
        "keep any.\n"
        "     /unlock opens them.\n",
    "client.cleared": "  [session cleared]\n",
    "client.library_empty":
        "     nothing read yet — /read <path> to add a book",
    "client.pending": "     {pend} passage(s) still to read",
    "client.pending_of": "       {origin}: {pending} left of {chunks}",
    "client.queued":
        "     {chunks} passages queued (~{minutes} min of idle reading)",
    "client.known": ", {already_had} already known",
    "client.shelved":
        "     shelved {archived} passage(s) of {title} — archived, "
        "still findable by name",
    "client.open": "  memories are open\n",
    "client.ask_or_return":
        "passphrase (or just return, to have Mati open its own key)",
    "client.unlocked": "  unlocked — memories are readable again\n",
    "client.still_locked": "  still locked: {e}\n",
    "client.episode": "  episode queued",
    "client.help": "Mati client",
    "client.help_text": "one-shot turn; omit for a REPL",
    "client.help_watch": "follow telemetry (what the pro terminal does)",
    "client.help_quiet": "reply only",
    "client.watching": "watching field telemetry — Ctrl-C to stop\n",
    "client.passages": "{chunks} passages",
    "client.passphrase": "passphrase",

    # ── when a person may be in danger (`safety.py`) ─────────────────────────
    "safety.reach.US":
        "You can call or text {number}, the {name}. It is free and "
        "confidential, 24 hours a day, every day.",
    "safety.reach.MX":
        "You can call {name} at {number}. It is free and confidential, 24 "
        "hours a day, every day.",
    "safety.elsewhere.US": "If you are in the United States, call or text {number}.",
    "safety.elsewhere.MX": "If you are in Mexico, call {name}: {number}.",
    "safety.ask": "Are you safe right now?",
    "safety.danger":
        "Thank you for telling me. I am sorry you are carrying something this "
        "heavy, and I take it seriously.\n\n"
        "{reach} You don't need to know what to say; you can start with what "
        "you just told me.\n\n"
        "If you are in danger at this moment, call {emergency}. If you can, put "
        "anything you might use to hurt yourself out of reach, and ask someone "
        "you trust to stay with you.\n\n"
        "I am a program, and I can't call for you, but you can keep talking to "
        "me.",
    "safety.again":
        "I am still reading, and I still take it seriously. You don't have to "
        "get through this moment alone.\n\n"
        "{reach} If you are in danger right now, call {emergency}.",
    "safety.now":
        "Call {emergency} now, please. Tell them what happened and where you "
        "are. If you took something, tell them what and how much, even if you "
        "feel fine.\n\n"
        "If anyone is nearby, ask them to come and stay with you. Move away "
        "from anything you could hurt yourself with.\n\n"
        "I am a program and can't call for you. {reach}",
    "safety.safe":
        "I'm glad you are safe right now. If that changes, don't wait. {reach}\n\n"
        "If you want to, tell me what happened today.",
    "safety.not_calling":
        "That's all right. You don't have to call right now, and you can change "
        "your mind at any hour: {name}, {number}.\n\n"
        "Is there someone who could be with you today, or make the call with "
        "you? You can send them one line: \"I'm having a hard time, can you "
        "come?\" If you feel you might hurt yourself, call {emergency}.\n\n"
        "Meanwhile, keep talking to me if it helps.",
    "safety.other":
        "It is good that you are taking this seriously. If they are in danger "
        "right now, call {emergency} and don't leave them alone.\n\n"
        "If they are not, ask them directly whether they are thinking about "
        "suicide. Asking does not put the idea in their head. Listen without "
        "arguing, and help them put anything dangerous out of reach.\n\n"
        "This is the crisis line, for them and for you. {reach}",
    "safety.note":
        "If this gets to be too much, or you would rather talk to a person, there is "
        "a line for that. {reach}",
}

ANSWERS = {
    "setup.yes": ("y", "yes"),
    "setup.risk.understood": ("i understand", "understand"),

    # yes and no, when Mati asks something in a conversation; `yes.start` may
    # have more after it
    "yes": ("yes",),
    "yes.start": ("yes",),
    "no": ("no",),
    "projects.new": ("new",),
}
