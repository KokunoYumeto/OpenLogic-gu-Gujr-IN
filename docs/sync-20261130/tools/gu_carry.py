r"""Gujarati: carry the placed blocks of the resolved body into the compiled reader (30 Nov 2026, session 5c7e951b fork 1,
Claude Opus 5.5 at effort max). reader/full-reader.tex holds the same 722 nested blocks as
reader/full-reader-resolved-body.tex. Starts from the RELEASED full-reader.tex (before/), after checking that the
current after/ file differs from it only inside blocks (its skeleton, every top-level block emptied, must be equal);
every block whose own text changed in the resolved body (after vs before) is set; all 722 must then be equal.
Writes after/reader/full-reader.tex. usage: python -X utf8 -I -B gu_carry.py"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gu_body import Body  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "work/gu"


def skeleton(b):
    tops = [u for u in b.span if not any(u in kids for kids in b.children.values())]
    t, out, pos = b.text, [], 0
    for s, e, u in sorted((b.span[u][0], b.span[u][1], u) for u in tops):
        out.append(t[pos:s])
        out.append("%%BLOCK " + u + "%%\n")
        pos = e
    out.append(t[pos:])
    return "".join(out)


def main():
    rb0 = Body(G / "before/reader/full-reader-resolved-body.tex")
    rb1 = Body(G / "after/reader/full-reader-resolved-body.tex")
    rel = Body(G / "before/reader/full-reader.tex")
    cur = Body(G / "after/reader/full-reader.tex")
    if skeleton(rel) != skeleton(cur):
        a, b = skeleton(rel), skeleton(cur)
        i = next(k for k in range(min(len(a), len(b))) if a[k] != b[k])
        sys.exit("the current full-reader.tex differs from the released one outside the blocks, near: "
                 + repr(a[max(0, i - 120):i + 120]) + " vs " + repr(b[max(0, i - 120):i + 120]))
    changed = [u for u in rb1.span if rb1.own_text(u) != rb0.own_text(u)]
    for u in changed:
        assert rel.own_text(u) == rb0.own_text(u), u
        rel.set_own_text(u, rb1.own_text(u))
    rel.path = G / "after/reader/full-reader.tex"
    rel.write()
    chk = Body(G / "after/reader/full-reader.tex")
    mism = [u for u in rb1.span if chk.own_text(u) != rb1.own_text(u)]
    print("blocks:", len(chk.span), "| carried:", len(changed), "| differing from the resolved body afterwards:", len(mism))
    if mism:
        sys.exit(1)


if __name__ == "__main__":
    main()
