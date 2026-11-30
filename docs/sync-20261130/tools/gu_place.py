r"""Gujarati: put the changed units the line patcher could not place into the reader's resolved body (30 Nov 2026, session
5c7e951b fork 1, Claude Opus 5.5 at effort max).
The body renders each unit: subfile wrapper dropped, a label line added, tag constructs expanded for the active profile,
'!!{term}' placeholders rendered in Gujarati. No tool for this ships with the edition, so:
1. LEARN: for each of the 722 released units, align the unit (unwrapped) with its own text in the released body
   (character level); every placeholder occurrence that falls exactly on a replaced span gives a rendering candidate;
   the majority rendering per placeholder form is kept (work/gu/GU_RENDERINGS.json, with counts and conflicts).
2. PLACE: for each changed unit whose block is still the released one, every hunk of its unit diff (released -> synced)
   is mapped to the body through the same alignment; render(old hunk) must equal the body text there exactly (tags
   tried with the profile FOL on and off; the one that reproduces the body is used), and then the region is replaced by
   render(new hunk). A unit whose every hunk passes is written; otherwise nothing of it is written and it is listed.
render(): \iftag{T}{A}{B} -> A or B; \tagitem{T}{A}{B} -> '\item A' or B; placeholders by the learned table; anything
unknown fails the hunk. Writes work/gu/GU_PLACE.tsv.
usage: python -X utf8 -I -B gu_place.py learn | place UNIT_LIST_FILE"""
import collections
import csv
import difflib
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gu_body import Body, unit_paths  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "work/gu"
B = chr(92)
TOKEN = re.compile(r"!!(?:a|A|\^|\+)?\{[^{}]*\}s?")
TAGWORDS = ("iftag", "tagitem")


def unwrap(t):
    t = t.replace("\r\n", "\n")
    k = t.find(B + "begin{document}")
    if k >= 0:
        t = t[t.find("\n", k) + 1:]
    e = t.rfind(B + "end{document}")
    if e >= 0:
        t = t[:e]
    return t


def mapper(a, b):
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()

    def m(pos, side):
        for tag, i1, i2, j1, j2 in ops:
            if i1 <= pos < i2 or (pos == i2 == len(a) and tag == "equal"):
                if tag == "equal":
                    return j1 + (pos - i1)
                return j1 if side == "start" else j2
            if pos == i1 == i2:
                return j1 if side == "start" else j2
        return len(b)
    return m, ops


def skip_space(t, i):
    while i < len(t):
        if t[i] in " \t\n":
            i += 1
        elif t[i] == "%":
            nl = t.find("\n", i)
            i = nl + 1 if nl >= 0 else len(t)
        else:
            return i
    return i


