"""
First run — lock the memories, and tell Mati who you are.

    python3 -m Mati.setup
    python3 -m Mati.setup --profile-only     # add facts later, keep the key
    python3 -m Mati.setup --show

Two jobs, and they belong together because both happen exactly once, before
Mati is any use.

1. THE VAULT. A key is made, wrapped into the keychain behind Touch ID and
   again behind a printed recovery passphrase, and every memory already stored
   is encrypted. See `Mati/vault.py` for why the check lives at the key and
   not at the app door.

2. WHO YOU ARE. A fresh install has no episodes, which is the correct state and
   also a bad first impression — ask it anything and it truthfully says it does
   not remember. Setup fixes that honestly rather than by faking a history: you
   tell Mati a few things about yourself, and they are imprinted into θ₀.

WHY THE PROFILE IS NOT LEFT TO RECALL. Each fact is imprinted (so the field is
genuinely shaped by knowing you) AND stored as a note that goes into every turn
unconditionally. The second part is what makes it reliable: retrieval here is
lexical, so "what is my name" would not dependably surface the note containing
it. An assistant that sometimes forgets who it is talking to is worse than one
that never knew, and this is cheap insurance against that.

Imprinting is ~1s per token, so the profile is deliberately a handful of short
facts rather than a biography.
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from . import bridge
from . import config as C
from . import exclusive
from . import inquiry
from . import vault
from .text import answers, t

# Asked in this order. Only the first is required — a name is what makes the
# difference between "I don't remember" and "I don't remember, Sam", and the
# rest are things people actually want an assistant to hold onto.
# ⚠️ NO "WHAT SHOULD MATI ALWAYS KNOW ABOUT YOU?" A program that opens by
# asking what it should always know about you reads as a program building a
# file on you, and it presses for something permanent at the moment someone is
# least sure what to hand over. There is an optional bio instead, in their
# words, at whatever length they like, or nothing at all.
# The wording is `setup.question.<field>` in `Mati/text/`.
QUESTIONS = [
    ("name", True),
    # Separate from what to CALL them: someone called Sam may be Samantha on
    # a form, and Mati should use the first while knowing the second.
    ("fullname", False),
    ("work", False),
    ("interests", False),
    ("use", False),
    ("bio", False),
    ("style", False),
]

# The answers that seed the first dream. Interests and intended use describe
# where conversations will actually go; name and talking style do not.
DREAM_SEED_FIELDS = ("interests", "use", "work")


def _fact(field, answer):
    """One profile fact, phrased as something the user said, in their words.

    ⚠️ ENGLISH IN EVERY LANGUAGE. This goes to the model and into the field,
    and `main` finds the topics again by how the sentence begins, so it is not
    a line of text for the screen.
    """
    answer = " ".join(answer.split())
    return {
        "name":      f"The person I talk to is called {answer}.",
        "fullname":  f"Their full name is {answer}.",
        "work":      f"They work on {answer}.",
        "interests": f"They are interested in {answer}.",
        "use":       f"They will use me for {answer}.",
        "bio":       f"They told me this about themselves, in their words: "
                     f"{answer}",
        "style":     f"They asked me to talk to them like this: {answer}",
    }[field]


def ask(prompt, required=False):
    while True:
        try:
            answer = input(f"  {prompt}\n  > ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        if answer or not required:
            return answer
        print(t("setup.ask.needed"))


def _pulled_models():
    """Which models Ollama already has. ([], reason) if it cannot be reached."""
    import json as _json
    import urllib.error
    import urllib.request
    try:
        with urllib.request.urlopen(C.OLLAMA_URL + "/api/tags", timeout=4) as r:
            tags = _json.loads(r.read().decode())
    except urllib.error.URLError as e:
        return [], t("setup.model.unreachable", url=C.OLLAMA_URL,
                     reason=e.reason)
    except Exception as e:                       # malformed reply, wrong service
        return [], t("setup.model.bad_reply", url=C.OLLAMA_URL, error=e)
    out = []
    for m in tags.get("models", []):
        name = m.get("name")
        if name:
            out.append((name, int(m.get("size") or 0)))
    return out, ""


def choose_model():
    """Ask which local model Mati should speak through, and remember it.

    Mati's LLM supplies COMPOSITION only — identity, memory and provenance
    live elsewhere — so the choice is about fluency and speed, not character.
    What it does NOT do is change where anything goes: every option here runs
    on this machine, which is why this step exists at all rather than a list of
    hosted APIs.
    """
    models, why = _pulled_models()
    if not models:
        print(t("setup.model.none", why=why, model=C.LOCAL_MODEL))
        return None

    print(t("setup.model.intro"))
    cur = C.LOCAL_MODEL
    default_i = 1
    for i, (name, size) in enumerate(models, 1):
        gb = f"{size/1e9:.1f} GB" if size else "    ?"
        mark = t("setup.model.in_use") if name == cur else ""
        if name == cur:
            default_i = i
        print(f"    {i}. {name:<28} {gb}{mark}")
    print()
    print(t("setup.model.size_note"))

    ans = ask(t("setup.model.which", count=len(models),
                default=models[default_i - 1][0]))
    pick = models[default_i - 1][0]
    if ans:
        try:
            k = int(ans)
            if 1 <= k <= len(models):
                pick = models[k - 1][0]
            else:
                print(t("setup.model.not_listed", number=k, model=pick))
        except ValueError:
            # A name rather than a number is a reasonable thing to type.
            match = [n for n, _ in models if n == ans or n.startswith(ans)]
            if match:
                pick = match[0]
            else:
                print(t("setup.model.no_match", answer=ans, model=pick))

    # Verify it actually answers before writing the choice down. A model that
    # is pulled but broken should be found here, not on the first real turn.
    print(t("setup.model.checking", model=pick))
    try:
        from .llm import LocalLLM
        ok, detail = LocalLLM("You are a test.", model=pick).available()
    except Exception as e:
        ok, detail = False, str(e)
    if not ok:
        print(t("setup.model.failed", model=pick, detail=detail,
                current=C.LOCAL_MODEL))
        return None

    # ⚠️ THE CHOICE TOO, not only `local_model`: once a service has been
    # chosen, `model_choice` outranks `local_model`, and running this step
    # again would otherwise change nothing.
    C.save_settings(local_model=pick, provider="local",
                    model_choice=f"local:{pick}")
    print(f"  {detail}\n")
    print(t("setup.model.chosen", model=pick))
    return pick


def choose_name():
    """What this person wants to call their assistant. Skippable.

    ⚠️ THE NAME IS THE PERSON'S CHOICE: Mati is a personal AI. Without this
    step, `assistant_name` would be settable only by hand-editing the settings
    JSON, which is not a choice anyone will make.

    ⚠️ THE PRODUCT STAYS MATI, and saying so here prevents the obvious
    confusion. The app, the commands and the docs do not change; what changes
    is what it calls ITSELF. A person who renames it and then cannot find
    `python3 -m Mati.setup` has been badly served by a half-explained option.
    """
    from . import config as _C
    current = _C.assistant_name()
    print(t("setup.name.intro", current=current))
    answer = ask(t("setup.name.which", current=current), required=False)
    if answer is None:                   # backed out of setup entirely
        return None
    name = " ".join((answer or "").split())
    if not name or name == current:
        print(t("setup.name.kept", current=current))
        return current
    # ⚠️ THE SAME CEILING AS `config.assistant_name`, checked here so the
    # person is told rather than silently ignored later.
    if len(name) > 32:
        print(t("setup.name.too_long", current=current))
        return current
    _C.save_settings(assistant_name=name)
    print(t("setup.name.chosen", name=name))
    return name


def _confirm_recorded(phrase, only):
    """Make the risk explicit and get an acknowledgement. True if given.

    ⚠️ A BARE RETURN IS NOT ENOUGH. "Write this down before continuing",
    continued on an empty line, makes the honest answer and the reflexive one
    the same keystroke — and an unrecorded passphrase is lost the one time it
    is needed.

    ⚠️ IT ASKS FOR UNDERSTANDING, NOT PROOF. Making the person type the
    passphrase back verifies more, but it is friction nobody asked for, and
    the thing actually missing is a plain statement of what gets lost. This
    says it, and asks them to say they have read it.

    ⭐ AND IT NAMES THE DURABLE ANSWER. A warning is not a remedy;
    `--recovery-kit` is, because it stops a remembered passphrase being the
    only way in.
    """
    print(t("setup.risk.title"))
    if only:
        print(t("setup.risk.only_key"))
    else:
        print(t("setup.risk.keychain"))
    print(t("setup.risk.kit"))
    try:
        got = input(t("setup.risk.confirm")).strip().lower()
    except EOFError:
        # ⚠️ NON-INTERACTIVE: say so loudly rather than hanging a harness.
        print(t("setup.risk.no_input"))
        return False
    if (got.replace("'", "").replace("\u2019", "")
            in answers("setup.risk.understood")):
        print()
        return True
    # ⚠️ NOT A LOOP. They have read it; refusing to proceed would only make
    # them kill the process with a half-made vault.
    print(t("setup.risk.not_confirmed"))
    return False


def choose_place():
    """Ask roughly where the person is, for weather. Optional, and skippable.

    ⚠️ THIS ANSWER DOES NOT GO INTO THE FIELD, and that is the whole reason it
    is asked here rather than in `QUESTIONS`. Every profile answer is imprinted
    into θ₀ and injected on every turn; a field cannot forget, so "delete my
    location" would be a promise nothing could keep. This one lands in
    `mati_settings.json` as four keys that `weather.forget_place()` genuinely
    removes.

    ⚠️ It is also the only setup answer that will ever leave the machine, so it
    says so before asking, not after.
    """
    from . import weather

    print(t("setup.place.intro"))

    from . import sun

    name = ask(t("setup.place.where"))
    if not name:
        print(t("setup.place.skipped", time=sun.FALLBACK))
        return None
    try:
        hits = weather.find_place(name)
    except weather.Unavailable as e:
        # ⚠️ An outage is not a bad place name. Saying "no such place" here
        # would teach someone their own city does not exist.
        print(t("setup.place.unavailable", error=e))
        return None
    if not hits:
        print(t("setup.place.no_match", name=name))
        return None

    pick = hits[0]
    if len(hits) > 1:
        print(t("setup.place.several"))
        for i, h in enumerate(hits, 1):
            print(f"    {i}. {h['label']}")
        ans = ask(t("setup.place.which", count=len(hits)))
        if ans:
            try:
                k = int(ans)
                if 1 <= k <= len(hits):
                    pick = hits[k - 1]
                else:
                    print(t("setup.place.not_listed", number=k,
                            place=pick["label"]))
            except ValueError:
                print(t("setup.place.not_number", place=pick["label"]))

    label = weather.set_place(pick)
    p = weather.where() or {}
    # Stored as "metric" or "imperial", which are names in the code and need a
    # word of their own on the screen.
    units = p.get("units")
    if units in ("metric", "imperial"):
        units = t(f"setup.place.units.{units}")
    print(t("setup.place.saved", place=label, latitude=p.get("latitude"),
            longitude=p.get("longitude"), units=units,
            time=sun.morning_at()))
    return label


def check_encyclopedia():
    """Report whether an offline encyclopedia is usable. Asks nothing.

    ⚠️ THIS STEP DOES NOT ASK A QUESTION, AND THAT IS DELIBERATE. It needs a
    binary Mati does not ship and a file of tens or hundreds of megabytes the
    person downloads themselves — so there is no answer that could be acted on
    here, and "would you like an encyclopedia?" during first run is a line in
    a wizard about a feature they have no use for yet. The setup principle is
    that a question is asked at the moment it blocks something; `asks.py`
    raises this one the first time a lookup actually fails.

    ⚠️ SO WHAT THIS DOES IS DETECT AND REPORT. If both pieces are already
    present it says so and the feature simply works. If not, it says the
    feature exists, in two lines, and moves on.
    """
    from . import encyclopedia

    st = encyclopedia.status()
    if st["connected"]:
        print(t("setup.encyclopedia.ready", count=len(st["zims"]),
                size=st["bytes"] / 1e6))
        return True
    try:
        os.makedirs(st["zim_dir"], exist_ok=True)
    except OSError:
        pass
    print(t("setup.encyclopedia.missing", folder=st["zim_dir"]))
    return False


def gather():
    """Collect profile facts. Returns (facts, seed_text) or None if backed out."""
    facts, seeds = [], []
    for field, required in QUESTIONS:
        answer = ask(t(f"setup.question.{field}"), required)
        if answer is None:
            return None
        if answer:
            facts.append(_fact(field, answer))
            if field in DREAM_SEED_FIELDS:
                seeds.append(" ".join(answer.split()))
        print()
    return facts, " ".join(seeds)


def first_dream(lm, tok, seed_text, cycles=None, verbose=True):
    """Let Mati sleep on what it just learned about you. OFF by default.

    `DreamingLoop` free-dreams from whatever θ₀ currently is — "a resonance of
    whatever the field IS right now", per its own docstring — and deepens the
    attractors that settle coherently. The idea was that dreaming right after
    imprinting the person's interests would deepen those regions.

    ⚠️ IT DOES THE OPPOSITE: free dreaming erodes a fresh imprint faster than
    a topic never mentioned, so `config.SETUP_DREAM_CYCLES` is 0. This is kept
    so that can be re-measured, with its control topic, not because it helps.
    It never teaches Mati anything about those topics either: the field has no
    knowledge of Mesoamerican archaeology or protein folding; it has a shape.
    """
    cycles = C.SETUP_DREAM_CYCLES if cycles is None else cycles
    if not seed_text or cycles <= 0:
        return None

    # Control topic: unrelated to anything the user said, so a coherence change
    # on the seed can be read against a change on something it should not touch.
    control = "the tide tables for a harbour in winter"
    before = (bridge.field_state(lm, tok, seed_text)[1],
              bridge.field_state(lm, tok, control)[1])

    if verbose:
        print(t("setup.dream.start", cycles=cycles), file=sys.stderr)
    out = bridge.dream(lm, tok, cycles=cycles, verbose=verbose)

    after = (bridge.field_state(lm, tok, seed_text)[1],
             bridge.field_state(lm, tok, control)[1])
    return {"cycles": cycles, "dream": out,
            "seed_coherence": (before[0], after[0]),
            "control_coherence": (before[1], after[1])}


def imprint_profile(lm, tok, facts, reindex=True, verbose=True):
    """Store each fact as a durable, always-present note. ~30s each.

    `reindex=False` when a dream follows — dreaming deforms θ₀ again and
    reindexes afterwards, so repairing the index twice is wasted work on the
    most expensive operation there is.
    """
    stored = []
    for fact in facts:
        if verbose:
            print(t("setup.learn.fact", fact=fact), file=sys.stderr)
        res = bridge.remember(lm, tok, fact, source=bridge.PROFILE_SOURCE)
        if res:
            stored.append(res[0])
    if stored and reindex:
        # Same rule as studying and dreaming: imprinting moved θ₀, so every
        # stored address is stale until the index is put back in one space.
        bridge.reindex(lm, tok)
        bridge.save_notes_field(lm)
    return stored


def show():
    facts = bridge.profile_notes()
    print(t("setup.show.vault_on" if vault.is_set_up()
            else "setup.show.vault_off"))
    print(t("setup.show.biometrics_on" if vault.biometrics_available()
            else "setup.show.biometrics_off"))
    if not facts:
        print(t("setup.show.profile_empty"))
        return 0
    print(t("setup.show.profile", count=len(facts)))
    for f in facts:
        print(f"    - {f}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=t("setup.help.description"))
    ap.add_argument("--profile-only", action="store_true",
                    help=t("setup.help.profile_only"))
    ap.add_argument("--vault-only", action="store_true",
                    help=t("setup.help.vault_only"))
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--model", action="store_true",
                    help=t("setup.help.model"))
    ap.add_argument("--force", action="store_true",
                    help=t("setup.help.force"))
    args = ap.parse_args()

    if args.model:
        # Standalone: changing the voice touches no memory, so it needs
        # neither the vault nor the field lock.
        print(t("setup.model.title"))
        choose_model()
        return 0

    if args.show:
        if vault.is_set_up() and not vault.unlocked():
            vault.unlock(reason=t("setup.touch_id.show"))
        return show()

    # Setup imprints θ₀ and rewrites stored bodies. Mati must not be holding
    # the field while that happens.
    rc = exclusive.guard("setup", force=args.force)
    if rc:
        return rc

    print(t("setup.start"))

    # ── 0. the machine ───────────────────────────────────────────────────────
    # ⚠️ BEFORE ANY QUESTION IS ASKED. Step 0: these are not
    # preferences, they are whether Mati can run at all — and a 4 GB Mac
    # should be told rather than left to discover it by being slow. This is
    # also the honest-latency moment: said here, nothing later has to
    # apologise for 55-102s replies on an Intel Mac.
    if not args.profile_only:
        from . import machine as _mach
        _prof = _mach.profile()
        print(_mach.describe(_prof))
        print()
        _stop = _mach.blockers(_prof)
        for _b in _stop:
            print(f"  ⚠️ {_b}\n")
        for _w in _mach.warnings(_prof):
            print(f"  {_w}\n")
        if _stop:
            # ⚠️ A BLOCKER IS NOT A WARNING. Carrying on past "no model
            # pulled" produces a setup that completes and an Mati that
            # cannot answer, which is the failure this step exists to catch.
            print(t("setup.blocked"))
            return 1
        # ⚠️ THE AVATAR DEFAULT COMES FROM THE MACHINE, not from a constant —
        # off on a slow machine. Written once, here, and freely changeable in
        # the app afterwards — this sets the STARTING point, not a policy.
        try:
            if not C._settings().get("avatar"):
                C.save_settings(avatar=_mach.avatar_default(_prof))
        except Exception:
            pass

    # ── 1. the vault ─────────────────────────────────────────────────────────
    if not args.profile_only:
        if vault.is_set_up():
            print(t("setup.vault.already"))
        else:
            # ⚠️ NO TOUCH ID MUST NOT MEAN NO ENCRYPTION. Every Mac is offered
            # the choice, and declining is a decision someone made rather than
            # a branch they never saw — otherwise an install would keep every
            # memory in the clear while the privacy wording read the same as
            # everywhere else.
            biometrics = vault.biometrics_available()
            if biometrics:
                print(t("setup.vault.choices_touch_id"))
                pick = ask(t("setup.vault.which"), required=False) or "1"
            else:
                # ⚠️ ON A MAC WITH NO TOUCH ID MATI OPENS ITS OWN KEY. The
                # fingerprint was only ever a check that someone is present;
                # the key is protected by the login keychain either way. A
                # passphrase typed at every start is still offered, for
                # someone who wants the key kept off the machine.
                print(t("setup.vault.choices_no_touch_id"))
                pick = ask(t("setup.vault.which"), required=False) or "1"

            pick = pick.strip()[:1]
            if pick == "3":
                # ⚠️ SAY WHAT DECLINING MEANS. "Skipped" is not informative;
                # the consequence is.
                print(t("setup.vault.declined"))
            else:
                only = (pick == "2")
                phrase = vault.setup(passphrase_only=only,
                                     presence_check=biometrics)
                n = vault.migrate()
                # Sibling tables too, not just `notes` — see SEALED_COLUMNS.
                n += vault.migrate_tables(verbose=False)
                vault.harden_permissions()
                print("  " + "=" * 60)
                print(t("setup.vault.passphrase", phrase=phrase))
                if only:
                    # ⚠️ A DIFFERENT WARNING, because the stakes are different.
                    # With no keychain copy this is the ONLY key in existence —
                    # there is no Touch ID fallback to be casual about.
                    print(t("setup.vault.only_key"))
                elif biometrics:
                    print(t("setup.vault.touch_id_key"))
                else:
                    # ⚠️ SAY WHAT THIS DOES AND DOES NOT PROTECT. A mode that
                    # needs nothing from the person is easy to mistake for
                    # one that protects against everything.
                    print(t("setup.vault.keychain_key"))
                print("  " + "=" * 60)
                if n:
                    print(t("setup.vault.migrated", count=n))
                _confirm_recorded(phrase, only)

    if args.vault_only:
        return 0

    # ── 1b. the voice ────────────────────────────────────────────────────────
    # Before the questions: the answers get imprinted, and a first run that
    # cannot reach a model should say so here rather than after the user has
    # typed out who they are.
    if not args.profile_only:
        choose_model()
        choose_name()

    # ── 2. who you are ───────────────────────────────────────────────────────
    if vault.is_set_up() and not vault.unlocked():
        vault.unlock(reason=t("setup.touch_id.setup"))

    existing = bridge.profile_notes()
    if existing:
        print(t("setup.known", count=len(existing)))
        for f in existing:
            print(f"    - {f}")
        more = (ask(t("setup.add_more")) or "n").lower()
        if more not in answers("setup.yes"):
            return 0
        print()

    print(t("setup.questions_intro"))
    gathered = gather()
    if not gathered or not gathered[0]:
        print(t("setup.nothing_added"))
        return 0
    facts, seed_text = gathered

    # ⚠️ Asked BEFORE the imprint, so all the typing happens together — the
    # imprint below takes about half a minute per fact, and coming back to ask
    # one more question after a two-minute wait reads as an afterthought.
    try:
        choose_place()
    except Exception as e:                                   # noqa: BLE001
        print(t("setup.place.failed", error=e))

    try:
        check_encyclopedia()
    except Exception as e:                                   # noqa: BLE001
        print(t("setup.encyclopedia.failed", error=e))

    print(t("setup.learn.start", count=len(facts)))
    lm, tok = bridge.load_field()
    stored = imprint_profile(lm, tok, facts, reindex=not seed_text)

    # The interests become things Mati will look into on its own when idle —
    # asking, comparing against what it holds, asking again. NOT free dreaming,
    # which erodes a fresh imprint rather than deepening it.
    topics = []
    for field, _req in QUESTIONS:
        if field in ("interests", "use"):
            for fact in facts:
                if fact.startswith(("They are interested in",
                                    "They will use me for")):
                    topics += inquiry.add_topics_from(
                        fact.split(" in ", 1)[-1].split(" for ", 1)[-1])
    topics = sorted(set(topics))
    if topics:
        print(t("setup.learn.topics"))
        for topic in topics:
            print(f"    - {topic}")

    result = None
    if seed_text:
        print()
        result = first_dream(lm, tok, seed_text)
        bridge.save_notes_field(lm)

    # ⚠️ NO PROMISE OF PERMANENT RECALL. "Mati will know these from now on, in
    # every conversation", said at the moment someone hands over their name,
    # reads as surveillance rather than reassurance — and what matters is that
    # the person stays in control of it.
    # ⚠️ Only promise what exists. `show()` is READ-ONLY, so a line offering to
    # "change or remove any of it with --show" would be a false assurance about
    # control over personal data.
    print(t("setup.done", count=len(stored)))
    if result:
        s0, s1 = result["seed_coherence"]
        c0, c1 = result["control_coherence"]
        print(t("setup.dream.result", cycles=result["cycles"],
                seed_before=s0, seed_after=s1,
                control_before=c0, control_after=c1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
