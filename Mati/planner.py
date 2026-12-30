from __future__ import annotations

import re
import sys
from .text import t

from .text.told import told

# ⚠️ `QUESTIONS:`, `TARGET:`, `STEPS:` and `UNKNOWNS:` are the same in every
# language, because the two parsers below read them.

# Asked when the model's own questions cannot be used.
FIXED_QUESTIONS = ("planner.where", "planner.when", "planner.who",
                   "planner.have", "planner.spend")
MAX_TOKENS = 300


def _client(prompt):
    from . import llm
    return llm.for_choice(prompt)


def _ask(prompt, user, client=None):
    c = client or _client(prompt)
    text, _ = c.reply([{"role": "user", "content": user}],
                      max_tokens=MAX_TOKENS)
    return text or ""


def parse_questions(text):
    m = re.search(r"^\s*[#*]*\s*QUESTIONS\s*\**\s*:?\s*\**\s*$(.*)", text or "",
                  re.M | re.S | re.I)
    qs = [q.strip() for q in re.findall(r"^\s*[-*•]\s+(.+)$", m.group(1), re.M)
          ] if m else []
    return [q for q in qs if q][:5]


def parse_plan(text):
    h = r"^\s*[#*]*\s*{}\s*\**\s*:?\s*\**"
    t = text or ""
    m = re.search(h.format("TARGET") + r"\s*(.+)$", t, re.M | re.I)
    s = re.search(h.format("STEPS") + r"\s*$(.*?)" + h.format("UNKNOWNS")
                  + r"\s*$", t, re.M | re.S | re.I)
    u = re.search(h.format("UNKNOWNS") + r"\s*$(.*)", t, re.M | re.S | re.I)
    if not (m and s and u):
        return None
    steps = [x.strip() for x in re.findall(r"^\s*\d+[.)]\s+(.+)$", s.group(1),
                                           re.M)]
    unknowns = [x.strip() for x in re.findall(r"^\s*[-*•]\s+(.+)$",
                                              u.group(1), re.M)]
    unknowns = [x for x in unknowns if x.lower().strip(". ") != "none"]
    if not m.group(1).strip() or not steps:
        return None
    return {"target": m.group(1).strip(), "steps": steps[:8],
            "unknowns": unknowns[:5]}


_SPECIFIC = re.compile(
    r"\$\s?\d|\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b|\bForm\s+[A-Z0-9-]{2,}|"
    r"\b[A-Z]{2}-\d{2,}\b|\b\d+(?:\.\d+)?\s*(?:%|percent)\b|"
    r"\b\d+(?:\s*-\s*\d+)?\s*(?:hours?|inches|feet|ft|miles|minutes|days|"
    r"weeks|months|GB|TB)\b", re.I)


def strip_specifics(items, given):
    have = (given or "").lower()
    out = []
    for it in items:
        bad = [m.group(0) for m in _SPECIFIC.finditer(it)
               if m.group(0).lower().replace(" ", "") not in
               have.replace(" ", "")]
        if not bad:
            out.append(it)
    return out


def questions(request, client=None):
    try:
        qs = parse_questions(_ask(told("plan.questions"), request, client))
    except Exception:
        qs = []
    return qs if len(qs) >= 2 else [t(q) for q in FIXED_QUESTIONS]


def plan(request, situation, client=None):
    facts = [f.strip() for f in situation if f and f.strip()]
    user = f"{request}\n\n{told('plan.told')}\n" + "\n".join(
        f"- {f}" for f in facts)
    try:
        got = parse_plan(_ask(told("plan.plan"), user, client))
    except Exception:
        return None
    if not got:
        return None
    given = request + " " + " ".join(facts)
    got["steps"] = strip_specifics(got["steps"], given)
    got["unknowns"] = strip_specifics(got["unknowns"], given)
    if strip_specifics([got["target"]], given) == []:
        got["target"] = None
    return got if got["steps"] else None


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(__doc__)
        return 0
    req = " ".join(argv)
    print("QUESTIONS:")
    for q in questions(req):
        print("  -", q)
    return 0


if __name__ == "__main__":
    sys.exit(main())