def balanced(t, i):
    """the next '{' after spaces and comments: return (content, index after the closing brace)."""
    i = skip_space(t, i)
    if i >= len(t) or t[i] != "{":
        raise ValueError("no argument")
    depth, j = 0, i
    while j < len(t):
        c = t[j]
        if c == B:
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return t[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced")


def _tag_defaults():
    """the reader's tag states: upstream's default open-logic-config.sty (\\tagtrue/\\tagfalse in order; not<T> is the
    negation of <T>). Measured on the released body by gu_tags.py (30 Nov ~07:3x UTC): prv* on, def* off, prob* off,
    limitClause on; the complete config's overrides (defIff, defTrue on; prvIff, prvTrue off; four prob* on) are NOT
    applied in this reader. The first version of active() took every tag but FOL as on."""
    states = {}
    cfg = (HERE / "work/gu/after/upstream/open-logic-config.sty").read_bytes().decode("utf-8")
    for line in cfg.splitlines():
        s = line.split("%", 1)[0].strip()
        for word, val in (("tagtrue", True), ("tagfalse", False)):
            if s.startswith(B + word + "{") and s.endswith("}"):
                for t in s[len(word) + 2:-1].split(","):
                    if t.strip():
                        states[t.strip()] = val
    return states


TAGSTATE = None
UNKNOWN_TAGS = collections.Counter()


def active(tag, fol):
    """\\iftag{list}: true when any listed tag is true (open-logic-selective.sty)."""
    global TAGSTATE
    if TAGSTATE is None:
        TAGSTATE = _tag_defaults()

    def one(t):
        t = t.strip()
        if t == "FOL":
            return fol
        if t == "notFOL":
            return not fol
        if t not in TAGSTATE and t.startswith("not") and t[3:] in TAGSTATE:
            return not TAGSTATE[t[3:]]  # \tagtrue/\tagfalse{X} also set the toggle notX to the opposite
        if t not in TAGSTATE:
            UNKNOWN_TAGS[t] += 1
            return False
        return TAGSTATE[t]
    return any(one(t) for t in tag.split(",") if t.strip())


def resolve_tags(t, fol):
    out, i = [], 0
    pat = re.compile(re.escape(B) + "(" + "|".join(TAGWORDS) + r")\b")
    while True:
        m = pat.search(t, i)
        if not m:
            out.append(t[i:])
            return "".join(out)
        out.append(t[i:m.start()])
        try:
            tag, j = balanced(t, m.end())
            yes, j = balanced(t, j)
            k = j
            while k < len(t) and t[k] in " \t":
                k += 1
            no = ""
            if k < len(t) and t[k] == "{":
                no, j = balanced(t, k)
        except ValueError:
            out.append(m.group(0))  # not parsable here: left as it is (the hunk will then fail its check)
            i = m.end()
            continue
        on = active(tag, fol)
        if m.group(1) == "tagitem":
            out.append((B + "item " + resolve_tags(yes, fol)) if on else resolve_tags(no, fol))
        else:
            out.append(resolve_tags(yes if on else no, fol))
        i = j


def render(t, table, fol):
    t = resolve_tags(t, fol)
    missing = []

    def rep(m):
        if m.group(0) in table:
            return table[m.group(0)]
        missing.append(m.group(0))
        return m.group(0)
    t = TOKEN.sub(rep, t)
    return t, missing


def learn():
    """Rendering candidates: placeholders that are exactly a replaced span of the alignment, and placeholders whose two
    ends fall on matching characters (the span between is then their rendering)."""
    body = Body(G / "before/reader/full-reader-resolved-body.tex")
    paths = unit_paths("before")
    cand = collections.defaultdict(collections.Counter)
    for uid, p in paths.items():
        u = unwrap((G / "before/gu" / p).read_bytes().decode("utf-8"))
        own = body.own_text(uid)
        r = resolve_tags(u, True)
        m, ops = mapper(r, own)
        for tag, i1, i2, j1, j2 in ops:
            if tag == "replace" and TOKEN.fullmatch(r[i1:i2]):
                cand[r[i1:i2]][own[j1:j2]] += 1
        for t in TOKEN.finditer(r):
            s, e = t.span()
            js, je = m(s, "start"), m(e, "start")
            if s > 0 and e < len(r) and js > 0 and je < len(own) and js <= je \
                    and r[s - 1] == own[js - 1] and r[e] == own[je] and "\n\n" not in own[js:je] and len(own[js:je]) < 80:
                cand[t.group(0)][own[js:je]] += 1
    table, report = {}, {}
    for tok, c in cand.items():
        best, n = c.most_common(1)[0]
        table[tok] = best
        report[tok] = {"rendering": best, "count": n, "others": dict(c.most_common()[1:4])}
    (G / "GU_RENDERINGS.json").write_text(json.dumps({"table": table, "report": report}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("placeholder forms learned:", len(table), "| with conflicting candidates:", sum(1 for v in report.values() if v["others"]))


def place(unit_list):
    global MANUAL
    table = json.loads((G / "GU_RENDERINGS.json").read_text(encoding="utf-8"))["table"]
    MANUAL = json.loads((G / "GU_MANUAL.json").read_text(encoding="utf-8")) if (G / "GU_MANUAL.json").exists() else {}
    rel = Body(G / "before/reader/full-reader-resolved-body.tex")
    import os
    cur_path = os.environ.get("GU_BODY_OUT") or str(G / "after/reader/full-reader-resolved-body.tex")
    tsv_out = os.environ.get("GU_PLACE_TSV") or str(G / "GU_PLACE.tsv")
    cur = Body(cur_path)
    paths = unit_paths("before")
    by_path = {v: k for k, v in paths.items()}
    rows = []
    for u in unit_list:
        uid = by_path["content/" + u.split("content/", 1)[1]]
        old_u = unwrap((G / "before/gu" / paths[uid]).read_bytes().decode("utf-8"))
        new_u = unwrap((G / "after/gu" / paths[uid]).read_bytes().decode("utf-8"))
        own_rel = rel.own_text(uid)
        if cur.own_text(uid) != own_rel:
            rows.append((uid, u, "block already changed in the current body: skipped"))
            continue
        a_lines, b_lines = old_u.split("\n"), new_u.split("\n")
        a_off, b_off = [0], [0]
        for l in a_lines:
            a_off.append(a_off[-1] + len(l) + 1)
        for l in b_lines:
            b_off.append(b_off[-1] + len(l) + 1)
        a_off = [min(x, len(old_u)) for x in a_off]
        b_off = [min(x, len(new_u)) for x in b_off]
        m, ops_c = mapper(old_u, own_rel)
        eq_spans = [(i1, i2) for tg, i1, i2, j1, j2 in ops_c if tg == "equal"]

        def printed(pos):
            """True when the unit character at pos is reproduced in the body (inside an equal span of the alignment)."""
            return 0 <= pos < len(old_u) and any(a <= pos < b for a, b in eq_spans)
        hunks = [op for op in difflib.SequenceMatcher(None, a_lines, b_lines, autojunk=False).get_opcodes() if op[0] != "equal"]
        ok, edits, notes = True, [], []
        for tag, i1, i2, j1, j2 in hunks:
            old_txt, new_txt = old_u[a_off[i1]:a_off[i2]], new_u[b_off[j1]:b_off[j2]]
            js, je = m(a_off[i1], "start"), m(a_off[i2], "start") if a_off[i2] < len(old_u) else len(own_rel)
            region = own_rel[js:je] if js <= je else None
            dec = MANUAL.get(f"{uid}:{i1}-{i2}")
            if dec is not None:
                # a recorded decision comes first (30 Nov ~07:4x UTC): the automatic path can place a hunk it cannot
                # resolve (one half of a tag construct split over two insertions) as raw text
                if dec["action"] == "replace":
                    assert own_rel.count(dec["old"]) == 1, (uid, i1, i2, own_rel.count(dec["old"]))
                    k = own_rel.find(dec["old"])
                    edits.append((k, k + len(dec["old"]), dec["new"]))
                notes.append(f"hunk {i1}-{i2}: by decision ({dec['action']}: {dec['reason']})")
                continue
            placed = False
            for fol in (True, False):
                ro, miss_o = render(old_txt, table, fol)
                rn, miss_n = render(new_txt, table, fol)
                if miss_o or miss_n:
                    continue
                if ro == "" and not (printed(a_off[i1] - 1) and (a_off[i2] >= len(old_u) or printed(a_off[i2]))):
                    # an insertion (or text rendering to nothing) whose neighbours this reader does not print: it sits
                    # inside an unprinted branch, so the body does not change
                    notes.append(f"hunk {i1}-{i2}: inside text this reader does not print: no change")
                    placed = True
                    break
                if region is not None and ro == region:
                    edits.append((js, je, rn))
                    notes.append(f"hunk {i1}-{i2}: at its aligned place (FOL {'on' if fol else 'off'})" + (", unchanged in the body" if ro == rn else ""))
                    placed = True
                    break
                if ro and own_rel.count(ro) == 1:
                    k = own_rel.find(ro)
                    edits.append((k, k + len(ro), rn))
                    notes.append(f"hunk {i1}-{i2}: found once (FOL {'on' if fol else 'off'})")
                    placed = True
                    break
                if ro == rn:
                    notes.append(f"hunk {i1}-{i2}: renders the same before and after: nothing to change")
                    placed = True
                    break
            if not placed:
                dec = MANUAL.get(f"{uid}:{i1}-{i2}")
                if dec is not None:
                    if dec["action"] == "replace":
                        assert own_rel.count(dec["old"]) == 1, (uid, i1, i2, own_rel.count(dec["old"]))
                        k = own_rel.find(dec["old"])
                        edits.append((k, k + len(dec["old"]), dec["new"]))
                    notes.append(f"hunk {i1}-{i2}: by decision ({dec['action']}: {dec['reason']})")
                    continue
                if all(l.lstrip().startswith("%") or not l.strip() for l in a_lines[i1:i2] + b_lines[j1:j2]):
                    notes.append(f"hunk {i1}-{i2}: comment or blank lines only")
                    continue
                ok = False
                ro, mo = render(old_txt, table, True)
                notes.append(f"hunk {i1}-{i2}: NOT PLACED (missing {sorted(set(mo))[:3]}; rendered old {ro[:60]!r} vs body {(region or '')[:60]!r})")
        if ok:
            new_own = own_rel
            spans = sorted((s, e) for s, e, _ in edits)
            assert all(spans[i][1] <= spans[i + 1][0] for i in range(len(spans) - 1)), (uid, "overlapping edits", spans)
            for s, e, rn in sorted(edits, key=lambda x: (x[0], x[1]), reverse=True):
                new_own = new_own[:s] + rn + new_own[e:]
            cur.set_own_text(uid, new_own)
            rows.append((uid, u, "placed: " + "; ".join(notes)))
        else:
            rows.append((uid, u, "NOT placed: " + "; ".join(notes)))
    cur.write()
    if UNKNOWN_TAGS:
        print("tags not in the config (taken as off):", dict(UNKNOWN_TAGS))
    with open(tsv_out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("unit_id\tunit\tresult\n")
        for r in rows:
            fh.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")
    print("placed:", sum(1 for r in rows if r[2].startswith("placed")), "| not placed:", sum(1 for r in rows if r[2].startswith("NOT")),
          "| skipped:", sum(1 for r in rows if r[2].startswith("block already")))


if __name__ == "__main__":
    if sys.argv[1] == "learn":
        learn()
    else:
        place([l.strip() for l in open(sys.argv[2], encoding="utf-8") if l.strip()])
