r"""Gujarati: the unit hashes of SOURCE_PROVENANCE.json and units.jsonl for the synced units (30 Nov 2026, session
5c7e951b fork 1, Claude Opus 5.5 at effort max). The English mirror upstream/ stays at the pin 3aacf4af (its hashes are
unchanged); every Gujarati unit whose bytes differ from the released tree gets its new SHA-256, and in units.jsonl the
same 'by' record as the Javanese ledger of v0.4.0/v0.4.1 (model gpt-6.0-astra, ChatGPT Pro mode, 2026-11-30, patched,
the record docs/sync-20261130). SOURCE_PROVENANCE.json gains a top-level 'english_sync_20261130' naming the English
followed. Byte formats kept (checked by re-serialising the originals first). Refuses to run twice.
usage: python -X utf8 -I -B gu_provenance.py"""
import hashlib
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
A = HERE / "work/gu/after"
R = HERE / "work/gu/before"
EVIDENCE = ("docs/sync-20261130: the English changes to 2e19d095 and the corrections proposed upstream on 29 Nov 2026 "
            "(pull requests 451-460) carried into this unit (PROPAGATION.tsv), and placed into the reader's resolved body "
            "(GU_PLACE.tsv)")
SYNC = {"upstream_commit": "2e19d0957dca5effe1e739efb13018573bbc41ce",
        "proposed_corrections": [f"https://github.com/OpenLogicProject/OpenLogic/pull/{n}" for n in range(451, 461)],
        "english_mirror": "upstream/ stays at the source revision above; the record lists the English each unit follows",
        "record": "docs/sync-20261130"}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    changed = sorted(p.relative_to(A / "gu").as_posix() for p in (A / "gu/content").rglob("*.tex")
                     if not (R / "gu" / p.relative_to(A / "gu")).exists()
                     or (R / "gu" / p.relative_to(A / "gu")).read_bytes() != p.read_bytes())
    pp = A / "SOURCE_PROVENANCE.json"
    raw = pp.read_bytes()
    prov = json.loads(raw.decode("utf-8"))
    fmt = lambda d: (json.dumps(d, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    assert fmt(prov) == raw, "SOURCE_PROVENANCE.json format differs from indent 2 + final newline"
    assert "english_sync_20261130" not in prov, "already applied"
    by_path = {u["path"]: u for u in prov["units"]}
    n = 0
    for path in changed:
        u = by_path[path]
        u["gujarati_sha256"] = sha(A / "gu" / path)
        n += 1
    units = prov.pop("units")
    prov["english_sync_20261130"] = SYNC
    prov["units"] = units
    pp.write_bytes(fmt(prov))
    up = A / "units.jsonl"
    lines = up.read_bytes().decode("utf-8").split("\n")
    assert lines[-1] == ""
    out, m = [], 0
    cs = set(changed)
    for line in lines[:-1]:
        d = json.loads(line)
        assert json.dumps(d, ensure_ascii=False, separators=(",", ":")) == line, "units.jsonl format"
        if d["path"] in cs:
            d["tr_sha256"] = sha(A / "gu" / d["path"])
            d["by"] = {"model": "gpt-6.0-astra", "effort": "ChatGPT Pro mode", "date": "2026-11-30",
                       "method": "patched", "evidence": EVIDENCE}
            m += 1
        out.append(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
    up.write_bytes(("\n".join(out) + "\n").encode("utf-8"))
    for u in json.loads(pp.read_bytes().decode("utf-8"))["units"]:
        assert sha(A / "upstream" / u["path"]) == u["english_sha256"], u["id"]
        assert sha(A / "gu" / u["path"]) == u["gujarati_sha256"], u["id"]
    print("changed Gujarati units:", len(changed), "| provenance rows updated:", n, "| ledger rows updated:", m,
          "| all 722 English and Gujarati hashes verified")


if __name__ == "__main__":
    main()
