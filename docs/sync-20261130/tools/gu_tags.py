r"""Gujarati: the tag states of the released full reader, read off the released body (30 Nov 2026, session 5c7e951b
fork 1, Claude Opus 5.5 at effort max). gu_place.py's first active() took every tag but FOL/notFOL as on; upstream's
defaults (open-logic-config.sty) and its complete config (open-logic-complete-config.sty) disagree on defIff, defTrue,
prvIff, prvTrue and several prob* tags, so the reader's own choices are measured: for each \iftag{T}{A}{B} and
\tagitem{T}{A}{B} in a released unit whose branches have no tag construct inside, render both branches (placeholders by
the learned table) and look, whitespace-normalised, which one the unit's own text in the released body contains; for
each tagblock, whether its content is there. A single-tag construct votes for that tag; a list voted off votes off for
every tag in it (\iftag is true when any listed tag is true); a list voted on is kept as evidence. not<T> is the
negation of <T>. FOL/notFOL are set per part in the body and are not learned here.
Writes work/gu/GU_TAGS.json. usage: python -X utf8 -I -B gu_tags.py"""
import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gu_body import Body, unit_paths  # noqa: E402
from gu_place import TOKEN, balanced, unwrap  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "work/gu"
B = chr(92)
TAGCMD = re.compile(re.escape(B) + r"(iftag|tagitem)(?![A-Za-z])")
NESTED = re.compile(re.escape(B) + r"(iftag|tagitem|tagprob|oliflabeldef)(?![A-Za-z])|" + re.escape(B) + r"begin\{tag")
BLOCK = re.compile(re.escape(B) + r"begin\{tagblock\}")
ENDBLOCK = B + "end{tagblock}"
WS = re.compile(r"\s+")


def norm(t):
    return WS.sub(" ", t).strip()


def rend(t, table):
    miss = []

    def rep(m):
        if m.group(0) in table:
            return table[m.group(0)]
        miss.append(m.group(0))
        return m.group(0)
    return TOKEN.sub(rep, t), miss


def base(tag):
    tag = tag.strip()
    return (tag[3:], True) if tag.startswith("not") and len(tag) > 3 and tag[3].isupper() else (tag, False)


def main():
    table = json.loads((G / "GU_RENDERINGS.json").read_text(encoding="utf-8"))["table"]
    body = Body(G / "before/reader/full-reader-resolved-body.tex")
    paths = unit_paths("before")
    single = collections.defaultdict(lambda: collections.Counter())
    lists_on, lists_off = collections.Counter(), collections.Counter()
    examples = collections.defaultdict(list)
    records = []
    for uid, p in sorted(paths.items()):
        u = unwrap((G / "before/gu" / p).read_bytes().decode("utf-8"))
        own = norm(body.own_text(uid))
        for m in TAGCMD.finditer(u):
            try:
                tags, j = balanced(u, m.end())
                yes, j = balanced(u, j)
                no, j = balanced(u, j)
            except ValueError:
                continue
            if NESTED.search(yes) or NESTED.search(no):
                continue
            ry, my = rend(yes, table)
            rn, mn = rend(no, table)
            if my or mn:
                continue
            ry, rn = norm(ry), norm(rn)
            if m.group(1) == "tagitem":
                ry = norm(B + "item " + ry) if ry else ""
                rn = norm(B + "item " + rn) if rn else ""
            if ry == rn or (ry and rn and (ry in rn or rn in ry)):
                continue
            vote = None
            if ry and len(ry) >= 6 and ry in own and not (rn and rn in own):
                vote = True
            elif rn and len(rn) >= 6 and rn in own and not (ry and ry in own):
                vote = False
            elif not rn and ry and len(ry) >= 12 and ry not in own:
                vote = False
            elif not ry and rn and len(rn) >= 12 and rn not in own:
                vote = True
            if vote is None:
                continue
            tl = [t.strip() for t in tags.split(",") if t.strip()]
            records.append({"uid": uid, "kind": m.group(1), "tags": tl, "vote": vote, "yes": ry[:70], "no": rn[:70]})
            tl_eff = [t for t in tl if base(t)[0] not in ("FOL",)]
            if not tl_eff or len(tl_eff) != len(tl):
                continue
            if len(tl) == 1:
                t, neg = base(tl[0])
                single[t][vote != neg] += 1
                if len(examples[t]) < 3:
                    examples[t].append((uid, tl[0], vote, (ry or rn)[:60]))
            elif vote:
                lists_on[",".join(tl)] += 1
            else:
                lists_off[",".join(tl)] += 1
                for x in tl:
                    t, neg = base(x)
                    single[t][neg] += 1  # all listed false: x false, so t is false unless x is not<t>
        k = 0
        while True:
            mb = BLOCK.search(u, k)
            if not mb:
                break
            try:
                tags, j = balanced(u, mb.end())
            except ValueError:
                break
            e = u.find(ENDBLOCK, j)
            if e < 0:
                break
            content = u[j:e]
            k = e + len(ENDBLOCK)
            if NESTED.search(content):
                continue
            rc, mc = rend(content, table)
            rc = norm(rc)
            if mc or len(rc) < 20:
                continue
            vote = rc in own
            tl = [t.strip() for t in tags.split(",") if t.strip()]
            records.append({"uid": uid, "kind": "tagblock", "tags": tl, "vote": vote, "yes": rc[:70], "no": ""})
            if any(base(t)[0] == "FOL" for t in tl):
                continue
            if len(tl) == 1:
                t, neg = base(tl[0])
                single[t][vote != neg] += 1
            elif vote:
                lists_on[",".join(tl)] += 1
            else:
                lists_off[",".join(tl)] += 1
                for x in tl:
                    t, neg = base(x)
                    single[t][neg] += 1
    states, report = {}, {}
    for t, c in sorted(single.items()):
        on, off = c[True], c[False]
        states[t] = on > off
        report[t] = {"on_votes": on, "off_votes": off, "examples": examples.get(t, [])}
    # a list voted on needs one of its tags on
    unexplained = [l for l in lists_on if not any(states.get(base(x)[0], None) is not None and (states[base(x)[0]] != base(x)[1]) for x in l.split(","))]
    out = {"states": states, "report": report, "lists_on": dict(lists_on), "lists_off": dict(lists_off),
           "lists_on_unexplained": unexplained, "records": records}
    (G / "GU_TAGS.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for t in sorted(states):
        r = report[t]
        flag = "  CONFLICT" if r["on_votes"] and r["off_votes"] else ""
        print(f"{t:14s} {'ON ' if states[t] else 'off'}  on {r['on_votes']:3d}  off {r['off_votes']:3d}{flag}")
    print("lists voted on but no listed tag on:", unexplained)


if __name__ == "__main__":
    main()
