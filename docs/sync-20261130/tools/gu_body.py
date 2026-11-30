r"""Gujarati resolved body: the block tree and each unit's own text (30 Nov 2026, session 5c7e951b fork 1, Claude Opus 5.5
at effort max). reader/full-reader-resolved-body.tex nests blocks ('% BEGIN OLP-nnnn' .. '% END OLP-nnnn'): a driver's
block contains the blocks of the units it imports. own_text(uid) is the block's text with every child block replaced
by a line '%%CHILD OLP-nnnn%%'; set_own_text writes a new own text back with the children in place.
usage (diagnostic): python -X utf8 -I -B gu_body.py diff SIDE OLP-nnnn [OLP-nnnn ...]"""
import difflib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "work/gu"
B = chr(92)
MARK = re.compile(r"^% (BEGIN|END) (OLP-\d{4})$", re.M)


class Body:
    def __init__(self, path):
        self.path = pathlib.Path(path)
        raw = self.path.read_bytes().decode("utf-8")
        self.crlf = "\r\n" in raw
        self.text = raw.replace("\r\n", "\n")
        self.parse()

    def parse(self):
        self.span, self.children, stack = {}, {}, []
        for m in MARK.finditer(self.text):
            kind, uid = m.group(1), m.group(2)
            if kind == "BEGIN":
                stack.append((uid, m.end() + 1))  # content starts after the marker line
                self.children.setdefault(uid, [])
            else:
                top, start = stack.pop()
                assert top == uid, (top, uid)
                self.span[uid] = (start, m.start())  # content up to the END marker line
                if stack:
                    self.children.setdefault(stack[-1][0], []).append(uid)
        assert not stack

    def own_text(self, uid):
        s, e = self.span[uid]
        out, pos = [], s
        for c in self.children.get(uid, []):
            cs, ce = self.span[c]
            begin_line = self.text.rfind("\n", 0, cs - 1) + 1  # the '% BEGIN c' line
            end_line_end = self.text.find("\n", ce) + 1         # through the '% END c' line
            out.append(self.text[pos:begin_line])
            out.append("%%CHILD " + c + "%%\n")
            pos = end_line_end
        out.append(self.text[pos:e])
        return "".join(out)

    def set_own_text(self, uid, new_own):
        s, e = self.span[uid]
        pieces = re.split(r"^%%CHILD (OLP-\d{4})%%\n", new_own, flags=re.M)
        rebuilt = [pieces[0]]
        for i in range(1, len(pieces), 2):
            c = pieces[i]
            cs, ce = self.span[c]
            begin_line = self.text.rfind("\n", 0, cs - 1) + 1
            end_line_end = self.text.find("\n", ce) + 1
            rebuilt.append(self.text[begin_line:end_line_end])
            rebuilt.append(pieces[i + 1])
        assert [c for c in re.findall(r"^%%CHILD (OLP-\d{4})%%$", new_own, flags=re.M)] == self.children.get(uid, [])
        self.text = self.text[:s] + "".join(rebuilt) + self.text[e:]
        self.parse()

    def write(self):
        self.path.write_bytes((self.text.replace("\n", "\r\n") if self.crlf else self.text).encode("utf-8"))


def unit_paths(side):
    out = {}
    for line in (G / side / "units.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            d = json.loads(line)
            out[d["id"]] = d["path"]
    return out


if __name__ == "__main__" and sys.argv[1] == "diff":
    side = sys.argv[2]
    body = Body(G / side / "reader/full-reader-resolved-body.tex")
    paths = unit_paths(side)
    print("blocks:", len(body.span))
    for uid in sys.argv[3:]:
        u = (G / side / "gu" / paths[uid]).read_bytes().decode("utf-8").replace("\r\n", "\n")
        own = body.own_text(uid)
        print("=====", uid, paths[uid])
        for l in difflib.unified_diff(u.split("\n"), own.split("\n"), "unit", "body", lineterm="", n=0):
            print("   ", l[:200])
